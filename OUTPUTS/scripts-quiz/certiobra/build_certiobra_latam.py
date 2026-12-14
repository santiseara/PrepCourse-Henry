# -*- coding: utf-8 -*-
"""CertiObra -> español neutro (LATAM), US$ 16,90.
Clon exacto de certiobra.impultienda.ar: mismo motor, mismo CSS, mismo orden.
Cambia: voseo -> tú, Argentina -> Latinoamérica, términos rioplatenses -> neutros,
las 2 capturas de testimonios (ciudades argentinas) se rehacen en HTML con las caras recortadas,
sin el script de utmify, y el checkout arrastra los UTMs.
Uso: python3 build_certiobra_latam.py <salida.html>
"""
import sys, os, re, base64

AQUI = os.path.dirname(os.path.abspath(__file__))
doc = open(os.path.join(AQUI, 'orig', 'vendor.html'), encoding='utf-8').read()

def par(viejo, nuevo, n=1):
    global doc
    c = doc.count(viejo)
    assert c == n, (c, viejo[:90])
    doc = doc.replace(viejo, nuevo)

# ---------- cabecera ----------
par('<html lang="es-AR">', '<html lang="es">')
par('<title>Certificado de competencia Profesional para Albañiles en Argentina | CertiObra Argentina</title>',
    '<title>Certificado de competencia Profesional para Albañiles | CertiObra Latinoamérica</title>')
par('ALBAÑILES · ARGENTINA', 'ALBAÑILES · LATINOAMÉRICA')

# ---------- portada ----------
par('aria-label="CertiObra Argentina"', 'aria-label="CertiObra Latinoamérica"')
par('<h1 class="brand">CertiObra <span>Argentina</span></h1>', '<h1 class="brand">CertiObra <span>Latinoamérica</span></h1>')
par('Desafío de Evaluación Técnica · CertiObra Argentina</p>', 'Desafío de Evaluación Técnica · CertiObra Latinoamérica</p>')
par('¿Ya trabajás o trabajaste como Albañil?', '¿Ya trabajas o trabajaste como Albañil?')
par('como <b>Albañil</b> en Argentina y buscan', 'como <b>Albañil</b> en Latinoamérica y buscan')
par('mezclas y materiales, mampostería, revoques y contrapisos, colocación de revestimientos, humedad y aislaciones y seguridad en obra. Al finalizar, podés emitir',
    'mezclas y materiales, mampostería, revoques y contrapisos, colocación de recubrimientos, humedad e impermeabilización y seguridad en obra. Al finalizar, puedes emitir')
par('confianza ante clientes, consorcios y empresas en toda la Argentina.',
    'confianza ante clientes, condominios y empresas en toda Latinoamérica.')
par('demostrá lo que sabés de mezclas', 'demuestra lo que sabes de mezclas')
par('mostrá tu oficio ante particulares, consorcios, arquitectos y constructoras',
    'muestra tu oficio ante particulares, condominios, arquitectos y constructoras')
par('defendé tu precio en cada pared, contrapiso y reforma', 'defiende tu precio en cada pared, contrapiso y remodelación')

# ---------- áreas / carga / no aprobado ----------
par('<h2 class="center">¿En qué áreas trabajás?</h2>', '<h2 class="center">¿En qué áreas trabajas?</h2>')
par('Seleccioná todas las áreas en las que tenés experiencia práctica.', 'Selecciona todas las áreas en las que tienes experiencia práctica.')
par('Validando competencias en mampostería, revoques y colocaciones...', 'Validando competencias en mampostería, revoques y colocaciones...', 1)
par('Repasá dosificaciones, aislaciones y seguridad, y volvé a intentarlo.',
    'Repasa dosificaciones, impermeabilización y seguridad, y vuelve a intentarlo.')

# ---------- resultado ----------
par('<h2>Mirá cómo va a quedar:</h2>', '<h2>Mira cómo va a quedar:</h2>')
par('Escribí tu nombre tal como debe aparecer', 'Escribe tu nombre tal como debe aparecer')
par('placeholder="Ej: Ramón Alberto Benítez"', 'placeholder="Ej: Ramón Alberto Hernández"')

