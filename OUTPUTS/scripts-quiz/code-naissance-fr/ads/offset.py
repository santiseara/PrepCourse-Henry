import subprocess,os,json,numpy as np
FF=os.path.expanduser('~/bin/ffmpeg'); P=json.load(open('pos.json')); O={}
def au(f): return np.frombuffer(subprocess.run([FF,'-v','error','-i',f,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,'f4')
C={k:au(f'heygen/{k}.mp4') for k in ('cuisine','bureau','jardin','salon','cafe')}
for n in range(1,11):
    k,p=P['pos'][str(n)]; a=au(f'voz/F{n:02d}.wav'); c=C[k]
    def co(seg,near):
        i0=max(0,int((near-1.5)*8000)); w=c[i0:i0+len(seg)+int(3.5*8000)]; N=1<<int(np.ceil(np.log2(len(w)+len(seg)))); r=np.fft.irfft(np.fft.rfft(w,N)*np.conj(np.fft.rfft(seg,N)),N)[:len(w)-len(seg)+1]; j=int(r.argmax()); return i0/8000+j/8000-near, r[j]/np.sqrt((seg**2).sum()*(w[j:j+len(seg)]**2).sum())
    x,q=co(a[:5*8000],p); m=len(a)//8000-6; y,q2=co(a[m*8000:(m+5)*8000],p+m)
    O[n]=round(float(x),3); print(n,k,'inicio',round(x,3),round(float(q),2),'final',round(y,3),round(float(q2),2))
json.dump(O,open('offset.json','w'))
