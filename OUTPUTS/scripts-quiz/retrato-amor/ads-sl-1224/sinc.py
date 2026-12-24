import subprocess,glob,json,numpy as np
def au(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def mv(p):
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-an','-vf','fps=30,scale=72:128,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,128,72).astype(float)
    return np.abs(np.diff(r[:,35:60],axis=0)).mean((1,2))
import sys
for n in ([int(x) for x in sys.argv[1:]] or range(1,11)):
    f=glob.glob(f'../esloveno/anuncios/RETRATO-SL-{n:02d} - *')[0]; s=f'heygen/a{n:02d}_c.mp4'
    A,B=au(f),au(s); la=[]
    for t in (6,25,45):
        x=B[t*8000:(t+4)*8000]; lo=t*8000-2400; c=np.correlate(A[lo:lo+32000+4800],x,'valid'); la.append(round((np.argmax(c)-2400)/8))
    a,b=mv(f),mv(s); L=min(len(a),len(b))-10; lv=[]
    for i in range(10,L-30,15):
        x=b[i:i+30]
        cs=[np.corrcoef(a[i+k:i+k+30],x)[0,1] for k in range(-8,9)]
        if np.nanmax(cs)>.9: lv.append(int(np.nanargmax(cs))-8)
    u,c=np.unique(lv,return_counts=True); print(n,'audio ms',la,'video cuadros',dict(zip(u.tolist(),c.tolist())))
