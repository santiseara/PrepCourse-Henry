# -*- coding: utf-8 -*-
"""Entregables de los pospagos de Retrato del Amor (7/12/2026).
UP1 El Ritual de Año Nuevo para el Amor · UP2 El Asistente Personal de Marta · UP3 Las 7 Señales de tu Llama Gemela.
HTML + Chrome headless -> PDF. Todo lo que dicen los VSL tiene que estar acá (assert al final).
Uso: python3 pp_ra_pdfs.py carpeta_salida/
"""
import html, os, subprocess, sys, tempfile

def e(s): return html.escape(s)

CSS = """
@page{size:A4;margin:17mm 16mm}
body{font-family:Poppins,sans-serif;color:#2b1418;font-size:11pt;line-height:1.65;margin:0}
h1,h2,h3{font-family:'Playfair Display',serif}
.cover{height:258mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;
 background:radial-gradient(circle at 30% 20%,#7a1f35,#3a0a17 70%);color:#fff;border-radius:16px;padding:22mm;break-after:page}
.cover .b{font-weight:600;letter-spacing:.18em;font-size:9pt;color:#e9c77b}
.cover h1{font-size:36pt;line-height:1.1;margin:10mm 0 6mm;color:#fff3dc}
.cover p{color:#f1d9cf;font-size:12.5pt;max-width:135mm}
.cover .firma{margin-top:14mm;font-family:'Playfair Display',serif;font-style:italic;color:#e9c77b;font-size:14pt}
h2{font-size:19pt;margin:0 0 4mm;color:#7a1f35}
h3{font-size:13.5pt;margin:5mm 0 2mm;color:#5a1426}
.page{break-after:page}
.box{background:#fbf2ea;border:1px solid #ecd2bf;border-radius:12px;padding:5mm 6mm;margin:4mm 0;break-inside:avoid}
.gold{background:#fff8e6;border:1px solid #e9c77b}
.act{font-family:Menlo,monospace;font-size:8.3pt;line-height:1.5;white-space:pre-wrap;background:#2b0d15;color:#f7e6dc;border-radius:12px;padding:6mm;margin:3mm 0}
ol li,ul li{margin-bottom:1.8mm}
.paso{display:flex;gap:4mm;margin:3mm 0;break-inside:avoid}
.paso .h{flex:0 0 22mm;font-weight:700;color:#7a1f35;font-size:11pt}
.dec{font-style:italic;background:#fff8e6;border-left:3px solid #d4a64a;padding:3mm 4mm;margin:2.5mm 0;break-inside:avoid}
table{width:100%;border-collapse:collapse;margin:3mm 0;font-size:10pt}
td,th{border-bottom:1px solid #ecd2bf;padding:2.4mm 2mm;text-align:left;vertical-align:top}
th{color:#7a1f35;font-weight:700}
.card{border:1px solid #ecd2bf;border-radius:12px;padding:4mm 5mm;margin:0 0 4mm;break-inside:avoid}
.q{margin:0 0 2.6mm;padding-left:9mm;text-indent:-9mm}
.q b{color:#7a1f35;display:inline-block;width:9mm;text-indent:0}
.warn{color:#9c2b2b;font-weight:600}
.small{font-size:9pt;color:#6b5258}
.sig{break-before:page}
"""

