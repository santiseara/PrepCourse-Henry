import json,subprocess,os,html
from PIL import Image
R='/Users/santiagoseara/Desktop/retrato-del-amor/'; W=R+'.app-trabajo/'
S=R+'subir-a-recursos/'; F=R+'pospagos-tsl/fotos-tsl/'
u=lambda p:'file://'+p
M=json.load(open('contenido.json')); J=[]
FOTO=dict(marta=S+'marta-apres.webp',retrato=W+'img/ret_p1_0.png',mesa=S+'mesa-olho-2.webp',cartas=W+'pdf/09.webp',check=W+'pdf/10.webp',rituales=W+'pdf/11.webp',tienda=F+'ra_UP3_4.webp',vela=S+'poster-fala_a.webp')
for i,m in enumerate(M):
    k,t,s=m['cov']
    tx=f'<div class="g"></div><div class="tx"><small>{s}</small><b>{t}</b></div>' if t else ''
    J.append((f'mod{i}',900,1200,f'<div class="im" style="background-image:url({u(FOTO[k])});{"background-size:contain;background-position:50% 18%;background-repeat:no-repeat;background-color:#f4f2f0" if k=="retrato" else ""}"></div>{tx}','cov'))
W9=dict(marta=(S+'marta-mesa.webp','50% 30%'),mesa=(S+'mesa-data-leque.webp','50% 50%'),retrato=(W+'img/ret_p1_0.png','50% 28%'),reloj=(S+'mesa-data-2.webp','50% 50%'),ojo=(S+'mesa-olho-2.webp','50% 50%'))
for m in M:
    for x in m['items']:
        if not x.get('img'): continue
        a,b=x['img']; n=a+'_'+b
        if a=='m': J.append((n,640,360,f'<div class="im" style="background-image:url({u(W9[b][0])});background-position:{W9[b][1]}"></div>',''))
        if a=='p':
            d=int(b); c=['#7a1f39,#4a0d20','#a4506a,#6d1c36','#b8863b,#7d4a14'][max(0,(d-1)//7)]
            J.append((n,640,360,f'<div class="im" style="background:linear-gradient(150deg,{c})"></div><div class="d">'+(f'<small>Día</small><b>{d}</b>' if d else '<small>Mi plan</small><b>21</b>')+'</div>',''))
        if a=='c':
            k=b[:-1]; J.append((n,640,360,f'<div class="im" style="background-image:url({u(FOTO[k])});filter:blur(14px) brightness(.62);transform:scale(1.15)"></div><div class="d"><small>Capítulo</small><b>{b[-1]}</b></div>',''))
        if a=='u': J.append((n,1100,619,f'<div class="im" style="background-image:url({u(F+{"up1":"ra_UP1_1","up2":"ra_UP2_2","up3":"ra_UP3_1","up4":"ra_UP4_4"}[b]+".webp")})"></div>',''))
J.append(('icono',512,512,f'<div class="im" style="background:radial-gradient(circle at 50% 35%,#a83354,#4a0d20)"></div><div class="ic"><i>R</i><u></u></div>',''))
J.append(('ban0',1280,720,f'<div class="im" style="background:linear-gradient(120deg,#7a1f39,#4a0d20)"></div><img class="rt" src="{u(FOTO["retrato"])}"><div class="bt"><small>Dibujado por Marta</small><b>Tu retrato<br>está listo</b><span>Ver su rostro →</span></div>',''))
for i,(f,t,s) in enumerate([('ra_UP1_1','¿No sabés qué<br>contestarle?','El Asistente de Marta'),('ra_UP2_2','La noche del 31<br>es una puerta','Ritual de Año Nuevo'),('ra_UP3_1','¿Es él, o es<br>otro más?','Las 7 Señales'),('ra_UP4_4','Que la historia<br>termine en vos','El Corte de Linaje')],1):
    J.append((f'ban{i}',1280,720,f'<div class="im" style="background-image:url({u(F+f+".webp")});background-position:50% 50%"></div><div class="gl"></div><div class="bt"><small>{s}</small><b>{t}</b><span>Lo quiero →</span></div>',''))
css='''@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Inter:wght@600;800&display=block');
*{box-sizing:border-box}body{margin:0;width:1300px}.b{position:relative;overflow:hidden}.im{position:absolute;inset:0;background-size:cover;background-position:50% 50%}
.g{position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,rgba(60,10,26,.93) 82%)}.gl{position:absolute;inset:0;background:linear-gradient(90deg,rgba(50,8,22,.95) 28%,rgba(50,8,22,.55) 55%,transparent 80%)}
.tx{position:absolute;left:60px;right:50px;bottom:64px;color:#fff3e6}.tx small{display:block;font:800 34px Inter;letter-spacing:.08em;text-transform:uppercase;color:#f0c987;margin-bottom:12px}.tx b{font:700 92px/1.05 "Playfair Display"}
.d{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff3e6}.d small{font:800 34px Inter;letter-spacing:.14em;text-transform:uppercase;color:#f6dfa5}.d b{font:700 190px/1 "Playfair Display";font-feature-settings:"lnum"}
.ic{position:absolute;inset:0;text-align:center;color:#f6dfa5}.ic i{font:italic 600 360px/470px "Playfair Display"}
.rt{position:absolute;right:70px;top:50px;height:620px;border:14px solid #fff;border-radius:6px;transform:rotate(3deg);box-shadow:0 20px 50px rgba(0,0,0,.5)}
.bt{position:absolute;left:70px;top:0;bottom:0;width:660px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;color:#fff3e6}.bt small{font:800 32px Inter;color:#f0c987;margin-bottom:16px}.bt b{font:700 84px/1.08 "Playfair Display"}.bt span{margin-top:34px;background:#f0c987;color:#4a0d20;font:800 36px Inter;padding:20px 38px;border-radius:99px}'''
y=0;H='';B=[]
for n,w,h,x,_ in J: H+=f'<div class="b" style="width:{w}px;height:{h}px">{x}</div>'; B.append((n,w,h,y)); y+=h
# de a tandas para no pasar el alto máximo
lote=[];acc=0;L=[]
for j in J:
    if acc+j[2]>9000: L.append(lote); lote=[]; acc=0
    lote.append(j); acc+=j[2]
L.append(lote)
def run(i):
    l=L[i]; alto=sum(j[2] for j in l)
    open(f'out/t{i}.html','w').write(f'<meta charset=utf8><style>{css}</style>'+''.join(f'<div class="b" style="width:{w}px;height:{h}px">{x}</div>' for _,w,h,x,_ in l))
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu',f'--user-data-dir={W}out/perfil{i}','--allow-file-access-from-files','--hide-scrollbars','--virtual-time-budget=9000',f'--window-size=1300,{alto}',f'--screenshot={W}out/t{i}.png',f'file://{W}out/t{i}.html'],capture_output=True,timeout=100)
    im=Image.open(f'out/t{i}.png').convert('RGB'); y=0
    for n,w,h,_,_ in l: im.crop((0,y,w,y+h)).save(f'out/{n}.jpg',quality=84,optimize=True); y+=h
from concurrent.futures import ThreadPoolExecutor
list(ThreadPoolExecutor(3).map(run,range(len(L))))
r=Image.open(FOTO['retrato']); r.thumbnail((900,1160)); r.convert('RGB').save('out/retrato.jpg',quality=85)
fs=[j[0] for j in J]; T=Image.new('RGB',(1840,230*((len(fs)+7)//8)),'white')
for i,n in enumerate(fs):
    a=Image.open(f'out/{n}.jpg'); a.thumbnail((226,226)); T.paste(a,(i%8*230,i//8*230))
T.save('out/hoja.png'); print(len(fs),sum(os.path.getsize(f'out/{n}.jpg') for n in fs)//1024,'KB')
