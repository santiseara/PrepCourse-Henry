import base64,io,os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))
im=Image.open(os.path.expanduser('~/Desktop/retrato-del-amor/.taller/looks/L8_bordo.jpg')).convert('RGB')
w,h=im.size; s=w/1438
im=im.crop([int(v*s) for v in (450,520,1030,1100)]).resize((200,200),Image.LANCZOS)
b=io.BytesIO(); im.save(b,'JPEG',quality=84)
F='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
t=open(D+'/plantilla.html').read().replace('/*TEXTOS*/',open(D+'/textos.js').read()).replace('/*DIBUJOS*/',open(D+'/cartas_svg.js').read()).replace('/*FOTO*/',F)
for o in (D+'/quiz-lectura-alma-gemela-AR.html',os.path.expanduser('~/Desktop/alma-gemela/landing/quiz-lectura-alma-gemela-AR.html')): open(o,'w').write(t)
print(len(t)//1024,'KB')

import json
R=lambda n:open(D+'/'+n).read()
A=os.path.expanduser('~/Desktop/alma-gemela/producto/meditacion-del-encuentro.mp3')
au='data:audio/mpeg;base64,'+base64.b64encode(open(A,'rb').read()).decode() if os.path.exists(A) else ''
a=R('app_plantilla.html').replace('/*TEXTOS*/',R('textos.js')).replace('/*DIBUJOS*/',R('cartas_svg.js')).replace('/*LECTURA*/',R('lectura.js')).replace('/*LIBROS*/',R('libros.js')+'\nconst MEDI='+json.dumps(R('meditacion.txt'),ensure_ascii=False)+';').replace('/*FOTO*/',F).replace('/*AUDIO*/',au)
open(D+'/app-alma-gemela-AR.html','w').write(a.replace(au,'') if au else a); open(os.path.expanduser('~/Desktop/alma-gemela/producto/app-alma-gemela-AR.html'),'w').write(a)
print('app',len(a)//1024,'KB')
