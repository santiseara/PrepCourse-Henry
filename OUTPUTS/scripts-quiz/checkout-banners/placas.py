import cv2,numpy as np
def panel(im,x0,x1,soft):
    h,w=im.shape[:2]; f=im.astype(np.float32)
    # fondo: mediana de los pixeles oscuros del panel por bloques, muy suavizada
    p=f[:,x1:]; lum=p.max(2); m=(lum<np.percentile(lum,45)).astype(np.float32)
    k=(0,0); num=cv2.GaussianBlur(p*m[...,None],k,90); den=cv2.GaussianBlur(m,k,90)[...,None]
    bg=num/np.maximum(den,1e-3)
    full=np.zeros_like(f); full[:,x1:]=bg; full[:,:x1]=bg[:,:1]
    full=cv2.GaussianBlur(full,k,25); full+=np.random.default_rng(1).normal(0,1.2,full.shape)
    a=np.clip((np.arange(w)-x0)/(soft),0,1); a=(a*a*(3-2*a))[None,:,None]
    return np.clip(f*(1-a)+full*a,0,255).astype(np.uint8)
ret=cv2.imread('base/ret_ar.png'); vp=cv2.imread('base/vp_ar.png')
r=panel(ret,1262,1330,60)
v=panel(vp,1250,1310,30)
# conservar el borde del pergamino/mantel abajo a la izquierda del panel
# el pergamino enrollado de abajo llega mas a la derecha: costura propia
v2=panel(vp,1322,1352,24); k=np.clip((np.arange(vp.shape[0])-596)/24,0,1)[:,None,None]
v=(v*(1-k)+v2*k); t=np.clip((np.arange(vp.shape[1])-1262)/90,0,1)[None,:,None]
v=np.clip(v*(1+.45*t)+np.array([14,3,12])*t,0,255).astype(np.uint8)
# titulo del pergamino
roi=np.zeros(vp.shape[:2],np.uint8); cv2.fillPoly(roi,[np.array([[812,165],[1170,140],[1185,250],[1150,272],[1010,266],[830,304],[812,240]])],255)
g=cv2.cvtColor(vp,cv2.COLOR_BGR2GRAY).astype(np.float32); loc=cv2.GaussianBlur(cv2.dilate(g,np.ones((25,25))),(0,0),12)
mask=((loc-g>38)&(roi>0)).astype(np.uint8)*255; mask=cv2.dilate(mask,np.ones((7,7)))
v=cv2.inpaint(v,mask,9,cv2.INPAINT_TELEA)
t=np.clip((np.arange(ret.shape[1])-1262)/90,0,1)[None,:,None]; r=np.clip(r+np.array([18,0,8])*t,0,255).astype(np.uint8)
cv2.imwrite('base/ret_base.png',r); cv2.imwrite('base/vp_base.png',v)
