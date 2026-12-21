import cv2,sys,numpy as np
out=sys.argv[1];sc=float(sys.argv[2]);ims=[]
for a in sys.argv[3:]:
    p,t=a.rsplit('@',1);c=cv2.VideoCapture(p);c.set(0,float(t)*1000);ok,f=c.read()
    if not ok: print('sin cuadro',a);continue
    f=cv2.resize(f,(720,1280));ims.append(cv2.resize(f,None,fx=sc,fy=sc,interpolation=3))
cv2.imwrite(out,np.hstack(ims))
