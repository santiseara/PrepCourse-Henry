# Placas en pantalla (PIL). Cada una: ancla de entrada, ancla de salida (o duración), dibujo. Centro de placa ~ y 620-900, subtítulo ~ y 960.
import json,os,re,unicodedata
from PIL import Image,ImageDraw,ImageFont
P=os.path.dirname(os.path.abspath(__file__)); L=os.path.expanduser('~/Library/Fonts')
XB=lambda s:ImageFont.truetype(f'{L}/Montserrat-ExtraBold.ttf',s); SB=lambda s:ImageFont.truetype(f'{L}/Montserrat-SemiBold.ttf',s)
AZ=(22,48,74,238); AM=(255,200,61,255); BL=(255,255,255,255); GR=(196,209,222,255)
def norm(t): t=unicodedata.normalize('NFD',t.lower()); return re.sub(r'[^a-z0-9]','',''.join(c for c in t if unicodedata.category(c)!='Mn'))
D=json.load(open(f'{P}/palabras.json')); N=[norm(x) for x in D['palabras']]; Z=D['t']
def T(fr,fin=False):
    f=[norm(x) for x in fr.split()]; h=[i for i in range(len(N)) if N[i:i+len(f)]==f]; assert h,fr; i=h[0]; return Z[i+len(f)-1][1] if fin else Z[i][0]
def caja(lin,y1=900,w=None,pad=26):
    # lin: [(texto,fuente,color,espacio_arriba)]; devuelve (imagen,x,y) apoyada en y1
    W=max(f.getlength(t) for t,f,c,e in lin)+2*pad+14; assert W<=672,(W,lin); W=int(max(W,w or 0))
    H=pad*2+sum(int(f.size*1.18)+e for t,f,c,e in lin); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,W-1,H-1),22,fill=AZ); d.rounded_rectangle((0,22,9,H-23),4,fill=AM); y=pad
    for t,f,c,e in lin: y+=e; (d.text((pad+10,y-f.size*.10),t,font=f,fill=c) if c[3] else None); y+=int(f.size*1.18)
    return im,(720-W)//2,y1-H
def dato(num,txt,fte): return caja([(num,XB(64),AM,0)]+[(t,XB(31),BL,2) for t in txt]+[(fte,SB(21),GR,10)])
def tema(n,txt):
    f=XB(38); w=int(f.getlength(txt))+130; im=Image.new('RGBA',(w,92),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,91),22,fill=AZ)
    d.rounded_rectangle((12,12,80,80),16,fill=AM); d.text((46,47),n,font=XB(42),fill=AZ[:3]+(255,),anchor='mm'); d.text((100,47),txt,font=f,fill=BL,anchor='lm'); return im,(720-w)//2,790
def lista(tit,its,k,marca='•',c=AM): # lista que se va completando: k renglones visibles
    ls=[(tit,XB(31),c,0)]+[((marca+' ' if marca else '')+t,SB(29),BL if i<k else (255,255,255,0),8) for i,t in enumerate(its)]; return caja(ls)
