"""Banner del checkout. Uso: python3 banner.py <original> <salida.webp> <carpeta fuentes>"""
import sys,glob,os,subprocess
from PIL import Image
O,S,T=sys.argv[1:4]; O=os.path.abspath(O); f=lambda n:'file://'+glob.glob(f'{O}/**/{n}*',recursive=True)[0]
C=[('Foto-3',60,150,-9,330),('Foto-7',250,60,-4,360),('Foto-5',800,60,5,360),('Foto-8',1010,150,10,330),('Foto-6',480,20,0,440)]
im=''.join(f'<img src="{f(n)}" style="left:{x}px;top:{y}px;width:{w}px;height:{int(w*1.45)}px;transform:rotate({r}deg)">' for n,x,y,r,w in C)
K='<svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5" fill="none" stroke="#ffd3de" stroke-width="3.5" stroke-linecap="round"/></svg>'
h=f'''<!doctype html><html lang=fr><meta charset=utf-8><style>@font-face{{font-family:Fraunces;src:url(file://{T}/Fraunces.ttf);font-weight:100 900}}@font-face{{font-family:'Plus Jakarta Sans';src:url(file://{T}/Jakarta.ttf);font-weight:200 800}}*{{margin:0;box-sizing:border-box}}body{{width:2172px;height:724px;position:relative;overflow:hidden;background:radial-gradient(circle at 32% 50%,#a11336 0,#650217 48%,#3c010d 100%)}}
img{{position:absolute;object-fit:cover;border-radius:26px;border:8px solid #fffaf2;box-shadow:0 24px 50px rgba(0,0,0,.45)}}
.r{{position:absolute;left:1400px;top:0;width:740px;height:724px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:26px;color:#fffaf2;font:600 38px/1.3 "Plus Jakarta Sans"}}
.t{{font:800 80px/1.1 Fraunces;text-align:center}}.s{{text-align:center;font-weight:700}}.p div{{display:flex;align-items:center;gap:20px;height:58px;font-size:35px}}svg{{width:40px}}
.g{{border:2px solid #ffd3de;border-radius:44px;height:80px;width:100%;display:flex;align-items:center;justify-content:center;font-size:33px}}</style>
{im}<div class=r><div class=t>Ta formation<br>est prête</div><div class=s>Crée tes premières pièces<br>de broderie chinoise</div><div class=p><div>{K}Cours pas à pas en vidéo</div><div>{K}Méthode avec modèles</div><div>{K}5 bonus offerts</div></div><div class=g>Paiement sécurisé • Garantie 7 jours</div></div>'''
t=S+'.html'; open(t,'w').write(h)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--user-data-dir=/private/tmp/claude-501/s/693493140169/scratchpad/pb','--window-size=2172,724','--timeout=5000','--screenshot='+S+'.png','file://'+t],capture_output=True,timeout=60)
Image.open(S+'.png').convert('RGB').save(S,quality=86); os.remove(t); os.remove(S+'.png'); print(os.path.getsize(S))
