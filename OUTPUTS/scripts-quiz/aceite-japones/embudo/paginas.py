import sys,re
sys.path.insert(0,'/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl')
import tsl_pospagos_todas as T
from tsl_pospagos_todas import P,linea,campos,incluye,O
M='&#10022; ACEITE JAPONÉS CASERO'
G='Se suma a tu compra sin volver a cargar la tarjeta, y tiene la misma garantía de 42 días.'
R='Lo recibes en PDF, en tu correo.'
U={1:dict(carga='Guardando tu cuaderno…',relato=P('Tus 12 noches están listas.','Pero casi nadie abandona la primera.','Se abandona en la <em>tercera semana, a solas</em>.'),bajada='Una acompañante digital que hace las 12 noches contigo, paso por paso.',icono='💬',ficha_small='Tu acompañante digital',producto='Emiko, Día y Noche',
 linea=linea(('Hoy','La activas en 3 minutos'),('Cada noche','Te cuenta el ichi, ni, san'),('Noche 12','Comparan tus fotos')),
 campos=campos(('Tu primer mensaje','«%s»'%O('Voy por la noche 1. Guíame.')),('Si te saltas una noche','te dice %s'%O('cómo seguir hoy')),('Antes del dermatólogo','te prepara %s'%O('cinco preguntas claras'))),
 frases=['Tu acompañante está lista…','Conoce las 12 noches…','Solo falta agregarla.'],
 argumento=P('La guía te dice qué hacer. Pero no te puede contestar cuando estás en el baño, no conseguiste la ortiga y no sabes si seguir o dejarlo para mañana.','Emiko, Día y Noche sí. Le escribes a la hora que sea y te responde con el próximo paso. <b>Es inteligencia artificial, no una persona ni una médica</b>, y te avisa cuando algo lo tiene que ver un profesional.'),
 si='Sí, quiero a Emiko conmigo',incluye=incluye(('El texto de activación','Lo pegas una vez en ChatGPT o Gemini. Alcanza con la versión gratuita.'),('35 preguntas listas para copiar','Para la primera noche, los reemplazos, el masaje y la consulta.'),('Tu control de cada semana','Una página para seguir las seis semanas.'),('Límites claros','No diagnostica, y te dice cuándo frenar y consultar.')),
 remate=R,cita='Una lista te dice qué hacer.<br>Una compañía te pregunta si lo hiciste.',mark='alguien que haga las 12 noches contigo',pd=G,no='No, gracias. Lo hago por mi cuenta'),
2:dict(carga='Guardando tu cuaderno…',relato=P('Vas a cuidar tu raíz.','Pero en la foto también sale otra cosa.','<em>Tu rostro</em>.'),bajada='El masaje facial japonés, noche por noche, con las mismas manos y el mismo conteo.',icono='🌸',ficha_small='21 noches, de 4 a 9 minutos',producto='Rostro de Seda',
 linea=linea(('Semana 1','Soltar'),('Semana 2','Levantar'),('Semana 3','La rutina completa')),
 campos=campos(('El movimiento que más se nota','%s, con los nudillos'%O('la mandíbula')),('El error de casi todas','estirar la piel %s'%O('hacia abajo'))),
 frases=['Tus 21 noches están ordenadas…','Nueve movimientos suaves…','Solo falta agregarlo.'],
 argumento=P('Años de preocupación se guardan en la mandíbula y en el entrecejo. Muchas aprietan los dientes sin darse cuenta.','Este masaje es un momento para soltar todo eso. No borra arrugas profundas ni reemplaza un tratamiento. <b>Te deja la cara relajada y la piel cuidada</b>, con cuatro pasos simples y nueve movimientos.'),
 si='Sí, quiero Rostro de Seda',incluye=incluye(('Los nueve movimientos','Dónde apoyar, hacia dónde ir y cuántas veces.'),('Las 21 noches ordenadas','De cuatro movimientos a nueve, de a poco.'),('Cómo preparar la piel','Cuatro pasos con lo que ya usas.'),('Los errores que la irritan','Para no hacerlos.')),
 remate=R,cita='El cabello enmarca.<br>El rostro es el cuadro.',mark='volver a mirarte con calma',pd=G,no='No, gracias. Por ahora solo mi cabello'),
3:dict(carga='Guardando tu cuaderno…',relato=P('El cabello y las uñas','se hacen de lo mismo.','¿<em>Las tuyas también se quiebran</em>?'),bajada='28 días para uñas que se abren, se doblan o no crecen.',icono='💅',ficha_small='28 días, cinco minutos',producto='Uñas Fuertes',
 linea=linea(('Semana 1','Descanso'),('Semanas 2 y 3','Forma y fuerza'),('Semana 4','Cuidado')),
 campos=campos(('Lo que más las debilita','el %s'%O('agua, no el esmalte')),('La lima correcta','de %s, en una dirección'%O('cartón o vidrio'))),
 frases=['Tus 28 días están listos…','Cuatro pasos por noche…','Solo falta agregarlo.'],
 argumento=P('Ya vas a tener el aceite en las manos. Es el mejor momento para cuidar tus uñas, y son cinco minutos.','Remojo corto, una gota de aceite, masaje y crema. <b>Va en una guía aparte porque la uña necesita su propia rutina</b>, y porque el aceite del cabello no es el que conviene usar aquí.'),
 si='Sí, quiero Uñas Fuertes',incluye=incluye(('La rutina de cinco minutos','Cuatro pasos, siempre en el mismo orden.'),('28 días para marcar','Una semana para cada objetivo.'),('Seis hábitos','Los que evitan que se vuelvan a quebrar.'),('Cuándo consultar','Las señales en la uña que no son de belleza.')),
 remate=R,cita='Las puntas son del viento.<br>Las manos las ve todo el mundo.',mark='manos que no quieras esconder',pd=G,no='No, gracias. Mis uñas están bien'),
4:dict(carga='Terminando tu pedido…',relato=P('El aceite trabaja mientras duermes.','Pero falta una pregunta.','¿<em>Estás durmiendo</em>?'),bajada='21 noches para bajar el ritmo y volver a descansar.',icono='🌙',ficha_small='21 noches, paso a paso',producto='Noches de Calma',
 linea=linea(('Noches 1 a 7','Ordenar'),('Noches 8 a 14','Bajar'),('Noches 15 a 21','Soltar')),
 campos=campos(('Si te despiertas a las tres','lo primero es %s'%O('no mirar la hora')),('Lo que ordena todo','la hora de %s'%O('levantarte'))),
 frases=['Tus 21 noches están listas…','Seis pasos antes de dormir…','Solo falta agregarlo.'],
 argumento=P('Te acuestas cansada y la cabeza sigue. O te duermes bien y a las tres estás mirando el techo.','Aquí no hay pastillas ni promesas raras. Hay una rutina corta, armada sobre lo que más se recomienda para dormir mejor: <b>horarios, luz, respiración y qué hacer cuando te despiertas</b>.'),
 si='Sí, quiero Noches de Calma',incluye=incluye(('Las 21 noches, una por una','Empiezas con dos pasos y llegas a seis.'),('La página de las tres de la mañana','Cinco pasos para cuando te despiertas.'),('Lo que se hace de día','Ocho hábitos, también para noches con sofocos.'),('Tu diario de sueño','Para ver el cambio o llevárselo a tu médico.')),
 remate=R,cita='Dos noches por semana son para tu raíz.<br>Las otras cinco también son tuyas.',mark='una noche entera de descanso',pd=G,no='No, gracias. Llévame a mi pedido')}