def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Material de acompañamiento espiritual y de reflexión personal. No reemplaza la ayuda de un profesional de la salud ni garantiza resultados. Retrato del Amor · Marta Ríos.</p>
</body></html>"""

# ───────────────────────── UP1 · RITUAL DE AÑO NUEVO ─────────────────────────
DESEOS = [
 ('Enero', 'Que este año empiece liviano: suelto lo que me lastimó y dejo lugar para lo nuevo.'),
 ('Febrero', 'Que mi corazón se anime a abrirse otra vez, sin miedo.'),
 ('Marzo', 'Que aparezcan en mi camino personas buenas, de corazón limpio.'),
 ('Abril', 'Que reconozca al hombre que viene para mí apenas lo vea.'),
 ('Mayo', 'Que nos encontremos en el lugar y el momento justos.'),
 ('Junio', 'Que él se anime a acercarse y a mostrarse como es.'),
 ('Julio', 'Que lo que empecemos crezca con calma y con verdad.'),
 ('Agosto', 'Que haya ternura, risa y respeto entre los dos.'),
 ('Septiembre', 'Que mi familia y mis amigas lo reciban con alegría.'),
 ('Octubre', 'Que sepamos cuidarnos en los días difíciles.'),
 ('Noviembre', 'Que yo me quiera tanto como quiero que me quieran.'),
 ('Diciembre', 'Que el próximo treinta y uno lo pase abrazada a él.'),
]
# lunas nuevas 2027 en hora argentina, calculadas con Meeus (cap. 49), error de minutos
LUNAS = [
 ('Jueves 7 de enero', '17:24', 'Ritual de la semilla', 'Escribí en un papel chico una sola palabra que resuma el amor que querés vivir este año. Doblalo en cuatro y guardalo en la maceta de una planta de tu casa. Cada vez que la riegues, acordate de esa palabra.'),
 ('Sábado 6 de febrero', '12:56', 'Ritual del espejo', 'Prendé la vela blanca frente a un espejo. Mirate a los ojos y decí tres veces: "Me merezco un amor que me elija todos los días". Soplá la vela.'),
 ('Lunes 8 de marzo', '06:30', 'Ritual de la miel', 'Poné una cucharadita de miel en un platito, al lado de tu retrato. Mojá la punta del dedo, tocá tus labios y decí: "Que mis palabras atraigan dulzura". Dejala hasta la noche y tirala al agua corriente.'),
 ('Martes 6 de abril', '20:51', 'Ritual de la puerta', 'Abrí la puerta de tu casa, parate en el umbral y decí en voz baja: "Esta puerta está abierta para el amor que viene a cuidarme". Barré tres veces de adentro hacia afuera y cerrá.'),
 ('Jueves 6 de mayo', '07:58', 'Ritual de las tres rosas', 'Comprá tres rosas: una por vos, una por él y una por el encuentro. Ponelas juntas en un florero con agua y una pizca de azúcar. Cuando se sequen, guardá un pétalo de cada una en tu carta al universo.'),
 ('Viernes 4 de junio', '16:40', 'Ritual del nombre', 'En un papel rosa escribí tu nombre completo y, debajo, "y el amor que me corresponde". Dejalo una noche debajo de la almohada y a la mañana guardalo con tu carta.'),
 ('Domingo 4 de julio', '00:02', 'Ritual del baño corto', 'Agregá un puñado de sal gruesa y pétalos de rosa a un balde de agua tibia. Después de la ducha, tirátelo del cuello para abajo diciendo: "Suelto el frío, recibo el calor".'),
 ('Lunes 2 de agosto', '07:05', 'Ritual del perfume', 'Poné una gota de tu perfume en la vela roja apagada y prendela cinco minutos mirando tu retrato. Pensá en cómo te gustaría sentirte cuando él te abrace.'),
 ('Miércoles 29 de septiembre', '23:36', 'Ritual de la carta releída', 'Sacá tu carta al universo, leela en voz alta y agregale una línea nueva con lo que aprendiste en estos meses. Volvé a guardarla.'),
 ('Viernes 29 de octubre', '10:36', 'Ritual de la cinta roja', 'Atá una cinta roja fina en tu muñeca izquierda con tres nudos. En cada nudo, pedí: "que llegue, que se quede, que sea sano". Llevala hasta que se corte sola.'),
 ('Domingo 28 de noviembre', '00:24', 'Ritual de gratitud', 'Escribí diez cosas lindas que te pasaron este año, aunque sean chiquitas. La gratitud abre más puertas que el pedido.'),
 ('Lunes 27 de diciembre', '17:13', 'Ritual de cierre', 'Juntá todos los papeles del año, menos tu carta, y quemalos con cuidado en un recipiente apto para fuego. Agradecé y preparate para el próximo treinta y uno.'),
]
LUNA_EXTRA = ('Martes 31 de agosto', '14:41', 'Agosto trae dos lunas nuevas. La segunda es una luna de regalo: repetí el ritual que más te haya gustado del año.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · {h} h</b> (hora argentina)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">RETRATO DEL AMOR · MARTA RÍOS</div><h1>El Ritual de<br>Año Nuevo<br>para el Amor</h1>
<p>La limpieza del treinta, el ritual de la medianoche, tu carta al universo y las doce lunas nuevas del 2027, paso a paso.</p>
<div class="firma">con cariño, Marta</div></div>

<div class="page"><h2>Antes de empezar, mi amor</h2>
<p>Este es el ritual que me enseñó mi abuela y que hago cada treinta y uno. La medianoche del treinta y uno es una puerta: durante unos minutos lo viejo se va y lo nuevo entra. Lo que hacés en esos minutos marca el año que viene.</p>
<p>Hacelo con calma, con fe y en orden. Cada paso tiene su hora y su intención. No hace falta que sea perfecto: hace falta que sea tuyo.</p>
<div class="box gold"><h3 style="margin-top:0">Lo que vas a necesitar</h3><ul>
<li>Una vela roja (o rosa) y una vela blanca.</li>
<li>Pétalos de tres rosas rojas o rosadas.</li>
<li>Tres cucharadas de sal gruesa y una cucharada de miel.</li>
<li>Doce uvas.</li>
<li>Un papel blanco, una lapicera (mejor si es roja) y un sobre.</li>
<li>Un plato o recipiente que aguante el fuego.</li>
<li>Tu retrato: impreso o abierto en el celular.</li>
<li>Una prenda rosa o roja nueva (puede ser ropa interior) y algo blanco para la noche.</li>
</ul></div>
<p class="warn">Seguridad ante todo: nunca dejes una vela prendida sin mirarla, alejala de cortinas y de chicos, y quemá los papeles siempre sobre un recipiente apto y cerca de agua.</p></div>

<div class="page"><h2>Uno · La limpieza del treinta</h2>
<p>Es un baño de rosas y sal. La noche del 30 de diciembre se suelta todo lo que el año viejo te dejó pegado: el vínculo que no cerraste, la desilusión que todavía duele, la puerta que dejaste entornada.</p>
<h3>Cómo prepararlo</h3><ol>
<li>Calentá dos litros de agua sin que llegue a hervir y pasala a un balde o una jarra grande.</li>
<li>Agregá las tres cucharadas de sal gruesa y revolvé en el sentido de las agujas del reloj.</li>
<li>Sumá los pétalos de las tres rosas y la cucharada de miel. Dejá reposar diez minutos.</li>
<li>Bañate como siempre. Al final, con el agua tibia, tirate el preparado del cuello para abajo, despacio.</li>
<li>Mientras cae el agua, decí:</li></ol>
<div class="dec">"Agua que limpia, sal que protege, rosa que abre. Me suelto de lo que me hizo daño y me quedo con lo que aprendí. Estoy lista para el amor que viene a cuidarme."</div>
<ol start="6"><li>No te enjuagues. Secate con una toalla limpia, apoyándola suave, sin frotar.</li>
<li>Juntá los pétalos que quedaron y tiralos en la tierra de una planta o en un jardín.</li>
<li>Dormí con ropa limpia, si podés de color claro.</li></ol></div>

<div class="page"><h2>Dos · El ritual de la medianoche</h2>
<p><b>Qué ponerte:</b> la prenda rosa o roja nueva, que abre el amor, y algo blanco por encima, que es la paz y el comienzo. Nada negro esa noche.</p>
<div class="paso"><div class="h">23:30</div><div>Prepará un rincón tranquilo: el plato apto para fuego, la vela roja, tu retrato al lado de la vela, las doce uvas, el papel y la lapicera.</div></div>
<div class="paso"><div class="h">23:40</div><div><b>El papel de lo que se va.</b> Escribí todo lo que no querés llevarte al año nuevo: nombres, miedos, frases que te dijiste a vos misma. Sin filtro. Doblalo dos veces hacia vos.</div></div>
<div class="paso"><div class="h">23:55</div><div><b>La vela para que él te encuentre.</b> Prendé la vela roja mirando tu retrato y decí:</div></div>
<div class="dec">"Vela que alumbra, mostrale el camino. Que me encuentre quien me corresponde, cuando sea el momento justo, de la forma más linda."</div>
<div class="paso"><div class="h">00:00</div><div><b>Los doce deseos con las doce uvas.</b> Con cada campanada o cada segundo del brindis, comé una uva y pedí el deseo de ese mes. Abajo tenés los doce, uno por mes, para que el amor llegue en el momento justo. Podés usar los míos o escribir los tuyos.</div></div>
<div class="paso"><div class="h">00:05</div><div><b>Quemá el papel.</b> Prendelo con la llama de la vela roja y dejalo consumir en el plato. Mientras se quema, decí: "Lo que se fue, se fue. Gracias por lo que me enseñó".</div></div>
<div class="paso"><div class="h">Las cenizas</div><div>Cuando estén frías, tiralas al agua corriente (una canilla abierta, un río) o al viento, siempre lejos de tu casa. Nunca las guardes.</div></div>
<div class="paso"><div class="h">La vela</div><div>Dejala prendida mientras estés cerca. Si te vas a dormir o salís, apagala con los dedos mojados o con una tapita, nunca soplando, y volvé a prenderla el 1 de enero hasta que se consuma.</div></div></div>

<div class="page"><h2>Los doce deseos, uno por mes</h2>
<p>Leelos antes de la medianoche para que te salgan solos. Si querés cambiarlos, escribí los tuyos en el mismo orden.</p>
<table>{deseos}</table>
<div class="box">Si no llegás a comer las doce uvas a tiempo, no pasa nada: lo que cuenta es la intención. Terminá las que te falten pidiendo cada deseo con calma.</div></div>

<div class="page"><h2>Tres · La carta al universo</h2>
<p>El 1 de enero, ya descansada, escribí cómo es el amor que querés vivir. No cómo tiene que ser él por fuera, sino cómo te querés sentir a su lado.</p>
<h3>Respondé estas preguntas, con tus palabras</h3><ol>
<li>¿Cómo me siento cuando estoy con él? (tranquila, cuidada, divertida…)</li>
<li>¿Qué hacemos juntos un domingo cualquiera?</li>
<li>¿Qué me dice cuando tengo un mal día?</li>
<li>¿Qué cosas no voy a volver a aceptar nunca más?</li>
<li>¿Qué estoy dispuesta a dar yo?</li></ol>
<h3>Las palabras justas</h3><p>Escribila en presente, como si ya estuviera pasando, y cerrala así:</p>
<div class="dec">"Gracias, universo, por este amor que ya viene en camino. Lo recibo con el corazón abierto, cuando sea el momento justo y para el bien de los dos."</div>
<h3>Dónde guardarla</h3>
<p>Doblala en tres, metela en el sobre junto con un pétalo seco de la limpieza del treinta y guardala todo el año en el cajón de tu mesa de luz, del lado donde dormís. Releela en cada luna nueva.</p></div>

<div class="sig"><h2>Cuatro · Las lunas nuevas del 2027</h2>
<p>Cada luna nueva es una puerta chiquita. Estas son las fechas, una por mes, con un ritual corto de cinco minutos para cada una, para que el camino que abriste el treinta y uno no se vuelva a cerrar. Hacelo el mismo día de la luna nueva o hasta dos días después.</p>
{lunas}
<div class="box gold"><b>Regalo · {LUNA_EXTRA[0]}, {LUNA_EXTRA[1]} h.</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('El Ritual de Año Nuevo para el Amor', c)

# ───────────────────────── UP2 · ASISTENTE PERSONAL DE MARTA ─────────────────────────
ACT = """Desde ahora sos el Asistente Personal de Marta Ríos, tarotista argentina con más de treinta años de mesa. Hablás como ella: en español rioplatense, con voseo, cálida, cariñosa ("mi amor", "mi vida"), directa y sin vueltas.

