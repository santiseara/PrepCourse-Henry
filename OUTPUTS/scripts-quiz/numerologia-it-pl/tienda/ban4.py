import subprocess,time,os,sys,tempfile
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
STAR='<svg viewBox="0 0 48 48"><path fill="#ffd778" d="M24 0 27 21 48 24 27 27 24 48 21 27 0 24 21 21Z"/></svg>'
T={'it':("L'Antico Rituale della<br>Numerologia Indiana",'3 notti · 10 minuti · il tuo numero maestro',['Il tuo numero del destino e del nome','Il rituale completo, passo dopo passo','Regalo: le Date Segrete del Denaro 2027'],'Pagamento 100% sicuro · Garanzia 30 giorni'),
'pl':('Starożytny Rytuał<br>Numerologii Indyjskiej','3 noce · 10 minut · twoja liczba mistrzowska',['Liczba przeznaczenia i liczba imienia','Cały rytuał, krok po kroku','Prezent: Tajne Daty Pieniędzy 2027'],'100% bezpieczna płatność · 30 dni gwarancji')}
for L,(h1,s,p,g) in T.items():
    h=f'''<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:2172px;height:724px;position:relative;overflow:hidden;background:radial-gradient(90% 130% at 72% 50%,#5a2a86,#2c0f4d 60%,#190730)}}
.f{{position:absolute;left:0;top:0;width:900px;height:724px;background:url(../orig/1797605921127_anaya-777-e2ed8a62.webp) 0 -70px/900px auto;-webkit-mask-image:linear-gradient(90deg,#000 80%,transparent)}}
.c{{position:absolute;left:900px;width:1250px;top:0;height:724px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;font-family:Arial;font-weight:700}}
h1{{font:800 {88}px/1.1 Georgia,"Times New Roman";background:linear-gradient(100deg,#f8dc8c,#e0a03a 45%,#ffeeb0 70%,#d8952e);-webkit-background-clip:text;color:transparent;padding:0 8px 8px}}
.s{{font-size:46px;margin:14px 0 26px}}.p div{{display:flex;gap:24px;align-items:center;font-size:43px;height:68px}}.p svg{{width:42px}}.g{{margin-top:26px;border:2px solid #d9a648;border-radius:50px;padding:16px 44px;font-size:38px;color:#f3cd70}}</style><body><div class=f></div><div class=c><h1>{h1}</h1><div class=s>{s}</div><div class=p>{''.join(f'<div>{STAR}{x}</div>' for x in p)}</div><div class=g>{g}</div></div>'''
    open(f'ban_{L}.html','w').write(h);o=os.path.abspath(f'ban_{L}.png')
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--hide-scrollbars','--allow-file-access-from-files','--user-data-dir='+tempfile.mkdtemp(),'--window-size=2172,724','--screenshot='+o,'file://'+os.path.abspath(f'ban_{L}.html')],stderr=subprocess.DEVNULL,timeout=40)
    Image.open(o).convert('RGB').save(f'banner-ni-{L}.webp',quality=88)
a=[Image.open(f'ban_{L}.png').convert('RGB').resize((1086,362)) for L in T];q=Image.new('RGB',(1086,730));q.paste(a[0],(0,0));q.paste(a[1],(0,366));q.save('ban4.jpg')
