import json,os,sys,subprocess,re,numpy as np
P=os.path.dirname(os.path.abspath(__file__)); FF=os.path.expanduser('~/bin/ffmpeg')
src=open(f'{P}/render.py').read(); g={'__file__':f'{P}/render.py'}; sys.argv=['x',sys.argv[1],'nada']; exec(src[:src.index('def cmd(')],g); plan=g['plan']; W=g['W']
def todo(f,vf): return np.frombuffer(subprocess.run([FF,'-v','error','-i',f,'-vf',vf+'format=gray','-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True).stdout,np.uint8)
A=todo(f'{P}/avatar.mp4','scale=180:320,').reshape(-1,320,180).astype(np.float32); V=todo(f'{W}/final.mp4','scale=180:320,').reshape(-1,320,180).astype(np.float32)
from PIL import Image
mal=0;n=0
for p in plan:
    if p['t']!='av': continue
    z=p['z']; w,h=180*z,320*z; x0,y0=(w-180)/2/z,(h-320)*.26/z
    fs=[f for f in range(p['f0']+8,p['f1']-8,max(1,(p['f1']-p['f0'])//12))]
    e=[]
    for s in range(-4,5):
        d=[]
        for f in fs:
            r=np.asarray(Image.fromarray(A[f+s].astype(np.uint8)).resize((180,320),Image.BILINEAR,box=(x0,y0,x0+180/z,y0+320/z))).astype(np.float32); d.append(np.abs(r[30:150,40:140]-V[f][30:150,40:140]).mean())
        e.append(np.mean(d))
    s=int(np.argmin(e))-4; n+=1
    if s: mal+=1; print(f"{p['f0']/25:.1f}s corrido {s} cuadros",[round(x,2) for x in e])
print('planos de avatar',n,'corridos',mal)
