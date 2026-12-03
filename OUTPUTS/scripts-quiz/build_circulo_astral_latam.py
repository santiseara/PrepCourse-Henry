# -*- coding: utf-8 -*-
"""Arma el quiz de Circulo Astral LATAM sobre el documento del original.
   Uso: python3 build_circulo_astral_latam.py <carpeta_fuente> <carpeta_salida>
   Regla 14/11: se construye sobre SU html, con reemplazos verificados uno por uno."""
import base64, io, re, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from textos_circulo_latam import BLOQUE_TEXTOS

SRC = Path(sys.argv[1]); OUT = Path(sys.argv[2])
doc = (SRC / 'comenzar.html').read_text(encoding='utf-8')

fallos = []
def rep(old, new, n=1):
    global doc
    c = doc.count(old)
    if c != n:
        fallos.append(f'[{c} de {n}] {old[:90]!r}')
        return
    doc = doc.replace(old, new)

def corta(ini, fin):
    """devuelve el trozo entre dos anclas unicas, incluyendo ini y excluyendo fin"""
    a = doc.index(ini); b = doc.index(fin, a)
    assert doc.count(ini) == 1 and doc.count(fin) == 1, (ini[:40], fin[:40])
    return doc[a:b]

def img64(ruta, ancho, calidad=78):
    im = Image.open(ruta)
    if 'A' in im.getbands() or im.mode == 'P': im = im.convert('RGBA')
    if im.width > ancho: im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=calidad, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

# ═══ 1 · LOS DOS DICCIONARIOS LARGOS, EN NEUTRO ════════════════════════════
rep(corta('const cardBlocks = {', '/* Reemplaza [Nombre]'), BLOQUE_TEXTOS)

# ═══ 2 · CONFIGURACION: la nuestra, sin servidor ni utmify ════════════════
rep(corta('const RT = window.__RUNTIME__', '/* ═══════════════════════════════════════════════════════\n   ESTADO'), '''const CONFIG = {
  CHECKOUT    : 'https://circuloastral.impultienda.ar/checkout',   /* verificado 2/12: 200 y 0 redirecciones */
  PIXEL_ID    : '',             /* id del pixel de Meta (vacio = sin pixel) */
  PRECHECKOUT : false,          /* true = la mini lectura lleva a la pagina de venta y recien ahi al checkout */
  PRECIO      : 12,             /* dolares */
  LECTORA     : 'Selene',
  FIRMA       : 'Selene Vargas',
  FOTO_LECTORA      : '',       /* foto de la vidente, solo para la pagina de venta */
  FOTO_LECTORA_CHICA: '',
  TERMINOS    : '#',
  PRIVACIDAD  : '#'
};

const CFG = {
  lectora      : CONFIG.LECTORA,
  equipo       : CONFIG.FIRMA,
  checkoutURL  : CONFIG.CHECKOUT,
  terminosURL  : CONFIG.TERMINOS,
  privacidadURL: CONFIG.PRIVACIDAD,
  testimonios  : [],   /* solo resenas reales propias (capturas): sumarlas aca */
  pre: {
    activo : CONFIG.PRECHECKOUT,
    precio : CONFIG.PRECIO,
    regalos: [
      { t:'El Mapa del Alma Gemela (libro completo)', d:'Tu camino entre los 5, las senales, los 4 bloqueos y que hacer en los primeros 90 dias.', v:9, i:'book-open' },
      { t:'21 dias de sincronicidad',                 d:'Una accion de 2 minutos por dia y un renglon para anotar lo que empieza a pasar.',        v:5, i:'calendar-heart' },
      { t:'El Diccionario de las Senales',            d:'Numeros repetidos, suenos, simbolos y animales: que te esta queriendo decir cada uno.',    v:4, i:'search' },
      { t:'La meditacion del encuentro',              d:'Cinco minutos y medio con la voz de ' + CONFIG.LECTORA + ', para escuchar antes de abrir tu lectura.', v:3, i:'headphones' }
    ]
  }
};

/* Pixel de Meta: solo si hay PIXEL_ID */
(function(){
  if(!CONFIG.PIXEL_ID) return;
  !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
  n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
  n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
  t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
  document,'script','https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', CONFIG.PIXEL_ID); fbq('track', 'PageView');
})();

''')

