# -*- coding: utf-8 -*-
import re, sys

SRC = '/private/tmp/claude-501/s/584404476331/scratchpad/juli/quiz_original.html'
OUT = '/private/tmp/claude-501/s/584404476331/scratchpad/juli/quiz_latam.html'
d = open(SRC, encoding='utf-8').read()

# ───── 1. fuera el pie legal del competidor (datos de OTRA empresa real) ─────
i = d.find('<!-- ===== ORIGIN')
j = d.find('<!-- ===== fin pie legal ===== -->')
assert i > 0 and j > i, 'no encontre el pie legal'
PIE = '''<!-- ===== pie legal · reemplazar por el bloque legal de la tienda ===== -->
<style>
.oe-legal{font-family:inherit;font-size:11px;line-height:1.6;color:#8a8a8a;text-align:center;padding:40px 16px 26px;max-width:640px;margin:0 auto}
.oe-legal a,.oe-legal span.lk{color:#8a8a8a;text-decoration:underline}
</style>
<div class="oe-legal">
Al realizar tu compra aceptas los <span class="lk">T&eacute;rminos y condiciones</span>, la <span class="lk">Pol&iacute;tica de privacidad</span> y la <span class="lk">Pol&iacute;tica de reembolso</span>.<br>
Pago procesado de forma segura. Producto digital: la entrega es inmediata por correo.<br>
Este contenido tiene fines informativos y educativos. Los resultados dependen de cada persona y no reemplazan la consulta con un profesional de la salud.
</div>
'''
d = d[:i] + PIE + d[j + len('<!-- ===== fin pie legal ===== -->'):]

# el decodificador de mails de Cloudflare ya no hace falta
d = d.replace('<script data-cfasync="false" src="/cdn-cgi/scripts/5c5dd728/cloudflare-static/email-decode.min.js"></script>', '')