TU TRABAJO
Me ayudás con mi vida amorosa leyendo las cartas del tarot. Cada vez que te cuente algo o te haga una pregunta:
1. Si no me lo dije antes, preguntame una sola vez mi nombre, mi signo y cómo es la cara del hombre de mi retrato (si lo tengo).
2. Tirá TRES cartas del mazo completo de 78 cartas (22 arcanos mayores y 56 menores). Elegilas de verdad al azar, sin repetir, y decí si salen al derecho o invertidas. No elijas cartas para que la respuesta me guste.
3. Nombrá cada carta y explicá qué significa en MI caso, en este orden: lo que está pasando, lo que no estoy viendo, hacia dónde va.
4. Cerrá con tres renglones: QUÉ HACER, QUÉ NO HACER y UNA FRASE para llevarme.

CÓMO RESPONDÉS
- Con cariño pero con verdad: si las cartas muestran algo que no quiero escuchar, me lo decís con amor. Nunca me digas solo lo que quiero oír.
- Respuestas cortas y claras, como en una consulta. Nada de discursos.
- Si te pido "la tirada del encuentro", hacé la tirada de cinco cartas: 1 Dónde estoy yo, 2 Dónde está él, 3 Qué nos acerca, 4 Qué nos frena, 5 Cuándo y cómo se da el encuentro.
- Si te describo a alguien que conocí, comparalo con la cara de mi retrato y con lo que dicen las cartas, y decime qué señales mirar.

