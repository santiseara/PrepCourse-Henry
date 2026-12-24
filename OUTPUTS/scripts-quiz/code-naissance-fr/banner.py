# banner del checkout (2172x724), misma medida que los de Vidas Pasadas
import subprocess,os,base64,time
from PIL import Image
P=os.path.expanduser('~/Desktop/code-de-naissance-fr/'); CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(P+'producto/'+f,'rb').read()).decode()
T=['Le Grand Livre du Code de Naissance','Ton Calendrier 2027','Le Guide des Affinités','Le Carnet des Proches']
pos=[(455,60,430,0,5),(150,150,330,-9,2),(835,150,330,9,2),(30,0,0,0,0)]
lib=''.join(f'<img src="{b("tapa - "+t+".jpg")}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z}">' for t,(x,y,w,r,z) in zip(T[:3],pos))
star='<i>✦</i>'
h=f'''<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:2172px;height:724px;overflow:hidden;position:relative;background:radial-gradient(circle at 30% 45%,#23507a,#10273f 60%,#0a1a2b);color:#fff;font-family:Arial}}
img{{position:absolute;border-radius:14px;box-shadow:0 24px 50px rgba(0,0,0,.6);border:2px solid #e8c36a}}
.c{{position:absolute;left:1270px;right:60px;top:44px}}h1{{font:700 88px/1.08 Georgia;color:#f3cf7e}}h2{{font:700 42px/1.25 Arial;margin:22px 0 26px}}li{{list-style:none;font-size:38px;line-height:1.7}}ul{{padding:0}}i{{color:#e2784a;font-style:normal;margin-right:18px}}
.p{{margin-top:30px;border:2px solid #e8c36a;border-radius:40px;padding:18px;text-align:center;font-size:35px;color:#f3cf7e}}</style>{lib}
<div class=c><h1>Ton code de naissance est prêt</h1><h2>Le livre complet et tes 3 cadeaux</h2><ul><li>{star}Ton chemin de vie, page par page</li><li>{star}Ton jour de naissance expliqué</li><li>{star}Le thème de ton année 2027</li></ul><div class=p>Paiement sécurisé • Garantie 30 jours</div></div>'''
t='/tmp/cn_banner'; open(t+'.html','w').write(h)
p=subprocess.Popen([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--user-data-dir=/tmp/chb-cn','--window-size=2172,724',f'--screenshot={t}.png','file://'+t+'.html'],stderr=subprocess.DEVNULL)
for _ in range(60):
    time.sleep(.5)
    if os.path.exists(t+'.png') and os.path.getsize(t+'.png')>1e5: time.sleep(.6);break
p.terminate()
im=Image.open(t+'.png').convert('RGB'); im.save(P+'imagenes/banner-checkout.webp',quality=88); im.save(os.path.expanduser('~/PrepCourse-Henry/.subida/code-naissance/banner.webp'),quality=88); im.resize((1086,362)).save(t+'.jpg')
