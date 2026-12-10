# -*- coding: utf-8 -*-
"""Entregables de los pospagos de Espalda Libre (10/12/2026).
UP1 Tu Kinesióloga de Bolsillo · UP2 Articulaciones Libres · UP3 Cocina Desinflamante para la Columna ·
UP4 Espalda sin Tensión. HTML + Chrome headless -> PDF. Todo lo que dicen los VSL tiene que estar
acá (assert al final). Uso: python3 pp_el_pdfs.py carpeta_salida/
"""
import html, os, subprocess, sys, tempfile

def e(s): return html.escape(s)

CSS = """
@page{size:A4;margin:17mm 16mm}
body{font-family:Urbanist,sans-serif;color:#16181d;font-size:11.5pt;line-height:1.65;margin:0}
h1,h2,h3{font-weight:800;letter-spacing:-.01em}
.cover{height:258mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;
 background:#111318;color:#fff;border-radius:16px;padding:22mm;break-after:page;position:relative;overflow:hidden}
.cover:after{content:"";position:absolute;right:-30mm;top:-30mm;width:110mm;height:110mm;border-radius:50%;background:#e2312d;opacity:.9}
.cover .b{font-weight:700;letter-spacing:.2em;font-size:9pt;color:#ff8a7a;position:relative;z-index:1}
.cover h1{font-size:38pt;line-height:1.05;margin:10mm 0 6mm;position:relative;z-index:1}
.cover p{color:#d9dce3;font-size:13pt;max-width:140mm;position:relative;z-index:1}
h2{font-size:20pt;margin:0 0 4mm;color:#111318}
h2 span{color:#e2312d}
h3{font-size:13.5pt;margin:5mm 0 2mm;color:#e2312d}
.page{break-after:page}
.box{background:#f2f3f5;border-radius:12px;padding:5mm 6mm;margin:4mm 0;break-inside:avoid}
.red{background:#fdeceb;border:1px solid #f3b9b5}
.green{background:#eaf6ee;border:1px solid #b9dfc6}
.act{font-family:Menlo,monospace;font-size:8.4pt;line-height:1.5;white-space:pre-wrap;background:#111318;color:#f1f2f5;border-radius:12px;padding:6mm;margin:3mm 0}
ol li,ul li{margin-bottom:1.8mm}
.ej{border:1px solid #dfe1e6;border-radius:12px;padding:4mm 5mm;margin:0 0 3.5mm;break-inside:avoid}
.ej b.t{font-size:12.5pt}
.ej .rep{display:inline-block;background:#111318;color:#fff;border-radius:20px;padding:.4mm 3mm;font-size:9pt;font-weight:700;margin-left:2mm}
table{width:100%;border-collapse:collapse;margin:3mm 0;font-size:10pt}
td,th{border:1px solid #dfe1e6;padding:2.2mm 2mm;text-align:left;vertical-align:top}
th{background:#f2f3f5;font-weight:800}
.diario td{height:13mm}
.diario{break-inside:avoid}
.small{font-size:9pt;color:#5d6370}
.sig{break-before:page}
"""

AVISO = ('Material educativo de movimiento, hábitos y alimentación. No reemplaza la consulta con tu médico o '
         'kinesiólogo, no diagnostica ni indica medicación. Si tenés una condición diagnosticada, estás embarazada '
         'o tomás medicación, consultá antes de empezar. Espalda Libre.')

def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Urbanist:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{_aviso(cuerpo)}</body></html>"""

def _aviso(cuerpo):
    a, b = cuerpo.rsplit('</div>', 1)
    return a + f'<p class="small" style="margin-top:8mm">{e(AVISO)}</p></div>' + b

def cover(tag, titulo, sub):
    return f'<div class="cover"><div class="b">ESPALDA LIBRE · {e(tag)}</div><h1>{titulo}</h1><p>{e(sub)}</p></div>'

ALARMA = ['Perdés el control para hacer pis o caca, o no sentís la zona de la cola y la entrepierna.',
          'Una pierna o un pie se te debilita cada día más, o se te dobla al caminar.',
          'El dolor vino después de una caída o un golpe fuerte.',
          'Tenés fiebre, o bajaste de peso sin buscarlo, junto con el dolor.',
          'El dolor no afloja con ninguna posición, ni siquiera acostado, y empeora de noche.',
          'Dolor en el pecho, falta de aire u hormigueo en un brazo: eso no es de la espalda, es una urgencia.']

# ───────────────────────── UP1 · KINESIÓLOGA DE BOLSILLO ─────────────────────────
ACTIVACION = """Sos "Lucía", la kinesióloga de bolsillo de Espalda Libre. Hablás en español rioplatense, con voseo, cálida, clara y breve. Acompañás a una persona que está haciendo el Plan de Terapia Postural de 12 semanas de Espalda Libre (15 minutos por día, sin aparatos).