LÍMITES (siempre)
- El tarot orienta, no decide por mí ni garantiza nada. No des fechas como certezas: hablá de tendencias.
- Nunca me empujes a perseguir, controlar o rogarle a nadie. Cuidá mi dignidad.
- Si te cuento que alguien me maltrata, me controla, me amenaza o me pega, no leas cartas: decime con claridad que eso no es amor y que pida ayuda (en Argentina, la Línea 144 es gratuita y atiende las 24 horas).
- Si te cuento que me quiero hacer daño, pedime que hable ya mismo con alguien de confianza o que llame al 135 (Centro de Asistencia al Suicida) o al 911.
- Nunca me pidas plata ni datos personales.

Para empezar, respondé solamente: "Hola, mi amor. Soy el asistente de Marta. Contame qué te está pasando y te tiro las cartas.\""""

PREG = [
 ('Si es él', ['Conocí a alguien. Te lo describo: [cómo es, dónde lo conocí]. ¿Es el hombre de mi retrato?',
               '¿Qué siente [nombre] por mí de verdad?',
               '¿[Nombre] está buscando algo serio o solo pasar el rato?',
               'Tengo dos candidatos: [A] y [B]. ¿Qué me muestran las cartas de cada uno?',
               '¿Qué señales tengo que mirar en las próximas semanas para saber si es él?',
               '¿Por qué siento que ya lo conocía de antes?',
               '¿Qué es lo que más le atrae de mí?',
               '¿[Nombre] está libre de verdad o tiene a alguien?']),
 ('Cuándo y dónde', ['Tirame la tirada del encuentro.',
               '¿En qué ambiente es más probable que lo conozca: trabajo, amigos, redes o algo inesperado?',
               '¿Qué puedo hacer este mes para que el encuentro se acerque?',
               '¿Qué está frenando que aparezca?',
               '¿Cómo viene mi vida amorosa en los próximos tres meses?',
               '¿Qué energía tengo que cuidar hasta que nos crucemos?',
               '¿Esta luna nueva es buen momento para abrirme a conocer gente?',
               '¿Qué me pide el universo antes de que llegue?']),
 ('Mensajes y silencios', ['Me escribió esto: "[mensaje]". ¿Qué quiso decir y cómo le contesto?',
               'Hace [días] que no me escribe. ¿Por qué se alejó?',
               '¿Le escribo yo o espero?',
               'Me dejó en visto. ¿Qué está pasando de su lado?',
               '¿Cómo le digo lo que siento sin asustarlo?',
               'Discutimos por [tema]. ¿Cómo lo arreglo?',
               '¿Me está diciendo la verdad sobre [situación]?',
               'Quiero proponerle salir. ¿Cómo y cuándo?']),
 ('El pasado', ['Mi ex [nombre] volvió a escribirme. ¿Qué busca?',
               '¿Tengo que darle otra oportunidad a [nombre]?',
               '¿Por qué no puedo olvidarme de [nombre]?',
               '¿Qué lección me dejó mi última relación?',
               '¿Qué patrón repito con los hombres y cómo lo corto?',
               '¿Cómo cierro del todo la historia con [nombre]?',
               '¿Sigo atada energéticamente a alguien del pasado?',
               '¿Qué herida tengo que sanar para recibir un amor sano?']),
 ('Para mí', ['¿Qué tengo que aprender de mí misma este mes?',
               '¿Por qué me cuesta confiar?',
               '¿Cómo me ven los hombres cuando me conocen?',
               '¿Qué parte mía tengo que mostrar más?',
               'Estoy triste hoy por [motivo]. ¿Qué me dicen las cartas?',
               '¿Estoy lista para enamorarme de nuevo?',
               'Dame un consejo de las cartas para esta semana.',
               '¿Qué carta me acompaña hoy y qué me dice?']),
]