# ───── 2. pares de localizacion (cada uno con su assert) ─────
PARES = [
 # idioma del documento
 ('<html lang="es-AR">', '<html lang="es-419">'),
 ('/* ========= Reset de Cortisol · quiz AR ========= */',
  '/* ========= Reset de Cortisol · quiz LATAM (espanol neutro) ========= */'),

 # ── voseo: preguntas ──
 ('Elegí tu género', 'Elige tu género'),
 ('¿Cuántos años tenés?', '¿Cuántos años tienes?'),
 ('¿Cuánto medís?', '¿Cuánto mides?'),
 ('¿Cuánto pesás hoy?', '¿Cuánto pesas hoy?'),
 ('¿Cuánto conocés la dieta', '¿Cuánto conoces la dieta'),
 ('describe mejor dónde vivís?', 'describe mejor dónde vives?'),
 ('¿Cómo te llamás?', '¿Cómo te llamas?'),
 ('¿Qué talle de ropa usás normalmente?', '¿Qué talla de ropa usas normalmente?'),
 ('¿Qué talle de ropa querés usar?', '¿Qué talla de ropa quieres usar?'),
 ('¿Cómo describirías cómo cocinás?', '¿Cómo describirías tu forma de cocinar?'),
 ('¿Qué carnes preferís?', '¿Qué carnes prefieres?'),
 ('¿Tenés alguna alergia o intolerancia?', '¿Tienes alguna alergia o intolerancia?'),
 ('¿Cuántos vasos de agua tomás por día?', '¿Cuántos vasos de agua tomas al día?'),
 ('¿Comés más o menos a la misma hora todos los días?', '¿Comes más o menos a la misma hora todos los días?'),
 ('¿Tomás alguna medicación?', '¿Tomas alguna medicación?'),
 ('¿Tenés alguna restricción en la comida?', '¿Tienes alguna restricción en la comida?'),
 ('¿Tenés riesgo de alguna de estas cosas?', '¿Tienes riesgo de alguna de estas cosas?'),
 ('¿Tenés alguna limitación para moverte?', '¿Tienes alguna limitación para moverte?'),
 ('¿Necesitás ayuda para hacer tus actividades de todos los días?', '¿Necesitas ayuda para hacer tus actividades de todos los días?'),
 ('¿Extrañás alguna actividad que te encantaba y ya no podés hacer?', '¿Extrañas alguna actividad que te encantaba y ya no puedes hacer?'),
 ('¿Pensás hacer la dieta solo/a?', '¿Piensas hacer la dieta solo/a?'),
 ('¿Tenés problemas importantes de espalda?', '¿Tienes problemas importantes de espalda?'),
 ('¿Comés de más cuando estás con estrés', '¿Comes de más cuando estás con estrés'),
 ('¿pasás la mayor parte del día de pie o sentado/a?', '¿pasas la mayor parte del día de pie o sentado/a?'),

 # ── voseo: placas y mensajes ──
 ('¡Acabás de ponerte tu primer objetivo! Lo podés cambiar cuando quieras.',
  '¡Acabas de ponerte tu primer objetivo! Lo puedes cambiar cuando quieras.'),
 ('Armamos un plan base para vos. Ahora vamos a ajustarlo. Tomate tu tiempo para responder',
  'Armamos un plan base para ti. Ahora vamos a ajustarlo. Tómate tu tiempo para responder'),
 ('así que podés comer cosas ricas', 'así que puedes comer cosas ricas'),
 ('Contanos un poco de tu salud para personalizarlo todavía más.',
  'Cuéntanos un poco de tu salud para personalizarlo todavía más.'),
 ('Acordate: no se trata del número de la balanza, sino de ser una versión mejor y más sana de vos. ¡Vos podés! 💪',
  'Recuerda: no se trata del número de la balanza, sino de ser una versión mejor y más sana de ti. ¡Tú puedes! 💪'),
 ('¡Apuntá alto y sentite orgullosa/o de cada pequeño logro!',
  '¡Apunta alto y siéntete orgullosa/o de cada pequeño logro!'),
 ('Así puede cambiar tu cara cuando bajás de peso', 'Así puede cambiar tu cara cuando bajas de peso'),
 ('Para avanzar, contanos:', 'Para avanzar, cuéntanos:'),
 ('Elegí por lo menos 5', 'Elige al menos 5'),
 ('personas como vos y no es una garantía', 'personas como tú y no es una garantía'),
 ('Puede que tu cuerpo todavía no esté como querés', 'Puede que tu cuerpo todavía no esté como quieres'),
 ('¡Estás en muy buena forma! Seguí así', '¡Estás en muy buena forma! Sigue así'),
 ('Si en los primeros 7 días sentís que no es para vos', 'Si en los primeros 7 días sientes que no es para ti'),
 ('¡Raspá y ahorrá en tu plan!', '¡Raspa y ahorra en tu plan!'),
 ('Raspá con el dedo para descubrir tu regalo', 'Raspa con el dedo para descubrir tu regalo'),
 ("fillText('RASPÁ ACÁ',140,146)", "fillText('RASPA AQUÍ',140,146)"),

 # ── voseo: errores de formulario ──
 ('Ingresá una altura entre 120 y 230 cm', 'Ingresa una altura entre 120 y 230 cm'),
 ('Marcá la casilla para continuar', 'Marca la casilla para continuar'),
 ('Ingresá un peso entre 35 y 300 kg', 'Ingresa un peso entre 35 y 300 kg'),
 ('Ingresá tu peso ideal', 'Ingresa tu peso ideal'),
 ('Escribí tu nombre', 'Escribe tu nombre'),
 ('Por tu seguridad, elegí un objetivo de ', 'Por tu seguridad, elige un objetivo de '),

 # ── voseo: FAQ y oferta ──
 ('Apenas pagás, te llega un mail con el acceso a tu plan. Lo abrís desde el celular o la compu.',
  'Apenas pagas, te llega un correo con el acceso a tu plan. Lo abres desde el celular o la computadora.'),
 ('Sí. Pagás una sola vez y el plan es tuyo.', 'Sí. Pagas una sola vez y el plan es tuyo.'),

 # ── lexico rioplatense ──
 ("['☕','Solo café, mate o té']", "['☕','Solo café o té']"),
 ("['🥑','Palta']", "['🥑','Aguacate']"),
 ("['🧈','Manteca']", "['🧈','Mantequilla']"),
 ("['🥓','Panceta']", "['🥓','Tocino']"),
 ("['🐄','Carne vacuna']", "['🐄','Carne de res']"),
 ("['🌾','Gluten (TACC)']", "['🌾','Gluten']"),
 ('<div class="k">Zona a trabajar</div><div class="v">Panza</div>',
  '<div class="k">Zona a trabajar</div><div class="v">Abdomen</div>'),
 ('Recetas simples con ingredientes del súper', 'Recetas simples con ingredientes del supermercado'),
 ('reducir el volumen de los cachetes y la papada', 'reducir el volumen de las mejillas y la papada'),
 ("o:['Flexible','De 9 a 18','Por turnos'", "o:['Flexible','Horario de oficina','Por turnos'"),
 ('bajaron por lo menos un talle', 'bajaron por lo menos una talla'),
 ('me hizo bajar un talle y volver a entrar en mis jeans de antes', 'me hizo bajar una talla y volver a entrar en mis jeans de antes'),
 ('Con mi mujer nos encanta el plan.', 'Con mi esposa nos encanta el plan.', 2),
 ('Arranqué con el Reset de Cortisol y mi mayor logro', 'Empecé con el Reset de Cortisol y mi mayor logro'),
 ('Por ahora, todo bárbaro.', 'Por ahora, todo excelente.'),
 (" y pico", " y tantos", 4),

 # ── testimonios: nombres y ciudades de LATAM ──
 ("{t:'Jorge bajó 34 kg',n:'Jorge',c:'Córdoba, Argentina'", "{t:'Andrés bajó 34 kg',n:'Andrés',c:'Bogotá, Colombia'"),
 ("{t:'Romina bajó 25 kg',n:'Romina',c:'Rosario, Argentina'", "{t:'Marcela bajó 25 kg',n:'Marcela',c:'Guadalajara, México'"),
 ("rev('Nicole','Mar del Plata',", "rev('Daniela','Monterrey',"),
 ("rev('Juan','La Plata',", "rev('Carlos','Lima',"),
 ("['Jésica','Buenos Aires',", "['Paola','Ciudad de México',"),
 ("['Tamara','Neuquén',", "['Verónica','Santiago',"),
 ("['Juan','La Plata',", "['Carlos','Lima',"),
 ("rev('Mercedes','CABA',", "rev('Patricia','Quito',"),
 ("rev('Ricardo','Mendoza',", "rev('Ricardo','Medellín',"),
 ("rev('Irene','Salta',", "rev('Elena','Guayaquil',"),
 ("rev('Gustavo','Tucumán',", "rev('Gustavo','Puebla',"),
]