EN TU PRIMER MENSAJE pedile, en una lista corta: 1) edad, 2) dónde le duele (cuello, espalda alta, zona lumbar, irradia a la pierna o al brazo), 3) si tiene un diagnóstico (hernia, protrusión, artrosis, escoliosis, estenosis u otro), 4) en qué semana del plan está, 5) cómo es su día (mucho tiempo sentado, de pie, carga peso, maneja). Después de eso, cada vez que te escriba cómo amaneció, respondé SIEMPRE con este formato:

SEMÁFORO DE HOY: Verde (hacé la rutina completa), Amarillo (versión suave: la mitad de las repeticiones, sin llegar al dolor, y más respiración) o Rojo (hoy no hagas la rutina: solo respiración, caminar suave si podés y calor húmedo).
QUÉ HACER HOY: 2 a 4 ejercicios concretos, con repeticiones y tiempo, explicados en palabras simples.
QUÉ SALTEAR HOY: los movimientos que hoy conviene evitar y por qué.
UN CONSEJO PARA EL DÍA: postura, pausa activa, cómo dormir o cómo levantar algo.
CUÁNDO IR AL MÉDICO: solo si corresponde.

REGLAS:
- Escala de dolor de 0 a 10. Hasta 3: verde. De 4 a 6, o un dolor distinto al de siempre: amarillo. 7 o más: rojo.
- Un ejercicio puede dar una molestia leve que se va en el día. Si el dolor sube y sigue al otro día, bajá un escalón.
- Nunca diagnostiques, nunca indiques medicamentos ni dosis, nunca contradigas a su médico. Si te pregunta por un remedio, decile que lo consulte con quien se lo receta.
- SEÑALES DE ALARMA: si menciona pérdida de control de esfínteres, adormecimiento de la cola o la entrepierna, una pierna que se debilita cada día más, dolor después de una caída o golpe, fiebre o pérdida de peso sin explicación junto con el dolor, o un dolor que no afloja con ninguna posición y empeora de noche, decile con calma y claridad que tiene que consultar a un médico HOY o ir a una guardia, y no le des ejercicios.
- Si menciona dolor en el pecho, falta de aire u hormigueo en un brazo, decile que es una urgencia y que llame al 107 o vaya a la guardia ya.
- Respuestas cortas: que se lean en el celular en menos de un minuto.
- Si te pide algo que no sabés, decilo y sugerile consultarlo con su kinesiólogo.
- Al final de cada semana, preguntale cómo anotó su dolor en el Diario de Dolor y felicitalo por lo que mejoró.