# ---------- oferta ----------
par('Para albañiles de toda la Argentina', 'Para albañiles de toda Latinoamérica')
par('¡lo lograste! Ahora asegurá tu Certificado', '¡lo lograste! Ahora asegura tu Certificado')
par('<span class="hl">Emitilo ahora y recibilo en el E-MAIL registrado.</span>', '<span class="hl">Emítelo ahora y recíbelo en el E-MAIL registrado.</span>')
par('Tenés años de oficio levantando paredes', 'Tienes años de oficio levantando paredes')
par('Perdés obras en consorcios, comercios y constructoras', 'Pierdes obras en condominios, comercios y constructoras')
par('Te pelean el presupuesto y te comparan con improvisados que no usan nivel ni hacen la capa aisladora',
    'Te regatean el presupuesto y te comparan con improvisados que no usan nivel ni impermeabilizan')
par('Documento con código QR para que tu cliente, consorcio o empresa lo verifique',
    'Documento con código QR para que tu cliente, condominio o empresa lo verifique')
par('Destacate al cotizar ampliaciones, revoques, pisos y refacciones completas',
    'Destácate al cotizar ampliaciones, revoques, pisos y remodelaciones completas')
par('Presentalo junto a tus presupuestos y defendé el precio', 'Preséntalo junto a tus presupuestos y defiende el precio')
par('Sumalo a tu currículum', 'Súmalo a tu currículum')
par('Mostralo en cada visita', 'Muéstralo en cada visita')
par('Envialo con tu presupuesto', 'Envíalo con tu presupuesto')
par('mezclas, mampostería, revoques, contrapisos, colocaciones, aislaciones y seguridad. Un documento',
    'mezclas, mampostería, revoques, contrapisos, colocaciones, impermeabilización y seguridad. Un documento')
par('Cualquier consorcio o empresa puede comprobar tu certificado', 'Cualquier condominio o empresa puede comprobar tu certificado')
par('Lo recuperás en tu primer trabajo.', 'Lo recuperas en tu primer trabajo.')
par('Completás tu emisión y se libera automáticamente', 'Completas tu emisión y se libera automáticamente')
par('Plantilla de presupuesto para trabajos de albañilería en Argentina', 'Plantilla de presupuesto para trabajos de albañilería')
par('Si no quedás 100% conforme', 'Si no quedas 100% conforme')
par('</svg>Tarjeta · Mercado Pago</span>', '</svg>Tarjeta de crédito o débito</span>')
par('Cómo lo recibís:', 'Cómo lo recibes:')
par('Revisá la bandeja de entrada, SPAM y papelera.', 'Revisa la bandeja de entrada, SPAM y papelera.')
par('Ahí vas a encontrar las instrucciones', 'Ahí vas a encontrar las instrucciones')
par('usá un e-mail al que tengas acceso', 'usa un e-mail al que tengas acceso')
par('Es un <b>valor que recuperás en el primer servicio</b>', 'Es un <b>valor que recuperas en el primer servicio</b>')
par('reconoce la participación en el desafío técnico de CertiObra Argentina.',
    'reconoce la participación en el desafío técnico de CertiObra Latinoamérica.')
par('<b>no es una matrícula ni habilita para firmar o ejecutar trabajos que la exijan</b>, y no reemplaza formaciones académicas ni habilitaciones de organismos provinciales o municipales.',
    '<b>no es una licencia profesional ni habilita para firmar o ejecutar trabajos que la exijan</b>, y no reemplaza formaciones académicas ni permisos de organismos gubernamentales o municipales.')

# ---------- testimonios: las 2 capturas se rehacen en HTML ----------
def av(n):
    b = open(os.path.join(AQUI, 'avatares', 'a%d.webp' % n), 'rb').read()
    return 'data:image/webp;base64,' + base64.b64encode(b).decode()