# el precheckout ya no lee precios del servidor
rep("  const L = RT.pre || null;", "  const L = null;")
rep("  // en la moneda del país de quien entra: los textos los arma el servidor (precios.js → textosPrecheckout); sin ellos, pesos argentinos\n", "")
rep("const plata  = n => '$' + Number(n).toLocaleString('es-AR');", "const plata  = n => 'US$ ' + Number(n);")

# ═══ 3 · EL CHECKOUT: un solo lugar, con los UTMs y el fbclid ══════════════
rep(corta('/* ═══════════════════════════════════════════════════════\n   VSL — video de venta', '/* ═══════════════════════════════════════════════════════\n   NAVEGACION'), '''/* ═══════════════════════════════════════════════════════
   CHECKOUT — un solo lugar con la URL, y se lleva los UTMs y el fbclid
   de la URL del quiz (si no, el trafico pagado llega sin atribucion).
   ═══════════════════════════════════════════════════════ */
const PAGO = (function(){
  let yendo = false;

  function destino(){
    const base = CFG.checkoutURL;
    if(!base || base === '#') return '';
    const q = (location.search || '').replace(/^\\?/, '');
    if(!q) return base;
    return base + (base.indexOf('?') > -1 ? '&' : '?') + q;
  }

  function ir(){
    const url = destino();
    if(yendo || !url){ if(!url) console.warn('[quiz] falta CONFIG.CHECKOUT'); return; }
    yendo = true;
    try{ if(window.fbq){ fbq('track','AddToCart'); fbq('track','InitiateCheckout'); } }catch(e){}
    setTimeout(() => { window.location.href = url; }, 350);   /* 350 ms antes de salir */
    setTimeout(() => { yendo = false; }, 4000);               /* por si vuelve con "atras" */
  }

  return { comprar: ir, destino: destino };
})();

''')

# el boton de la mini lectura
rep("""    if(CFG.vsl.activo) VSL.precargar();
    document.getElementById('cta-final').addEventListener('click', (ev) => {
      const btn = ev.currentTarget;
      if(btn.dataset.yendo) return;
      // con VSL=1 o PRECHECKOUT=1 la lectura no va al checkout: sigue en la pantalla 18 (el checkout se cuenta ahí)
      if(CFG.vsl.activo || CFG.pre.activo){ nextStep(); return; }
      btn.dataset.yendo = '1';
      if(CFG.checkoutURL && CFG.checkoutURL !== '#'){
        // 350 ms de espera antes de salir de la pagina
        setTimeout(() => { window.location.href = CFG.checkoutURL; }, 350);
      } else {
        btn.dataset.yendo = '';
        console.warn('[quiz] Falta configurar el link de checkout (checkoutURL en window.__RUNTIME__)');
      }
    });""",
"""    document.getElementById('cta-final').addEventListener('click', (ev) => {
      const btn = ev.currentTarget;
      if(btn.dataset.yendo) return;
      /* con PRECHECKOUT:true la lectura no va al checkout: sigue en la pantalla 18 */
      if(CFG.pre.activo){ nextStep(); return; }
      btn.dataset.yendo = '1';
      PAGO.comprar();
    });""")

# ═══ 4 · PANTALLA 18: solo la pagina de venta (el video de vturb es de ellos) ══
rep(corta("  /* ── 18 · PRECHECKOUT (con PRECHECKOUT=1) o VIDEO DE VENTA (con VSL=1) ── */", "\n  }\n\n  contentArea.appendChild(container);"),
'''  /* ── 18 · PAGINA DE VENTA (solo con PRECHECKOUT:true) ── */
  case 18: {
    container.className = "fade-in w-full";
    container.innerHTML = precheckoutHTML();
    contentArea.appendChild(container);
    container.querySelectorAll('[data-comprar]').forEach(b => b.addEventListener('click', () => PAGO.comprar()));
    if(window.lucide) lucide.createIcons();
    return;
  }''')

