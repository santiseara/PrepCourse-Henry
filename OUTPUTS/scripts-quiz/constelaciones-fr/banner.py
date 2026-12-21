import os,subprocess,time
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); I='file://'+os.path.dirname(H)+'/imagenes/'
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
S='<svg viewBox="0 0 48 48"><path fill="#f0c25c" d="M24 0 27 21 48 24 27 27 24 48 21 27 0 24 21 21Z"/></svg>'
C=[('c003',70,-15,120),('c052',245,-8,75),('c205',745,8,75),('c154',920,15,120),('c101',478,0,30)]
cartas=''.join(f'<img src="{I}{n}.webp" style="left:{x}px;top:{y}px;transform:rotate({r}deg);width:{400 if n=="c101" else 330}px">' for n,x,r,y in C)
h=f'''<!doctype html><meta charset=utf-8><html lang=fr><style>*{{margin:0;box-sizing:border-box}}body{{width:2172px;height:724px;position:relative;overflow:hidden;background:radial-gradient(circle at 31% 48%,#3a3a78 0,#1a1d42 32%,#0b0d1d 66%)}}
img{{position:absolute;border-radius:18px;box-shadow:0 24px 50px rgba(0,0,0,.65)}}
.an{{position:absolute;left:300px;top:-20px;width:760px;height:760px;border-radius:50%;border:2px dashed rgba(233,190,95,.3)}}
.r{{position:absolute;left:1325px;top:0;width:815px;height:724px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:24px;color:#fff;font-family:"Lucida Grande",Arial}}
.t{{font:italic 700 78px/1.12 Georgia;text-align:center;background:linear-gradient(100deg,#f8dc8c,#e0a03a 45%,#ffeeb0 70%,#d8952e);-webkit-background-clip:text;color:transparent;padding:0 8px 6px}}
.s{{font-weight:700;font-size:39px;line-height:1.28;text-align:center}}
.p div{{display:flex;align-items:center;gap:24px;font-size:36px;height:62px}}.p svg{{width:42px;height:42px;flex:none}}
.g{{border:2px solid #d9a648;border-radius:44px;height:80px;width:100%;display:flex;align-items:center;justify-content:center;color:#f3cd70;font-size:36px}}</style>
<div class=an></div>{cartas}<div class=r><div class=t>Tes 250 cartes<br>sont prêtes</div><div class=s>Pose ton histoire familiale<br>sur la table, dès aujourd’hui</div>
<div class=p><div>{S}Le Manuel du Champ</div><div>{S}7 tirages prêts à l’emploi</div><div>{S}5 bonus offerts</div></div>
<div class=g>Paiement 100 % sécurisé • Garantie 14 jours</div></div>'''
open(H+'/banner.html','w').write(h); png=H+'/banner.png'
if os.path.exists(png): os.remove(png)
p=subprocess.Popen([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--allow-file-access-from-files','--user-data-dir=/tmp/chb-cf','--window-size=2172,724','--screenshot='+png,'file://'+H+'/banner.html'],stdout=-3,stderr=-3)
for _ in range(60):
    time.sleep(.5)
    if os.path.exists(png) and os.path.getsize(png)>1e5: time.sleep(.5); break
p.terminate(); p.wait()
o=os.path.dirname(H)+'/imagenes/banner-checkout.webp'; Image.open(png).convert('RGB').save(o,quality=88); print(os.path.getsize(o))
