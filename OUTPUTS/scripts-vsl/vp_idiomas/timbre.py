# compara timbre: F0 mediana (autocorrelación) y espectro promedio (LTAS, dB) entre wavs; 40 s de cada uno
import sys, numpy as np, subprocess, os
def load(f):
    b=subprocess.run([os.path.expanduser('~/bin/ffmpeg'),'-v','error','-t','40','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.int16).astype(float)/32768
R=None
for f in sys.argv[1:]:
    y=load(f); N=640; F=[]; S=[]
    for i in range(0,len(y)-N,320):
        x=y[i:i+N]
        if np.sqrt((x**2).mean())<0.02: continue
        x=x-x.mean(); ac=np.correlate(x,x,'full')[N-1:]; lo,hi=16000//300,16000//60
        k=lo+np.argmax(ac[lo:hi])
        if ac[k]>0.4*ac[0]: F.append(16000/k)
        S.append(np.abs(np.fft.rfft(x*np.hanning(N)))**2)
    L=10*np.log10(np.mean(S,0)+1e-12); L-=L.max()
    bands=np.array([L[a:b].mean() for a,b in [(5,15),(15,40),(40,80),(80,160),(160,320)]])
    if R is None: R=bands
    print(f.split('/')[-1],'F0 med',round(float(np.median(F)),1),'p25/p75',np.percentile(F,[25,75]).round(1),'LTAS bandas',bands.round(1),'dif vs 1º',round(float(np.abs(bands-R).mean()),2))
