# recorta pausas (>MAX -> KEEP), acelera K, normaliza, y saca tiempos por palabra alineados al guion
import sys,json,re,subprocess,numpy as np,difflib,unicodedata,os
from scipy.io import wavfile
SR=48000; FF='/Users/santiagoseara/bin/ffmpeg'
KV={'06':1.06,'07':1.06,'08':1.06,'09':1.06,'10':1.03,'01':1.0,'02':1.06,'03':1.08,'04':1.06,'05':1.06}
def load(p,k=1):
    r=subprocess.run([FF,'-v','error','-i',p,'-af',f'atempo={k},highpass=f=60','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).copy()
q={x[0]:x[2] for x in json.load(open('voz/cola.json'))}
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=6)
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
for v in sys.argv[1:]:
    y=load(f'voz/web/FR3_{v}.wav',KV[v]); h=SR//100; e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); th=max(e.max()*.02,.0025); s=e<th
    out=[];i=0;n=len(e); MAX,KEEP=.42,.34
    while i<n:
        j=i
        while j<n and s[j]==s[i]: j+=1
        if s[i]:
            d=(j-i)*.01; k=.03 if i==0 or j==n else (KEEP if d>MAX else d); a=y[i*h:i*h+int(k*SR/2)]; b=y[j*h-int(k*SR/2):j*h]; out+=[a,b]
        else: out.append(y[i*h:j*h])
        i=j
    z=np.concatenate(out); z=z/np.abs(z).max()*.8; wavfile.write(f'wav/{v}.wav',SR,z.astype(np.float32))
    g,_=M.transcribe(f'wav/{v}.wav',language='fr',word_timestamps=True,beam_size=3); W=[(w.word.strip(),w.start,w.end) for x in g for w in x.words]
    T=[t for t in q[f'FR3_{v}'].split() if nz(t)]
    A=[nz(t) for t in T]; B=[nz(w[0]) for w in W]; t0=[None]*len(T);t1=[None]*len(T)
    for a,b,c in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for k in range(c): t0[a+k],t1[a+k]=W[b+k][1],W[b+k][2]
    cov=sum(x is not None for x in t0)/len(T)
    i=0
    while i<len(T):
        if t0[i] is None:
            j=i
            while j<len(T) and t0[j] is None: j+=1
            lo=t1[i-1] if i else 0.; hi=t0[j] if j<len(T) else len(z)/SR; L=[len(x)+1 for x in A[i:j]]; c=lo
            for k in range(i,j): t0[k]=c; c+=(hi-lo)*L[k-i]/sum(L); t1[k]=c
            i=j
        else: i+=1
    json.dump(dict(w=T,t0=[round(float(x),3) for x in t0],t1=[round(float(x),3) for x in t1],d=len(z)/SR),open(f'wav/{v}.json','w'),ensure_ascii=False)
    print(v,round(len(y)/SR,1),'->',round(len(z)/SR,1),'cobertura',round(cov,2),flush=True); print(' '.join(f'{t}@{a:.1f}' for t,a in zip(T,t0)))