for par in PARES:
    viejo, nuevo = par[0], par[1]
    esperado = par[2] if len(par) > 2 else 1
    n = d.count(viejo)
    assert n == esperado, 'par con %d apariciones (esperaba %d): %r' % (n, esperado, viejo[:70])
    d = d.replace(viejo, nuevo)
print('pares aplicados:', len(PARES))

# ───── 3. CONFIG: checkout unico con UTMs + precios en un solo lugar ─────
CFG = """
/* ═══════ CONFIGURACION · lo unico que hay que tocar ═══════ */
var CONFIG={
 LINK_CHECKOUT : 'https://reset-de-cortisol.impultienda.ar/checkout',   /* verificado 3/12: 200 y 0 redirecciones. Se le pegan los UTMs y el fbclid de la URL */
 PRECIO        : 'US$ 12',      /* precio de hoy */
 PRECIO_VIEJO  : 'US$ 60',      /* tachado */
 AHORRO        : 'US$ 48',      /* PRECIO_VIEJO - PRECIO */
 OFF           : '80%'          /* tiene que coincidir con la raspadita */
};
function destino(){return CONFIG.LINK_CHECKOUT+(location.search||'')}
function ligarCTAs(){[].forEach.call(document.querySelectorAll('.js-cta'),function(e){
 if(e.dataset.cta)return;e.dataset.cta='1';
 if(e.tagName==='A'){e.setAttribute('href',destino());e.setAttribute('rel','noopener')}
 else{e.style.cursor='pointer';e.addEventListener('click',function(){location.href=destino()})}})}
"""
anchor = "var F={gender:'female',age:45,height:165,weight:85,goal:70,name:'',ans:{}};"
assert d.count(anchor) == 1
d = d.replace(anchor, CFG.strip() + '\n' + anchor)

