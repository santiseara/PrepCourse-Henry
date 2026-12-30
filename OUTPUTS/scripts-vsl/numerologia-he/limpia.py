# borra subtitulos quemados del b-roll (y 575-620). limpia.py k n
import cv2,json,sys,numpy as np,subprocess
k,n=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,1);P=[p for p in json.load(open('pl.json')) if p['t']=='B'][k::n]
SOLO=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None   # tomas sueltas: recorta la mascara al ancho centrado del texto
if SOLO: P=[p for p in P if p['i'] in SOLO]
Y0,Y1=560,634;K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,17))
Kb=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))
def mask(c):
    B,G,R=[c[...,i].astype(np.int16) for i in range(3)]
    m=(((R>185)&(G>165)&(B<130))|(np.minimum(np.minimum(R,G),B)>195)).astype(np.uint8)
    nb=cv2.dilate((c.max(2)<60).astype(np.uint8),np.ones((5,5),np.uint8))
    q,l,s,_=cv2.connectedComponentsWithStats(m,8);o=np.zeros_like(m)
    for j in range(1,q):
        x,y,w,h,a=s[j]
        if 3<=h<=36 and w<=150 and a>8 and y+Y0>=576 and y+h+Y0<=622:
            if nb[max(0,y-3):y+h+3,max(0,x-3):x+w+3].mean()>.5: o[l==j]=1
    return o
def main():
    v=cv2.VideoCapture('orig/vsl.mp4')
    for p in P:
        v.set(1,p['a']);F=[v.read()[1] for _ in range(p['b']-p['a'])]
        M=[mask(f[Y0:Y1]) for f in F]
        o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','540x960','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f"limpio/{p['i']:03d}.mp4"],stdin=subprocess.PIPE)
        for i,f in enumerate(F):
            m=M[i].copy()
            for j in (i-1,i+1):   # completa letras que un cuadro no detecta
                if 0<=j<len(F): m|=M[j]
            if SOLO and m.any():
                xs=np.where(m.any(0))[0];h=min(270-xs[0],xs[-1]-270)+8;m[:,:max(0,270-h)]=0;m[:,270+h:]=0
            if m.any():
                g=f[Y0:Y1].max(2);bh=((cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,Kb)>50)&(g<80)).astype(np.uint8)
                xs=np.where(m.any(0))[0];q,l,s,_=cv2.connectedComponentsWithStats(bh,8)
                for j in range(1,q):
                    x,y,w,h,ar=s[j]
                    if 4<=w<=17 and 4<=h<=17 and ar>.5*w*h and 10<y<72-h and xs[0]-45<x<xs[-1]+45: m[l==j]=1
                m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,13),np.uint8)),K)
                xs=np.where(m.any(0))[0];x0=max(0,xs[0]-16);x1=min(540,xs[-1]+16);c=f[Y0:Y1,x0:x1];mm=m[:,x0:x1]
                r=cv2.GaussianBlur(cv2.inpaint(c,mm,4,cv2.INPAINT_TELEA),(0,0),2.5);a=cv2.GaussianBlur(mm.astype(np.float32),(0,0),1.5)[...,None]
                f[Y0:Y1,x0:x1]=(c*(1-a)+r*a).astype(np.uint8)
            o.stdin.write(f.tobytes())
        o.stdin.close();o.wait()
    print(k,'listo',len(P))
if __name__=='__main__': main()
