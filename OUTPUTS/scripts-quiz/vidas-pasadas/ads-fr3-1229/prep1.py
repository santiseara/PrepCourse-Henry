import cv2,numpy as np
F=cv2.imread('v1/Foto3.jpeg'); print(F.shape)
W,H=720,1280
# pergamino limpio: se borra texto/retrato/botón y se rellena con textura propia
h,w=F.shape[:2]; k=h/1120
g=F.astype(np.float32)
m=np.zeros((h,w),np.uint8); m[int(80*k):int(1045*k),int(75*k):int(845*k)]=255
low=cv2.inpaint(cv2.resize(F,(w//8,h//8),interpolation=cv2.INTER_AREA),cv2.resize(m,(w//8,h//8),interpolation=cv2.INTER_NEAREST),9,cv2.INPAINT_TELEA)
low=cv2.GaussianBlur(cv2.resize(low,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),30)
# luz central cálida
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.hypot((xx-w/2)/(w*.52),(yy-h/2)/(h*.56)); luz=np.clip(1-r,0,1)[...,None]**.8
base=low*.55*(1-luz)+ (np.array([150,190,218],np.float32))*luz+low*.0
base=np.where(True,base,base)
rng=np.random.default_rng(3); t=np.zeros((h,w),np.float32)
for s,a in((1,3.5),(3,6),(11,9),(45,14),(120,10)):
    n=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),s); t+=n/n.std()*a*.55
P=np.clip(base+t[...,None]*np.array([1.05,1,.9]),0,255)
P=cv2.resize(P,(W+80,int((W+80)*h/w))); 
pad=1400; P=cv2.resize(P,(800,1400),interpolation=cv2.INTER_CUBIC); vy,vx=np.mgrid[0:1400,0:800].astype(np.float32); v=np.clip(1.12-(np.hypot((vx-400)/470,(vy-700)/860))**3.2*.75,.1,1)[...,None]
cv2.imwrite('v1/perg.png',np.clip(P*v,0,255).astype(np.uint8))
# retratos en grabado sepia
def grab(img,out,sz=(620,740),ink=(20,30,44),pap=(150,188,214),con=1.25):
    im=cv2.resize(img,sz,interpolation=cv2.INTER_CUBIC); G=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); G=cv2.createCLAHE(2.2,(6,6)).apply(G).astype(np.float32)/255
    s=cv2.GaussianBlur(G,(0,0),1); det=G-cv2.GaussianBlur(G,(0,0),2.2); L=np.clip((s-.5)*con+.56+det*2.4,0,1)
    y,x=np.mgrid[0:sz[1],0:sz[0]].astype(np.float32); ph=(y*.92+x*.38+ L*9)*2*np.pi/4.6; hat=.5+.5*np.sin(ph); L2=np.clip(L+ (hat-.5)*.34*(1-L),0,1)[...,None]**.92
    o=np.array(ink)*(1-L2)+np.array(pap)*L2; cv2.imwrite(out,o.astype(np.uint8))
a=cv2.imread('v1/08.png'); b=cv2.imread('v1/50.png')
def crop(im,cx,cy,w,ar=740/620): h=w*ar; x0=int(max(0,min(cx-w/2,im.shape[1]-w))); y0=int(max(0,min(cy-h/2,im.shape[0]-h))); return im[y0:int(y0+h),x0:int(x0+w)]
grab(crop(a,330,430,470),'v1/p_camille.png'); grab(crop(b,400,410,500),'v1/p_michel.png',con=1.35)
c=F[int(405*k):int(905*k),int(238*k):int(657*k)]; cv2.imwrite('v1/p_toi.png',cv2.resize(c,(620,740),interpolation=cv2.INTER_CUBIC))
z=[cv2.resize(cv2.imread(p),(400,int(400*cv2.imread(p).shape[0]/cv2.imread(p).shape[1]))) for p in('v1/perg.png','v1/p_camille.png','v1/p_michel.png','v1/p_toi.png')]; mh=max(q.shape[0] for q in z)
cv2.imwrite('v1/prev.jpg',np.hstack([cv2.copyMakeBorder(q,0,mh-q.shape[0],0,0,cv2.BORDER_CONSTANT) for q in z]))
