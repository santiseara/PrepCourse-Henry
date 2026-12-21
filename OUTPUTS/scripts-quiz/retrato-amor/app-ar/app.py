# Arma contenido.json + tapas de la app «Retratos del Amor» (área de Impul)
import json,html,os,base64,sys
sys.path.insert(0,'.')
from bonos import cap_html
CSS='''<style>
.ra{--a:#9b2c4a;--h:#5a1229;--s:#f3e1e5;--o:#a56a0a;--t:#2a1a1d;color:var(--t);font-size:17px;line-height:1.6}
.ra *{box-sizing:border-box}.ra p{margin:0 0 14px}.ra h3{font-family:"Playfair Display",Georgia,serif;font-size:22px;line-height:1.25;color:var(--h);margin:26px 0 10px}
.ra .k{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--a);margin:0 0 6px}
.ra .lead{font-family:"Playfair Display",Georgia,serif;font-size:20px;line-height:1.4;color:var(--h)}
.ra .card{background:#fff;border:1px solid #ecdcd5;border-radius:18px;padding:18px;margin:0 0 14px}
.ra .box{background:var(--s);border-radius:16px;padding:16px;margin:4px 0 16px}.ra .box>b:first-child{display:block;color:var(--a);font-size:13px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:4px}
.ra .dk{background:linear-gradient(160deg,#7a1f39,#4a0d20);color:#fff3e6;border-radius:18px;padding:20px;margin:0 0 16px}.ra .dk .k{color:#f0c987}.ra .dk p:last-child{margin:0}
.ra blockquote{margin:18px 0;padding:4px 0 4px 16px;border-left:3px solid var(--a);font-family:"Playfair Display",Georgia,serif;font-style:italic;font-size:20px;line-height:1.4;color:var(--h)}
.ra ul,.ra ol{list-style:none;padding:0;margin:0 0 16px}.ra li{position:relative;padding:0 0 12px 32px}
.ra ul>li:before{content:"";position:absolute;left:6px;top:10px;width:9px;height:9px;border-radius:50%;background:var(--a)}
.ra ol{counter-reset:n}.ra ol>li{counter-increment:n;padding-left:42px;min-height:34px}.ra ol>li:before{content:counter(n);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;background:var(--s);color:var(--a);font-weight:800;font-size:15px;line-height:28px;text-align:center}
.ra .ck li:before{content:"\\2713";background:none;color:#2c8a57;font-weight:800;left:4px;top:0;width:auto;height:auto}
.ra .big{font-family:"Playfair Display",Georgia,serif;font-size:76px;line-height:1;color:var(--a);text-align:center;margin:0 0 6px}
.ra img{display:block;width:100%;border-radius:18px;margin:0 0 16px}
.ra .bt{display:block;background:var(--a);color:#fff!important;text-align:center;text-decoration:none!important;font-weight:800;font-size:18px;padding:17px 14px;border-radius:999px;margin:6px 0 10px}
.ra .bt2{display:block;color:var(--a)!important;border:2px solid var(--a);text-align:center;text-decoration:none!important;font-weight:700;padding:13px;border-radius:999px;margin:0 0 14px}
.ra .px{text-align:center;margin:6px 0 2px}.ra .px s{color:#8a7478;font-size:17px}.ra .px strong{display:block;font-family:"Playfair Display",Georgia,serif;font-size:40px;line-height:1.1;color:var(--h)}
.ra .ch{color:#7b6569;font-size:14px;text-align:center}.ra details{background:#fff;border:1px solid #ecdcd5;border-radius:14px;padding:14px 16px;margin:0 0 10px}.ra summary{font-weight:700;cursor:pointer}.ra details p{margin:10px 0 0}
</style>'''
def T(t,sub,h,img=None): return dict(tipo='Texto',t=t,sub=sub,h=CSS+'<div class="ra">'+h+'</div>',img=img)
def A(t,sub,pdf,img=None): return dict(tipo='Archivo',t=t,sub=sub,pdf=pdf,img=img)
P=lambda *x:''.join(f'<p>{i}</p>' for i in x)
OL=lambda *x:'<ol>'+''.join(f'<li>{i}</li>' for i in x)+'</ol>'
UL=lambda *x,c='':f'<ul class="{c}">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
K=lambda s:f'<p class="k">{s}</p>'
M=[]
# 1 ---------------------------------------------------------------
M.append(dict(t='Empezá acá',sub='Leé esto primero, son 2 minutos',cov=('marta','Empezá acá','2 minutos'),items=[
 T('Tu compra','Qué recibiste y dónde está',
  '<div class="dk">'+K('Hola, soy Marta')+'<p>Esto que estás viendo <b>es tu compra</b>. Tu retrato, tu lectura y tus tres regalos están adentro de esta app, listos para abrir.</p></div>'
  +UL('Es 100 % digital: se lee acá, en tu celular.','No te va a llegar nada físico a tu casa.','No tenés que descargar nada para leerlo. Si lo querés guardar, cada libro tiene su PDF.','Podés volver las veces que quieras.',c='ck')
  +'<h3>Lo que tenés adentro</h3><div class="card"><b>Tu retrato</b><br>Su cara, la inicial de su nombre, su signo, el día y las señales.</div><div class="card"><b>Mi plan de 21 días</b><br>Una cosa chiquita por día para llegar liviana al encuentro.</div><div class="card"><b>Tres regalos</b><br>Cartas para volver a vos, Checklist de conexión real y Rituales de cierre emocional.</div>',('m','marta')),
 T('Por dónde empezar','El orden que te recomiendo',
  '<p class="lead">No leas todo de una. Hacelo en este orden y le vas a sacar el doble.</p>'
  +OL('<b>Abrí Tu retrato.</b> Sola, tranquila, sin el televisor de fondo. Mirá la cara antes de leer nada.','<b>Leé su signo y el día.</b> Anotate la ventana en el calendario del celular.','<b>Empezá el Día 1 del plan.</b> Son 10 minutos por día. Cuando terminás, tocás «Terminado».','<b>Usá los regalos cuando los necesites.</b> El plan te dice qué capítulo leer cada día.')
  +'<div class="box"><b>Un consejo mío</b>Buscate un cuaderno. Lo vas a usar todos los días y en marzo te va a servir para releer.</div>',('m','mesa')),
 T('Guardar la app en tu celular','Para tenerla a un toque',
  '<h3>Si tenés iPhone</h3>'+OL('Abrí la app en Safari.','Tocá el botón de compartir: el cuadradito con la flecha para arriba.','Elegí «Agregar a inicio» y tocá «Agregar».')
  +'<h3>Si tenés Android</h3>'+OL('Abrí la app en Chrome.','Tocá los tres puntitos de arriba a la derecha.','Elegí «Agregar a la pantalla principal» o «Instalar app».')
  +'<div class="box">Listo: te queda el ícono al lado de tus otras aplicaciones.</div>'),
]))
# 2 ---------------------------------------------------------------
M.append(dict(t='Tu retrato',sub='Su cara, su inicial, su signo y el día',cov=('retrato','Tu retrato','Ya está listo'),items=[
 T('Su rostro','Mirá la cara antes de leer',
  P('Lo que tenés en las manos no es un dibujo bonito. Es una cara que ya viste.','Por eso te pido una cosa: <b>no busques a nadie. No repases nombres.</b> Mirá la cara, nada más. Dejala estar un rato.')
  +'<blockquote>Lo que reconocés sin pensar es lo que de verdad sabías.</blockquote>'
  +P('Si sentís algo —un tirón en el pecho, un «ya sé quién es» que llega antes que el nombre— esa es la respuesta. Lo que venga después solamente le va a poner fecha y lugar.')
  +'<h3>Tres cosas que se impusieron solas</h3>'+OL('<b>La mirada no está del todo acá.</b> Mira de frente, pero una parte suya mira algo que pasó. Arrastra una historia que no cerró, y lo vas a notar antes que ninguna otra cosa.','<b>La boca está contenida.</b> No es dureza: aprendió temprano que decir de más le costaba caro. Con vos esa mitad guardada se le va a escapar.','<b>La barba sin afeitar.</b> No es descuido. Viene de un tiempo en el que se ocupó de otros antes que de él.'),('m','retrato')),
 T('La inicial de su nombre','Y lo que no entró en el papel',
  '<div class="card">'+K('Su nombre empieza con')+'<p class="big">M</p></div>'
  +P('La letra llegó clara; el nombre entero, no. Eso pasa cuando el nombre con el que lo vas a conocer no es el del documento: un apodo, el segundo nombre, cómo lo llama la familia.')
  +'<div class="dk">'+K('Lo que no entró en el papel')+'<p><b>Su voz.</b> Es más baja de lo que su cara te hace esperar. Cuando la escuches, la vas a reconocer antes de darte vuelta.</p></div>'),
 T('Su signo y el día','14 de marzo de 2027',
  '<div class="card">'+K('Nació bajo')+'<p class="lead" style="margin:0">Escorpio · Agua · Plutón</p></div><div class="dk">'+K('Se cruzan el')+'<p style="font-size:28px;font-family:Georgia,serif;margin:0">14 de marzo de 2027</p><p>La ventana se abre entre el 9 y el 19 de marzo.</p></div>'
  +P('Escorpio no se entrega rápido, y conviene saberlo de entrada para no leer mal los primeros encuentros. Va a parecer reservado. No lo es: está midiendo.','Cuando se muestra lo hace entero, y esa demora que a vos te va a poner ansiosa es, en él, la forma de cuidar algo que ya considera importante.','La fecha exacta es el centro de la ventana. Si no pasa el 14, cayó un poco antes o un poco después: no quiere decir que no vaya a pasar.')
  +'<div class="box"><b>Qué hacer esos días</b>No cambies tu vida. Cambiá una sola cosa: aceptá los planes que normalmente rechazarías por cansancio. El encuentro necesita que estés en un lugar donde no tenías pensado estar.</div>',('m','reloj')),
 T('Dónde, y por qué todavía no','No va a ser en una cita',
  P('Ni en una app ni en una cena armada para conocerse. Va a ser en un lugar donde los dos estaban haciendo otra cosa: hay gente que pasa, hay una espera de por medio, y aparece alguien que los conoce a los dos por separado sin saber que los está juntando.','La primera conversación va a ser sobre una pavada. Guardala igual: en un año la van a contar como si fuera una película.')
  +'<h3>Lo que más duele</h3>'+P('Si él ya cruzó tu camino y no pasó nada, la explicación que primero llega es la peor: <i>no le interesé</i>. La carta dice otra cosa.','Llegó a tu vida en un tramo en el que no se sentía alguien para ofrecer. No le faltaban ganas: le faltaba estar en condiciones de perder. Y acercarse a alguien que te importa de verdad es exponerse a perder.')
  +'<div class="dk">'+K('El detalle que apareció tres veces')+'<p><b>Él se dio vuelta.</b> En algún momento vos seguiste caminando y él se dio vuelta a mirarte. No te enteraste nunca. No lo guardes como una pena: el registro ya existe de los dos lados. Lo que faltó fue el momento.</p></div>'),
 T('Cómo lo vas a reconocer','Las cinco señales',
  P('El retrato es una guía, no una fotografía: puede tener unos años más o la barba afeitada. Esto no cambia.')
  +'<div class="dk">'+K('La señal que no falla')+'<p>Vas a tener la sensación de estar <b>retomando</b> una conversación, no de empezarla.</p></div>'
  +OL('<b>La voz te llega antes que la cara.</b> Vas a girar por el sonido, no por la imagen.','<b>Se queda callado un segundo de más</b> antes de contestar. No duda: elige la palabra.','<b>Las manos son grandes para su cuerpo</b> y las usa poco al hablar. Cuando una mano aparece, es porque lo que dice le importa.','<b>Aguanta la mirada un segundo más que vos.</b> No es desafío: está confirmando algo.','<b>Tiene entre 34 y 38 años, o los aparenta.</b> En su cara hay una década que vivió de golpe.'),('m','ojo')),
 T('De acá hasta marzo','Cuatro cosas, y ninguna es esperar',
  OL('<b>Cerrá lo que quedó abierto.</b> Hay una conversación pendiente con alguien de antes. Lo nuevo necesita el lugar vacío.','<b>Decí que sí dos veces más por semana</b> a lo que rechazás por cansancio. El encuentro necesita que estés circulando.','<b>Mirá el retrato una vez por semana,</b> no todos los días. Mirarlo todos los días lo convierte en un dibujo.','<b>Anotá los encuentros raros,</b> los que te dejen pensando más de lo que ameritan. En marzo esa lista va a tener sentido.')
  +'<blockquote>La primera vez fue para registrarlo. La segunda va a ser para reconocerlo.</blockquote><div class="box"><b>Tu próximo paso</b>Abrí «Mi plan de 21 días» y hacé el Día 1. Estas cuatro cosas ya están repartidas adentro.</div>'),
 A('Descargar tu retrato','El PDF completo, para guardar o imprimir','retrato-del-amor.pdf'),
]))
# 3 ---------------------------------------------------------------
D=[
('Mirarlo una vez','Hoy no hacés nada con el retrato. Solo lo mirás.',['Sentate sola, con el celular en silencio.','Abrí «Su rostro» y miralo dos minutos, sin leer.','Anotá en tu cuaderno la primera palabra que te vino.'],'No la corrijas. La primera es la que vale.',None),
('La conversación pendiente','Hay alguien de antes con quien quedó algo sin decir. Hoy solo le ponés nombre.',['Escribí el nombre arriba de una hoja.','Abajo, completá: «Lo que nunca te dije fue…».','Doblá la hoja y guardala. La vas a usar mañana.'],'Ponerle nombre ya es empezar a soltar.','Rituales de cierre emocional · capítulo 1'),
('La carta que no se manda','Agarrá la hoja de ayer y escribila entera. No se la vas a dar a nadie.',['Escribí 15 minutos sin releer.','Cerrá con: «A partir de hoy, suelto…».','Guardala en un sobre. No la mandes por mensaje.'],'La carta no es para él. Es para vos.','Rituales de cierre emocional · capítulo 3'),
('Lo que sí y lo que no','Hoy mirás esa historia con hechos, no con ganas.',['Dividí la hoja en dos: «Lo que sí» y «Lo que no».','Escribí solo cosas que pasaron de verdad.','Leelas en voz alta una sola vez.'],'Los hechos no lastiman tanto como las vueltas.','Rituales de cierre emocional · capítulo 2'),
('La culpa que no es tuya','Todas cargamos con algo que no nos tocaba.',['Escribí una culpa que venís arrastrando.','Al lado poné qué parte fue tuya y qué parte no.','Tachá la que no.'],'No te toca pagar lo que hizo otro.','Cartas para volver a vos · capítulo 2'),
('Hacer lugar en tu casa','Lo nuevo necesita el lugar vacío, y eso también es de verdad.',['Elegí un cajón o una mesita de luz.','Sacá una sola cosa que te ate a una historia vieja.','Limpiá ese lugar y dejalo vacío.'],'No lo llenes. Que quede el hueco.',None),
('Descanso y repaso','Terminaste la primera semana. Hoy no hay tarea nueva.',['Releé lo que escribiste del día 1 al 6.','Marcá la frase que más te movió.','Mirá tu retrato de nuevo, dos minutos.'],'Fijate si hoy ves algo que el primer día no viste.',None),
('El primer sí','Esta semana salís a circular. Arrancamos chiquito.',['Pensá en un plan que venías rechazando por cansancio.','Decí que sí hoy, por mensaje, sin pensarlo mucho.','Anotá con quién y cuándo.'],'El encuentro necesita que estés en algún lado.',None),
('Qué necesitás vos','Antes de mirar a otro, mirarte a vos.',['Escribí tres cosas que necesitás en un vínculo.','Escribí tres que ya no vas a aceptar.','Pegá la lista en un lugar que veas.'],'Esto no es pedir mucho. Es saber.','Checklist de conexión real · capítulo 1'),
('Cambiar el camino','Hoy hacés algo de siempre de otra manera.',['Andá por otra calle, otro horario u otro negocio.','Guardá el celular durante ese rato.','Mirá las caras. No busques: mirá.'],'Va a ser donde los dos estaban haciendo otra cosa.',None),
('Tu mapa de encuentros','Alguien los conoce a los dos por separado. Hoy pensás quién podría ser.',['Anotá cinco personas que conocen a mucha gente.','Escribile a una, solo para saber cómo está.','No le cuentes nada del retrato todavía.'],'No pidas que te presenten a nadie. Volvé a estar presente.',None),
('Bajar la ansiedad','Si hoy te agarró el «¿y si no pasa?», esta es para vos.',['Inhalá en 4, soltá en 6. Diez veces.','Escribí la pregunta que te aprieta.','Al lado, escribí qué necesitás en este momento.'],'La pregunta es el vehículo. La necesidad es lo real.','Cartas para volver a vos · capítulo 3'),
('Algo para vos sola','No para gustarle a él. Para volver a vos.',['Elegí algo que te hacía bien y dejaste de hacer.','Dedicale media hora hoy.','Anotá cómo te sentiste después.'],'Una mujer que está en lo suyo se nota desde lejos.','Cartas para volver a vos · capítulo 4'),
('El segundo sí','Cerrás la semana diciendo que sí una vez más.',['Aceptá o proponé un plan simple: un café, una caminata.','Mirá tu retrato, dos minutos.','Anotá si hubo algún encuentro raro.'],'Los raros son los que te dejan pensando de más.',None),
('Entrenar el oído','La voz te llega antes que la cara. Esta semana aprendés a reconocer.',['Releé «Cómo lo vas a reconocer».','Hoy, en la calle, escuchá las voces sin darte vuelta.','Anotá si alguna te hizo sentir algo.'],'Más baja de lo que la cara te hace esperar.',None),
('Palabras y hechos','Para no confundir entusiasmo con coherencia.',['Pensá en alguien que hayas conocido.','Escribí qué dijo y qué hizo, en dos columnas.','Fijate si coinciden.'],'La coherencia se mide en el tiempo.','Checklist de conexión real · capítulo 2'),
('El piso es el respeto','Se parezca o no al retrato, esto no se negocia.',['Leé el capítulo del respeto.','Escribí tres límites tuyos en una frase corta cada uno.','Practicá decir uno en voz alta.'],'Si no te trata con cuidado, sea quien sea, no es para vos.','Checklist de conexión real · capítulo 3'),
('No correr, no desaparecer','Él va a parecer reservado. Hoy aprendés a no apurarlo.',['Pensá qué hacés cuando alguien tarda en contestar.','Escribí qué vas a hacer la próxima vez en lugar de eso.','Guardalo en las notas del celular.'],'Está midiendo. Dejalo medir.','Checklist de conexión real · capítulo 4'),
('La carta a quien viene','Hoy escribís para adelante.',['Empezá con: «Cuando estoy con vos me siento…».','Escribila en presente, como si ya pasara.','Guardala en el cajón que vaciaste el día 6.'],'No describas cómo es él. Describí cómo te sentís.','Cartas para volver a vos · capítulo 5'),
('La lista de los raros','Juntás todos los encuentros que fuiste anotando.',['Releé tu cuaderno entero.','Subrayá nombres, lugares o frases que se repitan.','Pasalos en limpio a una hoja sola.'],'En marzo esa lista va a tener sentido.',None),
('Lista para marzo','Llegaste. Y no llegaste igual que como empezaste.',['Mirá tu retrato y escribí la palabra que te viene hoy.','Comparala con la del día 1.','Agendá la ventana: del 9 al 19 de marzo.'],'De acá en más: un retrato por semana y dos síes por semana.','Rituales de cierre emocional · capítulo 5'),
]
F=[('Soltar','Semana 1'),('Abrir','Semana 2'),('Reconocer','Semana 3')]
it=[T('Cómo funciona el plan','21 días, 10 minutos por día',
 '<p class="lead">Una cosa chiquita por día. Con el cuaderno al lado y sin apuro.</p><div class="card"><b>Semana 1 · Soltar</b><br>Cerrás lo que quedó abierto para hacer lugar.</div><div class="card"><b>Semana 2 · Abrir</b><br>Volvés a circular y a estar en lo tuyo.</div><div class="card"><b>Semana 3 · Reconocer</b><br>Aprendés a mirar, a escuchar y a no apurarte.</div>'
 +'<h3>Si te salteás un día</h3>'+P('No pasa nada y no se empieza de cero. Seguí por el que te toca. Un día por vez: si hacés tres juntos, no te llega ninguno.')+'<div class="box">Al terminar cada día tocá «Terminado»: así ves cuánto avanzaste.</div>',('p','0'))]
