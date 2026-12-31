# fotos de la app original sin el texto en español (se rellena y despues va degradado + texto frances encima)
import cv2,numpy as np
for n,f,x0,y0,x1,y1,Z in(('lampe','hoy',24,168,516,692,[(0,45,0,1),(265,524,0,1)]),('s1','s1a',26,194,516,474,[(0,70,0,1),(165,280,0,1)]),('s2','s2',26,74,516,355,[(0,60,0,1),(165,281,0,1)]),('s3','s3',26,204,516,513,[(0,60,0,1),(150,309,0,1)]),('nuit','dor',26,96,516,554,[(255,458,0,1)])):
    i=cv2.imread(f'app/{f}.png')[y0:y1,x0:x1];g=i.min(2).astype(np.float32);h=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,np.ones((15,15)));m=np.zeros(g.shape,np.uint8)
    for a,b,*_ in Z: m[a:b]=(h[a:b]>(26 if n!='s3' else 20))*255
    if n=='lampe': m[318:425,385:480]=255
    m=cv2.dilate(m,np.ones((9,9)));o=cv2.inpaint(i,m,6,cv2.INPAINT_TELEA)
    for a,b,*_ in Z: B=cv2.GaussianBlur(o,(0,0),5);o[a:b]=np.where(cv2.dilate(m,np.ones((7,7)))[a:b,:,None]>0,B[a:b],o[a:b])
    cv2.imwrite(f'ap/{n}.jpg',o,[1,93])
c=cv2.imread('src/img/calma.webp');cv2.imwrite('ap/s4.jpg',c)
H=[cv2.resize(cv2.imread(f'ap/{n}.jpg'),(380,300)) for n in('lampe','s1','s2','s3','nuit','s4')];cv2.imwrite('chk/fotos.jpg',np.hstack(H))
