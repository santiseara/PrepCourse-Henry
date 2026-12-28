import subprocess,html,base64,io,os,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from contenido import *
from pospagos import *
B='/Users/santiagoseara/Desktop/aceite-japones';CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
TMP='/private/tmp/claude-501/s/248128624052/scratchpad'
E=html.escape
def img(k,w=760,ar=None):
    p=f'{B}/.taller/planos/{k}.png' if '/' not in k else k
    im=Image.open(p).convert('RGB')
    if ar:
        W,H=im.size;h=int(W/ar)
        if h<H: y=int((H-h)*.42);im=im.crop((0,y,W,y+h))
    im.thumbnail((w,2000));b=io.BytesIO();im.save(b,'JPEG',quality=80)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
F=lambda k,ar=1.6,c='':f'<figure><img src="{img(k,760,ar)}">'+(f'<figcaption>{c}</figcaption>' if c else '')+'</figure>'
# ---- dibujos del masaje
def cabeza(z,v='atras'):
    pelo='<path d="M60 128C52 50 96 22 130 22s78 28 70 106c-2 34-14 62-26 78H86C74 190 62 162 60 128z" fill="#3b2417"/>'
    cu='<path d="M108 196h44v34c30 8 52 16 60 40H48c8-24 30-32 60-40z" fill="#eec7a4"/>'
    ore='<ellipse cx="58" cy="136" rx="9" ry="16" fill="#e6b48d"/><ellipse cx="202" cy="136" rx="9" ry="16" fill="#e6b48d"/>'
    if v=='frente':
        pelo='<path d="M56 140C46 50 92 20 130 20s84 30 74 120c-4 40-8 60-10 74-6-40-10-80-20-104-26 6-66 4-88-14-14 26-18 70-20 118-4-16-8-40-10-74z" fill="#3b2417"/>'
        cara='<path d="M70 120c0-46 28-66 60-66s60 20 60 66-26 96-60 96-60-50-60-96z" fill="#eec7a4"/><path d="M100 138q8-6 16 0M144 138q8-6 16 0" stroke="#3b2417" stroke-width="3" fill="none"/><path d="M116 184q14 9 28 0" stroke="#a2582a" stroke-width="3" fill="none"/>'
        base=cu+cara+pelo+ore
    else: base=cu+ore+pelo
    D='<circle cx="%d" cy="%d" r="8.500" fill="#D9A43A" stroke="#fff" stroke-width="2"/>'
    A='<path d="%s" stroke="#fff" stroke-width="5" fill="none" marker-end="url(#f)" stroke-linecap="round"/>'
    M={'costados':([(74,150),(80,128),(90,108),(186,150),(180,128),(170,108)],['M84 98Q98 72 118 64','M176 98Q162 72 142 64']),
       'frente':([(94,66),(112,58),(130,55),(148,58),(166,66)],['M130 46V28']),
       'nuca':([(108,192),(130,196),(152,192),(100,172),(160,172)],['M112 160V112','M148 160V112']),
       'coronilla':([(110,66),(130,56),(150,66),(116,86),(144,86)],[]),
       'rayas':([(130,40),(130,60),(130,80),(100,52),(98,74),(160,52),(162,74)],[]),}
    p,a=M[z]
    return f'<svg viewBox="0 0 260 270" class="cab"><defs><marker id="f" markerWidth="5" markerHeight="5" refX="2.500" refY="2.500" orient="auto"><path d="M0 0L5 2.500 0 5z" fill="#fff"/></marker></defs><rect width="260" height="270" rx="18" fill="#F7EBD5"/>{base}'+''.join(A%x for x in a)+''.join(D%q for q in p)+'</svg>'
def tiempos():
    r=''
    for i,(n,t,y,c) in enumerate([('ICHI','Apoya la yema',0,'#D9A43A'),('NI','Presiona: el aceite baja',14,'#A2582A'),('SAN','Suelta: la sangre vuelve',-16,'#5E7F2A')]):
        r+=f'<div><svg viewBox="0 0 160 130"><rect width="160" height="130" rx="14" fill="#F7EBD5"/><path d="M10 {84 if i!=1 else 84}Q80 {84+(16 if i==1 else 0)} 150 84V120H10z" fill="#f0b9a0"/><path d="M80 {92 if i==1 else 84}v28" stroke="#3b2417" stroke-width="3"/><rect x="62" y="{14+y}" width="36" height="{70}" rx="18" fill="#eec7a4" stroke="#c99470" stroke-width="2"/><path d="M69 {76+y}q11 8 22 0" fill="none" stroke="#c99470" stroke-width="2"/></svg><b style="color:{c}">{n}</b><span>{t}</span></div>'
    return f'<div class="tres">{r}</div>'
