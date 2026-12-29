# boca (oscuridad en zona de labios) vs volumen de la voz: desfase en los tramos a cámara
import sys,cv2,numpy as np
from prep import load,SR
for f,a,b in [(x.split(':')[0],*map(float,x.split(':')[1:])) for x in sys.argv[1:]]:
    c=cv2.VideoCapture(f); c.set(cv2.CAP_PROP_POS_MSEC,a*1000); m=[];prev=None
    for i in range(int((b-a)*30)):
        ok,im=c.read()
        if not ok: break
        g=cv2.cvtColor(im[520:680,320:500],cv2.COLOR_BGR2GRAY).astype(float); m.append((g<70).mean())
    x=load(f)[int(a*SR):int(b*SR)]; h=SR//30; e=np.array([np.sqrt((x[i*h:(i+1)*h]**2).mean()) for i in range(len(m))])
    m=np.array(m); sm=lambda z:np.convolve(z-z.mean(),np.ones(3)/3,'same'); m,e=sm(m),sm(np.sqrt(e))
    r={k:np.corrcoef(m[max(0,k):len(m)+min(0,k)],e[max(0,-k):len(e)-max(0,k)])[0,1] for k in range(-12,13)}
    k=max(r,key=r.get); print(f[-9:],f'desfase boca {k} cuadros r={r[k]:.2f} r0={r[0]:.2f}')
