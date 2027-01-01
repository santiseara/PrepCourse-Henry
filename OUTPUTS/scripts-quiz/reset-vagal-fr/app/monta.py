# monta.py id... -> out/<id>.mp4 + out/<id>.json (subtitulos). Voz en su ciclo + respiracion suave + figura
import json,sys,re,subprocess,difflib,os,numpy as np,wave
SR=24000;S={s['id']:s for s in json.load(open('sesiones.json'))};LT=json.load(open('lotes.json'));N=lambda s:re.findall(r'\w+',s.lower().replace('œ','oe'))
PL={'soupir':['soupir']*11,'expire':['expire']*15,'fredonne':['fredonne']*11,'eau':['eau']*7,'nuque':['expire']+['nuque-oui']*3+['nuque-non']*3+['nuque-cote']*5+['expire']*3,
'machoire':['machoire']*4+['machoire-main']*4+['machoire']*2,'epaules':['epaules']*5+['epaules-cercle']*3+['epaules']*2,'regard':['regard-d']*5+['regard-g']*3+['expire']*2,'main':['main']*15,
'energie':['marche']*8+['tapote']*3+['marche']*3+['expire'],'point':['expire']+['point']*11+['expire']*3,'cercles':['cercles']*13+['expire']*2,'contre':['expire']+['contre-front']*3+['contre-nuque']*3+['contre-cote']*4+['expire']*4,
'sos1':['soupir']*5,'sos2':['expire']*5,'sos3':['pieds']*6,'nuit1':['nuit']*20,'nuit2':['nuit']*25,'nuit3':['nuit']*20,'dormir':['nuit']*50,'dur':['main']*18}
def lee(k):
    w=wave.open(f'voz/{k}.wav');assert w.getframerate()==SR and w.getnchannels()==1;return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
def frases(k):
    ids=LT[int(k[1])];tx=[(i,j,t) for i in ids for j,(c,t) in enumerate(S[i]['c'])];W=json.load(open(f'voz/{k}.json'));x=lee(k)
    g=[];own=[]
    for q,(i,j,t) in enumerate(tx):
        for z in N(t): g.append(z);own.append(q)
    h=[];hw=[]
    for a,w in enumerate(W):
        for z in N(w[0]): h.append(z);hw.append(a)
    lo={};hi={}
    for a,b,n in difflib.SequenceMatcher(None,g,h,autojunk=False).get_matching_blocks():
        for d in range(n): q=own[a+d];v=hw[b+d];lo[q]=min(lo.get(q,9**9),v);hi[q]=max(hi.get(q,-1),v)
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')[::240]);cut=[0]
    for q in range(1,len(tx)):
        a,b=W[hi[q-1]][1],W[lo[q]][2];ia,ib=int(a*100),max(int(a*100)+5,int(b*100));sg=e[ia:ib]<.006
        # silencio mas largo entre la ultima palabra de una frase y la primera de la siguiente
        best=(0,ia);st=None
        for z,s in enumerate(list(sg)+[False]):
            if s and st is None: st=z
            if not s and st is not None: best=max(best,(z-st,ia+(st+z)//2));st=None
        assert best[0]>=12,(k,q,tx[q][2][:30],best);cut.append(best[1])
    cut.append(len(e));o={}
    for q,(i,j,t) in enumerate(tx):
        y=x[cut[q]*240:cut[q+1]*240];v=np.where(np.abs(y)>.012)[0];y=y[max(0,v[0]-1200):v[-1]+3600].copy();y[:240]*=np.linspace(0,1,240);y[-2400:]*=np.linspace(1,0,2400);o[(i,j)]=y
    return o
def soplo(L,n,noc,plan):
    rng=np.random.default_rng(4);T=L*n;r=rng.standard_normal(T*SR).astype(np.float32);r=np.convolve(r,np.ones(14)/14,'same');r=r-np.convolve(r,np.ones(160)/160,'same');t=np.arange(T*SR)/SR;p=t%L;ins=4*L/12 if L==10 else 4
    env=np.where(p<ins,np.sin(np.pi*np.clip(p/ins,0,1))**1.3,.8*np.sin(np.pi*np.clip((p-ins)/(L-ins),0,1)**.6)**1.2);return r*env*(.018 if noc else .028)
def main(i):
    s=S[i];L,n=s['L'],s['n'];k=next(f'L{q}' for q,l in enumerate(LT) if i in l);F=frases(k);noc=i[:4]=='nuit' or i=='dormir'
    a=soplo(L,n,noc,PL[i]) if i not in('energie','point','contre','cercles') else np.zeros(L*n*SR,np.float32);sub=[];fin=0
    for j,(c,t) in enumerate(s['c']):
        y=F[(i,j)];y=y*(.13/max(1e-4,np.sqrt((y[np.abs(y)>.02]**2).mean())))*(.75 if noc else 1);st=max(c*L+(1.2 if c==0 else 0.15),fin+.7);A=int(st*SR);assert A+len(y)<len(a),(i,j);a[A:A+len(y)]+=y;fin=st+len(y)/SR;sub.append([round(st,2),round(fin,2),t]);
        if st-c*L>4: print('  corrida',i,j,round(st-c*L,1))
    a=np.clip(a,-.97,.97);os.makedirs('out',exist_ok=True);w=wave.open(f'out/{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype(np.int16).tobytes());w.close()
    assert len(PL[i])==n,(i,len(PL[i]),n);LE={'marche':4};l=[]
    for m in PL[i]: l+=[m]*(L//LE.get(m,{'main':10,'eau':10,'pieds':10}.get(m,12)))
    open(f'out/{i}.txt','w').write(''.join(f"file '{os.path.abspath('fig/loops')}/{m}.mp4'\n" for m in l))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'out/{i}.txt','-i',f'out/{i}.wav','-r','20','-c:v','libx264','-preset','medium','-crf','27','-g','100','-threads','3','-pix_fmt','yuv420p','-c:a','aac','-b:a','64k','-t',str(L*n),'-movflags','+faststart',f'out/{i}.mp4'],check=True)
    os.remove(f'out/{i}.wav');os.remove(f'out/{i}.txt');json.dump(sub,open(f'out/{i}.json','w'),ensure_ascii=False);print(i,L*n,'s',round(os.path.getsize(f'out/{i}.mp4')/1e6,2),'MB voz',round(sum(b-a for a,b,_ in sub)),flush=True)
if sys.argv[1]=='cortes':
    for q in range(len(LT)): o=frases(f'L{q}');print(q,[round(len(y)/SR,1) for y in o.values()])
else:
    for i in sys.argv[1:]: main(i)
