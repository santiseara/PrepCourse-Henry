import re as _re
def K(s):  # 'D116:10' o 'd/o035' con opciones |fx=.3,z=1.2
    if s.startswith('D155:') and '16.9' not in s and '|' not in s: s+='|z=1.36,fx=.4,fy=0'
    b,_,o=s.partition('|'); op={k:float(v) for k,v in (x.split('=') for x in o.split(',') if x)}
    if '/' in b: return ('a',b,op)
    k,t=b.split(':'); return ('t',k,float(t),op)
def filas(txt): return [(float(a) if _re.fullmatch(r'[\d.]+',a) else a, K(s)) for a,s in (tuple(x.strip() for x in l.split('=>')) for l in txt.strip().split('\n') if l.strip())]
SX='C113:4 D120:4 C25:2 C113:4 C54:16 C54:16 C25:2 D155:1 C113:4 C25:2'.split()
K1='D155:3 D120:0 D155:9 B21:1 C25:0 D155:5 D120:4 B46:3 D155:11 D120:9'.split()
K2='B46:0 B46:4 B46:7 B21:2 B46:0.5 D37:1 B46:5 B46:0 B21:3 B46:4'.split()
K3='D120:6 C54:29 D155:7 D120:7 D120:5 D120:8 C54:36 D155:5 D120:5 C54:42'.split()
K4='d/b336 d/b337 d/b345 d/b317 d/b336 d/b349 d/o104 d/b372 d/b331 d/b286'.split()
K5='A83:0 A90:0 A94:2 A99:6 C19:7 A85:8 C100:14 C120:0 A83:6 A84:0'.split()
K6='C25:2 C113:4 A9:8 C25:2 A9:14 A9:2 A9:8 A9:14 A9:8 C25:2'.split()
K7='D155:16.9 A59:8 D155:16.9 A59:8 D120:3 C46:21 C25:0 D155:16.9 A59:8 D120:3'.split()
K8='A83:6 C29:13 D61:12 A94:8 A90:18 A99:11 C113:24 D61:18 A99:11 D61:0'.split()
def cierre(i,sx=True):
    t=''
    if sx: t+=f'Sin contexto => {SX[i]}\n'
    return t+f'''Para eso existe => {K1[i]}
los setenta y tres libros uno => {K2[i]}
De qué trata => {K3[i]}
quién es quién => {K4[i]}
lo lee la Iglesia => {K5[i]}
Lo lees en el => {K6[i]}
y acompaña => {K7[i]}
Toca más información => {K8[i]}'''
N73=('los setenta y tres libros uno','numero','73','libros, uno por uno',2.0)
PLANES={}
PLANES['01']=dict(cita_y=230,gancho='No le podían quebrar\nni un solo hueso',gancho_fin=6.1,tomas=filas('''
0 => i/01_3a|fx=.45,enc=.8
ni un solo => i/01_3a|fx=.8,enc=.5
Pasaron más => D168:15
Es el libro => d/o032
Israel es => d/o036
y Dios está => B25:10
Pero antes => d/b345
El día diez => C60:33
macho de un => i/01_3b|fx=.2,enc=.5
El día catorce => C29:10
Con una rama => C26:43
la puerta de => d/o035|fy=.3,z=1.2
Y lo comen => C2:51
vestidos para => B25:36
Hay una regla => D155:13
no le pueden quebrar => i/01_3b|fx=.85,enc=.42
Esa noche donde => d/o035
pasa de largo => B25:48
Por eso se llama => B25:5
Siglos después => D55:10
este es el Cordero => C46:21
Según el Evangelio => D55:43
en que se sacrificaban => D55:38
Los soldados les => d/b319
a los dos que => d/p210
A Jesús no => d/b387
Y Juan lo => d/p226
'''+cierre(0)),placas=[('Es el libro','rotulo','Éxodo 12','la noche de la Pascua',2.6),('El día diez','rotulo','Un cordero por casa','de un año y sin defecto',3.2),('este es el Cordero','cita','«Este es el Cordero\nde Dios»','Juan 1,29',1.6),('no le quebrarán','cita','«No le quebrarán\nningún hueso»','Juan 19,36',2.2),N73])
PLANES['02']=dict(gancho_y=1030,gancho='La Biblia no dice\nque fueran tres',gancho_fin=6.4,tomas=filas('''
0 => D116:10
los Reyes Magos => D82:30
Y tampoco => D82:20
Está en el => D155:11
el único que => d/y_codex01|fx=.3,z=1.5
Jesús nace => D43:9
en tiempos => D116:30
A Jerusalén => D116:23
Vieron una => D143:0
y vienen a => B8:0
Herodes se => D116:42
Los llama => C47:60
y los manda => C2:25
Les pide que => D116:50
porque él también => D116:30
La estrella los => D116:56
y se detiene => D55:0
Entran en la => B8:12
y le ofrecen => D82:33
incienso y mirra => i/02_5b|fx=.35,z=1.1
Esa noche en => D116:0
no vuelvan a => D116:45
Y regresan por => D82:37
Mateo dice => d/p262
No dice cuántos => D116:16
ni cómo se => C29:10
El número tres => D88:0
tres regalos => D88:12
Lo de reyes => i/02_5b|fx=.6,z=1.5
y del profeta => d/o120
Y los nombres => D82:10
Gaspar y => D82:6
aparecen siglos => C54:3
'''+cierre(1)),placas=[('Está en el','rotulo','Mateo 2','el único que los cuenta',3.4),('Jesús nace','rotulo','Belén','en tiempos del rey Herodes',2.6),('Mateo dice magos','cita','Dice «magos».\nNo dice cuántos.','Mateo 2,1',2.8),('El número tres','numero','3','regalos, no tres personas',2.2),('Lo de reyes','rotulo','Salmo 72 · Isaías 60','de ahí viene lo de «reyes»',2.7),N73])
PLANES['03']=dict(cita_y=230,gancho='El Apocalipsis\ntermina en una boda',gancho_fin=5.8,tomas=filas('''
0 => D6:23
no termina => d/x_palido
Termina en una boda => A98:25
Hacia el año => D154:12
Juan está => d/p226
una isla => C39:3
Desde ahí => C54:36
a siete comunidades => C96:5
que sufrían => C51:22
Y les habla => B2:12
visiones números => C67:8
Los ciento => D6:14
El pueblo de => d/b286
Y enseguida => D168:10
que nadie puede => B25:36
El seiscientos => D6:12
muchos estudiosos => C51:5
el nombre del => C96:17
sumando el valor => C54:42
Las bestias => D144:14
el poder que => D79:13
Y en el centro => C110:10
un Cordero que => C46:12
Cristo muerto => D160:6
El final es => A98:12
las bodas del => A98:29
Una ciudad => d/x_jeru
donde ya no => C2:40
ni dolor => C104:13
Sin contexto => C25:2
este libro => B21:1
'''+cierre(2,False)),placas=[('Juan está','rotulo','Patmos, hacia el año 95','una isla del mar Egeo',2.6),('Los ciento','numero','144.000','12 por 12 por 1.000',2.7),('El seiscientos','numero','666','¿el nombre de Nerón?',1.65),('un Cordero que','cita','Un Cordero degollado\ny de pie','Apocalipsis 5,6',2.2),N73])
PLANES['04']=dict(gancho_y=1030,gancho='Lo que ningún evangelio\ndice de Magdalena',gancho_fin=7.4,tomas=filas('''
0 => d/y_magda11|fy=.35
se contó de => D159:0|z=1.28,fx=.5,fy=.5
algo que ningún => D155:9
que era una => d/y_magda11|fy=.2,z=1.6
Antes de la => D155:5
entre las mujeres => C2:10
Dice que de => D159:25|z=1.28,fx=.5,fy=.5
Y nada más => D159:33|z=1.28,fx=.5,fy=.5
La confusión => D120:6
Ahí una mujer => d/b291|fx=.3
le lava los => C37:6
con sus lágrimas => C37:10
En el año => i/04_7b
predicó que => i/04_7a|fy=.6
Y la idea => C54:22
Lo que sí => D155:11
Estuvo al pie => D55:38
Vio dónde => d/b357
Y el domingo => D55:30
fue al sepulcro => d/b373
Se quedó => D159:19|z=1.28,fx=.5,fy=.5
Alguien le => i/04_3a
y ella creyó => i/04_5a
Entonces él => D124:42
María Y => D159:45|z=1.16,fx=.6,fy=0
Fue la primera => D159:51|z=1.16,fx=.6,fy=0
Por eso la => d/b337
apóstol de => A88:6
'''+cierre(3)),placas=[('Dice que de','rotulo','Lucas 8,2','de ella salieron siete demonios',2.2),('Ahí una mujer','rotulo','Lucas 7','una mujer sin nombre',2.6),('En el año','rotulo','Año 591','san Gregorio Magno',3.0),('Estuvo al pie','rotulo','Al pie de la cruz','los cuatro evangelios la nombran',1.6),('María Y','cita','«¡María!»','Juan 20,16',1.5),N73])
PLANES['05']=dict(gancho='La Biblia católica tiene\n7 libros más',gancho_fin=5.8,tomas=filas('''
0 => B46:0
tiene siete => D120:0
que las Biblias => B46:4
No es que => B21:1
Son Tobías => d/o110
Judit => d/o113
primero y segundo => d/o144
Sabiduría => D160:16
y Baruc => d/o125
Además de => d/o115
y de Daniel => d/o131
Se conservaron => d/y_codex01|fx=.5,z=1.35
que se tradujo => C54:3
y que usaban => C2:51
En el año => C96:10
los incluyó => C54:16
Y durante más => A94:2
estuvieron en => C54:29
cada uno en => B46:7
En el siglo => i/05_5a|fx=.45
siguieron la => C54:22
Lutero los => i/05_5a|fx=.42,z=1.5,fy=.35
En mil quinientos => i/05_2b
confirmó la => A85:8
setenta y tres libros Y => B21:3
Y en uno => d/o142
de la oración => i/10_5a
Están en tu => D120:9
y casi nadie => D155:3
'''+cierre(4,False)),placas=[('Son Tobías','rotulo','Tobías','',1.0),('Judit','rotulo','Judit','',.75),('primero y segundo','rotulo','1 y 2 Macabeos','',1.4),('y Baruc','rotulo','Baruc','',1.2),('Se conservaron','rotulo','La Septuaginta','la Biblia griega',3.0),('En el año','rotulo','Año 393','concilio de Hipona',3.0),('En mil quinientos','rotulo','Año 1546','Concilio de Trento',3.0),('setenta y tres libros Y','numero','73','libros',1.5)])
PLANES['06']=dict(gancho_y=1030,gancho='En misa repites la frase\nde un militar romano',gancho_fin=5.2,tomas=filas('''
0 => B22:6
la frase de => d/y_cent00|fx=.5,z=1.05
Y ni siquiera => D91:2
Está en el => D155:9
Jesús entra => C2:15
y le sale => d/y_cent01|fx=.5,z=1.1
un oficial => D6:14
No pide nada => d/y_cent00|fx=.52,z=1.5,fy=.65
Tiene un criado => d/b385
Jesús le dice => D168:5
Y el oficial => d/y_cent01|fx=.45,z=1.6,fy=.6
no soy digno => C2:25
Di una sola => D148:15|z=1.2,fx=.6,fy=1
Él lo sabe => D6:14.5
Le dice a => C51:11
y va Jesús => d/b270
Dice que ni => D55:18
Y en esa => D100:8
sin que Jesús => C74:7
Casi dos mil => A83:0
su frase se => C78:0
justo antes => A90:6
Con un cambio => C100:1
ya no se => B22:18
Cada uno => A99:9
'''+cierre(5)),placas=[('Está en el','rotulo','Mateo 8','Cafarnaúm',3.0),('un oficial','rotulo','El centurión','un oficial con soldados a su mando',2.2),('no soy digno','cita','«Señor, no soy digno\nde que entres\nen mi casa»','Mateo 8,8',2.2),('su frase se','rotulo','Se dice en cada misa','justo antes de comulgar',2.8),N73])
PLANES['07']=dict(gancho_y=1030,numero_y=1130,gancho='Dos palabras\ny cayeron al suelo',gancho_fin=5.8,tomas=filas('''
0 => d/y_arresto00|fx=.3
con antorchas => d/b339
Jesús dijo => D148:15|z=1.2,fx=.6,fy=1
y cayeron al => d/t_guardias|fx=.6
Para entenderlo => C29:0
En el desierto => C62:0
que arde => D101:0
Desde el fuego => C62:6
a liberar a => B25:10
Moisés le => d/y_zarza02|fx=.35,fy=.85,z=1.35
Y Dios responde => C38:0
Siglos después => C2:35
Jesús dice antes => d/b317
yo soy No => C104:1
como en la => C62:12
Y los que => d/b371
Pero la escena => D55:30
Es de noche => d/p198
Llega Judas => d/b339|z=1.4,fy=.3
Jesús sale => D168:5
A Jesús el => d/y_arresto00|fx=.85,z=1.1
Y él responde => D117:3
Retroceden => d/t_guardias|fx=.35,z=1.1
Los que venían => d/y_arresto00|fx=.6,z=1.3
Y aun así => d/y_arresto00|fx=.45,z=1.5,fy=.9
'''+cierre(6)),placas=[('En el desierto','rotulo','Éxodo 3','la zarza que no se consume',3.0),('Yo soy el que','cita','«Yo soy el que soy»','Éxodo 3,14',1.8),('antes que Abraham','cita','«Antes que Abraham\nexistiera, yo soy»','Juan 8,58',3.0),('Es de noche','rotulo','Juan 18','el arresto en el huerto',2.2),('Yo soy Retroceden','numero','YO SOY','',1.5),N73])
PLANES['08']=dict(gancho_y=1030,gancho='Moisés nunca\ntuvo cuernos',gancho_fin=5.9,tomas=filas('''
0 => d/y_moises01|fy=.05,fx=.42,z=1.15
Pero durante => d/y_moises02|fy=0,z=1.1
Hasta Miguel => i/08_6b|fy=.85,z=1.3
Es el libro => D155:5
Moisés sube => B25:10
con dos tablas => d/o039
Las primeras => d/o041A
al ver al => d/y_becerro00|fx=.42,z=1.05
Se queda => d/o038
sin comer ni => B19:9
Y al bajar => d/o039|fy=.15,z=1.5
la piel de => C26:8
porque estuvo => C62:14
El pueblo tiene => C104:8
Desde entonces => d/o123b
En hebreo => C54:9
la palabra cuerno => d/y_moises01|fy=.05,fx=.42,z=2.0
Hacia el año => i/08_5a|fx=.85
tradujo la => i/08_5b|fx=.25
y escribió que => C54:36
Por eso los => d/y_moises02|fy=.5
El más famoso => i/08_6b|fy=.6
en Roma => i/08_6a|fx=.4
y con dos => d/y_moises01|fy=.3,z=1.1
Lo que cuenta => D120:9
Un hombre que => d/o109
que le brillaba => D160:3
'''+cierre(7)),placas=[('Es el libro','rotulo','Éxodo 34','',2.0),('Se queda','numero','40','días y 40 noches',2.2),('En hebreo','rotulo','Brillo y cuerno','comparten raíz en hebreo',3.0),('Hacia el año','rotulo','Hacia el año 400','san Jerónimo traduce al latín',3.0),('en Roma','rotulo','Miguel Ángel','San Pietro in Vincoli, Roma',2.3),N73])
PLANES['09']=dict(gancho='Un pez con una moneda\nen la boca',gancho_fin=3.6,tomas=filas('''
0 => d/y_pezcerca|z=1.02,dir=1
Está en el => D155:7
y esa moneda => i/09_3a|fx=.95,z=1.02
dos impuestos => i/09_3a|fx=.1,z=1.02
Es Mateo => D120:6
En Cafarnaúm => C74:7
le preguntan a => i/09_0b|fx=.75,z=1.1
si su maestro => i/09_0b|fx=.45,z=1.2
Entonces Jesús => C39:3
Le dice que => i/09_6a|fx=.4,z=1.1
del primer pez => d/y_pezcerca|z=1.35,fx=.3,fy=.55
Ahí va a => i/09_6a|fx=.27,z=2,fy=.7
de cuatro => i/09_3a|fx=.95,z=1.02
Y le dice => i/09_0a|fx=.45,z=1.1
El impuesto era => C2:35
Cuatro dracmas => i/09_3a|fx=.5,z=1.02
Jesús y Pedro => i/09_6a|fx=.1,z=1.4
Y los demás => d/b337
El texto no => C54:49
Ese impuesto => d/o109
y lo pagaban => C2:25
Pedro estaba => i/09_6a|fx=.27,z=2
Mateo nombra => C2:10
Por eso hay => D168:10
no llegaban => C47:34
Es un indicio => B21:1
'''+cierre(8)),placas=[('Es Mateo','rotulo','Mateo 17,27','',2.2),('y esa moneda','rotulo','Una moneda','dos impuestos exactos',2.2),('Cuatro dracmas dos','numero','2 + 2','Jesús y Pedro',2.0),('Ese impuesto','rotulo','Éxodo 30','desde los veinte años',3.0),('Es un indicio','rotulo','Un indicio','no una prueba',1.6),N73])
PLANES['10']=dict(gancho_y=1030,gancho='Rezar por los difuntos\nestá en la Biblia',gancho_fin=5.0,tomas=filas('''
0 => i/10_5a
Pero en un => B46:4
Es el segundo => d/o142
Siglo segundo => C51:31
Judas Macabeo => d/o145|fx=.6
que se levantaron => d/o143|fx=.45
contra un rey => D116:42
que quiso borrar => d/o141
Después de una => d/o152
sus hombres => d/o144
Y debajo de => D79:13
algo que la => d/o041A
Mira lo que => D61:0
Le piden a => d/b286
Y Judas hace => i/09_3a|fx=.95,z=1.02
y la manda => d/t_templo|fx=.5
para que se => C2:35
El libro => C54:36
si no hubiera => D160:13
que los muertos => C104:13
rezar por ellos => i/10_5b|z=1.3,fy=.3
Ahí la Iglesia => A83:0
de la oración => D61:12
La mayoría => D120:6
No por falta => A9:2
porque nadie => C54:16
'''+cierre(9,False)),placas=[('Es el segundo','rotulo','2 Macabeos 12','siglo II antes de Cristo',3.2),('Y debajo de','rotulo','Amuletos de ídolos','prohibidos por la Ley',2.6),('Le piden a','cita','Rezan por\nlos que ya murieron','2 Macabeos 12,42',2.2),('Y Judas hace','rotulo','Una colecta','para ofrecer un sacrificio',2.8),N73])
