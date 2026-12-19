# -*- coding: utf-8 -*-
"""Graficos del clon de Guardia Sin Dudas, version POLACA (18/12/2026, copia de la PT-PT; Montserrat y Arial tienen ą ę ł ś ż ź ć ń ó). 1080x1920.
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
def f_bold(s):  return ImageFont.truetype(FO + '/Montserrat-ExtraBold.ttf', s)
def f_med(s):   return ImageFont.truetype(SYS + '/Arial Bold.ttf', s)
def f_reg(s):   return ImageFont.truetype(SYS + '/Arial.ttf', s)

def medir(d, t, f):
    a = d.textbbox((0,0), t, font=f); return a[2]-a[0], a[3]-a[1]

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
    x = (W - tw)//2
    asc, desc = f.getmetrics()
    ty = cy - (asc+desc)//2 + 4
    for p, a in zip(partes, anchos):
        col = ROJO if (acento and p.strip('.,:;!?').lower() == acento.lower()) else TINTA
        d.text((x, ty), p, font=f, fill=col)
        x += a + esp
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
    d.text((x0+pad, y+pad-4), titulo.upper(), font=ft, fill=GRIS)
    yy = y + pad + 44
    for i,(t, ac) in enumerate(filas, 1):
        d.rounded_rectangle([x0+pad, yy+6, x0+pad+40, yy+46], 10, fill=numcol)
        wn = medir(d, str(i), fn)[0]
        d.text((x0+pad+20-wn//2, yy+10), str(i), font=fn, fill=(255,255,255,255))
        x = x0 + pad + 58
        for p in t.split():
            col = ROJO if (ac and p.strip('.,:').lower() in [a.lower() for a in ac.split()]) else TINTA
            d.text((x, yy+8), p, font=ff, fill=col)
            x += medir(d, p, ff)[0] + medir(d, ' ', ff)[0]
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
        d.rounded_rectangle([x0+22, yy+22, x0+22+48, yy+22+48], 14, fill=ROJO)
        d.line([(x0+36, yy+47),(x0+45, yy+57),(x0+60, yy+34)], fill=(255,255,255,255), width=7)
        d.text((x0+92, yy+16), rotulo.upper(), font=fr, fill=GRIS)
        d.text((x0+92, yy+44), t, font=ff, fill=TINTA)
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
    d.ellipse([x0+22, cy-44, x0+22+88, cy+44], fill=LIMA)
    fi = f_bold(38); wi = medir(d, iniciales, fi)[0]
    d.text((x0+22+44-wi//2, cy-22), iniciales, font=fi, fill=(12,14,10,255))
    d.text((x0+130, cy-42), rotulo.upper(), font=f_med(26), fill=(170,175,185,255))
    # onda
    import random
    random.seed(7)
    x = x0+130
    for i in range(44):
        hh = random.randint(8, 34)
        d.rounded_rectangle([x, cy+6-hh, x+6, cy+6+hh], 3, fill=LIMA if i < 30 else (90,98,80,255))
        x += 13
    d.text((x0+ancho-110, cy-14), reloj, font=f_med(28), fill=(200,205,215,255))
    if salida: im.save(salida)
    return im

# ─────────────────────────────────────────────────────────────
def placa(numero, bajada, y=620, salida=None):
    """Numero gigante blanco con sombra + bajada."""
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    fn = f_bold(230); fb = f_bold(44)
    wn, hn = medir(d, numero, fn)
    d.text(((W-wn)//2+6, y+8), numero, font=fn, fill=(0,0,0,110))
    d.text(((W-wn)//2, y), numero, font=fn, fill=(255,255,255,255))
    wb = medir(d, bajada.upper(), fb)[0]
    yy = y + hn + 46
    d.text(((W-wb)//2+4, yy+5), bajada.upper(), font=fb, fill=(0,0,0,110))
    d.text(((W-wb)//2, yy), bajada.upper(), font=fb, fill=(255,255,255,255))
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
    d.text(((W-wv)//2, y+54), viejo, font=fv, fill=GRIS)
    d.line([((W-wv)//2-12, y+54+40), ((W+wv)//2+12, y+54+40)], fill=ROJO, width=8)
    wn = medir(d, nuevo, fnw)[0]
    d.text(((W-wn)//2, y+140), nuevo, font=fnw, fill=TINTA)
    wl = medir(d, linea.upper(), fl)[0]
    d.text(((W-wl)//2, y+330), linea.upper(), font=fl, fill=GRIS)
    if salida: im.save(salida)
    return im

if __name__ == '__main__':
    o = '/private/tmp/claude-501/s/817963289701/scratchpad/empl/demo'
    os.makedirs(o, exist_ok=True)
    subtitulo('rozwarstwienie aorty', 'rozwarstwienie', o+'/sub.png')
    tarjeta_orden('W TEJ KOLEJNOŚCI', [('Najpierw tętno', 'tętno'), ('Potem ciśnienie', 'ciśnienie'), ('Angio-TK teraz', 'Angio-TK')], salida=o+'/orden.png')
    tarjeta_triage('SALA 4 - TRIAŻ', ['Pokrzywka uogólniona', 'Puchną wargi', 'Zaczyna świszczeć'], salida=o+'/triage.png')
    nota_voz('DR', 'Specjalista dyżurny', '00:06', salida=o+'/voz.png')
    placa('180', 'protokołów dla dorosłych', salida=o+'/placa.png')
    cierre('399 zł', '79,99 zł', 'jedna płatność - PDF od razu', salida=o+'/cierre.png')
    print('demo listo')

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
        d.text((x0+38, yy+24), rot.upper(), font=fr, fill=rotcol)
        yl = yy + 62
        for l in lineas:
            d.text((x0+38, yl), l, font=ff, fill=fg); yl += 50
        return alto
    h1 = caja(y, 'mit', mito, BLANCO, TINTA, ROJO)
    d.line([(x0+38, y+70), (x0+ancho-60, y+70)], fill=ROJO, width=0)
    h2 = caja(y+h1+26, 'rzeczywistość', realidad, (18,20,26,242), (255,255,255,255), LIMA)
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
    wn, hn = medir(d, str(valor), fn)
    d.text((cx-wn//2, y+r-hn//2-18), str(valor), font=fn, fill=col)
    we = medir(d, etiqueta.upper(), fe)[0]
    d.text((cx-we//2+3, y+2*r+40+4), etiqueta.upper(), font=fe, fill=(0,0,0,120))
    d.text((cx-we//2, y+2*r+40), etiqueta.upper(), font=fe, fill=(255,255,255,255))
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
    d.text((x0+38, y+28), "MEDYCYNA RATUNKOWA - ZERO WĄTPLIWOŚCI", font=f_med(22), fill=(150,200,215,255))
    d.text((x0+38, y+58), titulo.upper(), font=ft, fill=(255,255,255,255))
    yy = y + 150
    def bloque(rot, lineas, col=TINTA, num=False, rotcol=GRIS):
        nonlocal yy
        d.text((x0+38, yy), rot.upper(), font=fr, fill=rotcol)
        yy += 36
        for i, l in enumerate(lineas, 1):
            if num:
                d.rounded_rectangle([x0+38, yy+2, x0+38+paso-14, yy+paso-12], 9, fill=ROJO)
                wn = medir(d, str(i), fn)[0]
                d.text((x0+38+(paso-14)//2-wn//2, yy+5), str(i), font=fn, fill=(255,255,255,255))
                d.text((x0+90, yy+2), l, font=fb, fill=col)
            else:
                d.ellipse([x0+40, yy+paso//2-7, x0+54, yy+paso//2+7], fill=col)
                d.text((x0+70, yy+2), l, font=fb, fill=TINTA)
            yy += paso
        yy += 22
    bloque('jak się objawia', reconoces)
    bloque('ciężkość stanu', gravedad)
    d.line([(x0+38, yy-12), (x0+ancho-38, yy-12)], fill=(228,228,232,255), width=3)
    bloque('kolejność', orden, num=True)
    d.rounded_rectangle([x0+30, yy-10, x0+ancho-30, yy+len(nunca)*paso+54], 20, fill=(253,235,232,255))
    yy += 14
    bloque('nigdy', nunca, col=ROJO, rotcol=ROJO)
    yy += 16
    bloque('zanim przekażesz pacjenta', antes)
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
