# -*- coding: utf-8 -*-
# Cambia las 3 fotos fuera de tema: (libro, página) <- (pdf fuente, página)
import fitz,io,os,shutil
from PIL import Image
C=[('U1',11,'v1/ni_U1.pdf',25),('U1',31,'v1/ni_U1.pdf',28),('U3',53,'v1/ni_U4.pdf',26)]
def fotos(d,p):
    return [i for i in d[p-1].get_image_info(xrefs=True) if i['xref'] and i['bbox'][2]-i['bbox'][0]>150]
S={}
for f,p,sf,sp in C:
    d=S.setdefault(f,fitz.open(f'mio/{f}.pdf'));s=fitz.open(sf)
    a=max(fotos(s,sp),key=lambda i:i['width']*i['height'])
    im=Image.open(io.BytesIO(s.extract_image(a['xref'])['image'])).convert('RGB')
    L=fotos(d,p);print(f,p,[(i['xref'],i['width'],i['height'],i.get('has-mask')) for i in L])
    t=max(L,key=lambda i:i['width']*i['height']);b=t['bbox'];r=(b[2]-b[0])/(b[3]-b[1]);w,h=im.size
    if w/h>r: n=int(h*r);im=im.crop(((w-n)//2,0,(w-n)//2+n,h))
    else: n=int(w/r);im=im.crop((0,(h-n)//2,w,(h-n)//2+n))
    q=io.BytesIO();im.save(q,'JPEG',quality=88);d[p-1].replace_image(t['xref'],stream=q.getvalue())
I=[]
for f,d in S.items():
    d.save(f'mio/{f}_f.pdf',garbage=4,deflate=True);os.replace(f'mio/{f}_f.pdf',f'mio/{f}.pdf')
for f,p,*_ in C:
    x=fitz.open(f'mio/{f}.pdf')[p-1].get_pixmap(dpi=70);I.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
W=Image.new('RGB',(3*(I[0].width+6),I[0].height))
for i,m in enumerate(I): W.paste(m,(i*(I[0].width+6),0))
W.save('c.jpg')
