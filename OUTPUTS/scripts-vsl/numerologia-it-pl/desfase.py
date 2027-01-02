import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
# mide cuanto silencio agrega HeyGen al principio
import subprocess,json,numpy as np
from scipy.signal import fftconvolve
def a(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
D={}
for g in [g for g in range(4) if os.path.exists(f'heygen/av{g}.mp4')]:
    x,y=a(f'heygen/av{g}.mp4'),a(f'heygen/sube/av{g}.wav');R=[]
    for t in (10,50,82):
        r=y[t*8000:(t+5)*8000];b=max(0,t-3);z=x[b*8000:(t+9)*8000];c=fftconvolve(z,r[::-1],'valid');k=c.argmax();R.append(round(b+k/8000-t,3))
    v=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate,duration,start_time','-of','csv=p=0',f'heygen/av{g}.mp4'],capture_output=True,text=True).stdout.strip()
    print(g,R,v,round(len(y)/8000,1));D[str(g)]=R[1]
[D.setdefault(str(g),.8) for g in range(4)]
json.dump(D,open('desfase.json','w'))