DS={1:('35,90','Te acompaño por menos'),2:('23,90','Las mismas 21 noches, por menos'),3:('14,90','Los mismos 28 días, por menos'),4:('29,90','Las mismas 21 noches, por menos')}
V={1:'59,90',2:'39,90',3:'20,90',4:'59,90'}
css=T.css('claro')
for a,b in [('#c42824','#3F8414'),('#e2312d','#4E9A1E'),('#ef5350','#8CC63F'),('rgba(226,49,45','rgba(78,154,30'),('#fdeceb','#F7EBD5'),('#f6f7f9','#FFF8EC'),("'Urbanist',system-ui","'Inter','Urbanist',system-ui")]: css=css.replace(a,b)
T.css=lambda t:css
LEG='Un solo pago, en la misma tarjeta de tu compra.<br>Al tocar el botón aceptas los Términos y Condiciones, incluido el cobro del importe que ves en esta pantalla por esta oferta adicional.'
T.UI['neutro']['legal']='Precio: {price}. '+LEG+'<!--%%TACHADO%%-->'
VOS=re.compile(r'\b(tenés|querés|podés|sumás|agregás|llevás|quedás|aceptás|esperá|tocá|vos)\b',re.I)
for n,u in U.items():
    h=T.armar('neutro','claro',M,'Se desbloquea al agregarlo a tu pedido.',u).replace('<!--%%TACHADO%%-->','')
    p,t=DS[n];f=lambda x:float(x.replace(',','.'));pct=round((1-f(p)/f(V[n]))*100)
    m=re.search(r'(<section class="fade"><div class="abre">.*?</section>)',h,re.S).group(1)
    d=h[:h.index('<div id="tsl-intro"')]+f'''<div id="tsl"><main class="col">
  <div class="marca">{M}</div>
  <p class="eyebrow">Antes de que te vayas</p><h1 class="h1">{t}</h1>
  <p class="bajada">El mismo producto y la misma garantía. Si fue por el precio, llévate {u['producto']} con {pct} % de descuento, en esta página.</p>
  <div class="ficha" style="text-align:center"><div style="font-size:40px">{u['icono']}</div><b style="font-size:22px">{u['producto']}</b><div style="font-size:52px;font-weight:800;color:#4E9A1E;line-height:1.2">{pct} % OFF</div><small>Se aplica solo cuando tocas el botón</small></div>
  <div class="cta-medio"><button type="button" class="btn" data-pp-accept>Sí, agregar con {pct} % off</button></div>
  {m.replace(' class="fade"','')}
  <div class="cierre"><button type="button" class="btn" data-pp-accept>Sí, agregar con {pct} % off</button></div>
  <p class="legal">Precio: {{price}} (lo acabas de ver a US$ {V[n]}). {LEG}</p>
  <button type="button" class="no" data-pp-decline>No, gracias. Continuar sin esto</button>
</main></div>'''
    assert d.count('data-pp-accept')==2 and d.count('data-pp-decline')==1 and d.count('{price}')==1
    open(f'embudo/UP{n}.html','w').write(h);open(f'embudo/DS{n}.html','w').write(d)
    print(n,pct,len(h),len(d),set(VOS.findall(re.sub(r'<style.*?</style>','',h+d,flags=re.S))))