for i,(t,intro,pasos,fr,lib) in enumerate(D,1):
    f=F[(i-1)//7]
    it.append(T(f'Día {i} · {t}',f'{f[1]} · {f[0]}',K(f'Día {i} de 21')+f'<p class="lead">{intro}</p><div class="card">'+K('Hoy hacé esto')+OL(*pasos)+'</div>'+f'<div class="dk">'+K('Marta te dice')+f'<p>{fr}</p></div>'+(f'<div class="box"><b>Para leer hoy</b>{lib}</div>' if lib else ''),('p',str(i))))
M.append(dict(t='Mi plan de 21 días',sub='10 minutos por día',cov=('mesa','Mi plan','21 días')
 ,items=it))
# 4-6 -------------------------------------------------------------
for f,t,sub,pdf,kk in [('01','Cartas para volver a vos','Regalo · 5 capítulos','cartas-para-volver-a-vos.pdf','cartas'),('02','Checklist de conexión real','Regalo · 6 capítulos','checklist-de-conexion-real.pdf','check'),('03','Rituales de cierre emocional','Regalo · 5 capítulos','rituales-de-cierre-emocional.pdf','rituales')]:
    M.append(dict(t=t,sub=sub,cov=(kk,None,None),items=[T(f'{i}. {c}','',h,('c',kk+str(i))) for i,(c,_,h) in enumerate(cap_html(f),1)]+[A('Descargar el PDF','El libro completo, para guardar o imprimir',pdf)]))
# 7 ---------------------------------------------------------------
CK='https://retrato-del-amor.impultienda.ar/checkout?p='
U=[
('El Asistente Personal de Marta','Para cuando no sepas qué contestarle','aaaba17a-f1ec-40f9-9703-007d4854947d','193.999','440.000','up1','Conocés a alguien y no sabés si es él. Te escribe y no sabés si contestarle ya. Mi forma de leer las cartas, en tu celular, las 24 horas.',
 ['<b>El asistente, para siempre:</b> pegás mi texto una sola vez en ChatGPT o Gemini gratis.','<b>Las 40 preguntas de Marta:</b> las que mejor funcionan para el amor.','<b>Mi tirada del encuentro:</b> la que uso en mi mesa.','<b>Mensajes y silencios:</b> qué quiso decir y cómo contestarle.','<b>Se activa en dos minutos,</b> paso a paso.'],'¿Qué esperás para tener a quién preguntarle?'),
('El Ritual de Año Nuevo para el Amor','La noche del 31 es una puerta','add2b757-82a3-416a-94cd-3f99d9561f42','74.999','240.000','up2','El ritual para soltar lo que te frena y abrirle el camino, con cosas que ya tenés en tu casa.',
 ['<b>La limpieza del 30:</b> el baño de rosas y sal.','<b>El ritual de la medianoche:</b> qué ponerte, el papel que quemás y la vela.','<b>Los doce deseos,</b> uno por mes, con las doce uvas.','<b>La carta al universo:</b> cómo escribirla y dónde guardarla.','<b>Las 12 lunas nuevas de 2027,</b> con un ritual de 5 minutos para cada una.'],'¿Qué esperás para abrir la puerta?'),
('Las 7 Señales de tu Llama Gemela','Para saber si es él','cebc1ac7-1f90-47b1-b0d9-33f851a663c9','74.999','160.000','up3','A veces llega callado, medio frío, y parece uno más. Si no sabés qué mirar, lo tratás como a cualquiera y se va.',
 ['<b>Las 7 señales,</b> una por una, y qué mirar en cada una.','<b>Las tres frases</b> que suele decir en el primer encuentro.','<b>Las primeras semanas:</b> qué hacer y qué no, para no asustarlo.','<b>El test de 21 frases:</b> ¿es él o es otro más?','<b>Por qué se aleja</b> justo cuando todo iba bien.'],'¿Qué esperás para saber si es él?'),
('El Corte de Linaje','Para que la historia termine en vos','120e1905-e658-46a6-8db4-d8de5a61709b','74.999','180.000','up4','Mirá a tu mamá. Mirá a tu abuela. Fijate si en el amor no vivieron lo mismo que vos. Este es el mapa para verlo y el ritual para cortarlo.',
 ['<b>Lo que bajó hasta vos:</b> el mapa amoroso de las mujeres de tu familia.','<b>Cómo se te nota hoy</b> en tus vínculos.','<b>El punto exacto</b> donde la historia se repite.','<b>El ritual para hacer en casa:</b> una vela, un hilo rojo y una carta.','<b>Los 21 días siguientes</b> y una carta para la que viene después.'],'¿Qué esperás para cortar lo que se repite?'),
]
it=[]
for n,sub,i,p,c,im,int_,b,q in U:
    it.append(T(n,f'{sub} · ${p}',f'<p class="lead">{int_}</p><h3>Qué trae</h3>'+UL(*b,c='ck')+f'<div class="card"><p class="lead" style="text-align:center">{q}</p><p class="px"><s>${c}</s><strong>${p}</strong></p><p class="ch">Un solo pago. Lo recibís en tu mail.</p><a class="bt" href="{CK}{i}" target="_blank" rel="noopener">Comprar ahora →</a><p class="ch" style="margin:0">Pago seguro · 30 días de garantía</p></div><p class="ch">¿Ya lo compraste? Buscalo en el mail que usaste para pagar.</p><p class="ch">Material digital de tarot y lectura simbólica, con fines de entretenimiento y bienestar. No reemplaza ayuda profesional ni garantiza resultados.</p>',('u',im)))
M.append(dict(t='Tienda de Marta',sub='Para sumar a tu retrato',cov=('tienda','Para sumar a tu retrato','Tienda'),items=it))
# 8 ---------------------------------------------------------------
Q=[('¿Me va a llegar algo a mi casa?','No. Tu compra es digital y es esta app. Todo se lee acá, y cada libro tiene además su PDF para descargar.'),
('¿Cómo vuelvo a entrar?','Con el mismo mail que usaste para comprar. Si guardaste la app en tu celular, tocás el ícono y listo.'),
('¿Y si no lo reconozco por la cara?','El retrato es una guía, no una fotografía. Puede tener unos años más o la barba afeitada. Guiate por las cinco señales.'),
('¿Y si llega marzo y no pasa nada?','La fecha es el centro de una ventana, no una cita. Es una lectura simbólica: orienta, no garantiza. Seguí circulando y releé tu cuaderno.'),
('Me salteé un día del plan, ¿empiezo de nuevo?','No. Seguí por el día que te toca.'),
('Compré algo de la Tienda, ¿dónde está?','Te llega al mail que pusiste al pagar, en unos minutos. Si no lo ves, mirá en correo no deseado o en Promociones.'),
('¿Cómo pido ayuda?','Respondé el mail que recibiste con tu compra y te contestamos por ahí.')]
M.append(dict(t='Ayuda',sub='Preguntas frecuentes',cov=('vela','Ayuda','Preguntas frecuentes'),items=[
 T('Preguntas frecuentes','Lo que más me preguntan',''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in Q)),
 T('Antes de seguir','Para qué es y para qué no es',P('Esta app es material digital de tarot y lectura simbólica, con fines de entretenimiento y bienestar. No reemplaza ayuda profesional y no promete resultados.')+'<div class="box"><b>Si estás en una situación difícil</b>Si alguien te maltrata, te controla o te da miedo, eso no es amor. En Argentina la Línea 144 es gratuita y atiende las 24 horas.</div>'),
]))
json.dump(M,open('contenido.json','w'),ensure_ascii=False)
print([(m['t'],len(m['items'])) for m in M],os.path.getsize('contenido.json'))
