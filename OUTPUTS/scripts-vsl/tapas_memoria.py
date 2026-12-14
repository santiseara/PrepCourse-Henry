# -*- coding: utf-8 -*-
"""Tapas de Memoria Activa: ilustración (Gemini web) + título compuesto en HTML, 1200x1700.
Uso: python3 tapas_memoria.py -> ~/Desktop/Memoria Activa/imagenes/tapa-guia.jpg y tapa-hoja.jpg"""
import os, subprocess
from PIL import Image
B=os.path.expanduser('~/Desktop/Memoria Activa'); T=B+'/.taller/tapas'; FO=os.path.expanduser('~/Library/Fonts')
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CSS='''@font-face{font-family:M;font-weight:800;src:url("file://%s/Montserrat-ExtraBold.ttf")}@font-face{font-family:M;font-weight:600;src:url("file://%s/Montserrat-SemiBold.ttf")}
*{margin:0;box-sizing:border-box}body{width:1200px;height:1700px;position:relative;overflow:hidden;font-family:M;color:#fff;text-align:center}
img{position:absolute;left:0;bottom:0;width:1200px;height:1800px}
.s{position:absolute;inset:0;background:linear-gradient(var(--c) 0,var(--c) 9%%,var(--c0) 46%%)}
.t{position:absolute;left:0;right:0;top:78px}
.k{font-weight:800;font-size:34px;letter-spacing:.2em;color:#ffc93c;margin-bottom:22px}
h1{font-weight:800;letter-spacing:-.025em;line-height:.93;text-shadow:0 6px 22px rgba(0,0,0,.35)}h1 b{color:#ffc93c}
p{font-weight:600;font-size:40px;line-height:1.28;margin-top:30px;text-shadow:0 2px 12px rgba(0,0,0,.5)}'''%(FO,FO)
L=[('tapa-guia','g.jpeg','#102a40','rgba(16,42,64,0)','PLAN DE 21 DÍAS','<h1 style="font-size:206px">Memoria<br><b>Activa</b></h1>','Hábitos simples para cuidar tu memoria'),
   ('tapa-hoja','h.jpeg','#123f47','rgba(18,63,71,0)','PARA TU PRÓXIMO TURNO','<h1 style="font-size:158px">Preguntas<br><b>para el médico</b></h1>','Imprimila, completala y llevala a la consulta')]
for n,im,c,c0,k,h,p in L:
    h=h.replace('<b>para el médico</b>','<b style="font-size:126px">para el médico</b>')
    f=f'{T}/{n}.html'; open(f,'w').write(f'''<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="--c:{c};--c0:{c0}"><img src="{im}" style="bottom:{-165 if n=='tapa-guia' else -20}px"><div class="s"></div><div class="t"><div class="k">{k}</div>{h}<p>{p}</p></div>''')
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--window-size=1200,1700',f'--screenshot={T}/{n}.png','file://'+f.replace(' ','%20')],check=True,capture_output=True,timeout=120)
    Image.open(f'{T}/{n}.png').convert('RGB').save(f'{B}/imagenes/{n}.jpg',quality=90)
a,b=[Image.open(f'{B}/imagenes/{n}.jpg') for n in ('tapa-guia','tapa-hoja')]
v=Image.new('RGB',(1500,1063),'#eee'); v.paste(a.resize((700,992)),(20,35)); v.paste(b.resize((700,992)),(740,35)); v.paste(a.resize((56,79)),(1442,35)); v.paste(b.resize((56,79)),(1442,130)); v.save(T+'/ver.png')