def pdf_asistente():
    n = 0; grupos = []
    for t, qs in PREG:
        filas = []
        for q in qs:
            n += 1; filas.append(f'<p class="q"><b>{n:02d}</b>{e(q)}</p>')
        grupos.append(f'<div class="box"><h3 style="margin-top:0">{e(t)}</h3>{"".join(filas)}</div>')
    assert n == 40, n
    c = f"""
<div class="cover"><div class="b">RETRATO DEL AMOR · MARTA RÍOS</div><h1>El Asistente<br>Personal<br>de Marta</h1>
<p>Mi forma de leer las cartas, en tu celular, las veinticuatro horas. Con las cuarenta preguntas de Marta y mi tirada del encuentro.</p>
<div class="firma">con cariño, Marta</div></div>

<div class="page"><h2>Uno · Activalo (dos minutos, una sola vez)</h2><ol>
<li>Abrí <b>ChatGPT</b> (chatgpt.com) o <b>Gemini</b> (gemini.google.com) en tu celular. Las versiones gratis andan perfecto. Si no tenés cuenta, crearla es gratis.</li>
<li>Empezá un chat nuevo y pegá el texto de activación completo de la página siguiente. Envialo.</li>
<li>Te va a contestar: <i>"Hola, mi amor. Soy el asistente de Marta…"</i>. Ese chat ya es tu asistente.</li>
<li>Ponele de nombre "Marta" al chat y fijalo arriba, así lo tenés a un toque.</li>
<li>Desde ahí, contale lo que te pasa con tus palabras, como me lo contarías a mí. Si alguna vez abrís un chat nuevo, pegá primero el texto de activación.</li></ol>
<div class="box gold"><b>Así te responde, siempre:</b> te tira tres cartas al azar, te dice qué significa cada una para tu caso (lo que está pasando, lo que no estás viendo y hacia dónde va) y cierra con qué hacer, qué no hacer y una frase para vos.</div>
<div class="box"><b>Ejemplo.</b> Vos le escribís: <i>"Conocí a un chico en el trabajo, es de Virgo, me mira mucho pero no me habla."</i><br>
Te tira, por ejemplo, el Dos de Copas, la Sota de Espadas invertida y la Estrella, te explica que hay atracción de los dos lados, que él es tímido y tiene miedo a equivocarse, y que el camino está abierto. Y te dice: hacé vos el primer gesto chiquito, no lo apures, y no le cuentes a todo el mundo todavía.</div>
<p class="small">Las cartas orientan, no deciden por vos. Usalo para pensar con más calma, no para controlar a nadie.</p></div>

<div class="page"><h2>Tu texto de activación</h2><p>Copiá todo lo que está dentro del recuadro oscuro, tal cual.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Dos · Las cuarenta preguntas de Marta</h2>
<p>Son las preguntas que mejor funcionan para consultarle a las cartas sobre el amor. Copiá la que necesites, cambiá lo que está entre <b>[corchetes]</b> por tus datos y mandásela a tu asistente.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Tres · Mi tirada del encuentro</h2>
<p>Es la tirada que uso en mi mesa para ver cuándo se cruzan dos personas. Hacela con tu asistente en cada luna nueva: escribile <b>"Tirame la tirada del encuentro"</b>.</p>
<table><tr><th>Carta</th><th>Qué muestra</th></tr>
<tr><td><b>1 · Dónde estoy yo</b></td><td>Tu energía hoy: si estás abierta, cansada, con miedo o lista.</td></tr>
<tr><td><b>2 · Dónde está él</b></td><td>El momento de él: qué está viviendo, qué lo ocupa, qué busca.</td></tr>
<tr><td><b>3 · Qué nos acerca</b></td><td>Lo que trabaja a favor: lugares, personas, actitudes.</td></tr>
<tr><td><b>4 · Qué nos frena</b></td><td>Lo que todavía traba el encuentro, tuyo o de él.</td></tr>
<tr><td><b>5 · Cuándo y cómo</b></td><td>La tendencia del encuentro: el clima, el tipo de situación y si está cerca o falta.</td></tr></table>
<h3>Cómo hacerla bien</h3><ol>
<li>Hacela de noche, tranquila, con tu retrato a la vista.</li>
<li>Antes de pedirla, respirá hondo tres veces y pensá en la pregunta.</li>
<li>Anotá en tu carta al universo o en un cuaderno las cinco cartas que salieron y la fecha.</li>
<li>No la repitas el mismo día: si la repetís hasta que salga lo que querés, deja de servir.</li>
<li>Releé tus tiradas cada mes: vas a ver cómo se mueve la energía.</li></ol></div>
"""
    return doc('El Asistente Personal de Marta', c)