COMENTARIOS = [
    (1, 'Ramón Alberto Hernández', 'Acabo de recibir mi Certificado de competencia Profesional. Lo adjunté a un presupuesto para una ampliación en un local de Guadalajara y el dueño me eligió por la seriedad y el código QR. ¡Recomendado, colegas!', '1 día', 47, '2 respuestas'),
    (2, 'Hugo Daniel Restrepo', 'Llevo más de 12 años en la obra en Medellín y nunca había tenido un documento que muestre mi experiencia en mampostería, revoques y porcelanato. Ahora me confían remodelaciones grandes. ⭐⭐⭐⭐⭐', '5 días', 63, '1 respuesta'),
    (3, 'Walter Omar Quispe', 'El proceso fue súper claro y rápido. Una constructora de Lima escaneó el QR y me sumó a su lista de proveedores. 👏', '1 semana', 35, '3 respuestas'),
    (4, 'Julio César Medina', 'Hago remodelaciones y arreglos de humedad en Santiago, y este respaldo me dio otro peso al presentar presupuestos. 👍', '3 días', 52, '1 respuesta'),
]
RESENAS = [
    (5, 'Gabriel M.', 'Bogotá', 'Presenté mi certificado en un presupuesto en Chapinero para remodelar un baño y una cocina y me aprobaron la obra enseguida.'),
    (6, 'Rodrigo C.', 'Monterrey', 'Trabajo como albañil hace 8 años. Desde que mando mi certificado con el presupuesto, los clientes confían mucho más.'),
    (7, 'Federico L.', 'Quito', 'En menos de 10 minutos ya tenía mi certificado en el correo. Hoy hago las remodelaciones de una cadena de locales.'),
]
LIKE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#1877f2"/><path d="M7 11h2.4v6.5H7zM10.4 17.5V11l2.7-4.2c.5-.7 1.6-.4 1.6.5V10h2.6c.8 0 1.4.7 1.2 1.5l-1.1 5c-.1.6-.7 1-1.3 1z" fill="#fff"/></svg>'
fb = ''.join(
    f'<div class="fbc"><img class="fbav" src="{av(n)}" alt="" width="160" height="160"><div class="fbb"><div class="fbq"><b>{nom}</b>{txt}</div>'
    f'<div class="fbm"><span>Me gusta · Responder · {cuando}</span><span class="fbl">{LIKE}{likes} likes</span></div>'
    f'<div class="fbr">↳ {resp}</div></div></div>'
    for n, nom, txt, cuando, likes, resp in COMENTARIOS)
rv = ''.join(
    f'<div class="rvc"><img class="rvav" src="{av(n)}" alt="" width="160" height="160"><div><div class="rvh"><b>{nom}</b> — {ciudad}<span class="rvs">★★★★★</span></div>'
    f'<p>“{txt}”</p></div></div>'
    for n, nom, ciudad, txt in RESENAS)
par('<figure class="prov"><img src="https://cdn.impultienda.ar/store-resources/ec9483bf-2971-4410-8ca2-ef4699e32128/1796146658095_albanil-1.webp" alt="Ejemplo provisorio de comentarios" width="896" height="1200"></figure>',
    f'<figure class="prov"><div class="fbw">{fb}</div></figure>')
par('<figure class="prov"><img src="https://cdn.impultienda.ar/store-resources/ec9483bf-2971-4410-8ca2-ef4699e32128/1796146659212_albanil-2.webp" alt="Ejemplo provisorio de testimonios" width="896" height="1200"></figure>',
    f'<figure class="prov"><div class="rvw">{rv}</div></figure>')
CSS_TESTI = """
.fbw{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 12px 6px}
.fbc{display:flex;gap:9px;margin-bottom:16px}
.prov img.fbav{width:44px;height:44px;border:0;border-radius:50%;object-fit:cover;flex:none}
.fbb{flex:1;min-width:0}
.fbq{background:#eff0f2;border-radius:16px;padding:9px 12px;font-size:14px;line-height:1.4;color:#1c1e21}
.fbq b{display:block;font-size:14.5px;font-weight:800;margin-bottom:2px}
.fbm{display:flex;justify-content:space-between;align-items:center;gap:6px;font-size:12px;font-weight:600;color:#65676b;padding:5px 4px 0}
.fbl{display:flex;align-items:center;gap:5px;color:#1877f2;font-weight:700;font-size:13px;white-space:nowrap}
.fbl svg{width:17px;height:17px}
.fbr{font-size:13px;font-weight:700;color:#1877f2;padding:4px 4px 0}
.rvw{background:#eef0f2;border:1px solid var(--line);border-radius:18px;padding:14px 12px 2px}
.rvc{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #e1e3e6;border-radius:16px;padding:14px 13px;margin-bottom:12px;box-shadow:0 3px 8px -4px rgba(0,0,0,.18)}
.prov img.rvav{width:62px;height:62px;border:0;border-radius:50%;object-fit:cover;flex:none}
.rvh{font-size:14px;color:#1c1e21;line-height:1.3;margin-bottom:5px}
.rvh b{font-weight:800}
.rvs{display:block;color:#f5b800;font-size:15px;letter-spacing:1px;margin-top:2px}
.rvc p{font-size:13.5px;font-style:italic;line-height:1.45;color:#2a2c31}
"""
par('.prov{margin-bottom:24px}', CSS_TESTI.strip() + '\n.prov{margin-bottom:24px}')

