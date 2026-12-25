# lleva el papel del dibujo a blanco puro para que se funda con la página
import sys,numpy as np
from PIL import Image
for f in sys.argv[1:]:
    im=Image.open(f'img/{f}.png').convert('RGB'); im.thumbnail((1600,1600)); a=np.asarray(im).astype(float)
    h,w=a.shape[:2]; b=np.concatenate([a[:20].reshape(-1,3),a[-20:].reshape(-1,3),a[:,:20].reshape(-1,3),a[:,-20:].reshape(-1,3)]); m=np.percentile(b,12,axis=0)
    Image.fromarray(np.clip(a*255/m,0,255).astype('uint8')).save(f'img/{f}_b.png'); print(f,m.round())