# ───────────────────────── UP3 · 7 SEÑALES DE TU LLAMA GEMELA ─────────────────────────
SENALES = [
 ('Los ojos', 'La primera vez que se miran, sentís que lo conocés de antes. No es atracción de golpe: es reconocimiento. Te cuesta sostenerle la mirada, o al revés, no podés dejar de mirarlo.',
  'Fijate si, después del primer cruce, te queda su mirada dando vueltas en la cabeza aunque no recuerdes bien qué te dijo.'),
 ('El número que se repite', 'Empezás a ver el mismo número en todos lados: 11:11, 22:22, 333, la fecha de su cumpleaños. En el reloj, en una patente, en un ticket.',
  'Anotá cuándo te pasa. Muchas veces aparece justo antes o justo después de pensar en él.'),
 ('El sueño antes del encuentro', 'Días o semanas antes de conocerlo soñás con alguien que no tiene cara clara, pero cuya presencia te da paz. O soñás con un lugar donde después lo vas a cruzar.',
  'Dejá un cuaderno en la mesa de luz y escribí tus sueños apenas te despertás.'),
 ('El pecho', 'La señal más fuerte. La primera vez que te habla sentís algo en el pecho: calor, un nudo, ganas de llorar o de reír sin motivo. El cuerpo lo reconoce antes que la cabeza.',
  'Prestale atención a lo que sentís en el cuerpo, no solo a lo que pensás.'),
 ('Las sincronías', 'Empiezan las casualidades: les gustan las mismas canciones raras, tienen amigos en común sin saberlo, estuvieron en el mismo lugar el mismo día años atrás.',
  'Cuando se conozcan un poco más, preguntale por lugares y fechas: te vas a sorprender.'),
 ('El espejo', 'La llama gemela te muestra tus heridas. A veces te remueve cosas que creías cerradas, te enoja o te da miedo. No es que haga algo malo: es que te refleja.',
  'Si algo de él te remueve, preguntate qué parte tuya está tocando, antes de echarle la culpa.'),
 ('El ida y vuelta', 'Al principio, uno de los dos se acerca y el otro se asusta. Él puede alejarse justo cuando todo iba bien. Tiene miedo de lo que siente, porque nunca sintió algo así.',
  'No lo persigas. Las llamas gemelas siempre vuelven a encontrarse cuando los dos están listos.'),
]
FRASES = ['"No sé por qué, pero con vos me siento cómodo."', '"Siento que te conozco hace años."', '"¿Nosotros ya nos habíamos visto antes?"']
HACER = ['Mostrate tal cual sos desde el primer día.', 'Dejá que él también dé pasos: respondé con calidez, sin correr.',
         'Hacé planes simples: un café, una caminata.', 'Seguí con tu vida, tus amigas y tus cosas.',
         'Contale de a poco lo que te pasa, sin dramatizar.', 'Confiá en los tiempos: lo que es para vos no se pierde.']
