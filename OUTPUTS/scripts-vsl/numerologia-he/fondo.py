import numpy as np,cv2
W,H=720,1280
y,x=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot((x-360)/520,(y-575)/900)
b=np.zeros((H,W,3),np.float32)
a=np.clip(1-d,0,1)[...,None];b[:]=np.array([12,6,34]);b+=a*np.array([14,16,78])
def marco(b):
    for m,t in((20,2),(29,1)): cv2.rectangle(b,(m,m),(W-m,H-m),(110,170,214),t,cv2.LINE_AA)
    return b
base=marco(b.copy())
def anillos(t):
    o=np.zeros((H,W),np.float32)
    for i,r in enumerate(range(52,430,54)):
        cv2.circle(o,(360,575),r,.34,1,cv2.LINE_AA);n=10+i*7;ang=t*.05*(1 if i%2 else -1)
        for k in range(n):
            q=ang+k*2*np.pi/n;cv2.circle(o,(int((360+r*np.cos(q))*8),int((575+r*np.sin(q))*8)),20,1,-1,cv2.LINE_AA,3)
    return o
def fondo(t):
    o=anillos(t)[...,None]*.75;return base*(1-o)+o*np.array([130,200,246],np.float32)
if __name__=='__main__':
    import glob
    O=[]
    for f in sorted(glob.glob('placas/*.png')):
        p=cv2.imread(f,-1).astype(np.float32);al=p[...,3:]/255;g=fondo(1.) *(1-al)+p[...,:3]*al;O.append(cv2.resize(g,(270,480)))
    while len(O)%8:O.append(O[0]*0)
    cv2.imwrite('chk/placas.jpg',np.vstack([np.hstack(O[i:i+8]) for i in range(0,len(O),8)]))