# ---------- motor: AREAS + BANK en neutro ----------
AREAS_BANK = r'''const AREAS = [
 ["ruler", "Materiales y Mezclas", "Dosificaciones, cemento, cal, arena, agua y cálculo de materiales"],
 ["brick", "Mampostería", "Trazo, nivel, plomada, cuatrapeo de ladrillos, dinteles y juntas"],
 ["trowel", "Revoques y Contrapisos", "Repellado, revoque grueso, fino, contrapisos, firmes y pendientes"],
 ["grid", "Pisos y Recubrimientos", "Cerámica, porcelanato, adhesivos, juntas y boquilla"],
 ["drop", "Humedad e Impermeabilización", "Barrera contra la humedad, impermeabilizantes, membranas y filtraciones"],
 ["helmet", "Seguridad en Obra", "EPP, andamios, escaleras, excavaciones y orden"]
];
/* [pregunta, correcta, mal, mal, mal] — agrupadas por área, en el orden de AREAS */
const BANK = [
[
["¿Qué materiales forman un concreto común?", "Cemento, arena, grava y agua", "Cal, yeso y agua", "Cemento y yeso", "Arena, cal y pintura"],
["¿Qué pasa si se agrega demasiada agua a un concreto?", "Pierde resistencia y se agrieta con más facilidad", "Queda más resistente", "Fragua al instante", "No cambia nada"],
["¿Qué se hace con el concreto recién colado en los primeros días?", "Curarlo, manteniéndolo húmedo", "Secarlo con calor directo", "Cargarlo enseguida", "Pintarlo"],
["En una dosificación 1:3:3, ¿qué indica el primer número?", "La parte de cemento", "La parte de agua", "Los días de fraguado", "La cantidad de varillas"],
["¿Cómo se debe almacenar el cemento en obra?", "En lugar seco, separado del suelo y de las paredes", "A la intemperie", "Directo sobre tierra húmeda", "Dentro de una cubeta con agua"],
["¿Cuántos metros cúbicos de concreto lleva una losa de 4 × 5 m y 10 cm de espesor?", "2 m³", "20 m³", "0,2 m³", "9 m³"],
["¿Para qué se usa la cal en una mezcla de pega o revoque?", "Para dar plasticidad y trabajabilidad", "Para dar color rojo", "Para que fragüe en segundos", "Para reemplazar el agua"]
],
[
["¿Con qué se controla que un muro esté vertical?", "Con la plomada o un nivel", "Con una cinta de costura", "Con la cuchara", "Con un hilo suelto en el piso"],
["¿Por qué se cuatrapean las juntas verticales entre hiladas?", "Para que el muro trabaje en conjunto y sea más resistente", "Para gastar más mezcla", "Solo por estética", "Para que seque más rápido"],
["¿Qué conviene hacer con los ladrillos de barro o cerámicos muy secos antes de colocarlos?", "Humedecerlos", "Calentarlos", "Engrasarlos", "Pintarlos"],
["¿Qué elemento va sobre un vano para soportar la mampostería de arriba?", "Un dintel", "Un rodapié", "Un botaguas", "Un contrapiso"],
["¿Cómo se verifica que una esquina esté a 90 grados con una cinta métrica?", "Con la regla 3-4-5", "Midiendo solo un lado", "Con la regla 2-2-2", "A ojo desde la banqueta"],
["¿Para qué sirve el hilo o cordel al levantar una pared?", "Para mantener la hilada alineada y a nivel", "Para amarrar los ladrillos", "Para medir la humedad", "Para sostener el andamio"],
["¿Cuál es la función principal de las columnas de concreto armado?", "Transmitir cargas hacia la cimentación", "Decorar las esquinas", "Aislar del ruido", "Reemplazar las ventanas"]
],
[
["¿Cuál es el orden habitual de un revoque exterior completo?", "Repellado impermeable, grueso y fino", "Fino, grueso y repellado", "Pintura, fino y grueso", "Grueso, pintura y repellado"],
["¿Para qué se colocan las maestras antes del revoque grueso?", "Como guías para dejar la pared plana y a plomo", "Para reforzar la losa", "Para aislar la electricidad", "Para marcar los muebles"],
["¿Qué pendiente mínima orientativa se da hacia el desagüe en un piso de ducha o balcón?", "Entre 1 y 2 %", "0 %", "20 %", "50 %"],
["¿Qué es un firme o capa de nivelación?", "La capa de mortero que nivela y recibe el piso", "El plano de la obra", "La tapa de un registro", "La pintura del cielo raso"],
["¿Cuándo se aplica el revoque fino?", "Cuando el grueso ya fraguó y está firme", "Antes de levantar la pared", "Sobre el grueso recién tirado y escurriendo", "Antes del repellado"],
["¿Qué herramienta se usa para emparejar el revoque grueso entre maestras?", "La regla", "El marro", "Las tenazas", "El serrucho"],
["¿Por qué puede agrietarse un revoque?", "Por secado muy rápido o mezcla mal dosificada", "Por estar nivelado", "Por curarlo con humedad", "Por usar arena limpia"]
],
[
["¿Con qué herramienta se distribuye el adhesivo para cerámica?", "Con llana dentada", "Con brocha", "Con la plomada", "Con una pala ancha"],
["¿Para qué se usan las crucetas o separadores?", "Para mantener las juntas parejas", "Para pegar el rodapié", "Para cortar piezas", "Para nivelar la losa"],
["¿Qué adhesivo corresponde para porcelanato?", "Uno específico para piezas de baja absorción", "Yeso", "Cal sola", "Pegamento de carpintero"],
["¿Qué se hace con las juntas de dilatación existentes en la base?", "Respetarlas en el recubrimiento", "Taparlas con cerámica rígida", "Llenarlas de concreto", "Ignorarlas"],
["¿Cuándo conviene aplicar la boquilla?", "Cuando el adhesivo ya fraguó, según el fabricante", "Antes de colocar las piezas", "Al instante de apoyar la primera", "Nunca"],
["¿Qué es la técnica de doble encolado?", "Poner adhesivo en la base y en la pieza", "Pegar dos cerámicas una sobre otra", "Usar dos marcas de boquilla", "Colocar dos veces la misma pieza"],
["¿Cómo se detecta una cerámica mal adherida?", "Al golpear suave suena hueca", "Cambia de color", "Se pone más pesada", "Huele a cemento"]
],
[
["¿Para qué sirve la barrera horizontal contra la humedad en la base del muro?", "Para evitar que suba humedad del suelo por el muro", "Para aislar el sonido", "Para reforzar el techo", "Para nivelar ventanas"],
["Manchas y revoque descascarado en la base de la pared suelen indicar:", "Humedad ascendente", "Exceso de ventilación", "Pintura de buena calidad", "Falta de ladrillos"],
["¿Qué se agrega al mortero de un repellado impermeable?", "Impermeabilizante integral (hidrófugo)", "Yeso", "Aserrín", "Aceite quemado"],
["¿Qué conviene revisar primero ante una filtración en una azotea?", "Impermeabilizante, botaguas, desagües y juntas", "El color de las baldosas", "La puerta de entrada", "El medidor de gas"],
["¿Alcanza con pintar encima de una mancha de humedad?", "No, primero hay que resolver el origen", "Sí, siempre", "Sí, con dos manos", "Sí, si es pintura blanca"],
["¿Qué es un botaguas o tapajuntas?", "El remate que sella la unión entre la cubierta y el muro", "Un tipo de ladrillo", "Una herramienta de corte", "Una columna chica"],
["La condensación en una pared se reduce principalmente con:", "Ventilación y aislamiento térmico", "Más agua en la mezcla", "Cerrando todo", "Pintura brillante únicamente"]
],
[
["¿Qué elemento protege la cabeza en obra?", "El casco", "La gorra", "La capucha", "Los audífonos"],
["¿Qué debe tener un andamio en altura para evitar caídas?", "Plataforma completa, barandales y apoyos firmes", "Una sola tabla suelta", "Apoyos sobre ladrillos apilados", "Cuerdas flojas"],
["¿Qué protección corresponde al cortar con esmeriladora?", "Protección ocular, auditiva y la guarda colocada", "Solo guantes de lana", "Sandalias", "Ninguna si es rápido"],
["¿Cómo se apoya una escalera de mano?", "Firme, con inclinación segura y sobresaliendo del apoyo superior", "Totalmente vertical", "Sobre una cubeta", "Casi acostada"],
["¿Qué riesgo principal tiene una excavación profunda sin apuntalar?", "El derrumbe de las paredes", "Que se ensucie la ropa", "Que falte luz", "Que se seque la tierra"],
["¿Qué se usa al manipular cemento o cal?", "Guantes y protección ocular", "Las manos desnudas", "Solo gorra", "Nada"],
["¿Por qué es importante mantener la obra ordenada?", "Reduce tropiezos y accidentes", "Gasta más tiempo sin beneficio", "Solo por la foto", "Evita usar casco"]
]
];
'''
a = doc.index('const AREAS = [')
b = doc.index('const $=s=>document.querySelector')
doc = doc[:a] + AREAS_BANK + '\n' + doc[b:]