# los testimonios en video del precheckout eran de su cuenta de vturb
rep("""    <!-- Lo que cuentan sus clientas: testimonios en video + las mismas capturas de la pantalla 12 -->
    ${CFG.testimonios.length || pre.videos.length ? `""",
"""    <!-- Lo que cuentan sus clientas: las mismas capturas de la pantalla 12 -->
    ${CFG.testimonios.length ? `""")
rep("""        ${pre.videos.length ? `<div class="space-y-4 mb-4">
          ${pre.videos.map(id => `<div class="pc-video"><iframe id="ifr_${id}" allowfullscreen referrerpolicy="origin" loading="lazy" title="Testimonio en video"
            src="https://scripts.converteai.net/${pre.videosCuenta}/players/${id}/v4/embed.html${location.search || '?'}&vl=${encodeURIComponent(location.href)}"></iframe></div>`).join('')}
        </div>` : ''}
""", "")

# la foto de la vidente sale del CONFIG; si no hay, no se dibuja un <img> roto
rep("""        <div class="relative mb-2 max-w-md mx-auto">
          <div class="absolute inset-0 rounded-2xl blur-xl opacity-20 bg-[#8800A3]"></div>
          <img src="lana.jpg" onerror="this.style.display='none'" width="1280" height="1280" alt="${CFG.lectora}, lectura de alma gemela" class="relative w-full h-auto rounded-2xl shadow-lg">
        </div>
        <p class="text-[11px] italic text-gray-400 mb-5">${CFG.lectora} · vidente de Círculo Astral</p>""",
"""        ${CONFIG.FOTO_LECTORA ? `<div class="relative mb-2 max-w-md mx-auto">
          <div class="absolute inset-0 rounded-2xl blur-xl opacity-20 bg-[#8800A3]"></div>
          <img src="${CONFIG.FOTO_LECTORA}" width="1280" height="1280" alt="${CFG.lectora}, lectura de alma gemela" class="relative w-full h-auto rounded-2xl shadow-lg">
        </div>` : ''}
        <p class="text-[11px] italic text-gray-400 mb-5">${CFG.lectora} · vidente de Círculo Astral</p>""")
rep("""        <img src="lana-circulo.jpg" onerror="this.style.display='none'" width="240" height="240" alt="${CFG.lectora}" loading="lazy" class="w-24 h-24 rounded-full mx-auto mb-5 shadow-md object-cover border-4 border-white">""",
"""        ${CONFIG.FOTO_LECTORA_CHICA ? `<img src="${CONFIG.FOTO_LECTORA_CHICA}" width="240" height="240" alt="${CFG.lectora}" class="w-24 h-24 rounded-full mx-auto mb-5 shadow-md object-cover border-4 border-white">` : ''}""")