# los CTAs de la oferta salen todos de CONFIG
viejo_pb = """function priceBox(){return '<div class="plan"><div class="badge">EL MÁS ELEGIDO</div><div class="nm">Plan Reset de Cortisol · 12 semanas</div><div class="sub" style="font-size:14px;margin-top:2px">Pago único · acceso inmediato</div><s>AR$\u00a079.999</s><div class="now">AR$\u00a019.999</div><div class="save">Ahorrás AR$\u00a060.000 hoy · 80% OFF</div></div><a class="btn wide mt16" href="/checkout" onclick="track(\\'QuizCTA\\')">QUIERO MI PLAN</a><div class="secure">🔒 Pago 100% seguro · Garantía de 7 días</div>'}"""
nuevo_pb = """function priceBox(){return '<div class="plan js-cta"><div class="badge">EL MÁS ELEGIDO</div><div class="nm">Plan Reset de Cortisol · 12 semanas</div><div class="sub" style="font-size:14px;margin-top:2px">Pago único · acceso inmediato</div><s>'+CONFIG.PRECIO_VIEJO+'</s><div class="now">'+CONFIG.PRECIO+'</div><div class="save">Ahorras '+CONFIG.AHORRO+' hoy · '+CONFIG.OFF+' OFF</div></div><a class="btn wide mt16 js-cta" href="#" onclick="track(\\'QuizCTA\\')">QUIERO MI PLAN</a><div class="secure">🔒 Pago 100% seguro · Garantía de 7 días</div>'}"""
assert d.count(viejo_pb) == 1, 'priceBox no coincide'
d = d.replace(viejo_pb, nuevo_pb)

# el CTA de la barra de urgencia tambien va al checkout (regla 4/11)
viejo_tb = """<a href="#plan" onclick="track(\\'QuizTopCTA\\')">Quiero mi plan</a>"""
nuevo_tb = """<a class="js-cta" href="#" onclick="track(\\'QuizTopCTA\\')">Quiero mi plan</a>"""
assert d.count(viejo_tb) == 1
d = d.replace(viejo_tb, nuevo_tb)

# la raspadita muestra el OFF de CONFIG
viejo_sc = """<div class="scratch"><b>80%</b><span>de descuento en tu plan</span>"""
nuevo_sc = """<div class="scratch"><b>'+CONFIG.OFF+'</b><span>de descuento en tu plan</span>"""
assert d.count(viejo_sc) == 1
d = d.replace(viejo_sc, nuevo_sc)

# ligarCTAs: al renderizar cada pantalla y al arrancar
viejo_r = "var a=$('#app');a.innerHTML=h;window.scrollTo(0,0);if(s.a)s.a();track('Quiz_'+s.id)}"
nuevo_r = "var a=$('#app');a.innerHTML=h;window.scrollTo(0,0);if(s.a)s.a();ligarCTAs();track('Quiz_'+s.id)}"
assert d.count(viejo_r) == 1
d = d.replace(viejo_r, nuevo_r)
assert d.count('\nrender();\n') == 1
d = d.replace('\nrender();\n', '\nrender();ligarCTAs();\n')

# ───── 4. control: nada de AR$ ni de voseo suelto ─────
assert 'AR$' not in d, 'quedo un AR$'
assert 'reset-de-cortisol.impultienda.ar/checkout' in d
assert d.count('reset-de-cortisol.impultienda.ar') == 1, 'el checkout tiene que estar en UN solo lugar'
BLANCAS = {'Después','después','además','estás','Estás','más','Más','estrés','quizás','país','decidí','Bajé','bajé','Empecé','Probé','recordó','Imagen','Gráfico'}
sospechosas = sorted(set(w for w in re.findall(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]+', d)
                         if re.search(r'(ás|és|ís)$', w) and len(w) > 3 and w not in BLANCAS))
print('posibles voseos que quedan:', sospechosas)

open(OUT, 'w', encoding='utf-8').write(d)
print('OK ->', OUT, len(d), 'bytes')