DIB={'Reparte':('rayas','atras'),'Costados':('costados','atras'),'Frente':('frente','frente'),'Nuca':('nuca','atras'),'Coronilla':('coronilla','atras')}
CSS='''@page{size:5.2in 8.6in;margin:.5in .45in .55in}*{box-sizing:border-box}body{font:11.2pt/1.44 'Avenir Next',Helvetica,sans-serif;color:#2E1D13;margin:0}
.tapa{height:7.5in;display:flex;flex-direction:column;justify-content:flex-end;break-after:page;border-radius:14px;background-size:cover;background-position:center;color:#FFF8EC;overflow:hidden}
.tapa div{background:linear-gradient(transparent,#1b100af2 32%);padding:1.2in .35in .3in}.tapa h1{font:700 32pt/1.03 'Cormorant Garamond',Georgia,serif;margin:0 0 .08in}.tapa p{margin:0;color:#EBCFA0;font-size:12.500pt}.tapa small{display:block;margin-top:.2in;font-size:7.500pt;opacity:.8;line-height:1.4}
h1.c{font:700 25pt/1.08 'Cormorant Garamond',Georgia,serif;break-before:page;margin:0 0 .14in;color:#1E3B2A;border-bottom:2px solid #D9A43A;padding-bottom:.08in}h2{font:700 17pt/1.15 'Cormorant Garamond',Georgia,serif;color:#A2582A;margin:.22in 0 .05in;break-after:avoid}h3{font-size:12pt;margin:.1in 0 .01in;break-after:avoid;color:#1E3B2A}
p{margin:.05in 0}ul,ol{margin:.04in 0 .1in;padding-left:.22in}li{margin:.035in 0;break-inside:avoid}figure{margin:.08in 0 .14in;break-inside:avoid}figure img{width:100%;border-radius:12px;display:block}figcaption{font-size:9.500pt;color:#5E4636;margin-top:.04in}
.box{background:#F7EBD5;border-radius:12px;padding:.12in .16in;margin:.12in 0;break-inside:avoid}.box h3{margin-top:0}.al{background:#fbe6dc}.ve{background:#1E3B2A;color:#FFF8EC}.ve b,.ve h3{color:#EBCFA0}
.paso{display:flex;gap:.14in;break-inside:avoid;margin:.12in 0;border-bottom:1px solid #EBCFA0;padding-bottom:.1in}.paso .n{flex:0 0 .34in;height:.34in;border-radius:50%;background:#5E7F2A;color:#fff;font-weight:700;text-align:center;line-height:.34in}.paso p{margin:0}
.cab{width:1.75in;flex:none}.ej{display:flex;gap:.16in;align-items:center;break-inside:avoid;margin:.12in 0}.ej p{margin:.02in 0}.q{color:#5E4636;font-size:10.500pt}
.tres{display:grid;grid-template-columns:1fr 1fr 1fr;gap:.1in;text-align:center;margin:.14in 0;break-inside:avoid}.tres svg{width:100%}.tres b{display:block;font-size:14pt}.tres span{font-size:9.500pt;line-height:1.3;display:block}
.k{display:inline-block;width:.14in;height:.14in;border:1.500px solid #5E7F2A;border-radius:3px;margin-right:.07in;vertical-align:-1px}.r{break-inside:avoid;margin:.12in 0}
table{width:100%;border-collapse:collapse}td{border-bottom:1px solid #EBCFA0;padding:.042in .04in;vertical-align:top;font-size:11pt}.no{break-inside:avoid;border:1.500px solid #EBCFA0;border-radius:12px;padding:.07in .13in;margin:.07in 0}.no b.t{color:#A2582A}.lin{border-bottom:1px solid #c9ab7c;height:.25in}pre{white-space:pre-wrap;font:8.700pt/1.36 'Avenir Next',Helvetica,sans-serif;background:#F7EBD5;border-radius:12px;padding:.14in;margin:.1in 0;-webkit-box-decoration-break:clone}'''
tapa=lambda t,s,k:f'<div class="tapa" style="background-image:url({img(k,1000)})"><div><h1>{t}</h1><p>{s}</p><small>{AVISO}</small></div></div>'
C=lambda t:f'<h1 class="c">{E(t)}</h1>'
U=lambda x:'<ul>'+''.join(f'<li>{E(i)}</li>' for i in x)+'</ul>'
O=lambda x:'<ol>'+''.join(f'<li>{E(i)}</li>' for i in x)+'</ol>'
P=lambda x:''.join(f'<div class="paso"><div class="n">{i+1}</div><div><b>{E(a)}</b><p>{E(b)}</p></div></div>' for i,(a,b) in enumerate(x))
T=lambda x:'<table>'+''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a,b in x)+'</table>'
BX=lambda t,x,c='':f'<div class="box {c}"><h3>{E(t)}</h3>{U(x) if isinstance(x,list) else "<p>"+E(x)+"</p>"}</div>'
def ritual():
    h='<p>Se hace de noche, dos veces por semana, con tres días de por medio. Por ejemplo, lunes y jueves. Diez minutos.</p>'+tiempos()+'<div class="box ve"><b>No se frota.</b> La yema no se desliza: apoya, presiona, sostiene y suelta.</div>'
    for i,(a,t,b) in enumerate(PASOS):
        d=DIB.get(a);h+=f'<div class="ej">{cabeza(*d) if d else ""}<div><h3>{i+1}. {a} <span class="q">· {t}</span></h3><p>{E(b)}</p></div></div>'
    return h
