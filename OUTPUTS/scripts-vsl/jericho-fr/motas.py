import cv2,numpy as np
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35))
def limpiar(a,y0=598,y1=694):
    "borra motas negras chicas (puntos y comas del subtitulo viejo) de un cuadro 1280x720; a: uint8 HxWx3 modificable"
    c=a[y0:y1,330:950];g=c.max(2);bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,K)
    m=((bh>45)&(g<95)).astype(np.uint8)
    if not m.any(): return a
    q,l,s,_=cv2.connectedComponentsWithStats(m,8);k=np.zeros_like(m)
    for j in range(1,q):
        x,y,w,h,ar=s[j]
        if 5<=w<=34 and 5<=h<=52 and ar>.38*w*h and 2<y and y+h<y1-y0-2: k[l==j]=1
    if k.any():
        k=cv2.dilate(k,np.ones((17,17),np.uint8));c[:]=cv2.inpaint(c.copy(),k,4,cv2.INPAINT_TELEA)
    return a
def raya(a):
    "borra guiones sueltos del subtitulo viejo (claro con borde negro) - solo planos 337 y 340; a en RGB"
    c=a[600:690,400:900];R,G,B=[c[...,k].astype(int) for k in range(3)]
    m=(((R>190)&(G>150)&(B<130))|(np.minimum(np.minimum(R,G),B)>200)).astype(np.uint8)
    blk=cv2.dilate((c.max(2)<70).astype(np.uint8),np.ones((5,5),np.uint8));q,l,s,_=cv2.connectedComponentsWithStats(m,8);k=np.zeros_like(m)
    for j in range(1,q):
        x,y,w,h,ar=s[j]
        if 2<=h<=20 and 14<=w<=140 and blk[max(0,y-4):y+h+4,max(0,x-4):x+w+4].mean()>.4: k[max(0,y-9):y+h+9,max(0,x-9):x+w+26]=1
    if k.any(): c[:]=cv2.inpaint(c.copy(),k,5,cv2.INPAINT_TELEA)
    return a
if __name__=='__main__':
    import subprocess,json
    PL=json.load(open('original/planos.json'));PD=2103.9/6;o=[]
    for x in (197,163,288,304,162,4,17,13):
        a,b=PL[x];p=min(5,int(a//PD))
        r=subprocess.run(['ffmpeg','-v','error','-ss',f'{(a+b)/2-p*PD:.2f}','-i',f'limpio2/p{p:02d}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        f=np.frombuffer(r,np.uint8).reshape(720,1280,3).copy();u=f[560:700,320:960].copy();limpiar(f);o.append(np.hstack([u,f[560:700,320:960]]))
    cv2.imwrite('chk/motas.jpg',np.vstack(o))
