# -*- coding: utf-8 -*-
"""Retrato del Amor → versión en ESPAÑOL NEUTRO (tienda "ESP Retratos del amor", 8/12/2026).
Toma el quiz argentino (../sitio/index.html) y cambia SOLO: textos a neutro con «tú», precio US$ 12,90 (salida US$ 8,90),
checkout relativo y moneda USD. Motor, CSS, animaciones, imágenes, videos y VOCES ARGENTINAS: intactos (pedido de Santiago:
"los videos dejalos igual, los de argentina"). Única excepción: en el recado se cortó "dieciséis mil novecientos noventa
pesos" (71,30 → 74,08 s), porque el precio ahora es en dólares; el precio aparece en pantalla en ese momento.
Cada par se controla con assert.  Uso: python3 build_esp.py → escribe sitio_esp/index.html"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(H, '..', 'sitio', 'index.html')
OUT = os.path.join(H, 'sitio_esp')
d = open(SRC, encoding='utf-8').read()

def R(old, new, n=1):
    global d
    k = d.count(old)
    assert (k == n if n else k >= 1), (k, n, old[:90])
    d = d.replace(old, new)

# ---------- cabecera, config y moneda ----------
R('<html lang="es-AR">', '<html lang="es">')
R("""  CHECKOUT:'https://retrato-del-amor.impultienda.ar/checkout',         /* ImpulTienda (3/12) */
  CHECKOUT_SALIDA:'https://retrato-del-amor.impultienda.ar/checkout',  /* la salida usa el mismo checkout hasta que haya uno propio */
  PRECIO:16990,                    /* precio del retrato */
  PRECIO_SALIDA:11490,             /* oferta de salida: el mismo 67 % del original (24,90 / 37) */""",
  """  CHECKOUT:'/checkout',           /* relativo: el quiz vive en la tienda ESP Retratos del amor */
  CHECKOUT_SALIDA:'/checkout',    /* la salida usa el mismo checkout hasta que haya uno propio */
  PRECIO:12.90,                   /* precio del retrato en dólares (Santiago, 8/12) */
  PRECIO_SALIDA:8.90,             /* oferta de salida: ~el mismo 67 % del original (24,90 / 37) */""")
R("versao:'ar1'", "versao:'esp1'")
R("const R$=v=>'$'+Math.round(v).toLocaleString('es-AR');",
  "const USD=v=>Number(v).toFixed(2).replace('.',','); const R$=v=>'$'+USD(v)+' USD';")
R("currency:'ARS'", "currency:'USD'")
R("<small>Todo esto por solo</small><b><sup>$</sup>${Math.round(P.front).toLocaleString('es-AR')}</b><span>pago único · con Mercado Pago · entrega en el momento</span>",
  "<small>Todo esto por solo</small><b><sup>$</sup>${USD(P.front)}<sup>USD</sup></b><span>pago único · seguro · entrega en el momento</span>")
R("<b><sup>$</sup>${Math.round(P.down).toLocaleString('es-AR')}</b>", "<b><sup>$</sup>${USD(P.down)}<sup>USD</sup></b>")

# ---------- textos (voseo → tú) ----------
R("Mi amor, si ahora estás justa, no pasa nada.", "Mi amor, si ahora no te alcanza, no pasa nada.")
R("'Tenés a alguien, y aun así sentís que te falta un pedazo.", "'Tienes a alguien, y aun así sientes que te falta un pedazo.")
R("'Cuando buscás un <em>amor</em>, ¿cómo solés salir a buscarlo?'", "'Cuando buscas un <em>amor</em>, ¿cómo sueles salir a buscarlo?'")
R("viene una persona que les cierra a ellos, y no a vos.", "viene una persona que les conviene a ellos, y no a ti.")
R("llega cuando menos lo esperás, y tu mapa lo muestra.", "llega cuando menos lo esperas, y tu mapa lo muestra.")
R("Aire:'escucha lo que vos no te animás a decir'", "Aire:'escucha lo que tú no te atreves a decir'")
R("Él llega para cargar el peso con vos, y no para ser un peso más.", "Él llega para cargar el peso contigo, y no para ser un peso más.")
R("'Solo querías que alguien hiciera por vos la mitad de lo que vos hacés por todo el mundo.", "'Solo querías que alguien hiciera por ti la mitad de lo que tú haces por todo el mundo.")
R("'El único error que cometés es confiar. Él es justamente el hombre que se queda después de que te abrís.'",
  "'El único error que cometes es confiar. Él es justamente el hombre que se queda después de que te abres.'")
R("Él no te fuerza la puerta: espera, y vos abrís sin apuro.", "Él no te fuerza la puerta: espera, y tú abres sin prisa.")
R("'Una mujer igualita a vos dio todo la vida entera", "'Una mujer igualita a ti dio todo la vida entera")
# portadas y abanico
R("'Respondeme unas preguntas rápidas. Abro tu mapa y te dibujo la cara de él.'", "'Respóndeme unas preguntas rápidas. Abro tu mapa y te dibujo la cara de él.'")
R("'Con tu mapa. Son 3 preguntitas y arranco.'", "'Con tu mapa. Son 3 preguntitas y empiezo.'")
R("'Tocá una respuesta para empezar · lleva 1 minuto'", "'Toca una respuesta para empezar · toma 1 minuto'")
R("'Lleva más o menos 1 minuto'", "'Toma más o menos 1 minuto'")
R("'Elegí una <em>carta</em> para empezar'", "'Elige una <em>carta</em> para empezar'")
R("'Pensá en alguien especial y tocá la carta que más te llame.'", "'Piensa en alguien especial y toca la carta que más te llame.'")
R("'Tocá una carta para revelar el mensaje.'", "'Toca una carta para revelar el mensaje.'")
# presentación
R("'¿Viste cuando la policía tiene que encontrar a alguien que no tiene foto?", "'¿Sabes cuando la policía tiene que encontrar a alguien que no tiene foto?")
R("No necesitás saber cómo es él: vos respondés sobre vos y sobre tu amor,", "No necesitas saber cómo es él: tú respondes sobre ti y sobre tu amor,")
# mapa
R("['Por fuera sos fuerte: resolvés todo, aguantás en silencio, sos el hombro de todo el mundo.','Pero hace rato que nadie te pregunta cómo estás. No sos vos, mi amor.",
  "['Por fuera eres fuerte: resuelves todo, aguantas en silencio, eres el hombro de todo el mundo.','Pero hace tiempo que nadie te pregunta cómo estás. No eres tú, mi amor.")
R("Por ahí lo vas a reconocer.", "Por eso lo vas a reconocer.")
R("'¿Le <em>acerté</em> con vos?'", "'¿<em>Acerté</em> contigo?'")
R("'Le acertaste, Marta'", "'Acertaste, Marta'", 2)
R("'La parte que no coincidió con vos es la que todavía te falta vivir.'", "'La parte que no coincidió contigo es la que todavía te falta vivir.'")
R("'De un gran amor, ¿qué es lo que <em>más querés</em>?'", "'De un gran amor, ¿qué es lo que <em>más quieres</em>?'")
R("'¿Y a qué <em>no renunciás</em>?'", "'¿Y a qué <em>no renuncias</em>?'")
R("'Elegí la carta que te <em>llame</em>'", "'Elige la carta que te <em>llame</em>'")
R("'Tocá la carta o uno de los botones'", "'Toca la carta o uno de los botones'", 2)
R("'Ya podés empezar mi dibujo'", "'Ya puedes empezar mi dibujo'")
# dibujo
R("'Subí el <em>volumen</em>'", "'Sube el <em>volumen</em>'")
R("'Ya lo subí, podés empezar'", "'Ya lo subí, puedes empezar'")
R("h(b,'Elegí una <em>carta</em>');", "h(b,'Elige una <em>carta</em>');")
R("Dejame anotar todo en el papel", "Déjame anotar todo en el papel")
R("Está mucho más cerca de lo que te imaginás.", "Está mucho más cerca de lo que te imaginas.")
R("'▶ Ver mi mensaje para vos'", "'▶ Ver mi mensaje para ti'")
# recado
R("'Mi <em>mensaje</em> para vos'", "'Mi <em>mensaje</em> para ti'")
R("'<b>▶</b>Tocá para escuchar'", "'<b>▶</b>Toca para escuchar'")
R("const PRECO_T=71.4;", "const PRECO_T=71.1; /* ESP: se cortó \"dieciséis mil novecientos noventa pesos\": el precio sale justo después de \"es chiquita\" */")
R("'¿Aceptás recibir <em>lo que ya es tuyo</em>?'", "'¿Aceptas recibir <em>lo que ya es tuyo</em>?'")
# salida y guardado
R("'Esperá, <em>mi amor</em>'", "'Espera, <em>mi amor</em>'")
R("'Estar corta de plata no es falta de fe.", "'Estar corta de dinero no es falta de fe.")
R("${metade?'Vos ponés la mitad.':`Vos ponés <b>${R$(P.down)}</b>.`}", "${metade?'Tú pones la mitad.':`Tú pones <b>${R$(P.down)}</b>.`}")
R("Cuando lo sientas en el corazón, volvé y dame tu sí.", "Cuando lo sientas en el corazón, vuelve y dame tu sí.")

R("Solo diste lo mejor de vos a quien", "Solo diste lo mejor de ti a quien")
R("Tu dibujo se queda acá conmigo", "Tu dibujo se queda aquí conmigo")
R("Recién terminé", "Acabo de terminar", 4)
R("y nunca la eligieron de vuelta.", "y nunca la eligieron a cambio.")

# ---------- subtítulos del recado: sacar el precio en pesos y correr lo que sigue ----------
CORTE_INI, CORTE_FIN = 71.30, 74.08
m = re.search(r'^LEG\.recado=(\[.*?\]);$', d, re.M); assert m
L = json.loads(m.group(1)); N = []
for w in L:
    if w['s'] >= CORTE_INI and w['e'] <= CORTE_FIN + 0.01:
        continue                                   # "$16.990" y "pesos."
    if w['s'] >= CORTE_FIN:
        w = dict(w, s=round(w['s'] - (CORTE_FIN - CORTE_INI), 2), e=round(w['e'] - (CORTE_FIN - CORTE_INI), 2))
    N.append(w)
assert len(N) == len(L) - 2, (len(L), len(N))
assert [x['w'] for x in L if x['w'] in ('$16.990', 'pesos.')] and not [x for x in N if x['w'] in ('$16.990', 'pesos.')]
d = d[:m.start()] + 'LEG.recado=' + json.dumps(N, ensure_ascii=False, separators=(',', ':')) + ';' + d[m.end():]

# ---------- control: no puede quedar voseo visible fuera de los subtítulos (que transcriben la voz argentina) ----------
VOS = [' vos', 'Tocá', 'Elegí', 'querés', 'podés', 'tenés', 'sentís', 'Dejame', 'Pensá', 'Respondeme', 'Esperá', 'volvé', 'Decime',
       'Mercado Pago', "'es-AR'", 'pesos', 'plata', ' sos ', 'Aceptás', 'esperás', 'imaginás', 'Subí el', 'arranco']
txt = re.sub(r'/\*.*?\*/', '', d, flags=re.S)
txt = re.sub(r'^LEG\..*$', '', txt, flags=re.M)
resto = {w: txt.count(w) for w in VOS if txt.count(w)}
print('voseo/AR que queda (fuera de comentarios y subtítulos):', resto)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(d)
print('OK', os.path.join(OUT, 'index.html'), len(d.encode()) // 1024, 'KB')
