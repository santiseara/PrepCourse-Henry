# limpia.py k n : extrae los clips B del 3am y borra el subtitulo quemado (blanco/verde agua)
import cv2,sys,subprocess,numpy as np
k,n=int(sys.argv[1]),int(sys.argv[2]);B=[]
for l in open('guion.txt'):
    if l[0]=='#': continue
    b,t,v,x=l.rstrip('\n').split('|')
    if t[0]=='B': B.append(v)
Y0,Y1=690,780
def mask(c):
    b,g,r=[c[...,i].astype(int) for i in range(3)]
    w=np.minimum(np.minimum(r,g),b)>205;t=(g>200)&(b>150)&(r<190)&(g-r>45)
    m=(w|t).astype(np.uint8);q,l,s,_=cv2.connectedComponentsWithStats(m,8);o=np.zeros_like(m)
    for j in range(1,q):
        x,y,ww,h,a=s[j]
        if 3<=h<=44 and ww<=170 and a>8 and y>=6 and y+h<=66: o[l==j]=1
    return o
for v in B[k::n]:
    a,b=[round(float(z)*30) for z in v.split('-')];c=cv2.VideoCapture('src/video/vsl-c-3am.mp4');c.set(1,a);F=[c.read()[1] for _ in range(b-a)]
    M=[mask(f[Y0:Y1]) for f in F]
    o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','540x960','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',f'limpio/{v}.mp4'],stdin=subprocess.PIPE)
    for i,f in enumerate(F):
        m=M[i].copy()
        for j in(i-1,i+1):
            if 0<=j<len(F): m|=M[j]
        if m.any():
            m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,13),np.uint8)),cv2.getStructuringElement(2,(17,17)));z=f[Y0:Y1];r=cv2.GaussianBlur(cv2.inpaint(z,m,5,cv2.INPAINT_TELEA),(0,0),2);al=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None];f[Y0:Y1]=(z*(1-al)+r*al).astype(np.uint8)
        o.stdin.write(f.tobytes())
    o.stdin.close();o.wait();cv2.imwrite(f'chk/l-{v}.jpg',np.hstack([cv2.resize(F[q],(180,320)) for q in(0,len(F)//3,2*len(F)//3,len(F)-1)]))