# ═══ 5 · EL ACENTO: voseo → espanol neutro de LATAM ═══════════════════════
PARES = [
 # pantalla 1
 ("Tocá la carta que te llame y empezá tu mini lectura gratis", "Toca la carta que te llame y empieza tu mini lectura gratis", 1),
 (">Hecha para vos<", ">Hecha para ti<", 1),
 ("Al elegir una carta aceptás los", "Al elegir una carta aceptas los", 1),
 # visor de resenas
 ("Deslizá para leer · tocá afuera para cerrar", "Desliza para leer · toca afuera para cerrar", 1),
 ("Tocá una reseña para leerla más grande", "Toca una reseña para leerla más grande", 1),
 # encabezado
 ('sectionTitle.innerText = "Sobre vos"', 'sectionTitle.innerText = "Sobre ti"', 1),
 # carrusel de la pantalla 12
 ("t:'Una lectura hecha para vos'", "t:'Una lectura hecha para ti'", 1),
 # pantalla 6
 ("para ver si ${p.sub} es capaz del compromiso que necesitás.", "para ver si ${p.sub} es capaz del compromiso que necesitas.", 1),
 ("Sentís que estás en el momento, pero el tiempo no acompaña.", "Sientes que estás en el momento, pero el tiempo no acompaña.", 1),
 # pantalla 7
 ("¿Qué es lo que más ganas tenés de vivir?", "¿Qué es lo que más ganas tienes de vivir?", 1),
 ("Podés elegir todas las que quieras", "Puedes elegir todas las que quieras", 1),
 ('l:"Alguien que banque mis sueños"', 'l:"Alguien que apoye mis sueños"', 1),
 # pantalla 8
 ('q = "¿Qué es lo que más necesitás ahora?"', 'q = "¿Qué es lo que más necesitas ahora?"', 1),
 # pantalla 12
 ("Tenés que dejar de mirar perfiles y empezar a mirar", "Tienes que dejar de mirar perfiles y empezar a mirar", 1),
 ("cuando no sabés exactamente a quién estás llamando", "cuando no sabes exactamente a quién estás llamando", 1),
 ("No tenés malos hábitos que desaprender.", "No tienes malos hábitos que desaprender.", 1),
 ("personalizadas para vos y solo para vos", "personalizadas para ti y solo para ti", 1),
 # pantalla 14
 ("¿Con cuánta urgencia necesitás respuestas?", "¿Con cuánta urgencia necesitas respuestas?", 1),
 # popups de la pantalla de carga
 ('showPopup("¿Te sentís una persona espiritual?"', 'showPopup("¿Te sientes una persona espiritual?"', 1),
 ('showPopup("¿Creés en el amor a primera vista?"', 'showPopup("¿Crees en el amor a primera vista?"', 1),
 # pantalla 15
 ("¿Querés saber la verdad?", "¿Quieres saber la verdad?", 1),
 # el comentario del precheckout nombra a la vidente de ellos
 ('Sin temporizador ni "quedan pocos lugares": Aldana no usa urgencia falsa.',
  'Sin temporizador ni "quedan pocos lugares": la vidente no usa urgencia falsa.', 1),
 # pagina de venta
 ("la escribe con tus respuestas y la abrís en tu Mapa en 8 horas", "la escribe con tus respuestas y la abres en tu Mapa en 8 horas", 1),
 ("Tampoco te digo lo que querés escuchar.", "Tampoco te digo lo que quieres escuchar.", 1),
 ("Por eso llegaste hasta acá.", "Por eso llegaste hasta aquí.", 1),
 ("Después de pagar entrás a tu Mapa y respondés unas preguntas", "Después de pagar entras a tu Mapa y respondes unas preguntas", 1),
 ("la persona en la que pensás y lo que necesitás saber", "la persona en la que piensas y lo que necesitas saber", 1),
 ("Apenas pagás te llega un mail con el link a tu Mapa. Entrás con el mismo mail de la compra",
  "Apenas pagas te llega un correo con el link a tu Mapa. Entras con el mismo correo de la compra", 1),
 ("te avisamos por mail. Si no lo ves, revisá la carpeta de spam.", "te avisamos por correo. Si no lo ves, revisa la carpeta de spam.", 1),
 ("Leela una vez entera, sin volver atrás.", "Léela una vez entera, sin volver atrás.", 1),
 ("escribinos: te contestamos en el día.", "escríbenos: te contestamos el mismo día.", 1),
 # medios de pago: Mercado Pago es solo Argentina
 ("Pago seguro con Mercado Pago</span>", "Pago seguro con tarjeta</span>", 1),
 ("Pago único con Mercado Pago", "Pago único y seguro", 1),
 ("'Pago seguro con Mercado Pago')", "'Pago seguro con tarjeta')", 1),
 ("Pagás en la tienda de Círculo Astral con Mercado Pago: tarjeta de crédito, débito o dinero en cuenta.",
  "Pagas en la tienda de Círculo Astral con tarjeta de crédito, débito o el medio de pago de tu país.", 1),
 ("Acceso al instante por mail</span>", "Acceso al instante por correo</span>", 1),
 ("'Acceso al instante por mail'", "'Acceso al instante por correo'", 1),
 # pie legal
 ("Si necesitás ese tipo de asesoramiento, consultá a un profesional matriculado.",
  "Si necesitas ese tipo de asesoramiento, consulta a un profesional calificado.", 1),
 # idioma del documento
 ('<html data-tema="lana" lang="es-AR">', '<html data-tema="lana" lang="es-419">', 1),
 # el acento de la clase: su script de traduccion le puso tilde a "animate" y rompio las dos animaciones
 ('anímate-pulse', 'animate-pulse', 3),
 ('anímate-bounce', 'animate-bounce', 1),
]
for o, n, k in PARES: rep(o, n, k)