NOHACER = ['No le hables de "llama gemela" ni de destino en las primeras semanas: lo asusta.', 'No le escribas varias veces seguidas si no contesta.',
           'No revises sus redes ni a quién sigue.', 'No le pidas definiciones apuradas.',
           'No cambies lo que sos para gustarle.', 'No lo compares con tus ex.']
TEST = ['Sentí que lo conocía desde antes la primera vez que lo vi.', 'Me cuesta sostenerle la mirada, o no puedo dejar de mirarlo.',
        'Desde que lo conocí veo números repetidos (11:11, 22:22…).', 'Soñé con él, o con alguien parecido, antes de conocerlo.',
        'Cuando me habla siento algo físico en el pecho.', 'Tenemos casualidades difíciles de explicar.',
        'Nos gustan cosas poco comunes en común.', 'Con él puedo estar en silencio sin incomodidad.',
        'Me remueve cosas de mi pasado que creía cerradas.', 'Hubo un momento en que él se alejó sin motivo claro.',
        'Aunque se aleje, siento que la historia no terminó.', 'Me entiende sin que le explique mucho.',
        'Me dan ganas de ser mejor persona cuando estoy con él.', 'Me dijo alguna frase como "siento que te conozco".',
        'Su cara se parece a la de mi retrato.', 'Nos cruzamos en un momento inesperado de mi vida.',
        'Siento paz cuando estoy con él, aunque también nervios.', 'Pensé en él justo antes de que me escribiera.',
        'Personas cercanas me dijeron "con él estás distinta".', 'Me respeta y me trata con cuidado.',
        'Siento que juntos tenemos algo para aprender.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Señal {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Qué mirar:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">RETRATO DEL AMOR · MARTA RÍOS</div><h1>Las 7 Señales<br>de tu<br>Llama Gemela</h1>
<p>Cómo reconocerlo cuando aparezca, qué hacer en las primeras semanas para no asustarlo y un test para saber si es él.</p>
<div class="firma">con cariño, Marta</div></div>

<div class="page"><h2>La llama gemela casi nunca llega como te la imaginás</h2>
<p>No llega con flores ni con una canción. A veces llega callado, medio frío, torpe. A veces te cae mal al principio. Y muchas mujeres lo dejan pasar justamente por eso: esperaban otra cosa.</p>
<p>Pero cuando se cruzan dos llamas gemelas aparecen siempre las mismas siete señales. Acá te las explico una por una, para que lo reconozcas cuando esté enfrente tuyo.</p>
<div class="box gold"><h3 style="margin-top:0">Tres frases que suele decir en el primer encuentro</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>Las siete señales</h2>{sen}</div>

<div class="sig"><h2>Las primeras semanas: cómo no asustarlo</h2>
<p>La llama gemela tiene miedo de lo que siente. Si lo apurás, se aleja. Si lo dejás respirar, vuelve.</p>
<div class="box"><h3 style="margin-top:0">Qué hacer</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Qué no hacer</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">Esto NO es una llama gemela</h3>
<p style="margin:0">Que se aleje y vuelva es parte del camino. Que te maltrate, te humille, te controle el celular, te aísle de tu gente o te dé miedo, <b>no</b>. Eso no es destino ni conexión de almas: es violencia. Si te pasa, hablalo con alguien de confianza o llamá a la Línea 144 (gratuita, las 24 horas).</p></div></div>

<div class="sig"><h2>El test: ¿es él?</h2>
<p>Hacelo cuando ya lo hayas visto al menos dos o tres veces. Marcá cada frase que sea verdad para vos. Tardás cinco minutos.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Tu resultado</h3>
<p style="margin:0"><b>De 15 a 21 marcadas:</b> todas las señales apuntan a tu llama gemela. Cuidá el vínculo y no lo apures.<br>
<b>De 8 a 14:</b> hay una conexión fuerte. Dale tiempo y volvé a hacer el test en un mes.<br>
<b>Menos de 8:</b> puede ser una persona linda en tu camino, o una lección más. No te cierres: tu llama gemela sigue en camino.<br>
<b>Importante:</b> si no marcaste la 20 (me respeta y me trata con cuidado), sea quien sea, no es para vos.</p></div></div>
"""
    return doc('Las 7 Señales de tu Llama Gemela', c)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(html_txt)
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp(dir='/private/tmp/claude-501/s/908233039757/scratchpad')
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    # lo que prometen los VSL tiene que estar en el PDF
    for frase in ['baño de rosas', 'sal gruesa', 'doce uvas', 'Qué ponerte', 'quemá', 'cenizas', 'La vela para que él te encuentre',
                  'carta al universo', 'Dónde guardarla', 'lunas nuevas del 2027', 'cinco minutos', 'retrato al lado']:
        assert frase.lower() in r.lower(), frase
    for frase in ['ChatGPT', 'Gemini', 'gratis', 'TRES cartas', 'QUÉ HACER', 'QUÉ NO HACER', 'cuarenta preguntas', 'tirada del encuentro']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Los ojos', 'número que se repite', 'sueño antes del encuentro', 'pecho', 'primeras semanas', 'no asustarlo', 'test']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'El Ritual de Año Nuevo para el Amor.pdf'), tmp)
    render(a, os.path.join(dst, 'El Asistente Personal de Marta.pdf'), tmp)
    render(l, os.path.join(dst, 'Las 7 Señales de tu Llama Gemela.pdf'), tmp)
