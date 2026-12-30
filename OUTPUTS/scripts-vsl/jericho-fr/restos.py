# busca restos del subtitulo viejo (claros con borde negro) en la franja, despues de motas.limpiar
import json,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from motas import limpiar
C=json.load(open('clips.json'))
def det(a):
    c=a[600:690,200:1080];B,G,R=[c[...,k].astype(int) for k in (2,1,0)]
    m=(((R>200)&(G>170)&(B<110))|(np.minimum(np.minimum(R,G),B)>205)).astype(np.uint8)
    blk=cv2.dilate((c.max(2)<60).astype(np.uint8),np.ones((5,5),np.uint8));q,l,s,_=cv2.connectedComponentsWithStats(m,8);o=[]
    for j in range(1,q):
        x,y,w,h,ar=s[j]
        if 3<=h<=54 and 6<=w<=140 and ar>18 and y>3 and y+h<87:
            e=blk[max(0,y-3):y+h+3,max(0,x-3):x+w+3].mean()
            if e>.5: o.append((int(x)+200,int(y)+600,int(w),int(h)))
    return o
def g(j):
    c=C[j]
    if isinstance(c['x'],str): return None
    r=subprocess.run(['ffmpeg','-v','error','-i',f'clips/{j:04d}.mp4','-vf','fps=2','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,720,1280,3);b=(0,None,[])
    n=0
    for f in F:
        f=f.copy();limpiar(f);d=det(f)
        if d: n+=1
        if len(d)>b[0]: b=(len(d),f,d)
    return j,c['x'],n,len(F),b
if __name__=='__main__':
    with ThreadPoolExecutor(5) as e: R=[x for x in e.map(g,range(len(C))) if x and x[2]]
    R.sort(key=lambda x:-x[4][0]);print(len(R),[(r[0],r[1],r[2],r[3],r[4][0]) for r in R])
    M=np.zeros((14*150,3*640,3),np.uint8)
    for i,r in enumerate(R[:42]):
        q=r[4][1][570:720].copy();[cv2.rectangle(q,(x-3,y-573),(x+w+3,y-567+h),(255,0,0),1) for x,y,w,h in r[4][2]]
        q=cv2.resize(q[:,0:1280],(640,75));q=np.vstack([q,cv2.resize(r[4][1][570:720],(640,75))]);cv2.putText(q,f'{r[0]}/{r[1]}',(4,14),0,.45,(0,255,255),1);M[i//3*150:i//3*150+150,i%3*640:i%3*640+640]=q
    cv2.imwrite('chk/restos.jpg',M[...,::-1])
