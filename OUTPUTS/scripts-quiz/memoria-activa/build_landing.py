# Landing Memoria Activa (AR): misma estructura que la referencia. Uso: build_landing.py ['<iframe de Panda>']
import base64,io,os,subprocess,sys
from PIL import Image
D=os.path.expanduser('~/Desktop/Memoria Activa'); H=os.path.dirname(os.path.abspath(__file__)); ar=f'{H}/embed.txt'
if len(sys.argv)>1: open(ar,'w').write(sys.argv[1])
EMBED=open(ar).read().strip() if os.path.exists(ar) else ''
def b64(im,q=82): b=io.BytesIO(); im.save(b,'WEBP',quality=q); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
m=Image.open(f'{D}/imagenes/martin-rios.png').convert('RGB'); w,h=m.size; r=.75
if w/h>r: nw=int(h*r); m=m.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
else: m=m.crop((0,0,w,int(w/r)))
FOTO=b64(m.resize((540,720),Image.LANCZOS))
p=subprocess.run([os.path.expanduser('~/bin/ffmpeg'),'-v','error','-ss','6.2','-i',f'{D}/.taller/plan/avatar.mp4','-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
POSTER=b64(Image.open(io.BytesIO(p)).convert('RGB').resize((720,1280)),74)
T=open(f'{H}/landing.tpl.html',encoding='utf-8').read().replace('{{FOTO}}',FOTO).replace('{{POSTER}}',POSTER).replace('{{EMBED}}',EMBED)
assert '{{' not in T
for o in (f'{D}/landing/landing-memoria-activa.html',f'{D}/landing/landing-memoria-activa.txt'): open(o,'w',encoding='utf-8').write(T)
print(len(T)//1024,'KB','con embed' if EMBED else 'SIN embed')
