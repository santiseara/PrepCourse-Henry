# voz/final_{o1,o2,o3,c}.wav + linea.json: planos con cuadros y palabras con tiempo (30 fps)
import json,re,wave,difflib,unicodedata,numpy as np
SR=24000;N=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe')).encode('ascii','ignore').decode());MAXS=.42;GAP=.32
L=[l.rstrip('\n').split('|') for l in open('guion.txt') if l[0]!='#'];OUT={}
for G,bl in(('o1',['o1']),('o2',['o2']),('o3',['o3']),('c',['c1','c2','c3','c4','c5'])):
    P=[dict(i=i,b=l[0],t=l[1],v=l[2],tx=l[3]) for i,l in enumerate(x for x in L if x[0] in bl)];pos=0;au=[];WT=[];lim={}
    for b in bl:
        w=wave.open(f'voz/{b}.wav');assert w.getframerate()==SR;x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32);W=json.load(open(f'voz/{b}.json'));q=[p for p in P if p['b']==b]
        T=[]
        for p in q:
            for t in p['tx'].split():
                if N(t): T.append([p['i'],t])
                elif T: T[-1][1]+='\u00a0'+t
        gs=''.join(N(t) for _,t in T);hs='';hc=[]
        for t,a,e in W:
            n=N(t)
            for k in range(len(n)): hs+=n[k];hc.append((a+(e-a)*k/len(n),a+(e-a)*(k+1)/len(n)))
        m={}
        for a,c,n in difflib.SequenceMatcher(None,gs,hs,autojunk=False).get_matching_blocks():
            for k in range(n): m[a+k]=hc[c+k]
        ks=sorted(m);T0=np.interp(range(len(gs)),ks,[m[k][0] for k in ks]);T1=np.interp(range(len(gs)),ks,[m[k][1] for k in ks]);ws=[];c=0
        for i,t in T: n=len(N(t));ws.append([i,t,float(T0[c]),float(T1[c+n-1])]);c+=n
        h=SR//100;r=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))/32768+1e-9);s=np.convolve(r,np.ones(5)/5,'same');sil=s<-42;S=[];i=0
        while i<len(sil):
            if sil[i]:
                j=i
                while j<len(sil) and sil[j]: j+=1
                S.append((i/100,j/100));i=j
            else: i+=1
        for k in range(1,len(ws)):   # palabra tras pausa: arranque real de la voz
            for a,e in S:
                if e-a>.12 and a<ws[k][2]<e and ws[k][3]>e: ws[k][2]=e
        keep=[];c=0;D=len(x)/SR
        for a,e in S:
            if a<.05: c=max(0,e-.05);continue
            if e>D-.05: D=min(D,a+.08);break
            if e-a>MAXS: keep.append((c,a+MAXS/2));c=e-MAXS/2
        keep.append((c,D))
        def mp(t):
            o=0
            for a,e in keep:
                if t<a: return o
                if t<=e: return o+t-a
                o+=e-a
            return o
        y=np.concatenate([x[int(a*SR):int(e*SR)] for a,e in keep]);y*=10**((-19-20*np.log10(np.sqrt((y**2).mean())/32768))/20)
        for k in range(1,len(ws)):
            if ws[k][0]!=ws[k-1][0]:
                t=(ws[k-1][3]+ws[k][2])/2;C=[(a,e) for a,e in S if a<t+.3 and e>t-.3]
                if C: a,e=min(C,key=lambda z:abs((z[0]+z[1])/2-t)-(z[1]-z[0]));t=(a+e)/2 if e-a<.4 else e-.18
                else: i0=max(0,int((t-.15)*100));t=(i0+int(np.argmin(s[i0:i0+30])))/100
                lim[ws[k][0]]=pos+mp(t)
        if pos: lim[q[0]['i']]=pos-GAP/2
        for i,t,a,e in ws: WT.append([i,t,round(pos+mp(a),3),round(pos+mp(e),3)])
        au+=[y,np.zeros(int(GAP*SR),np.float32)];pos+=len(y)/SR+int(GAP*SR)/SR
    A=np.concatenate(au+([np.zeros(int(.7*SR),np.float32)] if G=='c' else []));n=round(len(A)/SR*30);A=np.resize(np.concatenate([A,np.zeros(SR)]),n*SR//30);A=np.clip(A,-32000,32000)
    w=wave.open(f'voz/final_{G}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(A.astype(np.int16).tobytes());w.close()
    F=[0]+[round(lim[p['i']]*30) for p in P[1:]]+[n]
    for p,a,b in zip(P,F,F[1:]): p['f0'],p['f1']=a,b;assert b>a,p
    OUT[G]=dict(P=P,W=WT,n=n);print(G,round(n/30,1),'s avatar',round(sum(p['f1']-p['f0'] for p in P if p['t'][0]=='A')/30,1))
    if G=='c':
        print('precio (placa) empieza en',[p['f0']/30 for p in P if p['v']=='prix'])
        for p in P:
            if p['t'][0]=='B': a,b=map(float,p['v'].split('-'));print('  B',p['v'],'x',round((p['f1']-p['f0'])/30/(b-a),2))
json.dump(OUT,open('linea.json','w'),ensure_ascii=False)
