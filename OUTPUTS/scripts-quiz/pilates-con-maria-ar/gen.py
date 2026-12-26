import os,subprocess,time,sys
D=os.path.dirname(os.path.abspath(__file__))+'/'
F='<meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Poppins:wght@500;600;700;800&display=swap" rel=stylesheet>'
def tapa(n,ic,tit,sub,dato,foto,pos):
    return F+f'''<style>body{{margin:0;width:1080px;height:1080px;overflow:hidden;background:#0b1f4d;font-family:Poppins;color:#fff;position:relative}}
.f{{position:absolute;right:0;top:0;width:620px;height:1080px;background:url({foto}) {pos}/cover}}.g{{position:absolute;inset:0;background:linear-gradient(90deg,#0b1f4d 42%,rgba(11,31,77,.55) 60%,rgba(11,31,77,0) 82%)}}
.b{{position:absolute;inset:26px;border:3px solid #e2b84f;border-radius:34px}}.t{{position:absolute;left:78px;top:110px;width:600px}}.k{{display:inline-block;background:#f0c14e;color:#14295a;font-weight:800;font-size:27px;letter-spacing:3px;padding:10px 24px;border-radius:99px}}
h1{{font:900 100px/1.04 Cinzel;margin:46px 0 30px;background:linear-gradient(180deg,#fff3c4,#f0c14e 60%,#c98f25);-webkit-background-clip:text;color:transparent}}p{{font-size:39px;line-height:1.35;font-weight:600;margin:0;width:500px}}.d{{position:absolute;left:78px;bottom:100px;font-size:33px;font-weight:700;background:#fff;color:#14295a;padding:18px 32px;border-radius:20px}}.i{{font-size:92px;margin-top:40px}}</style>
<div class=f></div><div class=g></div><div class=b></div><div class=t><span class=k>PILATES CON MARÍA</span><h1>{tit}</h1><p>{sub}</p></div><div class=d>{dato}</div>'''
P={'tapa-asistente':(1080,1080,tapa(1,'','Asistente de Caro','Tu consulta de cada día, en el celular','A cualquier hora · para siempre','caro_A.png','50% 20%')),
'tapa-rostro':(1080,1080,tapa(2,'','Rostro Sereno','Gimnasia facial y automasaje frente al espejo','7 minutos · 21 días','caro_V.png','50% 30%')),
'tapa-reir':(1080,1080,tapa(3,'','Reír sin Miedo','Ejercicios suaves de piso pélvico','5 minutos · 28 días','caro_GRU.png','50% 40%')),
'tapa-piernas':(1080,1080,tapa(4,'','Piernas Livianas','Descanso para tus piernas, en la cama','8 minutos · 14 noches','caro_SEN.png','50% 60%')),
'banner':(1500,560,F+'''<style>body{margin:0;width:1500px;height:560px;overflow:hidden;background:radial-gradient(90% 140% at 75% 40%,#2458b3,#0b1f4d 75%);font-family:Poppins;color:#fff;position:relative}.m{position:absolute;right:40px;top:30px;height:500px;border-radius:30px}.t{position:absolute;left:70px;top:58px;width:850px}h1{font:900 82px/1.05 Cinzel;margin:0;background:linear-gradient(180deg,#fff3c4,#f0c14e 60%,#c98f25);-webkit-background-clip:text;color:transparent}p{font-size:38px;line-height:1.3;font-weight:600;margin:20px 0 30px}.c{display:flex;gap:16px}.c span{background:#fff;color:#14295a;font-weight:700;font-size:27px;padding:12px 24px;border-radius:99px;white-space:nowrap}b{color:#ffe09a}</style><img class=m src=mock.png><div class=t><h1>PILATES<br>CON MARÍA</h1><p>33 días de pilates en tu casa,<br><b>rezando el Rosario</b></p><div class=c><span>20 min por día</span><span>Pago único</span><span>30 días de garantía</span></div></div>''')}
S='/private/tmp/claude-501/s/084076419462/scratchpad/ct';C='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
for k,(w,h,t) in P.items():
    open(D+k+'.html','w').write(t);o=D+k+'.png'
    if os.path.exists(o): os.remove(o)
    p=subprocess.Popen([C,'--headless=new','--user-data-dir='+S,'--allow-file-access-from-files','--hide-scrollbars',f'--window-size={w},{h}','--virtual-time-budget=5000','--screenshot='+o,'file://'+D+k+'.html'],stdout=-3,stderr=-3)
    for _ in range(80):
        time.sleep(.25)
        if os.path.exists(o) and os.path.getsize(o): break
    time.sleep(.4);p.terminate();p.wait()
from PIL import Image
r=Image.open(D+'../img/regalos.png').convert('RGB')
for n,(a,b) in enumerate(((.012,.345),(.336,.662),(.648,.988))):
    c=r.crop((int(a*r.width),int(.2*r.height),int(b*r.width),int(.83*r.height)));q=Image.new('RGB',(1000,1000),(11,31,77));c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS);q.paste(c,((1000-c.width)//2,20));q.save(D+f'bono{n+1}.jpg',quality=88)
for k,(w,h,_) in P.items(): Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=88)
Image.open(D+'mock.png').convert('RGB').save(D+'principal.jpg',quality=90)
s=Image.new('RGB',(2100,900));x=0
for k in ('tapa-asistente','tapa-rostro','tapa-reir','tapa-piernas'): s.paste(Image.open(D+k+'.jpg').resize((520,520)),(x,0));x+=525
s.paste(Image.open(D+'banner.jpg').resize((960,358)),(0,530));x=980
for n in (1,2,3): s.paste(Image.open(D+f'bono{n}.jpg').resize((350,350)),(x,530));x+=360
s.save(D+'hoja.jpg')
