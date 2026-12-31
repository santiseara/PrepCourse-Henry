import json,subprocess,sys,cv2,numpy as np
g=sys.argv[1];F=f'../vsl/vsl-reset-vagal-fr-'+{'o1':'1-nuque','o2':'2-nuit','o3':'3-analyses'}[g]+'.mp4'
L=json.load(open('linea.json'));M=json.load(open('mapa.json'));D=json.load(open('desfase.json'));n0=L[g]['n']
def fr(f,t,n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,t):.4f}','-i',f,'-vf','fps=30,scale=180:320,format=gray','-frames:v',str(n),'-f','rawvideo','-'],capture_output=True).stdout,np.uint8).astype(np.float32).reshape(-1,320,180)
R=[]
for G,off in((g,0),('c',n0)):
    for p in L[G]['P']:
        if p['t'][0]!='A' or p['f1']-p['f0']<34 or (G=='c' and g!='o1'and p['i']%3): continue
        z=1.0 if p['i']%2 else 1.09;n=min(70,p['f1']-p['f0']-14);A=fr(F,(p['f0']+off)/30+.2,n);k,f=M[f"{G}-{p['i']}"];B=fr(f'heygen/av{k}.mp4',f/30+D[str(k)]+.2-.2,n+12)
        if z!=1: w,h=int(180/z),int(320/z);x,y=(180-w)//2,int((320-h)*.32);B=np.stack([cv2.resize(b[y:y+h,x:x+w],(180,320)) for b in B])
        a=A[:,60:215,35:145];e=[np.abs(a-B[o:o+len(a),60:215,35:145]).mean() for o in range(12)];R.append((G,p['i'],(int(np.argmin(e))-6)/30,round(float(min(e)),2)))
print(g,'planos',len(R),'desfases',sorted({round(r[2],3) for r in R}),'error max',max(r[3] for r in R),[r for r in R if abs(r[2])>.04])
# voz real del MP4 contra los subtitulos
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float);e=np.sqrt((x[:len(x)//160*160].reshape(-1,160)**2).mean(1));th=np.percentile(e,95)*.06
W=[(w[2],w[3]) for w in L[g]['W']]+[(w[2]+n0/30,w[3]+n0/30) for w in L['c']['W']];d=[]
for a,b in zip(W,W[1:]):
    if b[0]-a[1]>.2:
        k=int(b[0]*100);on=[j for j in range(max(6,k-25),min(len(e),k+25)) if e[j]>th and e[j-6:j].max()<th]
        if on: d.append(min(on,key=lambda j:abs(j-k))/100-b[0])
d=np.array(d);c=cv2.VideoCapture(F);N=int(c.get(7));print(g,'subs',len(d),'mediana',round(np.median(d),3),'max',round(abs(d).max(),3),'| cuadros',N,n0+L['c']['n'],'seg',round(N/30,1),'audio',round(len(x)/16000,1),c.get(3),c.get(4),c.get(5))
