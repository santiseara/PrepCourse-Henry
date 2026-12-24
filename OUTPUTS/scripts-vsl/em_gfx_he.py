# -*- coding: utf-8 -*-
"""Graficos del clon de Guardia Sin Dudas, version HEBREA (24/12/2026, copia de la DA). RTL: Heebo, bidi por linea, todo anclado a la derecha. 1080x1920.
Geometria medida sobre sus creativos (720x1280, x1.5):
  pildora de subtitulo: alto 164, centro y=1382, capsula
  tarjetas: blanco #FDFDFD, texto #0D0B0F, acento #F0452B
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920
BLANCO = (253, 253, 253, 255)
TINTA  = (13, 11, 15, 255)
ROJO   = (240, 69, 43, 255)
GRIS   = (138, 138, 146, 255)
AZUL   = (16, 58, 74, 255)
LIMA   = (200, 240, 0, 255)
FO = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts'
SYS = '/System/Library/Fonts/Supplemental'
from bidi.algorithm import get_display
HB = '/Users/santiagoseara/Library/Fonts/Heebo.ttf'
_fc = {}
def _he(s, wght):
    if (s, wght) not in _fc:
        f = ImageFont.truetype(HB, s, layout_engine=ImageFont.Layout.BASIC); f.set_variation_by_axes([wght]); _fc[(s, wght)] = f
    return _fc[(s, wght)]
def f_bold(s):  return _he(round(s*1.12), 800)   # el hebreo no tiene ascendentes: va mas grande
def f_med(s):   return _he(round(s*1.15), 700)
def f_reg(s):   return _he(round(s*1.15), 400)
def V(t): return get_display(t, base_dir='R')    # orden visual, parrafo RTL

def medir(d, t, f):
    a = d.textbbox((0,0), V(t), font=f); return a[2]-a[0], a[3]-a[1]
def der(d, x, y, t, f, fill):
    """Texto con el borde DERECHO en x."""
    d.text((x, y), V(t), font=f, fill=fill, anchor='ra')
def palabras_rtl(d, x, y, t, f, colf):
    """Linea con palabras coloreadas, de derecha a izquierda. Los tramos latinos/numericos van juntos."""
    esp = d.textlength(' ', font=f)
    for p in t.split(' '):
        d.text((x, y), V(p), font=f, fill=colf(p), anchor='ra')
        x -= d.textlength(V(p), font=f) + esp

def capsula(d, x0, y0, x1, y1, color, r=None, sombra=None):
    if r is None: r = (y1-y0)//2
    if sombra:
        d.rounded_rectangle([x0+sombra[0], y0+sombra[1], x1+sombra[0], y1+sombra[1]], r, fill=sombra[2])
    d.rounded_rectangle([x0,y0,x1,y1], r, fill=color)

# ─────────────────────────────────────────────────────────────
def subtitulo(texto, acento=None, salida=None):
    """Pildora blanca centrada con 1-3 palabras. `acento` = palabra en rojo."""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    fs = 68
    f = f_bold(fs)
    partes = texto.split()
    anchos = [medir(d, p, f)[0] for p in partes]
    esp = medir(d, ' ', f)[0]
    tw = sum(anchos) + esp*(len(partes)-1)
    while tw > W - 200 and fs > 40:
        fs -= 4; f = f_bold(fs)
        anchos = [medir(d, p, f)[0] for p in partes]
        esp = medir(d, ' ', f)[0]; tw = sum(anchos) + esp*(len(partes)-1)
    alto = 164
    cy = 1382
    pad = 46
    x0 = (W - tw)//2 - pad; x1 = (W + tw)//2 + pad
    y0 = cy - alto//2; y1 = cy + alto//2
    capsula(d, x0, y0, x1, y1, BLANCO, sombra=(0, 8, (0,0,0,60)))
    x = (W + tw)//2                       # RTL: la primera palabra es la de la derecha
    asc, desc = f.getmetrics()
    ty = cy - (asc+desc)//2 + 4
    for p, a in zip(partes, anchos):
        col = ROJO if (acento and p.strip('.,:;!?').lower() == acento.lower()) else TINTA
        d.text((x, ty), V(p), font=f, fill=col, anchor='ra')
        x -= a + esp
    if salida: im.save(salida)
    return im

# ─────────────────────────────────────────────────────────────
def tarjeta_orden(titulo, filas, y=430, salida=None, ancho=880, numcol=ROJO):
    """Tarjeta blanca: titulo chiquito gris + filas numeradas. filas = [(texto, acento)]"""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    ft = f_med(26); ff = f_bold(40); fn = f_bold(32)
    x0 = (W - ancho)//2
    pad = 36
    alto = pad + 40 + len(filas)*74 + pad - 20
    d.rounded_rectangle([x0+0, y+10, x0+ancho, y+alto+10], 28, fill=(0,0,0,70))
    d.rounded_rectangle([x0, y, x0+ancho, y+alto], 28, fill=BLANCO)
    der(d, x0+ancho-pad, y+pad-8, titulo, ft, GRIS)
    yy = y + pad + 44
    for i,(t, ac) in enumerate(filas, 1):
        xr = x0 + ancho - pad
        d.rounded_rectangle([xr-40, yy+6, xr, yy+46], 10, fill=numcol)
        d.text((xr-20, yy+26), str(i), font=fn, fill=(255,255,255,255), anchor='mm')
        acs = [a.lower() for a in (ac or '').split()]
        palabras_rtl(d, xr-58, yy-2, t, ff, lambda p: ROJO if p.strip('.,:').lower() in acs else TINTA)
        yy += 74
    if salida: im.save(salida)
    return im

# ─────────────────────────────────────────────────────────────
def tarjeta_triage(rotulo, items, y=330, salida=None, ancho=820):
    """Filas sueltas con check rojo, estilo CUBICULO 3 - TRIAGE."""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    fr = f_med(24); ff = f_bold(38)
    x0 = (W - ancho)//2
    yy = y
    for t in items:
        h = 92
        d.rounded_rectangle([x0, yy+8, x0+ancho, yy+h+8], 22, fill=(0,0,0,70))
        d.rounded_rectangle([x0, yy, x0+ancho, yy+h], 22, fill=BLANCO)
        cx = x0+ancho-22-48
        d.rounded_rectangle([cx, yy+22, cx+48, yy+22+48], 14, fill=ROJO)
        d.line([(cx+14, yy+47),(cx+23, yy+57),(cx+38, yy+34)], fill=(255,255,255,255), width=7)
        der(d, cx-22, yy+8, rotulo, fr, GRIS)
        der(d, cx-22, yy+32, t, ff, TINTA)
        yy += h + 14
    if salida: im.save(salida)
    return im

# ─────────────────────────────────────────────────────────────
def nota_voz(iniciales, rotulo, reloj, y=250, salida=None):
    """Barra de nota de voz: circulo con iniciales, rotulo, onda lima y cronometro."""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    ancho, alto = 880, 150
    x0 = (W-ancho)//2
    d.rounded_rectangle([x0, y+10, x0+ancho, y+alto+10], 32, fill=(0,0,0,80))
    d.rounded_rectangle([x0, y, x0+ancho, y+alto], 32, fill=(18,20,26,242))
    cy = y + alto//2
    xr = x0+ancho
    d.ellipse([xr-22-88, cy-44, xr-22, cy+44], fill=LIMA)
    d.text((xr-22-44, cy), V(iniciales), font=f_bold(36), fill=(12,14,10,255), anchor='mm')
    der(d, xr-130, cy-52, rotulo, f_med(26), (170,175,185,255))
    import random
    random.seed(7)
    x = xr-130
    for i in range(44):
        hh = random.randint(8, 28)
        d.rounded_rectangle([x-6, cy+16-hh, x, cy+16+hh], 3, fill=LIMA if i < 30 else (90,98,80,255))
        x -= 13
    d.text((x0+34, cy-14), reloj, font=f_med(28), fill=(200,205,215,255))
    if salida: im.save(salida)
    return im

# ─────────────────────────────────────────────────────────────
def placa(numero, bajada, y=620, salida=None):
    """Numero gigante blanco con sombra + bajada."""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    fn = f_bold(230); fb = f_bold(44)
    cx = W//2
    d.text((cx+6, y+98), numero, font=fn, fill=(0,0,0,110), anchor='mm')
    d.text((cx, y+90), numero, font=fn, fill=(255,255,255,255), anchor='mm')
    yy = y + 90 + 150
    while medir(d, bajada, fb)[0] > W-90: fb = _he(fb.size-3, 800)
    d.text((cx+4, yy+5), V(bajada), font=fb, fill=(0,0,0,110), anchor='mm')
    d.text((cx, yy), V(bajada), font=fb, fill=(255,255,255,255), anchor='mm')
    if salida: im.save(salida)
    return im

# ─────────────────────────────────────────────────────────────
def cierre(viejo, nuevo, linea, y=560, salida=None):
    """Placa final: precio tachado -> precio, y una linea de entrega."""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    ancho = 900; x0 = (W-ancho)//2; alto = 420
    d.rounded_rectangle([x0, y+12, x0+ancho, y+alto+12], 34, fill=(0,0,0,90))
    d.rounded_rectangle([x0, y, x0+ancho, y+alto], 34, fill=BLANCO)
    fv = f_bold(64); fnw = f_bold(150); fl = f_med(34)
    wv = medir(d, viejo, fv)[0]
    d.text(((W-wv)//2, y+54), V(viejo), font=fv, fill=GRIS)
    d.line([((W-wv)//2-12, y+54+40), ((W+wv)//2+12, y+54+40)], fill=ROJO, width=8)
    wn = medir(d, nuevo, fnw)[0]
    d.text(((W-wn)//2, y+140), V(nuevo), font=fnw, fill=TINTA)
    wl = medir(d, linea, fl)[0]
    d.text(((W-wl)//2, y+330), V(linea), font=fl, fill=GRIS)
    if salida: im.save(salida)
    return im

# ── piezas extra ─────────────────────────────────────────────
def mito_realidad(mito, realidad, y=420, salida=None, ancho=880):
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    fr = f_med(26); ff = f_bold(40)
    x0 = (W-ancho)//2
    def caja(yy, rot, txt, bg, fg, rotcol):
        lineas, linea = [], ''
        for p in txt.split():
            t = (linea + ' ' + p).strip()
            if medir(d, t, ff)[0] > ancho - 80: lineas.append(linea); linea = p
            else: linea = t
        lineas.append(linea)
        alto = 34 + 40 + len(lineas)*50
        d.rounded_rectangle([x0, yy+10, x0+ancho, yy+alto+10], 26, fill=(0,0,0,80))
        d.rounded_rectangle([x0, yy, x0+ancho, yy+alto], 26, fill=bg)
        der(d, x0+ancho-38, yy+16, rot, fr, rotcol)
        yl = yy + 62
        for l in lineas:
            der(d, x0+ancho-38, yl-6, l, ff, fg); yl += 50
        return alto
    h1 = caja(y, 'מיתוס', mito, BLANCO, TINTA, ROJO)
    h2 = caja(y+h1+26, 'עובדה', realidad, (18,20,26,242), (255,255,255,255), LIMA)
    if salida: im.save(salida)
    return im

def nota_puntaje(valor, etiqueta, y=380, salida=None):
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    fn = f_bold(150); fe = f_med(34)
    col = LIMA if int(valor) >= 8 else (ROJO if int(valor) <= 3 else BLANCO)
    r = 150
    cx = W//2
    d.ellipse([cx-r, y+10, cx+r, y+2*r+10], fill=(0,0,0,90))
    d.ellipse([cx-r, y, cx+r, y+2*r], fill=(18,20,26,240))
    d.ellipse([cx-r, y, cx+r, y+2*r], outline=col, width=9)
    d.text((cx, y+r), str(valor), font=fn, fill=col, anchor='mm')
    we = medir(d, etiqueta, fe)[0]
    d.text((cx-we//2+3, y+2*r+40+4), V(etiqueta), font=fe, fill=(0,0,0,120))
    d.text((cx-we//2, y+2*r+40), V(etiqueta), font=fe, fill=(255,255,255,255))
    if salida: im.save(salida)
    return im

def pagina(titulo, reconoces, gravedad, orden, nunca, antes, y=150, salida=None):
    """La pagina del protocolo, una por cuadro. Es lo que el ganador muestra al cerrar."""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    # 5/12/2026: la pagina tiene que terminar ARRIBA de la pildora del subtitulo
    # (la franja 1295-1470). Antes iba de 180 a 1480 y lo tapaba todo: en el 7 no
    # se veia un solo subtitulo hasta el final. Alto y pasos se ajustan al contenido.
    ancho, alto = 900, 1120
    x0 = (W-ancho)//2
    d.rounded_rectangle([x0, y+14, x0+ancho, y+alto+14], 30, fill=(0,0,0,100))
    d.rounded_rectangle([x0, y, x0+ancho, y+alto], 30, fill=BLANCO)
    nlineas = len(reconoces) + len(gravedad) + len(orden) + len(nunca) + len(antes)
    alto_util = alto - 150 - 40                     # titulo y margen de abajo
    paso = min(48, max(34, int((alto_util - 5*62 - 30) / max(nlineas, 1))))
    fsb  = min(32, max(23, paso - 16))
    fr = f_med(24); ft = f_bold(52); fb = f_bold(fsb); fn = f_bold(min(28, fsb - 3))
    d.rounded_rectangle([x0, y, x0+ancho, y+120], 30, fill=AZUL)
    d.rectangle([x0, y+70, x0+ancho, y+120], fill=AZUL)
    der(d, x0+ancho-38, y+14, "רפואה דחופה: אפס ספקות", f_med(22), (150,200,215,255))
    der(d, x0+ancho-38, y+38, titulo, ft, (255,255,255,255))
    yy = y + 150
    xr = x0+ancho-38
    def bloque(rot, lineas, col=TINTA, num=False, rotcol=GRIS):
        nonlocal yy
        der(d, xr, yy-6, rot, fr, rotcol)
        yy += 36
        for i, l in enumerate(lineas, 1):
            if num:
                c = paso-14
                d.rounded_rectangle([xr-c, yy+2, xr, yy+paso-12], 9, fill=ROJO)
                d.text((xr-c//2, yy+paso//2-5), str(i), font=fn, fill=(255,255,255,255), anchor='mm')
                der(d, xr-c-18, yy-5, l, fb, col)
            else:
                d.ellipse([xr-16, yy+paso//2-7, xr-2, yy+paso//2+7], fill=col)
                der(d, xr-32, yy-5, l, fb, TINTA)
            yy += paso
        yy += 22
    bloque('איך מזהים', reconoces)
    bloque('חומרה', gravedad)
    d.line([(x0+38, yy-12), (x0+ancho-38, yy-12)], fill=(228,228,232,255), width=3)
    bloque('הסדר', orden, num=True)
    d.rounded_rectangle([x0+30, yy-10, x0+ancho-30, yy+len(nunca)*paso+54], 20, fill=(253,235,232,255))
    yy += 14
    bloque('אסור', nunca, col=ROJO, rotcol=ROJO)
    yy += 16
    bloque('לפני שמעבירים את המטופל', antes)
    # recorta la caja a lo que ocupa el contenido: nada de blanco de sobra
    usado = yy + 26
    if usado < y + alto:
        rec = Image.new('RGBA', (W, H), (0,0,0,0)); dr = ImageDraw.Draw(rec)
        dr.rounded_rectangle([x0, y+14, x0+ancho, usado+14], 30, fill=(0,0,0,100))
        dr.rounded_rectangle([x0, y, x0+ancho, usado], 30, fill=BLANCO)
        dr.rounded_rectangle([x0, y, x0+ancho, y+120], 30, fill=AZUL)
        dr.rectangle([x0, y+70, x0+ancho, y+120], fill=AZUL)
        contenido = im.crop((0, y+120, W, usado))
        rec.paste(contenido, (0, y+120), contenido)
        enc = im.crop((0, y, W, y+120))
        rec.paste(enc, (0, y), enc)
        im = rec
    if salida: im.save(salida)
    return im
