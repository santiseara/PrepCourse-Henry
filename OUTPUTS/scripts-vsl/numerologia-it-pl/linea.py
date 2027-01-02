import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
# une los bloques, recorta silencios largos y da a cada plano sus cuadros + palabras con tiempo
import json,re,wave,difflib,numpy as np
P=json.load(open('pl.json'));B=json.load(open('bloques.json'));SR=24000
import unicodedata
N=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('ø','o').replace('æ','ae').replace('đ','d').replace('ł','l')).encode('ascii','ignore').decode())
J=lambda s:re.sub(r'\s+([?!:;»])',r'\1',s)
MAXS=.55;GAP=.42
audio=[];pos=0;WT=[];lim={}
for k,b in enumerate(B):
    w=wave.open(f'voz/b{k:02d}.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32);W=json.load(open(f'voz/b{k:02d}.json'))
    G=[(p,t) for p in b for t in J(P[p]['tx']).split() if N(t)]
    gs=''.join(N(t) for _,t in G);hs='';hc=[]
    for t,a,e in W:
        n=N(t)
        for q in range(len(n)): hs+=n[q];hc.append((a+(e-a)*q/len(n),a+(e-a)*(q+1)/len(n)))
    m={}
    for a,c,n in difflib.SequenceMatcher(None,gs,hs,autojunk=False).get_matching_blocks():
        for q in range(n): m[a+q]=hc[c+q]
    ks=sorted(m);T0=np.interp(np.arange(len(gs)),ks,[m[i][0] for i in ks]);T1=np.interp(np.arange(len(gs)),ks,[m[i][1] for i in ks])
    ws=[];c=0
    for p,t in G: n=len(N(t));ws.append([p,t,float(T0[c]),float(T1[c+n-1])]);c+=n
    # energia cada 10 ms
    h=SR//100;r=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))/32768+1e-9);s=np.convolve(r,np.ones(5)/5,'same')
    q=s<-42;S=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            S.append((i/100,j/100));i=j
        else: i+=1
    # tramos que se conservan
    keep=[];c=0;D=len(x)/SR
    for a,e in S:
        if a<.05: c=max(0,e-.05);continue
        if e>D-.05: D=min(D,a+.06);break
        if e-a>MAXS: keep.append((c,a+MAXS/2));c=e-MAXS/2
    keep.append((c,D))
    def mp(t):
        o=0
        for a,e in keep:
            if t<a: return o
            if t<=e: return o+t-a
            o+=e-a
        return o
    y=np.concatenate([x[int(a*SR):int(e*SR)] for a,e in keep])
    y*= 10**((-19-20*np.log10(np.sqrt((y**2).mean())/32768))/20)
    # limite entre planos: el centro del silencio (o minimo de energia) mas cercano al cambio de palabra
    for i in range(1,len(ws)):
        if ws[i][0]!=ws[i-1][0]:
            t=(ws[i-1][3]+ws[i][2])/2;C=[(a,e) for a,e in S if a<t+.35 and e>t-.35]
            if C: a,e=min(C,key=lambda z:abs((z[0]+z[1])/2-t)-(z[1]-z[0]));t=(a+e)/2 if e-a<.5 else e-.25
            else: i0=int((t-.18)*100);t=(i0+int(np.argmin(s[i0:i0+36])))/100
            lim[ws[i][0]]=pos+mp(t)
    if k: lim[b[0]]=pos-GAP/2
    for p,t,a,e in ws: WT.append([p,t,round(pos+mp(a),3),round(pos+mp(e),3)])
    audio+= [np.zeros(int(GAP*SR),np.float32)] if False else []
    audio.append(y);pos+=len(y)/SR;audio.append(np.zeros(int(GAP*SR),np.float32));pos+=int(GAP*SR)/SR
A=np.concatenate(audio+[np.zeros(int(.6*SR),np.float32)]);A=np.clip(A,-32000,32000)
w=wave.open('voz/final.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(A.astype(np.int16).tobytes());w.close()
tot=len(A)/SR;F=[0]+[round(lim[i]*30) for i in range(1,len(P))]+[int(tot*30)]
for p,a,b in zip(P,F,F[1:]): p['f0'],p['f1']=a,b;assert b>a,p['i']
json.dump(dict(P=P,W=WT,tot=tot),open('linea.json','w'),ensure_ascii=False)
print('total',round(tot,1),'avatar',round(sum(p['f1']-p['f0'] for p in P if p['t']=='A')/30,1));R=[(p['i'],round((p['f1']-p['f0'])/(p['b']-p['a']),2)) for p in P if p['t']=='B'];print('estiran >1.3',[r for r in R if r[1]>1.3]);print('boton (placa 192)',P[193]['f0']/30);open('quiz/seg.txt','w').write(str(round(P[193]['f0']/30)))
print('cortos',[(p['i'],p['t'],p['f1']-p['f0']) for p in P if p['f1']-p['f0']<30])
