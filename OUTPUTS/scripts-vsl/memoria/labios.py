# Diferencia directa de imagen: qué cuadro del render original es el que se ve en cada momento (decodificando en orden, sin saltos).
import json,os,sys,subprocess,numpy as np
P=os.path.dirname(os.path.abspath(__file__)); FF=os.path.expanduser('~/bin/ffmpeg')
def todo(f):
    b=subprocess.run([FF,'-v','error','-i',f,'-vf','scale=90:160,format=gray','-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True).stdout; return np.frombuffer(b,np.uint8).reshape(-1,160,90).astype(np.float32)
H=[todo(f'{P}/heygen_parte{k}.mp4') for k in (1,2,3)]; OFF=json.load(open(f'{P}/desfase.json')); M=json.load(open(f'{P}/avatar_mapa.json'))
for f in sys.argv[1:]:
    A=todo(f); print(os.path.basename(f),len(A),'cuadros'); r=[]
    for m in M:
        for fr in range(m['f0']+15,m['f1']-40,max(1,(m['f1']-m['f0'])//4)):
            q=round(m['pos']+fr-m['f0']+OFF[str(m['parte'])]*25); h=H[m['parte']]
            reg=(slice(None),slice(20,75),slice(25,65)); a=A[fr:fr+30][reg]; best=[]
            for s in range(-12,13):
                if q+s<0 or q+s+30>len(h): best.append(1e9); continue
                b=h[q+s:q+s+30][reg]; aa=np.diff(a,axis=0).reshape(29,-1); bb=np.diff(b,axis=0).reshape(29,-1); e1=np.abs(aa).mean(1);e2=np.abs(bb).mean(1); best.append(np.abs(a-b).mean() if 'avatar' in f else -np.corrcoef(e1,e2)[0,1])
            r.append((fr/25,int(np.argmin(best))-12))
    print(' '.join(f'{t:.0f}s:{s:+d}' for t,s in r))
