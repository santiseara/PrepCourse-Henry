import cv2,numpy as np,sys
p=sys.argv[1];c=cv2.VideoCapture(p);f0=c.get(5);R=[];i=0
while True:
    if not c.grab():break
    if i%12==0:
        _,f=c.retrieve();g=cv2.resize(f,(360,640))[:,:,1].astype(np.float32);l=np.abs(cv2.Laplacian(g,cv2.CV_32F));R.append((i/f0,cv2.resize(l,(9,16),interpolation=cv2.INTER_AREA)))
    i+=1
A=np.array([r[1] for r in R]);m=np.median(A,0);bad=(A>3*m+6)
print(p,[(round(R[k][0],1),int(b.sum()),tuple(int(v) for v in np.argwhere(b)[0])) for k,b in enumerate(bad) if b.any()][:25],flush=True)