# ---------- certificado SVG ----------
par("${t(166,'CertiObra Argentina'", "${t(166,'CertiObra Latinoamérica'")
par("de CertiObra Argentina, respondiendo sobre mezclas y materiales,", "de CertiObra Latinoamérica, respondiendo sobre mezclas y materiales,")
par("mampostería, revoques, contrapisos, colocaciones, aislaciones y seguridad en obra.", "mampostería, revoques, contrapisos, colocaciones, impermeabilización y seguridad en obra.")
par('<text x="440" y="462" text-anchor="middle" font-family="\'Great Vibes\',cursive" font-size="28" fill="#23262b">CertiObra Argentina</text>',
    '<text x="452" y="462" text-anchor="middle" font-family="\'Great Vibes\',cursive" font-size="22" fill="#23262b">CertiObra Latinoamérica</text>')

# ---------- precio + checkout con UTMs ----------
par('precio: "AR$\xa019.990 ARS",', 'precio: "US$ 16,90",')
par("if(CONFIG.checkoutUrl) a.href=CONFIG.checkoutUrl;",
    "if(CONFIG.checkoutUrl) a.href=CONFIG.checkoutUrl+(location.search.length>1?(CONFIG.checkoutUrl.includes('?')?'&':'?')+location.search.slice(1):'');")

# ---------- fuera el script de rastreo del competidor (utmify ofuscado) ----------
m = re.findall(r'<script>\(function\(\)\{var \w+=atob\(".*?</script>\n?', doc, flags=re.S)
assert len(m) == 1, len(m)
doc = doc.replace(m[0], '')

# ---------- controles ----------
assert 'Argentin' not in doc and 'argentin' not in doc
assert 'cdn.impultienda.ar' not in doc and 'utmify' not in doc and 'Mercado Pago' not in doc
voseo = re.findall(r'\b\w+(?:ás|és|ís)\b', re.sub(r'<[^>]+>', ' ', doc))
blanca = {'más', 'Más', 'después', 'estás', 'Estás', 'través', 'país', 'demás', 'Además', 'además', 'inglés', 'interés', 'atrás', 'jamás', 'quizás'}
sospechosas = sorted(set(v for v in voseo if v not in blanca))
print('formas en -ás/-és/-ís:', sospechosas)

out = sys.argv[1]
open(out, 'w', encoding='utf-8').write(doc)
print('ok', out, len(doc.encode()), 'bytes')