# ═══ 6 · FUERA EL TRACKING DE ELLOS ═══════════════════════════════════════
for marca in ('<!-- UTMs (Utmify) -->', '<!-- Pixel (Utmify) -->'):
    i = doc.index(marca); j = doc.index('</script>', i) + len('</script>\n')
    doc = doc[:i] + doc[j:]

# ═══ 7 · TODO ADENTRO: css, iconos e imagenes ═════════════════════════════
tw    = (SRC / 'tw.css').read_text(encoding='utf-8')
base  = (SRC / 'temas/base.css').read_text(encoding='utf-8')
lana  = (SRC / 'temas/lana.css').read_text(encoding='utf-8')
icon  = (SRC / 'iconos.js').read_text(encoding='utf-8')

emblema = img64(SRC / 'temas/emblema.png', 300, 82)
assert lana.count('url(emblema.png)') == 1
lana = lana.replace('url(emblema.png)', 'url(' + emblema + ')')

rep('<script src="iconos.js"></script>', '<script>\n' + icon + '\n</script>')
rep('<link rel="stylesheet" href="tw.css">', '<style>\n' + tw + '\n</style>')
rep('<link rel="stylesheet" href="temas/base.css"><link rel="stylesheet" href="temas/lana.css">',
    '<style>\n' + base + '\n</style>\n<style>\n' + lana + '\n</style>')
rep('<img src="logo.png" alt="Círculo Astral" width="720" height="235" class="logo-marca">',
    '<img src="' + img64(SRC / 'logo.png', 720, 86) + '" alt="Círculo Astral" width="720" height="235" class="logo-marca">')

# ═══ 8 · CONTROLES ════════════════════════════════════════════════════════
if fallos:
    print('\n⛔ REEMPLAZOS QUE NO MATCHEARON:')
    for f in fallos: print('   ', f)
    sys.exit(1)

visible = re.sub(r'<style>.*?</style>', '', doc, flags=re.S)
visible = re.sub(r'data:image/[^"\')]+', '', visible)
mal = [w for w in re.findall(r'\b[A-Za-zÁÉÍÓÚáéíóúñÑ]+(?:ás|és|ís)\b', visible)
       if w.lower() not in ('más','demás','después','estás','estrés','jamás','quizás','atrás','detrás','además')]
rastros = {
  'voseo'            : sorted(set(mal)),
  'vos/acá'          : sorted(set(re.findall(r'\b[Vv]os\b|\b[Aa]cá\b', visible))),
  'Aldana'           : re.findall(r'Aldana', doc),
  'Mercado Pago'     : re.findall(r'Mercado Pago', doc),
  'pesos / ARS'      : re.findall(r'\$ ?1?[0-9]{1,2}\.[0-9]{3}', doc),
  'converteai/vturb' : re.findall(r'converteai|vturb|VSL\.', doc),
  'utmify'           : re.findall(r'[Uu]tmify', doc),
  'archivos sueltos' : re.findall(r'src="(?!data:)[^"]+"|href="(?:tw|temas)[^"]*"', doc),
  'anímate'          : re.findall(r'anímate', doc),
}
print('── rastros ──')
for k, v in rastros.items(): print(f'  {k:18s} {v if v else "limpio"}')

OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'circulo-astral-quiz.txt').write_text(doc, encoding='utf-8')
(OUT / 'PRUEBA.html').write_text(doc, encoding='utf-8')
kb = len(doc.encode()) / 1024
print(f'\n✅ {kb:.0f} KB  ·  {len(doc.splitlines())} líneas  ·  tope de ImpulTienda 1536 KB')
assert kb < 1400, 'no entra en ImpulTienda'