def chico(ls,y):
    f=SB(20); W=int(max(f.getlength(t) for t in ls))+28; im=Image.new('RGBA',(W,len(ls)*27+14),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,W-1,im.height-1),12,fill=(0,0,0,135))
    for i,t in enumerate(ls): d.text((W//2,7+13+i*27),t,font=f,fill=(255,255,255,235),anchor='mm')
    return im,(720-W)//2,y
AV=chico(['Contenido educativo. No reemplaza la consulta médica.','Presentador generado con IA.'],1150)
E=[]
def add(a,b,c): E.append((a,b,c))
def progr(a_s,fin,fn):  # placa que suma renglones
    for k,a in enumerate(a_s): add(a,a_s[k+1] if k+1<len(a_s) else fin,fn(k+1))
add(0.0,9.0,AV)
add(T('Soy Martín Ríos'),T('diagnosticar nada',1),caja([('MARTÍN RÍOS',XB(38),BL,0),('Divulgación · No es médico',SB(26),AM,2)]))
add(T('Soy Martín Ríos'),T('así lo podés',1),AV)
add(T('cincuenta y siete millones'),T('viven con demencia',1)+.6,dato('57 MILLONES',['de personas con demencia'],'Fuente: OMS'))
add(T('casi diez millones'),T('casos nuevos',1)+.4,dato('+10 MILLONES'.replace('+','~ '),['de casos nuevos por año'],'Fuente: OMS'))
add(T('cuatrocientas mil'),T('hubo un caso',1),dato('+400.000',['personas en la Argentina'],'Fuente: Biblioteca del Congreso'))
add(T('cuarenta y cinco por ciento de los casos'),T('lo largo de la vida',1)+.3,dato('~ 45 %',['de los casos podría prevenirse','o demorarse (14 factores)'],'Fuente: The Lancet, 2024'))
add(T('Es una estimación sobre'),T('garantía de nada',1),caja([('ESTIMACIÓN SOBRE TODA',XB(31),BL,0),('LA POBLACIÓN',XB(31),BL,0),('No es una garantía personal',SB(27),AM,6)]))
pa=['Se te va un nombre y vuelve','Entrás y no sabés a qué ibas','No encontrás los anteojos']
progr([T('Que se te vaya un nombre y te'),T('Que entres a una pieza'),T('Que no encuentres los anteojos')],T('también pasa',1)+.2,lambda k:lista('SUELE PASAR',pa,k))
co=['Repetir la misma pregunta','Perderte en un lugar conocido','Que te cueste lo de siempre','Que los tuyos noten un cambio']
progr([T('Repetir la misma pregunta'),T('Perderte en un'),T('Que te cueste hacer'),T('los tuyos noten')],T('con tu médico. En serio',1),lambda k:lista('4 SEÑALES PARA CONSULTAR',co,k))
tr=['Tiroides','Falta de vitamina B12','Depresión','Algún medicamento']
progr([T('la tiroides,'),T('la falta de vitamina'),T('la depresión, algún'),T('algún medicamento')],T('reemplaza esa consulta',1),lambda k:lista('CAUSAS QUE SE TRATAN',tr,k))
add(T('Se llama hipocampo'),T('Es la que agarra',1)+1.0,caja([('HIPOCAMPO',XB(54),AM,0),('La puerta de los recuerdos',SB(28),BL,2)]))
add(T('La primera: dormir'),T('cerebro no se apaga',1),tema('1','EL SUEÑO'))
add(T('cinco por ciento más'),T('una mala noche no te enferma',1)+.2,dato('~ 5 % MÁS',['de beta amiloide después','de una noche sin dormir'],'Estudio chico: 20 personas · PNAS, 2018'))
add(T('La segunda: el cuerpo'),T('Volvés sentado',1),tema('2','EL CUERPO QUIETO'))
add(T('creció alrededor de'),T('se achicó',1)+.5,dato('~ 2 % MÁS',['creció el hipocampo en un año','de ejercicio aeróbico'],'120 adultos mayores · PNAS, 2011'))
add(T('No. Y en las pruebas'),T('no fue clara',1)+.3,caja([('EN MEMORIA, LA DIFERENCIA',XB(29),BL,0),('ENTRE GRUPOS NO FUE CLARA',XB(29),BL,0),('Mismo estudio · PNAS, 2011',SB(21),GR,8)]))
add(T('La tercera es silenciosa'),T('el azúcar, la'),tema('3','LA SANGRE'))
az=['Azúcar','Presión','Colesterol']
progr([T('el azúcar, la'),T('la presión y el colesterol'),T('y el colesterol. Tu')],T('Tu cerebro vive de lo'),lambda k:lista('3 COSAS QUE SE MIDEN',az,k))
add(T('Las tres cosas están'),T('se pueden medir',1)+.2,lista('3 COSAS QUE SE MIDEN',az,3,'✓' if 0 else '•'))
add(T('y la cuarta es'),T('El aislamiento está'),tema('4','EL CEREBRO SOLO'))
so=['Aislamiento','Depresión','Audición sin tratar']
progr([T('El aislamiento está'),T('La depresión está en'),T('Y la pérdida de')],T('Tiene lógica'),lambda k:lista('EN LA LISTA DE FACTORES',so,k))
add(T('Una era la hermana'),T('en las pruebas. Cuando')+.9,caja([('HERMANA MARY',XB(44),AM,0),('Murió a los 101 años',XB(29),BL,2),('Nun Study · Gerontologist, 1997',SB(21),GR,8)]))
add(T('lesiones típicas'),T('cabeza lúcida',1)+.5,caja([('CON LAS LESIONES',XB(44),BL,0),('Y LÚCIDA A LOS 101',XB(44),AM,0),('Nun Study, 1997',SB(21),GR,8)]))
add(T('reserva cognitiva'),T('Imaginate una ciudad'),caja([('RESERVA COGNITIVA',XB(46),AM,0)]))
add(T('"hacelo a tu'),T('los dos grupos mejoraron',1),caja([('2 GRUPOS, 2 AÑOS',XB(36),AM,0),('• Hábitos, a su manera',SB(29),BL,8),('• Hábitos, con un programa',SB(29),BL,8),('U.S. POINTER · JAMA, 2025',SB(21),GR,10)]))
add(T('Y el del programa'),T('prometerte eso en tres semanas',1),caja([('EL GRUPO CON PROGRAMA',XB(33),BL,0),('MEJORÓ MÁS',XB(50),AM,0),('Fueron 2 años y con un equipo',SB(26),BL,6),('U.S. POINTER · JAMA, 2025',SB(21),GR,8)]))
add(T('No es un tratamiento'),T('para gente común',1),caja([('GUÍA DE HÁBITOS',XB(42),AM,0),('No es un tratamiento',XB(29),BL,4),('No cura ni previene enfermedades',SB(26),BL,6)]))
add(T('No es un tratamiento'),T('con una vida ocupada',1),AV)
for n,nom,a,b in (('1','SEMANA 1: ORDENAR','La primera es para ordenar','cinco minutos. La segunda'),('2','SEMANA 2: SUMAR','La segunda es para sumar','sin mirar la receta'),('3','SEMANA 3: SOSTENER','La tercera es para sostener','la del trabajo')): add(T(a),T(b,1) if n!='1' else T('La segunda es para sumar'),tema(n,nom))
add(T('Diecinueve mil'),T('Entrás apenas'),caja([('$19.990',XB(88),AM,0),('Un solo pago · Pesos argentinos',SB(28),BL,2)]))
add(T('Entrás apenas'),T('Y tenés treinta'),caja([('ACCESO DIGITAL',XB(38),AM,0),('Desde el celular o la compu',SB(28),BL,4),('Te queda para siempre',SB(28),BL,4)]))
add(T('treinta días de garantía'),T('devolvemos la plata',1)+.3,caja([('30 DÍAS DE GARANTÍA',XB(42),AM,0),('Escribís un mail y te',SB(28),BL,4),('devolvemos la plata',SB(28),BL,2)]))
add(T('¿Cuánto sale?'),T('con tranquilidad',1),AV)
si=['Te preocupa tu memoria','Lo viviste en tu familia','Te quedaste a mitad de camino']
progr([T('si te preocupa tu'),T('Si lo viviste en'),T('O si ya intentaste')],T('No es para vos si'),lambda k:lista('ES PARA VOS SI…',si,k))
no=['Buscás una pastilla mágica','Con diagnóstico: primero, tu médico','Con medicación: consultá antes']
progr([T('No es para vos si'),T('Y si ya tenés un'),T('Lo mismo si hace')],T('Volvamos a esa'),lambda k:lista('NO ES PARA VOS SI…' if k==1 else 'ANTES DE EMPEZAR',no[:1] if k==1 else no[1:],1 if k==1 else k-1))
add(T('tocá el botón'),Z[-1][1]+9,caja([('TOCÁ EL BOTÓN DE ABAJO',XB(36),AM,0),('Memoria Activa · $19.990',SB(28),BL,4)]))
add(T('tocá el botón'),Z[-1][1]+9,AV)
E=[e for e in E if e[2] is not AV]   # pedido de Santiago 14/12: VSL limpio, el aviso va en la landing
if __name__=='__main__':
    for a,b,_ in E: assert b-a>.35,(a,b)
    n=len(E); c=5; S=Image.new('RGB',(c*360,((n+c-1)//c)*175),(120,130,120))
    for i,(a,b,(im,x,y)) in enumerate(E):
        t=im.resize((im.width//2,im.height//2)); S.paste(t,(i%c*360+(360-t.width)//2,i//c*175+20),t); ImageDraw.Draw(S).text((i%c*360+4,i//c*175+2),f'{a:.1f}-{b:.1f}',font=SB(14),fill='black')
    S.save(f'{P}/placas_hoja.png'); print(n,'placas')