def principal():
    h=tapa('Aceite Japonés Casero','El ritual de la raíz despierta, paso a paso','romero')
    h+=C('Empieza por aquí')+'<p>Este cuaderno tiene una sola idea: cuidar la raíz, y no solo el largo. Lo vas a hacer con un aceite tibio, tus manos y doce noches.</p>'+P([('Lee la página de seguridad','Dos minutos. Es la más importante.'),('Haz el test de tu raíz','Para saber por dónde empezar.'),('Compra y prepara','La lista completa está aquí. El aceite lleva menos de diez minutos.'),('Haz la prueba del codo','24 horas antes de tu primera noche.'),('Sigue el calendario','Dos noches por semana, seis semanas. Marca cada una en tu planner.')])
    h+=C('Tu seguridad primero')+''.join(BX(a,b,'al' if i==1 else '') for i,(a,b) in enumerate(SEG))
    h+=C('La fábrica y la puerta')+F('fab',1.5)+'<p>Imagina que cada raíz es una fábrica pequeña que hace un solo producto: tu cabello. En algunas mujeres esa raíz es más sensible a una hormona llamada DHT, y con el tiempo la fábrica se encoge. El cabello que sale es cada vez más fino.</p><p>A eso le decimos caída invisible: no la ves en el cepillo, la ves en las fotos.</p>'+F('f_chica',1.5)+'<p>El ritual tiene tres tiempos. <b>Cierra:</b> ortiga, semilla de calabaza y té verde, plantas que se investigan por su relación con esa hormona. <b>Calma:</b> romero y té verde, para un cuero cabelludo cómodo. <b>Despierta:</b> el masaje, que lleva sangre a la zona.</p>'+BX('Lo que se sabe y lo que no','Hay estudios pequeños: uno japonés con masaje diario de cuatro minutos durante 24 semanas, y uno con aceite de romero durante seis meses. Los dos vieron cambios, pero con pocas personas. Las otras plantas tienen menos evidencia. Por eso esta guía no te promete que el cabello vuelva: te da un hábito ordenado para cuidar tu raíz.')
    h+=C('El test de tu raíz')+'<p>Suma 0 puntos por la primera respuesta, 1 por la segunda y 2 por la tercera.</p>'+''.join(f'<div class="r"><h3>{i+1}. {E(q)}</h3>'+''.join(f'<div><span class="k"></span>{E(a)} <span class="q">({p})</span></div>' for p,a in enumerate(r))+'</div>' for i,(q,r) in enumerate(TEST))+'<h2>Tu resultado</h2>'+''.join(BX(a,b) for a,b in NIV)+'<p class="q">El test orienta. No es un diagnóstico.</p>'
    h+=F('macro',1.7,'Pelusa fina alrededor del cabello grueso: ahí todavía hay actividad. Piel lisa y brillante, sin poros: eso lo tiene que mirar un dermatólogo.')
    h+=C('La lista de compras')+F('mercado',1.7)+''.join(f'<h3>{a}</h3>'+''.join(f'<div><span class="k"></span>{E(x)}</div>' for x in b) for a,b in LISTA)
    h+=C('La receta del aceite')+F('olla',1.6)+'<h2>Ingredientes</h2>'+T(ING)+'<h2>Utensilios</h2>'+U(UTIL)+'<h2>Preparación</h2>'+P(PREP)+f'<div class="box ve">{CONS}</div>'+BX('La prueba del codo. No te la saltes.',PRUEBA,'al')
    h+=C('Ichi, ni, san')+ritual()+'<h2>Los seis errores más comunes</h2>'+U(ERR)
    h+=C('El calendario de las 12 noches')+'<p>Elige tus dos noches y escríbelas: ____________ y ____________</p>'
    for s in range(6): h+=f'<div class="no"><b>Semana {s+1}</b>'+''.join(f'<div style="margin:.05in 0"><span class="k"></span><b class="t">Noche {n+1} · {NOCHES[n][0]}.</b> {NOCHES[n][1]}</div>' for n in (2*s,2*s+1))+'</div>'
    h+=C('Qué vas a ir mirando')+F('liga',1.7)+''.join(f'<h3>{a}</h3><p>{E(b)}</p>' for a,b in MIRAR)
    h+=C('Los hábitos que mantienen la puerta cerrada')+P(HAB)+'<h2>Después de la noche doce</h2><p>'+SEGUIR+'</p>'
    h+=C('Las dudas que más me hacen')+''.join(f'<div class="r"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in DUDAS)
    h+=C('Fuentes')+U(['Koyama T. y otros. Standardized scalp massage results in increased hair thickness. Eplasty, 2016.','Panahi Y. y otros. Rosemary oil vs minoxidil 2% for the treatment of androgenetic alopecia. Skinmed, 2015.','Cho Y. H. y otros. Effect of pumpkin seed oil on hair growth in men with androgenetic alopecia. Evidence-Based Complementary and Alternative Medicine, 2014 (en cápsulas, no en aceite sobre la piel).','Lademann J. y otros. Hair follicles: a long-term reservoir for drug delivery. Skin Pharmacology and Physiology, 2006.'])+'<div class="box ve"><b>Donde queda raíz, queda camino.</b></div><p class="q">Emiko, la abuela Hana y Lucía son personajes con los que se cuenta este método. Las imágenes fueron creadas con inteligencia artificial.</p>'
    return h
def planner():
    h=tapa('Planner de las 12 Noches','Para pegar en el espejo y marcar','n3')+C('Mi punto de partida')+'<table>'+''.join(f'<tr><td>{x}</td><td style="width:45%"></td></tr>' for x in ['Fecha de inicio','Mis dos noches','Vueltas de la liga','Cabellos en una lavada','Puntaje del test','Fecha del aceite 1','Fecha del aceite 2'])+'</table>'+BX('Cómo sacar la foto',['Mismo lugar y misma hora.','Luz de frente, sin flash.','Cabello seco, sin fibras ni sombra.','El teléfono a dos palmas de la coronilla.'])
    h+=C('Las 12 noches')+'<table>'+''.join(f'<tr><td><span class="k"></span><b>Noche {n+1}</b><br><span class="q">{a}</span></td><td>Fecha: ____ /____</td><td>Liga: ____</td></tr>' for n,(a,b) in enumerate(NOCHES))+'</table>'
    for s in range(6): h+=C(f'Semana {s+1}')+''.join(f'<div class="no"><b class="t">Noche {n+1} · {NOCHES[n][0]}</b><p>{NOCHES[n][1]}</p>'+''.join(f'<div><span class="k"></span>{x}</div>' for x in ['Costados','Frente','Nuca','Coronilla'])+'<div class="lin"></div><div class="lin"></div></div>' for n in (2*s,2*s+1))+'<p>Desagüe: ________ &nbsp; Vueltas de la liga: ______</p>'
    h+=C('Mis fotos')+''.join(f'<div class="no" style="height:2.1in"><b class="t">{x}</b> · Fecha: ____ /____</div>' for x in ['Noche 1','Noche 6','Noche 12'])
    return h+C('Los meses que siguen')+T([(f'Mes {i}','Foto ☐   Liga: ____   Desagüe: ____') for i in range(2,7)])+f'<p>{SEGUIR}</p>'+BX('Tu garantía','Si haces las 12 noches y no notas ninguna diferencia, escribe dentro de los 42 días de tu compra y envía este planner completo.')
def lamina(): return '<div style="text-align:center"><h1 class="c" style="break-before:auto;font-size:34pt;border:0;margin:0">Ichi · Ni · San</h1><p class="q">Dos noches por semana · 10 minutos · sin frotar</p></div>'+tiempos()+'<div style="display:grid;grid-template-columns:1fr 1fr;gap:.12in;text-align:center">'+''.join(f'<div>{cabeza(*DIB[a]).replace("cab","ca2")}<b>{i+1}. {a}</b><br><span class="q">{t}</span></div>' for i,(a,t) in enumerate([('Costados','2 minutos'),('Frente','1 minuto'),('Nuca','1 minuto'),('Coronilla','2 minutos')]))+'</div><div class="box ve" style="text-align:center">Las puntas son del viento. La raíz es tuya, cuídala.</div><style>.tres{margin:.06in 0}.ca2{width:1.4in;display:block;margin:0 auto .04in}</style>'
def shampoo(): return tapa('El Shampoo Casero de la Abuela','Para retirar el aceite por la mañana, sin peso','shampoo')+C('La receta')+'<h2>Ingredientes</h2>'+U(SH['ing'])+'<h2>Preparación</h2>'+O(SH['pasos'])+BX('Dura 7 días en el refrigerador','Lleva agua y no tiene conservantes. Prepara poco. Si cambia el olor o el color, tíralo.','al')+C('Cómo quitarte el aceite')+F('desague',1.8)+P([(x.split('.')[0],'.'.join(x.split('.')[1:]).strip()) for x in SH['lavar']])+C('Cuatro versiones')+T(SH['var'])+'<h2>Lo que no conviene usar</h2>'+U(SH['no'])+BX('¿Quedó pesado?','Usaste aceite de más o empezaste con el cabello mojado. La próxima vez, la mitad del aceite y el shampoo en seco.')
def peinados(): return tapa('Peinados de Transición','Volumen arriba en cinco minutos','peinado')+C('Antes de empezar')+U(PEINT)+''.join(C(a)+f'<p class="q">{t} · {E(b)}</p>'+(F({'La media cola alta':'peinado','El pañuelo':'ropero','El flequillo de lado':'l_antes','El secado al revés':'despierta'}[a],1.35) if a in('La media cola alta','El pañuelo','El flequillo de lado','El secado al revés') else '')+P([(x,'') for x in p]) for a,t,b,p in PEIN)+BX('La regla de todos','Nada tirante. Si duele o deja la piel levantada, está apretado.')
def consulta(): return tapa('La Consulta Preparada','Qué pedir, qué preguntar y qué llevar','doctor')+C('Mi ficha para llevar')+''.join(f'<h3>{x}</h3><div class="lin"></div>' for x in CONS_FI)+C('Los análisis para conversar')+'<p>Tu médico decide cuáles necesitas. Llega sabiendo para qué sirve cada uno.</p>'+T(CONS_AN)+BX('No tomes suplementos «por las dudas»','El hierro y la vitamina A en exceso hacen mal, y la biotina puede alterar algunos análisis: avisa si la tomas.','al')+C('Las once preguntas')+''.join(f'<div class="r"><span class="k"></span>{E(x)}<div class="lin"></div></div>' for x in CONS_PR)+C('Qué decir cuando…')+''.join(BX(a,b) for a,b in CONS_FR)+'<h2>Lo que me dijeron</h2>'+'<div class="lin"></div>'*8
def u1(): return tapa('Emiko, Día y Noche','Tu acompañante digital para las 12 noches','sofa')+C('Actívala en 3 minutos')+P([('Abre ChatGPT o Gemini','La versión gratuita alcanza.'),('Empieza una conversación nueva','Copia el texto de activación completo y pégalo.'),('Escribe en qué noche vas','Y sigue siempre en la misma conversación, para que recuerde tu avance.')])+BX('Qué es y qué no es',['Es inteligencia artificial, no una persona.','No es médica y puede equivocarse. Ante la duda, vale tu guía.','No le des datos como tu documento, tu dirección o tus tarjetas.'],'al')+C('El texto de activación')+f'<pre>{E(ACT)}</pre>'+C('35 preguntas listas para copiar')+''.join(f'<h2>{a}</h2>'+U(b) for a,b in PREG)+C('Mi control de cada semana')+''.join(f'<div class="no"><b class="t">Semana {i}</b><p>Desagüe: ____ &nbsp; Liga: ____ &nbsp; Foto <span class="k"></span></p><p>Lo que le pregunté a Emiko:</p><div class="lin"></div></div>' for i in range(1,7))
def dias(n,sem,noms,pal):
    h=''
    for s,(t,d,ix) in enumerate(sem): h+=C(t)+f'<p>{d}</p>'+''.join(f'<div class="no"><b class="t">{pal} {k}</b><div>'+' &nbsp; '.join(f'<span class="k"></span>{noms[i]}' for i in ix)+'</div></div>' for k in range(s*7+1,s*7+8))
    return h
def u2(): return tapa('Rostro de Seda','El masaje facial japonés en 21 noches','nieta' if 0 else 'vestido')+C('Antes de empezar')+U(ROS['aviso'])+C('Prepara la piel')+P(ROS['piel'])+C('Los nueve movimientos')+P(ROS['ej'])+'<h2>Errores comunes</h2>'+U(ROS['err'])+dias(21,ROS['sem'],[a for a,b in ROS['ej']],'Noche')+C('Para seguir')+'<p>Quédate con la rutina completa tres noches por semana. Lo que vas a notar primero es la mandíbula y la frente más relajadas.</p>'
def u3():
    n=[a for a,b in UNA['paso']]
    return tapa('Uñas Fuertes','28 días para dejar de quebrarlas','gotero')+C('Antes de empezar')+U(UNA['aviso'])+C('La rutina de cinco minutos')+P(UNA['paso'])+C('Los hábitos')+U(UNA['hab'])+'<h2>En el plato</h2>'+U(UNA['com'])+dias(28,[(a,b,[0,1,2,3]) for a,b in UNA['sem']],n,'Día')+C('Para seguir')+'<p>Una uña de la mano tarda alrededor de seis meses en renovarse entera. Sigue con el aceite tres noches por semana. Si después de ese tiempo siguen quebrándose, pide un control de tiroides y de hierro.</p>'
def u4(): return tapa('Noches de Calma','21 noches para volver a dormir bien','almohada')+C('Antes de empezar')+U(SUE['aviso'])+C('La rutina de la noche')+P(SUE['rit'])+C('Si te despiertas a las tres')+F('reloj',1.8)+O(SUE['desp'])+C('Lo que se hace de día')+U(SUE['dia'])+dias(21,SUE['sem'],[a for a,b in SUE['rit']],'Noche')+C('Mi diario de sueño')+'<table>'+''.join(f'<tr><td>Noche {i}</td><td>Me dormí: ____</td><td>Me levanté: ____</td></tr>' for i in range(1,22))+'</table>'
D={'Aceite-Japones-Casero':principal,'REGALO-1-Lamina-Ichi-Ni-San':lamina,'REGALO-2-Shampoo-de-la-Abuela':shampoo,'REGALO-3-Peinados-de-Transicion':peinados,'REGALO-4-La-Consulta-Preparada':consulta,'REGALO-5-Planner-12-Noches':planner,'UP1-Emiko-Dia-y-Noche':u1,'UP2-Rostro-de-Seda':u2,'UP3-Unas-Fuertes':u3,'UP4-Noches-de-Calma':u4}
def g(k):
    f=f'{B}/.taller/prod/{k}.html';open(f,'w').write(f'<!doctype html><html lang=es><meta charset=utf8><title>{k.replace("-"," ")}</title><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&display=swap" rel="stylesheet"><style>{CSS}</style>'+D[k]())
    subprocess.run([CH,'--headless=new','--disable-gpu',f'--user-data-dir={TMP}/pd_{k}','--no-pdf-header-footer',f'--print-to-pdf={B}/producto/{k}.pdf','file://'+f],capture_output=True,timeout=120)
if __name__=='__main__':
    from pypdf import PdfReader
    ks=[k for k in D if len(sys.argv)<2 or any(a in k for a in sys.argv[1:])]
    with ThreadPoolExecutor(4) as e: list(e.map(g,ks))
    for k in ks: p=f'{B}/producto/{k}.pdf';print(k,len(PdfReader(p).pages),round(os.path.getsize(p)/1e6,2),'MB')
