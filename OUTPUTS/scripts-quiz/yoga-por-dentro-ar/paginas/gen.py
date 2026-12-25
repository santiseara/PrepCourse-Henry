import os,subprocess,html,sys
from fichas import F
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; H=os.getcwd()
CSS='''@font-face{font-family:Fr;src:url(Fraunces.ttf);font-weight:100 900}@font-face{font-family:In;src:url(Inter.ttf);font-weight:100 900}
*{box-sizing:border-box;margin:0}body{width:900px;height:1240px;background:#FBF8F1;font-family:In;color:#2b2622;overflow:hidden}
.p{padding:44px 54px;height:1240px;position:relative}.top{display:flex;justify-content:space-between;font-size:17px;letter-spacing:.09em;color:#8c7f72;font-weight:600}
h1{font-family:Fr;font-weight:600;font-size:62px;line-height:1;margin-top:16px;color:#5B2A4E}.sa{font-family:Fr;font-style:italic;font-size:25px;color:#8c7f72;margin-top:8px}
.im{height:430px;margin:18px -20px 12px;background:center/contain no-repeat;mix-blend-mode:multiply}
.mu{display:flex;gap:18px;margin-bottom:16px}.mu div{flex:1;border-radius:14px;padding:14px 18px;font-size:20px;line-height:1.35}.r{background:#F8DEDA}.v{background:#DDEBDD}.mu b{display:block;font-size:17px;margin-bottom:3px}.r b{color:#B3332A}.v b{color:#2F6E45}
.g{display:grid;grid-template-columns:1fr 1fr;gap:14px 28px}.g>div{font-size:19.5px;line-height:1.38}.g b,.er b{display:block;font-family:Fr;font-size:23px;color:#5B2A4E;margin-bottom:2px;font-weight:600}
.er{grid-column:1/3;background:#F2E9DA;border-radius:14px;padding:14px 20px}.er i{display:block;font-family:Fr;font-size:27px;color:#2b2622;margin-top:6px}
.pie{position:absolute;bottom:26px;left:54px;right:54px;display:flex;justify-content:space-between;font-size:16px;color:#8c7f72}'''
lis=lambda L:', '.join(x if i==0 else x[0].lower()+x[1:] for i,x in enumerate(L))
def shot(n,body,w=900,h=1240,css=''):
    open(n+'.html','w').write(f'<meta charset=utf8><style>{CSS}{css}</style>{body}')
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--force-device-scale-factor=1.6',f'--window-size={w},{h}',f'--screenshot={H}/{n}.png',f'file://{H}/{n}.html'],capture_output=True,timeout=60)
def ficha(k,nom,sa,fam,niv,img,ro,ve,re,er,fr,ma,fa,di,num):
    return f'''<div class=p><div class=top><span>{fam}</span><span>{niv}</span></div><h1>{nom}</h1><div class=sa>{sa}</div><div class=im style="background-image:url(../img/{img}_b.png)"></div>
<div class=mu><div class=r><b>Trabajan</b>{lis(ro)}</div><div class=v><b>Sostienen</b>{lis(ve)}</div></div>
<div class=g><div class=er><b>El error más común</b>{er}<i>«{fr}»</i></div><div><b>Respiración</b>{re}</div><div><b>Tus manos</b>{ma}</div><div><b>Más fácil</b>{fa}</div><div><b>Más difícil</b>{di}</div></div>
<div class=pie><span>Yoga por Dentro</span><span>{num}</span></div></div>'''
def musculo(k,nom,sub,img,ori,ins,cor,pos,fr,num):
    return f'''<div class=p><div class=top><span>Atlas de músculos</span></div><h1>{nom}</h1><div class=sa>{sub}</div><div class=im style="height:480px;background-image:url(../img/{img}_b.png)"></div>
<div class=g><div><b>De dónde sale</b>{ori}</div><div><b>Dónde termina</b>{ins}</div><div><b>Si está acortado</b>{cor}</div><div><b>En qué posturas trabaja</b>{pos}</div><div class=er><b>Para decir en clase</b><i>«{fr}»</i></div></div>
<div class=pie><span>Yoga por Dentro</span><span>{num}</span></div></div>'''
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    J=[]
    for i,f in enumerate(F):
        if os.path.exists(f'../img/{f[5]}_b.png'): J.append((f[0],ficha(*f,12+i*4)))
    if os.path.exists('../img/psoas.png'):
        J.append(('psoas',musculo('psoas','Psoas ilíaco','El que une la espalda con la pierna','psoas','Vértebras lumbares y cara interna de la pelvis.','Trocánter menor, arriba y adentro del fémur.','Tira de la zona lumbar hacia adelante y cuesta extender la cadera.','Barco, guerrero I, paloma, luna creciente.','Alargá la pierna de atrás desde la panza, no desde el pie.',96)))
        J.append(('isquios',musculo('isquios','Isquiotibiales','La parte de atrás del muslo','isquios','Isquion, el hueso con el que te sentás.','Tibia y peroné, justo debajo de la rodilla.','Tiran de la pelvis hacia atrás y la espalda se redondea al flexionar.','Perro boca abajo, pinza, triángulo.','Aflojá las rodillas y llevá la cola lejos de las manos.',102)))

    TC='body{width:900px;height:1240px}.t{height:1240px;padding:80px 70px;position:relative;color:#FBF3E4;background:#5B2A4E;overflow:hidden}.t h2{font-family:Fr;font-weight:600;font-size:128px;line-height:.92}.t .s{font-size:31px;line-height:1.35;margin-top:26px;max-width:640px}.t .c{position:absolute;left:0;right:0;bottom:0;height:690px;background:#FBF8F1;display:flex;align-items:center;justify-content:center}.t .c div{width:840px;height:600px;background:center/contain no-repeat;mix-blend-mode:multiply}'
    J.append(('tapa','<div class=t><h2>Yoga<br>por Dentro</h2><div class=s>Qué músculo trabaja, qué decir y dónde poner las manos. 40 posturas para profes.</div><div class=c><div style="background-image:url(../img/guerrero2_b.png)"></div></div></div>',900,1240,TC))
    for k,t,s2,im,col in [('b1','Embarazo<br>y posparto','Qué mantener, qué adaptar y qué dejar para después','arbol','#8A3B3B'),('b2','Espaldas<br>delicadas','Cómo adaptar la clase y cuándo mandar al médico','pinza','#2F5D50'),('b3','Suelo pélvico<br>y respiración','La anatomía que casi nadie explica','puente','#3C4A7A'),('b4','Kit<br>del profe','Ficha de alumno, plan de clase y secuencias para imprimir','torsion','#9A6A1F')]:
        J.append((k,f'<div class=t style="background:{col}"><h2 style="font-size:98px">{t}</h2><div class=s>{s2}</div><div class=c><div style="background-image:url(../img/{im}_b.png)"></div></div></div>',900,1240,TC))
    filas=[('0 a 8 min','Llegada y respiración','Sentados. Mano en la panza, exhalación larga.'),('8 a 18 min','Movilidad','Gato y vaca, balanceos de cadera.'),('18 a 38 min','De pie','Perro, guerrero II, triángulo. Tres respiraciones por lado.'),('38 a 48 min','Al piso','Cobra, puente, torsión sentada.'),('48 a 60 min','Cierre','Pinza con manta y relajación final.')]
    J.append(('clase','<div class=p><div class=top><span>Clases armadas</span><span>60 minutos</span></div><h1>Principiantes</h1><div class=sa>Clase 1 de 6</div><div style="margin-top:34px">'+''.join(f'<div style="display:flex;gap:26px;padding:26px 0;border-top:2px solid #e6dccb"><div style="width:170px;font-size:21px;font-weight:700;color:#5B2A4E">{a}</div><div style="flex:1;font-size:21px;line-height:1.4"><span style="font-family:Fr;font-size:29px;font-weight:600;display:block">{b}</span>{c}</div></div>' for a,b,c in filas)+'</div><div class=er style="margin-top:20px"><b>Si alguien no llega</b><div style="font-size:20px;line-height:1.4">Bloques en el triángulo, rodillas flexionadas en el perro y manta para sentarse.</div></div><div class=pie><span>Yoga por Dentro</span><span>148</span></div></div>'))
    sel=sys.argv[1:]
    with ThreadPoolExecutor(4) as e: list(e.map(lambda j:shot(*j),[j for j in J if not sel or j[0] in sel]))
    print([j[0] for j in J])
