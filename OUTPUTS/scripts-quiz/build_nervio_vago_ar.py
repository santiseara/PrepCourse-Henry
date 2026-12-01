#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quiz "Reseteo del Nervio Vago 28" para ARGENTINA (30/11/2026).

Clon del original que corre hoy en https://nervio-vago.impultienda.ar/ (37 pasos,
motor engine v2 de ImpulTienda). El copy queda tal cual (ya es argentino). Cambia:
  - 4 pantallas afuera (a_ciencia, a_grafico, s12, s13) -> 33 pasos.
    Las bandas de puntaje se reescalan porque s12 y s13 sumaban 20 de los 161 puntos.
  - Precio $16.990, tachado $39.999 (el de ellos).
  - Color: el violeta azulado (#6E4FD0) pasa a orquidea, girando el tono de toda la
    familia de violetas (CSS, bloques HTML, tema) y de las imagenes-icono.
  - Fuera su stack: Whop, su A/B de precio (fetch a /checkout/precio14990), sus
    targets de checkout, Supabase, Sentry y su pixel.

Uso: python3 build_nervio_vago_ar.py <carpeta-trabajo> <carpeta-salida>
  <carpeta-trabajo> tiene quiz-data.json, script3.js (motor), css-q-home.*.css, img/
Variables: CHECKOUT (default /checkout), PIXEL_ID, PRECIO, TACHADO, GIRO (grados).
"""
import base64, colorsys, glob, io, json, mimetypes, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_nervio_vago_latam as LATAM  # PROGRESO_VIEJO / PROGRESO_NUEVO y la plantilla

CHECKOUT = os.environ.get("CHECKOUT", "/checkout")
PIXEL_ID = os.environ.get("PIXEL_ID", "")
PRECIO = os.environ.get("PRECIO", "$16.990")
TACHADO = os.environ.get("TACHADO", "$39.999")
GIRO = float(os.environ.get("GIRO", "24"))      # grados de tono: violeta -> orquidea

FUERA_PASOS = ["a_ciencia", "a_grafico", "s12", "s13"]
FUERA_BLOQUES = ["bsm9m4qd", "bab_pref"]          # Whop + A/B de precio de la portada
# Bandas: puntaje maximo 161 -> 141. Se escalan x0,876 y se redondean.
BANDAS = {(0, 45): (0, 39), (46, 85): (40, 74), (86, 9999): (75, 9999)}
ICONOS = ["logo-es", "bat-1", "bat-2", "bat-3", "barq-1", "barq-2", "barq-3", "barq-4", "nv-03-nervio"]


def es_violeta(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return 0.62 <= h <= 0.78 and s >= 0.12, (h, l, s)


def girar_hex(m):
    hx = m.group(0)
    v = hx[1:]
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    r, g, b = (int(v[i:i + 2], 16) for i in (0, 2, 4))
    ok, (h, l, s) = es_violeta(r, g, b)
    if not ok:
        return hx
    h = (h + GIRO / 360) % 1
    if l < 0.65:                       # el acento baja un toque para contraste con blanco
        l = max(0, l - 0.03)
    r, g, b = (round(x * 255) for x in colorsys.hls_to_rgb(h, l, s))
    nuevo = "#%02X%02X%02X" % (r, g, b)
    return nuevo.lower() if hx.islower() else nuevo


HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b")


def girar_texto(t):
    t = HEX.sub(girar_hex, t)
    # rgba(110,79,208,...) y similares
    def rgba(m):
        r, g, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
        hx = girar_hex(re.match(r".*", "#%02x%02x%02x" % (r, g, b)))
        return "rgba(%d,%d,%d," % (int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16))
    return re.sub(r"rgba\((\d+),\s*(\d+),\s*(\d+),", rgba, t)


def girar_imagen(path):
    from PIL import Image
    im = Image.open(path).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            ok, (hh, l, s) = es_violeta(r, g, b)
            if ok:
                hh = (hh + GIRO / 360) % 1
                r2, g2, b2 = colorsys.hls_to_rgb(hh, l, s)
                px[x, y] = (round(r2 * 255), round(g2 * 255), round(b2 * 255), a)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=90, method=6)
    return buf.getvalue()


def data_uri(nombre, datos):
    mime = mimetypes.guess_type(nombre)[0] or "image/webp"
    return "data:%s;base64,%s" % (mime, base64.b64encode(datos).decode())


def main():
    trabajo, salida = sys.argv[1], sys.argv[2]
    os.makedirs(salida, exist_ok=True)
    D = json.load(open(os.path.join(trabajo, "quiz-data.json"), encoding="utf-8"))
    spec = D["spec"]

    # --- pasos fuera -------------------------------------------------------
    antes = len(spec["steps"])
    spec["steps"] = [s for s in spec["steps"] if s.get("id") not in FUERA_PASOS]
    assert antes - len(spec["steps"]) == len(FUERA_PASOS), "no encontre todos los pasos a sacar"

    # --- bloques del competidor fuera + bandas + targets --------------------
    fuera, bandas, targets = 0, 0, 0
    for s in spec["steps"]:
        nb = [b for b in s.get("blocks", []) if b.get("id") not in FUERA_BLOQUES]
        fuera += len(s.get("blocks", [])) - len(nb)
        s["blocks"] = nb
        o = s.get("outcome")
        if isinstance(o, dict):
            if o.pop("target", None) is not None:
                targets += 1
            k = (o.get("min"), o.get("max"))
            if k in BANDAS:
                o["min"], o["max"] = BANDAS[k]
                bandas += 1
    assert fuera == 2, f"esperaba sacar 2 bloques (Whop y A/B), saque {fuera}"
    assert targets == 3, f"esperaba 3 targets de checkout, encontre {targets}"
    assert bandas == 6, f"esperaba 6 pantallas por banda (3 perfiles + 3 resultados), encontre {bandas}"

    bruto = json.dumps(spec, ensure_ascii=False)

    # --- su A/B de precio en la oferta (fetch a /checkout/precio14990) -------
    patron_ab = re.compile(r'\(function\(\)\{var u=\\"/checkout/precio14990\\".*?\}\)\(\)\}\)\(\);', re.S)
    bruto, n_ab = patron_ab.subn("", bruto)
    if n_ab == 0:   # el bloque termina distinto: se busca hasta el catch final
        patron_ab = re.compile(r'\(function\(\)\{var u=\\"/checkout/precio14990\\".*?\.catch\(function\(\)\{\}\)\}\)\(\);', re.S)
        bruto, n_ab = patron_ab.subn("", bruto)
    assert n_ab == 3, f"esperaba sacar 3 A/B de precio, saque {n_ab}"
    assert "precio14990" not in bruto and "whop" not in bruto.lower(), "quedo stack del competidor"

    # --- precios -------------------------------------------------------------
    assert bruto.count("$19.990") == 6 and bruto.count("$39.999") == 6, "cambiaron los precios del original"
    bruto = bruto.replace("$19.990", PRECIO).replace("$39.999", TACHADO)

    # Nombre del producto en la tarjeta de precio (Santiago, 01/12: "en vez de decir plan de 28 dias, quiero que
    # diga Plan Personalizado + 3 Bonos")
    assert bruto.count(">Plan de 28 días + 3 bonos<") == 6, "cambio la tarjeta de precio del original"
    bruto = bruto.replace(">Plan de 28 días + 3 bonos<", ">Plan Personalizado + 3 Bonos<")

    # --- color ---------------------------------------------------------------
    bruto = girar_texto(bruto)

    # --- imagenes: icono violeta -> girado; fotos tal cual; todas embebidas ---
    usadas = set(re.findall(r'https://cdn\.impultienda\.ar/[^"\\ )]*', bruto))
    mapa = {}
    for u in usadas:
        nombre = os.path.basename(u.split("?")[0])
        p = os.path.join(trabajo, "img", nombre)
        clave = re.sub(r"^\d+_", "", nombre).rsplit(".", 1)[0]
        if clave in ICONOS:
            datos, nombre = girar_imagen(p), nombre.rsplit(".", 1)[0] + ".webp"
        else:
            datos = open(p, "rb").read()
        mapa[u] = data_uri(nombre, datos)
    for u, uri in mapa.items():
        bruto = bruto.replace(u, uri)
    assert "cdn.impultienda.ar" not in bruto, "quedaron imagenes del competidor"
    spec = json.loads(bruto)

    theme = dict(D["theme"])
    theme["accentColor"] = girar_texto(theme["accentColor"])
    theme["bgColor"] = girar_texto(theme["bgColor"])
    logo = [p for p in glob.glob(os.path.join(trabajo, "img", "*logo-es*"))][0]
    theme["logoUrl"] = data_uri("logo.webp", girar_imagen(logo))

    datos = {"quizId": "", "slug": "reseteo-nervio-vago-28-ar", "spec": spec, "theme": theme,
             "checkoutBase": "__CHECKOUT__", "supabaseUrl": "", "supabaseKey": "",
             "preview": False, "edit": False}

    css = open(glob.glob(os.path.join(trabajo, "css-q-home.*.css"))[0], encoding="utf-8").read()
    css = girar_texto(css)
    # La barra fija del contador se cuelga del <body> (fuera de .quiz-wrap) y heredaba
    # la fuente de la pagina (Times en Chrome pelado).
    css += "\n.nvbar,.nvbar *{font-family:Inter,system-ui,-apple-system,sans-serif}"
    runtime = open(os.path.join(trabajo, "script3.js"), encoding="utf-8").read()
    assert runtime.count(LATAM.PROGRESO_VIEJO) == 1, "no encontre el progressBar del motor"
    runtime = runtime.replace(LATAM.PROGRESO_VIEJO, LATAM.PROGRESO_NUEVO)

    pl = LATAM.PLANTILLA
    # Configuracion propia (sin carril de VSL: el original de hoy ya no lo tiene)
    ini = pl.index("<script>\nwindow.CONFIG_QUIZ")
    fin = pl.index("</script>", ini) + len("</script>")
    conf = ('<script>\nwindow.CONFIG_QUIZ = {\n'
            '  // Checkout: unico lugar donde vive la URL. Los CTAs de la oferta la leen de aca\n'
            '  // y le enganchan los UTMs y los click id.\n'
            '  CHECKOUT: %s,\n'
            '  // Pixel de Meta. Vacio = no dispara nada.\n'
            '  PIXEL_ID: %s\n};\n</script>') % (json.dumps(CHECKOUT), json.dumps(PIXEL_ID))
    pl = pl[:ini] + conf + pl[fin:]
    pl = pl.replace("RESETEO DEL NERVIO VAGO 28 — quiz LATAM (espanol neutro)",
                    "RESETEO DEL NERVIO VAGO 28 — quiz ARGENTINA")
    acento, fondo = theme["accentColor"], theme["bgColor"]
    assert pl.count("--quiz-accent:#6E4FD0;--quiz-bg:#F7F5FB") == 1
    pl = pl.replace("--quiz-accent:#6E4FD0;--quiz-bg:#F7F5FB", "--quiz-accent:%s;--quiz-bg:%s" % (acento, fondo))

    js = json.dumps(datos, ensure_ascii=False).replace("</script>", "<\\/script>")
    frag = pl.replace("@@CSS@@", css).replace("@@DATOS@@", js).replace("@@RUNTIME@@", runtime)
    assert "@@" not in frag

    out = os.path.join(salida, "nervio-vago-ar-quiz.txt")
    open(out, "w", encoding="utf-8").write(frag)
    open(os.path.join(salida, "PRUEBA.html"), "w", encoding="utf-8").write(
        '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Reseteo del Nervio Vago 28</title></head><body style="margin:0">' + frag + "</body></html>")
    print("OK  %d pasos · acento %s · fondo %s · %d imagenes · %.0f KB"
          % (len(spec["steps"]), acento, fondo, len(mapa), os.path.getsize(out) / 1024))


if __name__ == "__main__":
    main()
