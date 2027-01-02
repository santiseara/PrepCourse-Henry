import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
# cruza movimiento de cara del VSL final con el render de HeyGen, y arranque de voz contra subtitulo
import json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
F=f'../vsl/vsl-numerologia-{IDI}.mp4';L=json.load(open('linea.json'));P={p['i']:p for p in L['P']};M={int(k):v for k,v in json.load(open('mapa.json')).items()};D=json.load(open('desfase.json'))
def g(f,t,n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.4f}','-i',f,'-vf','fps=30,scale=180:320,format=gray','-frames:v',str(n),'-f','rawvideo','-'],capture_output=True).stdout,np.uint8).astype(np.float32).reshape(-1,320,180)
def mov(X): return np.abs(np.diff(X[:,60:150,50:135],axis=0)).mean((1,2))
def uno(i):
    p=P[i];a=.3;n=min(75,p['f1']-p['f0']-12);A=mov(g(F,p['f0']/30+a,n));B=mov(g(f"heygen/av{M[i][0]}.mp4",M[i][1]+D[str(M[i][0])]+a-.2,n+12))
    c=[np.corrcoef(A,B[o:o+len(A)])[0,1] for o in range(12)];k=int(np.argmax(c));return i,round(c[k],2),round((k-6)/30,3)
ks=[i for i in M if P[i]['f1']-P[i]['f0']>40];R=list(ThreadPoolExecutor(4).map(uno,ks));print('avatar',len(R),'corr min',min(r[1] for r in R),'desfases',sorted(set(r[2] for r in R)));print([r for r in R if abs(r[2])>.04 or r[1]<.8])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float);e=np.sqrt((x[:len(x)//160*160].reshape(-1,160)**2).mean(1));th=np.percentile(e,95)*.06
W=L['W'];d=[]
for a,b in zip(W,W[1:]):
    if b[2]-a[3]>.25:
        k=int(b[2]*100);z=np.arange(max(0,k-25),k+25);on=[j for j in z if e[j]>th and e[max(0,j-6):j].max()<th]
        if on: d.append(min(on,key=lambda j:abs(j-k))/100-b[2])
d=np.array(d);print('subs: pausas',len(d),'mediana',np.median(d).round(3),'p90 abs',np.percentile(abs(d),90).round(3))
