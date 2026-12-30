import cv2,json,numpy as np
from limpia import mask,Y0,Y1
v=cv2.VideoCapture('orig/vsl.mp4')
def fr(i): v.set(1,i);return v.read()[1]
def M(g):
    m=np.zeros(g.shape[:2],np.uint8);m[Y0:Y1]=cv2.dilate(cv2.morphologyEx(mask(g[Y0:Y1]),cv2.MORPH_CLOSE,np.ones((7,13),np.uint8)),np.ones((19,23),np.uint8));return m
b=fr(1234);mb=M(b);ys=slice(500,700);gb=cv2.cvtColor(b[ys],cv2.COLOR_BGR2GRAY).astype(np.float32)
A=[p for p in json.load(open('pl.json')) if p['t']=='A' and p['a']<36900];S=[]
for p in A:
    for f in range(p['a'],p['b'],25):
        g=fr(f);m=M(g);W=np.eye(2,3,dtype=np.float32)
        try: c,W=cv2.findTransformECC(gb,cv2.cvtColor(g[ys],cv2.COLOR_BGR2GRAY).astype(np.float32),W,cv2.MOTION_AFFINE,(3,40,1e-4),((mb[ys]==0)*255).astype(np.uint8),5)
        except cv2.error: continue
        w=cv2.warpAffine(g[ys],W,(540,200),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP);mm=cv2.warpAffine(m[ys],W,(540,200),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
        S.append((c,w,mm))
S.sort(key=lambda x:-x[0]);print(len(S),S[0][0],S[30][0])
S=S[:60];X=np.stack([s[1] for s in S]).astype(np.float32);Q=np.stack([s[2] for s in S])>0;X[Q]=np.nan
r=np.nanmedian(X[:, :],0);print('sin dato',np.isnan(r).sum());r=np.where(np.isnan(r),cv2.inpaint(b,mb,4,cv2.INPAINT_TELEA)[ys],r)
a=cv2.GaussianBlur(mb[ys].astype(np.float32),(0,0),2)[...,None];o=b.copy();o[ys]=(b[ys]*(1-a)+r*a).astype(np.uint8)
cv2.imwrite('heygen/anaya540.png',o);u=cv2.resize(o,(1080,1920),interpolation=cv2.INTER_LANCZOS4);u=cv2.addWeighted(u,1.35,cv2.GaussianBlur(u,(0,0),2),-.35,0);cv2.imwrite('heygen/sube/anaya.png',u)
cv2.imwrite('chk/still.jpg',np.hstack([b,o]))