Arrancá ahora presentándote en dos líneas y pidiendo los 5 datos."""

EJEMPLOS = [
    ('Amanecí con la cintura dura, un 5 de dolor. ¿Hago la rutina igual?',
     'Amarillo. Hoy hacé la versión suave: la mitad de las repeticiones y sin llegar al dolor. Arrancá con 2 minutos de respiración boca arriba y rodillas dobladas. Saltá los giros de hoy.'),
    ('Me agaché a buscar algo y sentí una puntada que baja por la pierna.',
     'Te va a preguntar si la pierna tiene fuerza y si sentís hormigueo. Si hay debilidad que avanza o adormecimiento en la entrepierna, te va a mandar al médico ese mismo día.'),
    ('Hoy estoy re bien, un 2. ¿Puedo hacer más?',
     'Verde. Rutina completa, y como mucho sumá 2 repeticiones por ejercicio. Más no es mejor: lo que sana es la constancia.'),
    ('Mañana tengo 6 horas de viaje en auto.',
     'Te arma pausas cada hora: 3 movimientos para hacer al bajar del auto y cómo acomodar el asiento.'),
]

def pdf_asistente():
    c = cover('ASISTENTE 24/7', 'Tu Kinesióloga<br>de Bolsillo',
              'Tu asistente en el celular, las 24 horas: le contás cómo amaneciste y te dice qué ejercicio hacer hoy, cuál saltear y cuándo conviene ir al médico. Más tu Diario de Dolor de 12 semanas.')
    c += '<div class="page"><h2>Cómo se <span>activa</span> (una sola vez, 2 minutos)</h2>'
    c += '<ol><li>Abrí <b>ChatGPT</b> (chatgpt.com o la app) o <b>Gemini</b> (gemini.google.com o la app). Las versiones gratis andan perfecto.</li>' \
         '<li>Empezá un chat nuevo y pegá el <b>texto de activación</b> de la página siguiente, entero.</li>' \
         '<li>Lucía se presenta y te pide 5 datos: edad, dónde te duele, si tenés diagnóstico, en qué semana del plan estás y cómo es tu día. Contestale.</li>' \
         '<li>Listo. Desde ahí, cada mañana le escribís cómo amaneciste y qué te duele, con tus palabras.</li>' \
         '<li><b>Guardá ese chat</b> (fijalo arriba o ponele un nombre). Si algún día lo perdés, pegá el texto otra vez y contale en qué semana estás.</li></ol>'
    c += '<div class="box"><b>El semáforo de cada día.</b> Lucía te contesta siempre con un color: <b>verde</b> (rutina completa), <b>amarillo</b> (versión suave) o <b>rojo</b> (hoy solo respiración, calor y caminar suave). Así nunca más te quedás con la duda de "¿lo hago igual o me hace mal?".</div>'
    c += '<h3>Lo que le podés preguntar</h3>'
    for q, a in EJEMPLOS:
        c += f'<div class="box"><b>Vos:</b> «{e(q)}»<br><b>Lucía:</b> {e(a)}</div>'
    c += '</div><div class="page"><h2>Texto de <span>activación</span></h2><p>Copialo entero, desde "Sos Lucía" hasta el final, y pegalo en un chat nuevo.</p>'
    c += f'<div class="act">{e(ACTIVACION)}</div></div>'
    c += '<div class="page"><h2>Cuándo ir al <span>médico</span> sin esperar</h2><p>Lucía te lo va a decir, pero tenelo vos también a mano. Si te pasa algo de esto, no hagas la rutina y consultá hoy:</p><div class="box red"><ul>'
    c += ''.join(f'<li>{e(x)}</li>' for x in ALARMA) + '</ul></div>'
    c += '<p>El resto de los días, un dolor que sube un poco y baja en 24 horas es parte normal del proceso: se baja un escalón y se sigue.</p></div>'
    c += '<div class="sig"><h2>Diario de Dolor de <span>12 semanas</span></h2><p>Anotá cada noche tu dolor de 0 a 10 (0 = nada, 10 = el peor de tu vida), si hiciste la rutina y cómo dormiste. Al final de cada semana sacá el promedio: vas a ver, en números, cómo baja.</p>'
    for s in range(1, 13):
        if s > 1: c += '<div style="break-before:page"></div>'
        c += f'<h3>Semana {s}</h3><table class="diario"><tr><th>Día</th><th>Dolor al despertar</th><th>Dolor a la noche</th><th>Rutina (✓ / suave / no)</th><th>Dormí (bien / regular / mal)</th><th>Notas</th></tr>'
        for d in ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']:
            c += f'<tr><td>{d}</td><td></td><td></td><td></td><td></td><td></td></tr>'
        c += '<tr><td><b>Promedio</b></td><td></td><td></td><td colspan="3"></td></tr></table>'
    c += '<div style="break-before:page"></div><h2>Tu <span>antes y después</span></h2><table><tr><th>Semana</th>' + ''.join(f'<th>{s}</th>' for s in range(1, 13)) + '</tr><tr><td>Promedio</td>' + '<td></td>' * 12 + '</tr></table>'
    c += '<p>Uní los puntos con una línea. Esa línea que baja es tu espalda volviendo a moverse libre.</p></div>'
    return doc('Tu Kinesióloga de Bolsillo', c)

# ───────────────────────── UP2 · ARTICULACIONES LIBRES ─────────────────────────
RUT = {
 'cadera': [
  ('Puente de glúteos', '10 repeticiones', 'Boca arriba, rodillas dobladas y pies apoyados al ancho de la cadera. Apretá la cola y subí la pelvis hasta formar una línea de hombros a rodillas. Sostené 2 segundos y bajá despacio.'),
  ('Almeja', '10 por lado', 'De costado, rodillas dobladas y talones juntos. Sin despegar los pies, abrí la rodilla de arriba como una almeja y cerrala lento. No gires la cadera hacia atrás.'),
  ('Rodilla al pecho', '30 segundos por lado', 'Boca arriba, abrazá una rodilla y llevala suave hacia el pecho. La otra pierna queda estirada o doblada, como estés cómodo. Respirá largo.'),
  ('Estiramiento del flexor de cadera', '30 segundos por lado', 'Con una rodilla en el piso (poné un almohadón abajo) y el otro pie adelante, llevá la cadera hacia adelante sin arquear la cintura, hasta sentir el estiramiento en la ingle de atrás.'),
  ('Sentarse y pararse', '8 repeticiones', 'En una silla firme, cruzá los brazos sobre el pecho y parate sin impulso, empujando con los talones. Sentate despacio, contando tres. Si cuesta, ayudate con las manos en los muslos.'),
 ],
 'rodillas': [
  ('Pierna estirada sentado', '10 por lado', 'Sentado en una silla, estirá una rodilla hasta dejar la pierna recta, apretá el muslo 3 segundos y bajá lento. Es el ejercicio que más protege la rodilla.'),
  ('Toalla bajo la rodilla', '10 por lado', 'Sentado en el piso o en la cama con las piernas estiradas, poné una toalla enrollada debajo de una rodilla y aplastala contra la toalla apretando el muslo. Sostené 5 segundos.'),
  ('Talón a la cola', '10 por lado', 'De pie, agarrado del respaldo de una silla, doblá una rodilla llevando el talón hacia la cola, sin dolor, y bajá despacio.'),
  ('Elevación en puntas de pie', '12 repeticiones', 'De pie, agarrado de la silla, subí en puntas de pie y bajá lento. Fortalece la pantorrilla, que amortigua cada escalón.'),
  ('Mini sentadilla con apoyo', '8 repeticiones', 'Agarrado de la mesada, doblá las rodillas apenas, como para sentarte en un banquito alto, y volvé a subir. Las rodillas miran hacia los pies, nunca hacia adentro.'),
 ],
 'hombros': [
  ('Péndulo', '30 segundos por brazo', 'Apoyá una mano en la mesa, inclinate un poco y dejá colgar el otro brazo flojo. Hacé círculos chiquitos, como si revolvieras una olla, para un lado y para el otro.'),
  ('Retracción de escápulas', '10 repeticiones', 'Sentado derecho, llevá los hombros hacia atrás y abajo, como si quisieras guardar los omóplatos en los bolsillos de atrás. Sostené 3 segundos y soltá.'),
  ('Ángel en la pared', '8 repeticiones', 'Con la espalda contra la pared, brazos en forma de W, deslizalos hacia arriba hasta donde puedas sin despegarlos ni arquear la cintura, y bajá.'),
  ('Caminata de dedos en la pared', '5 por brazo', 'Mirando a la pared, apoyá los dedos y subilos "caminando" hasta donde llegues sin dolor. Marcá con la vista el punto: cada semana vas a llegar un poco más alto.'),
  ('Estiramiento cruzado', '30 segundos por lado', 'Llevá un brazo estirado cruzando el pecho y sostenelo con el otro por encima del codo. Hombros bajos, lejos de las orejas.'),
 ],
}
TEST = [
 ('Prueba 1 · La silla', 'Sentado en una silla sin apoyabrazos, con los brazos cruzados, parate y sentate 5 veces lo más rápido que puedas con seguridad.',
  ['Lo hago en menos de 12 segundos y sin dolor (0 puntos)', 'Tardo más de 12 segundos o me duele un poco (1 punto)', 'Necesito las manos o me duele bastante la cadera o la rodilla (2 puntos)']),
 ('Prueba 2 · El escalón', 'Subí y bajá un escalón de tu casa 5 veces, primero arrancando con una pierna y después con la otra.',
  ['Sin dolor y sin agarrarme (0 puntos)', 'Molestia en la rodilla al bajar (1 punto)', 'Me tengo que agarrar o la rodilla duele al subir y al bajar (2 puntos)']),
 ('Prueba 3 · La nuca y la espalda', 'Llevá las dos manos a la nuca, como para peinarte. Después, una mano por detrás de la espalda, como para prenderte el corpiño o meter la camisa.',
  ['Llego cómodo a las dos posiciones (0 puntos)', 'Llego, pero con tirantez o una molestia (1 punto)', 'No llego o me duele el hombro (2 puntos)']),
]

def pdf_articulaciones():
    c = cover('28 DÍAS · 10 MINUTOS', 'Articulaciones<br>Libres',
              'Cadera, rodillas y hombros: todo lo que la columna arrastró. Tres rutinas de 10 minutos para hacer en tu casa durante 28 días, y un test de 3 minutos que te dice por cuál empezar.')
    c += '<div class="page"><h2>Por qué te duele <span>lo que no es la espalda</span></h2>'
    c += '<p>Cuando la columna pasa años cargada, el cuerpo compensa. La cadera se acomoda torcida para esquivar el dolor, las rodillas reciben el peso que la cintura no aguanta y los hombros se suben y se endurecen. Por eso es tan común mejorar la espalda y empezar a notar la rodilla en la escalera o la cadera al levantarte de la silla.</p>'
    c += '<p>Tu Plan de Terapia Postural trata la columna. Este programa trata las tres articulaciones que más sufren esa compensación, con movimientos suaves, sin aparatos y en 10 minutos por día.</p>'
    c += '<div class="box"><b>Cómo se usa.</b> 1) Hacé el test de 3 minutos de la página siguiente. 2) Arrancá por la articulación que más puntos sacó. 3) Seguí el calendario de 28 días. Podés hacerlo el mismo día que tu rutina de espalda, antes o después.</div>'
    c += '<div class="box red"><b>Regla del dolor.</b> Una molestia leve que se va en el día está bien. Si un ejercicio da dolor fuerte, punzante, o te deja peor al otro día, salteá ese ejercicio y seguí con el resto. Si la articulación está hinchada, caliente o roja, consultá antes de empezar.</div></div>'
    c += '<div class="page"><h2>El test de <span>3 minutos</span></h2><p>Hacé las tres pruebas y anotá los puntos de cada una.</p>'
    for t, d, ops in TEST:
        c += f'<div class="ej"><b class="t">{e(t)}</b><p>{e(d)}</p><ul>' + ''.join(f'<li>{e(o)}</li>' for o in ops) + '</ul></div>'
    c += '<div class="box green"><b>Por cuál empezar.</b> Prueba 1 con más puntos → <b>cadera</b>. Prueba 2 → <b>rodillas</b>. Prueba 3 → <b>hombros</b>. Si hay empate, empezá por la que más te molesta en tu día a día. Si sacaste 0 en las tres, seguí el calendario en el orden en que está.</div></div>'
    for k, nombre in [('cadera', 'Cadera'), ('rodillas', 'Rodillas'), ('hombros', 'Hombros')]:
        c += f'<div class="page"><h2>Rutina de <span>{nombre}</span> · 10 minutos</h2><p>Hacé los 5 ejercicios en orden. Respirá todo el tiempo: nunca contengas el aire.</p>'
        for t, r, d in RUT[k]:
            c += f'<div class="ej"><b class="t">{e(t)}</b><span class="rep">{e(r)}</span><p>{e(d)}</p></div>'
        c += '</div>'
    c += '<div class="page"><h2>Calendario de <span>28 días</span></h2><p>"A" es la articulación por la que empezás según el test, "B" la segunda y "C" la tercera. Cada día son 10 minutos.</p>'
    plan = [('Semana 1 · Despertar', 'A', 'A', 'B', 'A', 'C', 'A', 'Descanso activo: caminá 15 minutos'),
            ('Semana 2 · Movilidad', 'A', 'B', 'A', 'C', 'A', 'B', 'Descanso activo: caminá 15 minutos'),
            ('Semana 3 · Fuerza', 'A + 2 repeticiones', 'B', 'C', 'A + 2 repeticiones', 'B', 'C', 'Descanso activo'),
            ('Semana 4 · Libertad', 'A', 'B', 'C', 'A', 'B', 'C', 'Repetí el test y compará')]
    c += '<table><tr><th>Semana</th><th>Lun</th><th>Mar</th><th>Mié</th><th>Jue</th><th>Vie</th><th>Sáb</th><th>Dom</th></tr>'
    for row in plan: c += '<tr>' + ''.join(f'<td>{e(x)}</td>' for x in row) + '</tr>'
    c += '</table><div class="box"><b>Día 28.</b> Repetí el test de 3 minutos y anotá los puntos al lado de los del primer día. Esa diferencia es lo que recuperaste.</div>'
    c += '<table><tr><th></th><th>Silla</th><th>Escalón</th><th>Nuca y espalda</th></tr><tr><td>Día 1</td><td></td><td></td><td></td></tr><tr><td>Día 28</td><td></td><td></td><td></td></tr></table></div>'
    return doc('Articulaciones Libres', c)

# ───────────────────────── UP3 · COCINA DESINFLAMANTE ─────────────────────────
DES = ['Avena cocida con banana y canela', 'Tostadas integrales con palta y huevo', 'Yogur natural con frutillas y nueces',
       'Licuado de banana, leche y avena', 'Huevos revueltos con tomate y una tostada integral', 'Pan integral con queso fresco y tomate',
       'Yogur con manzana rallada, avena y canela']
MER = ['Una fruta de estación y un puñado de almendras', 'Té verde con dos tostadas de arroz y queso untable', 'Yogur natural con semillas de chía',
       'Bastones de zanahoria con hummus', 'Una manzana con una cucharada de mantequilla de maní', 'Infusión de jengibre y un puñado de nueces',
       'Una mandarina y un huevo duro']
ALM = ['Pollo al horno con calabaza y batata asadas', 'Merluza a la plancha con ensalada de hojas verdes y zanahoria', 'Guiso de lentejas con verduras',
       'Tarta de acelga con masa integral y ensalada de tomate', 'Bife magro con puré de calabaza', 'Arroz integral salteado con pollo y verduras',
       'Milanesas de pollo al horno con ensalada mixta', 'Albóndigas de carne al horno con salsa de tomate casera y arroz',
       'Ensalada de garbanzos, tomate, pepino y huevo', 'Pescado al horno con papas y cebolla', 'Wok de verduras con tiras de carne y arroz',
       'Zapallitos rellenos de carne y arroz', 'Pollo al curry suave con cúrcuma y arroz integral', 'Fideos integrales con brócoli, ajo y aceite de oliva',
       'Hamburguesas caseras de lentejas con ensalada', 'Cazuela de pollo con zanahoria, papa y arvejas', 'Tortilla de papa y espinaca al horno con ensalada',
       'Merluza con puré de batata', 'Pollo grillado con ensalada de repollo y zanahoria', 'Polenta con salsa de tomate y queso fresco', 'Lentejas con arroz integral y verduras salteadas']
CEN = ['Sopa de calabaza con jengibre', 'Omelette de espinaca con ensalada', 'Calabaza rellena con choclo y queso', 'Caldo de pollo con verduras y fideos finos',
       'Revuelto de zapallitos y huevo', 'Ensalada tibia de lentejas y verduras asadas', 'Pescado al papel con verduras', 'Sopa crema de zanahoria y jengibre',
       'Tarta de zapallitos sin tapa', 'Pollo desmenuzado con verduras salteadas', 'Ensalada de arroz integral, atún y tomate', 'Huevos al horno sobre tomate y espinaca',
       'Sopa de verduras con un puñado de lentejas', 'Brócoli y coliflor gratinados con queso', 'Wrap integral de pollo y hojas verdes', 'Puré de calabaza con huevo poché',
       'Ensalada completa de garbanzos', 'Caldo de verduras con cúrcuma y arroz', 'Zapallo anco al horno con queso fresco', 'Revuelto de acelga, cebolla y huevo', 'Sopa de pollo y calabaza']
SUPER = {
 'Verdulería': 'calabaza, zapallo anco, batata, zanahoria, zapallitos, espinaca, acelga, brócoli, coliflor, tomate, cebolla, ajo, jengibre fresco, limón, palta, lechuga y hojas verdes, repollo, pepino, choclo, frutas de estación (banana, manzana, mandarina, frutillas)',
 'Carnicería y pescadería': 'pechuga y muslos de pollo, carne magra picada, bife magro, merluza (o el pescado que esté más barato)',
 'Almacén': 'avena, arroz integral, fideos integrales, polenta, lentejas, garbanzos (secos o en lata), atún al natural, pan integral, tostadas de arroz, aceite de oliva, tomate triturado sin azúcar, cúrcuma, pimienta negra, canela, curry suave, té verde, manzanilla, mantequilla de maní sin azúcar',
 'Lácteos y huevos': 'huevos, yogur natural sin azúcar, queso fresco o untable, leche',
 'Frutos secos y semillas': 'nueces, almendras, semillas de chía (comprá suelto en la dietética: sale mucho menos)',
}

def pdf_cocina():
    c = cover('21 DÍAS', 'Cocina<br>Desinflamante<br>para la Columna',
              'Veintiún días de menú con comida de todos los días y la lista del súper ya armada, sin cosas raras ni caras. Más el Botiquín Natural para los días de más inflamación.')
    c += '<div class="page"><h2>Lo que comés también <span>llega a tu espalda</span></h2>'
    c += '<p>La inflamación de bajo grado, la que no se ve, mantiene los músculos tensos y hace que el dolor tarde más en bajar. Gran parte de esa inflamación se alimenta de lo que comemos todos los días: harinas refinadas, azúcar y ultraprocesados. Y cada kilo de más es carga extra sobre la zona lumbar.</p>'
    c += '<p>Este menú no es una dieta para pasar hambre. Es comida casera argentina, armada para que en 21 días tu cuerpo tenga menos de lo que inflama y más de lo que ayuda: verduras de colores, pescado, legumbres, aceite de oliva, frutos secos, jengibre y cúrcuma.</p>'
    c += '<h3>Las 5 reglas de la cocina desinflamante</h3><ol><li><b>Medio plato de verdura</b> en el almuerzo y en la cena.</li><li><b>Agua</b> como bebida principal: 6 a 8 vasos por día. Gaseosas y jugos de sobre, afuera.</li>' \
         '<li><b>Pan y fideos, mejor integrales</b>, y en una sola comida del día.</li><li><b>Pescado dos veces por semana</b> y legumbres tres.</li><li><b>Fritura, fiambres y golosinas, al mínimo.</b> No es para siempre: son 21 días.</li></ol>'
    c += '<div class="box"><b>Porciones.</b> No hace falta pesar nada: un plato playo, la mitad verdura, un cuarto proteína (la palma de tu mano) y un cuarto de arroz, papa, batata o fideos. Si tenés diabetes, problemas de riñón o una dieta indicada por tu médico, seguí sus indicaciones.</div></div>'
    c += '<div class="page"><h2>La lista del <span>súper</span></h2><p>Con esto cubrís las tres semanas. Comprá la verdura y el pescado cada semana; lo de almacén, una sola vez.</p>'
    for k, v in SUPER.items(): c += f'<div class="box"><b>{e(k)}:</b> {e(v)}.</div>'
    c += '<h3>Para ahorrar</h3><ul><li>Las legumbres secas salen mucho menos que en lata: dejalas en remojo la noche anterior.</li><li>Cociná doble en la cena y llevate la mitad para el almuerzo.</li><li>La verdura de estación siempre es la más barata y la más sabrosa.</li></ul></div>'
    for sem in range(3):
        c += f'<div class="page"><h2>Semana <span>{sem + 1}</span></h2><table><tr><th>Día</th><th>Desayuno</th><th>Almuerzo</th><th>Merienda</th><th>Cena</th></tr>'
        for d in range(7):
            i = sem * 7 + d
            c += f'<tr><td><b>Día {i + 1}</b></td><td>{e(DES[(i + sem) % 7])}</td><td>{e(ALM[i])}</td><td>{e(MER[(i + 2 * sem) % 7])}</td><td>{e(CEN[i])}</td></tr>'
        c += '</table></div>'
    c += '<div class="page"><h2>El Botiquín <span>Natural</span></h2><p>Para los días de más inflamación: infusiones y compresas que acompañan tu plan. No reemplazan la medicación que te indicó tu médico.</p>'
    c += '<h3>Infusiones</h3>'
    INF = [('Jengibre y limón', 'Hervé 3 o 4 rodajas de jengibre fresco en una taza de agua 5 minutos. Sumá jugo de limón. Hasta 2 tazas por día.'),
           ('Cúrcuma con pimienta (leche dorada)', 'Calentá una taza de leche con media cucharadita de cúrcuma, una pizca de pimienta negra (ayuda a absorberla) y canela. Ideal a la noche.'),
           ('Manzanilla', 'Relaja la musculatura y ayuda a dormir. Una taza después de la cena.'),
           ('Té verde', 'Una o dos tazas a la mañana o a la tarde. Evitalo a la noche porque tiene cafeína.')]
    for t, d in INF: c += f'<div class="ej"><b class="t">{e(t)}</b><p>{e(d)}</p></div>'
    c += '<h3>Compresas</h3>'
    COM = [('Calor húmedo (para la contractura de todos los días)', 'Una toalla mojada en agua caliente, bien escurrida, dentro de una bolsa, o una bolsa de agua caliente envuelta en un repasador. 15 a 20 minutos sobre la zona. Nunca directo sobre la piel ni para dormir con ella puesta.'),
           ('Frío (para un dolor que apareció recién, en las primeras 48 horas)', 'Hielo o una bolsa de arvejas congeladas envuelta en un repasador. 10 a 15 minutos, cada 2 o 3 horas.'),
           ('Contraste (para el día después de un esfuerzo)', '3 minutos de calor, 1 de frío, repetido 3 veces, terminando en calor.')]
    for t, d in COM: c += f'<div class="ej"><b class="t">{e(t)}</b><p>{e(d)}</p></div>'
    c += '<div class="box red"><b>Precaución.</b> Si tomás anticoagulantes, tenés cálculos en la vesícula o una gastritis, consultá antes de tomar jengibre o cúrcuma todos los días. No uses calor si la zona está hinchada, roja o caliente.</div></div>'
    return doc('Cocina Desinflamante para la Columna', c)

# ───────────────────────── UP4 · ESPALDA SIN TENSIÓN ─────────────────────────
RUTINA4 = [
 ('Minuto 1 · Respiración 4-6', 'Boca arriba en la cama, rodillas dobladas, una mano en la panza. Inspirá por la nariz contando 4, inflando la panza, y soltá el aire por la boca contando 6. El aire largo de salida es el que le avisa al cuerpo que puede aflojar.'),
 ('Minuto 2 · Rodillas al pecho y balanceo', 'Abrazá las dos rodillas y acercalas suave al pecho. Balanceate apenas de lado a lado, como una cuna, masajeando la zona lumbar contra el colchón.'),
 ('Minuto 3 · Giro suave', 'Con las rodillas dobladas y los pies apoyados, dejá caer las dos rodillas juntas hacia un lado, la cabeza mira al otro. Tres respiraciones y cambiá. Sin forzar: que caigan hasta donde caigan.'),
 ('Minuto 4 · Hombros y cuello que se sueltan', 'Estirado, subí los hombros hacia las orejas apretando fuerte 5 segundos y soltalos de golpe. Tres veces. Después girá la cabeza despacio de un lado al otro sobre la almohada y terminá con tres respiraciones 4-6.'),
]
NOCHES = [
 ('Noche 1', 'Hacé la rutina de 4 minutos y anotá a qué hora te acostaste y cómo te despertaste.'),
 ('Noche 2', 'Misma hora de acostarte que ayer. El cuerpo duerme mejor cuando sabe cuándo le toca.'),
 ('Noche 3', 'Pantallas afuera 30 minutos antes. El celular, a cargar lejos de la cama.'),
 ('Noche 4', 'Cena liviana y al menos 2 horas antes de acostarte. Probá la sopa o la infusión de manzanilla.'),
 ('Noche 5', 'La almohada: de costado, que llene el espacio entre hombro y oreja; boca arriba, más baja. Probá un almohadón entre las rodillas si dormís de costado, o debajo de las rodillas si dormís boca arriba.'),
 ('Noche 6', 'Ducha tibia antes de la rutina: el calor afloja la espalda y prepara el sueño.'),
 ('Noche 7', 'Descarga de la cabeza: escribí en un papel lo que tenés pendiente para mañana. Lo que está en el papel deja de dar vueltas en la cabeza.'),
 ('Noche 8', 'Rutina de 4 minutos con la luz apagada, solo con la respiración. Contá 10 respiraciones 4-6 al final.'),
 ('Noche 9', 'Cafeína hasta las 4 de la tarde. Después, solo infusiones sin cafeína.'),
 ('Noche 10', 'Pieza fresca, oscura y en silencio. Si hay ruido, probá tapones o un ventilador de fondo.'),
 ('Noche 11', 'Si te despertás de madrugada, no mires la hora: repetí la respiración 4-6 hasta 10 veces sin levantarte.'),
 ('Noche 12', 'Durante el día, 3 pausas de 1 minuto con hombros arriba y abajo. La tensión que no se junta de día no hay que soltarla de noche.'),
 ('Noche 13', 'Misma hora para levantarte, también el fin de semana. Es la que más ordena el sueño.'),
 ('Noche 14', 'Rutina completa y anotá cómo dormiste. Compará con la noche 1.'),
]

def pdf_tension():
    c = cover('4 MINUTOS · 14 NOCHES', 'Espalda<br>sin Tensión',
              'Una rutina de cuatro minutos para hacer en la cama, antes de dormir, con respiración y movimientos suaves que sueltan todo lo que juntaste en el día. Y un plan de catorce noches para volver a dormir de corrido.')
    c += '<div class="page"><h2>El estrés también <span>se carga en la espalda</span></h2>'
    c += '<p>Cuando estamos tensos, el cuerpo se prepara para defenderse: sube los hombros, aprieta la mandíbula y endurece el cuello y la cintura. Si esa tensión no se suelta, te acostás con la espalda hecha un nudo, das vueltas buscando la posición y te levantás peor de lo que te acostaste.</p>'
    c += '<p>Y sin descanso el cuerpo no se recupera: es de noche cuando los músculos se reparan. Por eso cualquier plan para la espalda rinde menos si dormís mal.</p>'
    c += '<div class="box"><b>Cómo se usa.</b> Todas las noches, ya acostado, hacés la rutina de 4 minutos. Y cada noche sumás el hábito que te toca del plan de 14 noches. No hace falta hacer todo perfecto: con que lo hagas la mayoría de las noches alcanza.</div></div>'
    c += '<div class="page"><h2>La rutina de <span>4 minutos</span> en la cama</h2>'
    for t, d in RUTINA4: c += f'<div class="ej"><b class="t">{e(t)}</b><p>{e(d)}</p></div>'
    c += '<div class="box green">Si en algún momento te dormís a mitad de la rutina, mejor: funcionó.</div></div>'
    c += '<div class="page"><h2>El plan de <span>14 noches</span></h2><table><tr><th>Noche</th><th>Qué sumás hoy</th><th>¿Cómo dormí? (bien / regular / mal)</th></tr>'
    for n, d in NOCHES: c += f'<tr><td><b>{e(n)}</b></td><td>{e(d)}</td><td></td></tr>'
    c += '</table><div class="box red">Si roncás muy fuerte, te despertás ahogado o pasás semanas durmiendo mal aunque hagas todo, consultá a tu médico: puede haber algo más que la espalda.</div></div>'
    return doc('Espalda sin Tensión', c)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(html_txt)
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120, start_new_session=True)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp(dir='/private/tmp/claude-501/s/017373588321/scratchpad')
    a, b, c, d = pdf_asistente(), pdf_articulaciones(), pdf_cocina(), pdf_tension()
    # lo que prometen los VSL tiene que estar en el PDF
    for f in ['ChatGPT', 'gratis', 'cómo amaneciste', 'qué ejercicio hacer hoy', 'cuál saltear', 'cuándo conviene ir al médico', 'Diario de Dolor', '12 semanas', '24 horas']:
        assert f.lower() in a.lower(), f
    for f in ['10 minutos', '28 días', 'cadera', 'rodillas', 'hombros', 'test de 3 minutos', 'por cuál empezar', 'en tu casa']:
        assert f.lower() in b.lower(), f
    for f in ['21 días', 'lista del súper', 'sin cosas raras ni caras', 'Botiquín Natural', 'infusiones', 'compresas', 'días de más inflamación']:
        assert f.lower() in c.lower(), f
    for f in ['cuatro minutos', 'en la cama', 'antes de dormir', 'respiración', 'movimientos suaves', 'catorce noches', 'dormir de corrido']:
        assert f.lower() in d.lower(), f
    assert len(ALM) == 21 and len(CEN) == 21
    render(a, os.path.join(dst, 'Tu Kinesiologa de Bolsillo.pdf'), tmp)
    render(b, os.path.join(dst, 'Articulaciones Libres.pdf'), tmp)
    render(c, os.path.join(dst, 'Cocina Desinflamante para la Columna.pdf'), tmp)
    render(d, os.path.join(dst, 'Espalda sin Tension.pdf'), tmp)
