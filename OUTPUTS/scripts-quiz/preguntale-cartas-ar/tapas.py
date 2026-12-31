"""Tapas de producto (900x1200) y banner del checkout (1536x512). Salida: ~/Desktop/preguntale-a-las-cartas/imagenes y .subida/plc/img"""
import os,subprocess,sys,shutil
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/'; T=sys.argv[1]+'/tapas'; os.makedirs(T,exist_ok=True)
OUT=[os.path.expanduser('~/Desktop/preguntale-a-las-cartas/imagenes/'),os.path.expanduser('~/PrepCourse-Henry/.subida/plc/img/')]
for o in OUT: os.makedirs(o,exist_ok=True)
C=lambda n:'file://'+D+'cartas/RWS_Tarot_'+n+'.jpg'
Image.open(D+'../retrato-amor/sitio/i/w/marta-mesa.webp').convert('RGB').save(T+'/marta.png')
CSS='''<meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&display=swap"><style>*{box-sizing:border-box;margin:0}body{font-family:'Plus Jakarta Sans';color:#fff;background:radial-gradient(110% 75% at 50% 25%,#6a35b5,#2a1450 60%,#160c2e);overflow:hidden;position:relative}
.c{position:absolute;border-radius:16px;border:5px solid #f0cd86;box-shadow:0 26px 60px rgba(0,0,0,.55)}h1{font-weight:800;line-height:1.08;letter-spacing:-.02em;text-wrap:balance}.g{color:#f0cd86}</style>'''
def tapa(cards,t,s):
    n=len(cards); w=300 if n>1 else 390; im=''
    for i,c in enumerate(cards):
        d=i-(n-1)/2; im+=f'<img class=c src="{C(c)}" style="width:{w}px;left:{450-w/2+d*215}px;top:{(110 if n>1 else 80)+abs(d)*34}px;transform:rotate({d*9}deg)">'
    return f'{CSS}<body style="width:900px;height:1200px">{im}<div style="position:absolute;left:60px;right:60px;bottom:70px;text-align:center"><h1 style="font-size:84px">{t}</h1><p style="font-weight:700;font-size:35px;color:#dccdf5;margin-top:22px;line-height:1.35">{s}</p><p class=g style="font-weight:800;font-size:31px;margin-top:26px">Marta Ríos</p></div>'
J={'principal':(tapa(['10_Wheel_of_Fortune','06_Lovers','18_Moon'],'Preguntale a las Cartas','2 preguntas respondidas con una tirada de 10 cartas cada una'),900,1200),
'tercera':(tapa(['17_Star'],'Tu tercera pregunta','Una tirada nueva de 10 cartas y su respuesta escrita'),900,1200),
'cuarta':(tapa(['09_Hermit'],'Tu cuarta pregunta','Una tirada nueva de 10 cartas y su respuesta escrita'),900,1200),
'quinta':(tapa(['02_High_Priestess'],'Tu quinta pregunta','Una tirada nueva de 10 cartas y su respuesta escrita'),900,1200),
'fondo':(tapa(['21_World'],'La Carta del Fondo','Lo que no te están diciendo y tus próximos 12 meses'),900,1200),
'bono1':(tapa(['19_Sun','08_Strength'],'Tu pregunta de regalo','La segunda pregunta va sin cargo'),900,1200),
'bono2':(tapa(['09_Hermit','14_Temperance'],'Tu consejo de la semana','Un paso concreto para cada pregunta'),900,1200),
'bono3':(tapa(['06_Lovers'],'La compatibilidad de sus signos','Cómo quiere cada uno y qué los acerca'),900,1200),
'banner':(f'''{CSS}<body style="width:1536px;height:512px;background:radial-gradient(70% 130% at 70% 40%,#6a35b5,#2a1450 60%,#160c2e)"><div style="position:absolute;inset:0 auto 0 0;width:520px;background:url(marta.png) 50% 12%/cover;-webkit-mask:linear-gradient(90deg,#000 72%,transparent)"></div>
<img class=c src="{C('06_Lovers')}" style="width:150px;left:440px;top:196px;transform:rotate(-9deg)"><img class=c src="{C('17_Star')}" style="width:150px;left:560px;top:206px;transform:rotate(7deg)">
<div style="position:absolute;left:760px;right:44px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center"><h1 class=g style="font-size:74px">Tus cartas ya están elegidas</h1><p style="font-weight:700;font-size:37px;line-height:1.4;margin-top:22px">✓ 2 preguntas respondidas<br>✓ 10 cartas por pregunta<br>✓ Lo recibís al instante</p></div>''',1536,512)}
for k,(h,w,H) in J.items():
    if sys.argv[2:] and k not in sys.argv[2:]: continue
    open(f'{T}/{k}.html','w').write(h)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={T}/prof',f'--window-size={w},{H+100}','--virtual-time-budget=5000',f'--screenshot={T}/{k}.png',f'file://{T}/{k}.html'],capture_output=True,timeout=60)
    im=Image.open(f'{T}/{k}.png').convert('RGB').crop((0,0,w,H))
    for o in OUT: im.save(f'{o}{k}.jpg',quality=88)
