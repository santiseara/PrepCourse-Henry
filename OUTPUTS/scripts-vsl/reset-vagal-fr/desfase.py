import subprocess,json,os,cv2,numpy as np
from scipy.signal import fftconvolve
def a(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
D={}
for g in range(3):
    if not os.path.exists(f'heygen/av{g}.mp4'): print('falta',g);D[str(g)]=.8;continue
    x,y=a(f'heygen/av{g}.mp4'),a(f'heygen/sube/av{g}.wav');R=[]
    for t in(4,25,46):
        r=y[t*8000:(t+5)*8000];b=max(0,t-3);z=x[b*8000:(t+9)*8000];c=fftconvolve(z,r[::-1],'valid');R.append(round(b+c.argmax()/8000-t,3))
    v=cv2.VideoCapture(f'heygen/av{g}.mp4');print(g,R,[v.get(k) for k in(3,4,5,7)],round(len(y)/8000,1));D[str(g)]=sorted(R)[1]
json.dump(D,open('desfase.json','w'))
