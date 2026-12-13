# -*- coding: utf-8 -*-
"""Graficos de los 5 formatos nuevos de las renovaciones del 10/12/2026 (AD16-AD20)
de Emergency Medicine: No Guesswork. Mismo codigo visual que la tanda 1 (lima, rojo,
cajas blancas), formatos que la tanda no tenia: chat, reloj, monitor, comentario y
pantalla dividida. 1080x1920, RGBA transparente.
"""
import math, random
from PIL import Image, ImageDraw
from em_gfx import (W, H, BLANCO, TINTA, ROJO, GRIS, LIMA, f_bold, f_med, f_reg, medir)

VERDE_MON = (60, 255, 120, 255)
AMBAR = (255, 196, 0, 255)
CIAN = (0, 220, 255, 255)
AZUL_IOS = (10, 132, 255, 255)
GRIS_IOS = (233, 233, 235, 255)


def _lienzo():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def _envolver(d, texto, f, ancho):
    lineas, cur = [], ''
    for p in texto.split():
        t = (cur + ' ' + p).strip()
        if medir(d, t, f)[0] <= ancho: cur = t
        else: lineas.append(cur); cur = p
    if cur: lineas.append(cur)
    return lineas


# ── 1 · Chat de guardia ─────────────────────────────────────────────
def chat(cabecera, msgs, escribiendo=False, y=170, salida=None):
    """Hilo de mensajes. msgs = [(lado, texto, color)] lado 'in' (gris, izq) u 'out' (azul, der).
    color opcional: 'rojo' para la burbuja de salida en rojo."""
    im, d = _lienzo()
    x0, ancho = 70, W - 140
    # cabecera tipo iMessage
    d.rounded_rectangle([x0, y + 8, x0 + ancho, y + 128 + 8], 30, fill=(0, 0, 0, 70))
    d.rounded_rectangle([x0, y, x0 + ancho, y + 128], 30, fill=(250, 250, 252, 245))
    d.ellipse([x0 + 28, y + 24, x0 + 28 + 80, y + 104], fill=ROJO)
    fi = f_bold(34); t = 'ER'; wi = medir(d, t, fi)[0]
    d.text((x0 + 68 - wi // 2, y + 44), t, font=fi, fill=BLANCO)
    d.text((x0 + 132, y + 26), cabecera, font=f_bold(38), fill=TINTA)
    d.text((x0 + 132, y + 76), 'now', font=f_reg(26), fill=GRIS)
    yy = y + 160
    fm = f_med(40)
    for lado, texto, *col in msgs:
        lineas = _envolver(d, texto, fm, 640)
        tw = max(medir(d, l, fm)[0] for l in lineas)
        bh = 34 + len(lineas) * 52
        if lado == 'in':
            bx0, bx1, fondo, tinta = x0, x0 + tw + 64, GRIS_IOS, TINTA
            if col and col[0] == 'rojo': fondo, tinta = ROJO, BLANCO
        elif lado == 'info':   # rotulo centrado gris (llamadas perdidas, "Delivered")
            fi2 = f_med(30); wi2 = medir(d, texto, fi2)[0]
            px0 = x0 + ancho // 2 - wi2 // 2 - 28
            d.rounded_rectangle([px0, yy, px0 + wi2 + 56, yy + 54], 27, fill=(20, 22, 26, 200))
            d.text((px0 + 28, yy + 9), texto, font=fi2, fill=(240, 240, 245, 255))
            yy += 76
            continue
        else:
            fondo = ROJO if (col and col[0] == 'rojo') else AZUL_IOS
            bx0, bx1, tinta = x0 + ancho - tw - 64, x0 + ancho, BLANCO
        d.rounded_rectangle([bx0, yy + 6, bx1, yy + bh + 6], 40, fill=(0, 0, 0, 60))
        d.rounded_rectangle([bx0, yy, bx1, yy + bh], 40, fill=fondo)
        ty = yy + 18
        for l in lineas:
            d.text((bx0 + 32, ty), l, font=fm, fill=tinta); ty += 52
        yy += bh + 22
    if escribiendo:
        d.rounded_rectangle([x0, yy, x0 + 150, yy + 84], 40, fill=GRIS_IOS)
        for k in range(3):
            cx = x0 + 42 + k * 34
            d.ellipse([cx - 10, yy + 32, cx + 10, yy + 52], fill=(150, 150, 156, 255))
    if salida: im.save(salida)
    return im


# ── 2 · Reloj en cuenta regresiva ───────────────────────────────────
def reloj(seg, rojo=False, rotulo='UNTIL THE CATH LAB', y=150, salida=None):
    im, d = _lienzo()
    txt = '%02d:%02d' % (seg // 60, seg % 60)
    fn = f_bold(190)
    tw, th = medir(d, txt, fn)
    ancho = tw + 120
    x0 = (W - ancho) // 2
    alto = 300
    d.rounded_rectangle([x0, y + 10, x0 + ancho, y + alto + 10], 40, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x0, y, x0 + ancho, y + alto], 40, fill=(14, 16, 20, 235))
    col = ROJO if rojo else LIMA
    d.text(((W - tw) // 2, y + 22), txt, font=fn, fill=col)
    fr = f_med(30); rw = medir(d, rotulo, fr)[0]
    d.text(((W - rw) // 2, y + alto - 62), rotulo, font=fr, fill=(190, 195, 205, 255))
    # barra de progreso
    frac = max(0.0, min(1.0, seg / 90.0))
    d.rounded_rectangle([x0 + 40, y + alto - 20, x0 + ancho - 40, y + alto - 10], 5, fill=(60, 64, 72, 255))
    d.rounded_rectangle([x0 + 40, y + alto - 20, x0 + 40 + int((ancho - 80) * frac), y + alto - 10], 5, fill=col)
    if salida: im.save(salida)
    return im


# ── 3 · Monitor de signos vitales ───────────────────────────────────
def _ecg(t):
    """Forma de un latido, t en [0,1)."""
    v = 0.0
    v += 0.12 * math.exp(-((t - 0.18) / 0.035) ** 2)            # P
    v -= 0.10 * math.exp(-((t - 0.36) / 0.012) ** 2)            # Q
    v += 1.00 * math.exp(-((t - 0.40) / 0.014) ** 2)            # R
    v -= 0.25 * math.exp(-((t - 0.44) / 0.014) ** 2)            # S
    v += 0.25 * math.exp(-((t - 0.66) / 0.06) ** 2)             # T
    return v


def monitor(filas, fase=0.0, y=140, salida=None):
    """Panel de monitor. filas = [(etiqueta, valor, color)] color: 'verde','ambar','rojo','cian'.
    fase 0..1 = barrido del trazo (se animan varios cuadros)."""
    im, d = _lienzo()
    x0, ancho, alto = 60, W - 120, 250 + len(filas) * 112
    d.rounded_rectangle([x0, y + 10, x0 + ancho, y + alto + 10], 30, fill=(0, 0, 0, 110))
    d.rounded_rectangle([x0, y, x0 + ancho, y + alto], 30, fill=(4, 10, 8, 232))
    d.rounded_rectangle([x0, y, x0 + ancho, y + alto], 30, outline=(40, 90, 60, 255), width=3)
    d.text((x0 + 34, y + 22), 'BED 4  ·  MONITOR', font=f_med(26), fill=(120, 200, 150, 255))
    # trazo de ECG con barrido
    gx0, gx1, gy = x0 + 34, x0 + ancho - 34, y + 150
    n = gx1 - gx0
    corte = int(n * fase)
    pts = []
    for i in range(n):
        t = (i / n * 3.2) % 1.0
        pts.append((gx0 + i, gy - _ecg(t) * 85))
    viejo = [p for k, p in enumerate(pts) if k > corte + 28]
    nuevo = [p for k, p in enumerate(pts) if k <= corte]
    if len(viejo) > 1: d.line(viejo, fill=(40, 140, 80, 255), width=5)
    if len(nuevo) > 1: d.line(nuevo, fill=VERDE_MON, width=6)
    if nuevo:
        cx, cy = nuevo[-1]; d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(200, 255, 210, 255))
    cols = {'verde': VERDE_MON, 'ambar': AMBAR, 'rojo': ROJO, 'cian': CIAN}
    yy = y + 250
    for et, val, c in filas:
        col = cols.get(c, VERDE_MON)
        d.text((x0 + 40, yy + 28), et, font=f_med(34), fill=col)
        fv = f_bold(84); vw = medir(d, val, fv)[0]
        d.text((x0 + ancho - 40 - vw, yy - 6), val, font=fv, fill=col)
        d.line([(x0 + 34, yy + 100), (x0 + ancho - 34, yy + 100)], fill=(30, 60, 45, 255), width=2)
        yy += 112
    if salida: im.save(salida)
    return im


# ── 4 · Comentario respondido ───────────────────────────────────────
def comentario(usuario, texto, likes='1,204', y=210, salida=None):
    im, d = _lienzo()
    x0, ancho = 70, W - 140
    fm = f_med(42)
    lineas = _envolver(d, texto, fm, ancho - 290)
    alto = 150 + len(lineas) * 56
    # rotulo "Reply to ..." estilo respuesta en video
    fr = f_med(28)
    rot = 'Replying to ' + usuario
    rw = medir(d, rot, fr)[0]
    d.rounded_rectangle([x0, y - 70, x0 + rw + 60, y - 14], 28, fill=LIMA)
    d.text((x0 + 30, y - 62), rot, font=fr, fill=(12, 14, 10, 255))
    d.rounded_rectangle([x0, y + 10, x0 + ancho, y + alto + 10], 34, fill=(0, 0, 0, 80))
    d.rounded_rectangle([x0, y, x0 + ancho, y + alto], 34, fill=BLANCO)
    d.ellipse([x0 + 30, y + 30, x0 + 30 + 96, y + 126], fill=(205, 210, 220, 255))
    d.ellipse([x0 + 60, y + 46, x0 + 96, y + 82], fill=(150, 156, 168, 255))
    d.pieslice([x0 + 44, y + 84, x0 + 112, y + 150], 180, 360, fill=(150, 156, 168, 255))
    d.text((x0 + 150, y + 30), usuario, font=f_bold(32), fill=GRIS)
    ty = y + 78
    for l in lineas:
        d.text((x0 + 150, ty), l, font=fm, fill=TINTA); ty += 56
    # corazon + likes
    hx, hy = x0 + ancho - 70, y + 44
    d.ellipse([hx - 22, hy, hx, hy + 22], fill=ROJO); d.ellipse([hx - 4, hy, hx + 18, hy + 22], fill=ROJO)
    d.polygon([(hx - 22, hy + 14), (hx + 18, hy + 14), (hx - 2, hy + 40)], fill=ROJO)
    fl = f_reg(24); lw = medir(d, likes, fl)[0]
    d.text((hx - 2 - lw // 2, hy + 48), likes, font=fl, fill=GRIS)
    if salida: im.save(salida)
    return im


# ── 5 · Pantalla dividida: etiquetas de cada mitad ─────────────────
def etiqueta_mitad(rotulo, items, malo, y, salida=None, tachar=False):
    """Pildora de rotulo + items. malo=True -> rojo con cruz; False -> lima con check."""
    im, d = _lienzo()
    col = ROJO if malo else LIMA
    tinta = BLANCO if malo else (12, 14, 10, 255)
    fr = f_bold(38)
    rw = medir(d, rotulo, fr)[0]
    x0 = 60
    d.rounded_rectangle([x0, y + 6, x0 + rw + 70, y + 82], 38, fill=(0, 0, 0, 80))
    d.rounded_rectangle([x0, y, x0 + rw + 70, y + 76], 38, fill=col)
    d.text((x0 + 35, y + 16), rotulo, font=fr, fill=tinta)
    yy = y + 100
    fi = f_bold(44)
    for it in items:
        iw = medir(d, it, fi)[0]
        d.rounded_rectangle([x0, yy + 6, x0 + iw + 120, yy + 82], 20, fill=(0, 0, 0, 70))
        d.rounded_rectangle([x0, yy, x0 + iw + 120, yy + 76], 20, fill=BLANCO)
        cx, cy = x0 + 44, yy + 38
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=col)
        if malo:
            d.line([(cx - 9, cy - 9), (cx + 9, cy + 9)], fill=BLANCO, width=6)
            d.line([(cx - 9, cy + 9), (cx + 9, cy - 9)], fill=BLANCO, width=6)
        else:
            d.line([(cx - 11, cy + 1), (cx - 3, cy + 10), (cx + 12, cy - 9)], fill=(12, 14, 10, 255), width=6)
        d.text((x0 + 84, yy + 12), it, font=fi, fill=TINTA)
        if tachar:
            d.line([(x0 + 80, yy + 40), (x0 + 96 + iw, yy + 40)], fill=ROJO, width=6)
        yy += 92
    if salida: im.save(salida)
    return im


def divisor(salida=None):
    im, d = _lienzo()
    d.rectangle([0, H // 2 - 5, W, H // 2 + 5], fill=BLANCO)
    if salida: im.save(salida)
    return im


if __name__ == '__main__':
    import os, sys
    o = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
    chat('Bed 4 · ER', [('in', 'Chest pain tearing straight through to the back'),
                        ('in', 'Okay to start the heparin?'), ('out', 'STOP.', 'rojo')],
         escribiendo=False, salida=o + '/chat.png')
    reloj(73, salida=o + '/reloj.png'); reloj(61, rojo=True, salida=o + '/reloj_r.png')
    monitor([('HR', '112', 'verde'), ('NIBP  R ARM', '180/96', 'ambar'), ('NIBP  L ARM', '110/64', 'rojo')],
            fase=0.6, salida=o + '/monitor.png')
    comentario('@nightshift_md', 'every doctor knows this. basic stuff', salida=o + '/coment.png')
    etiqueta_mitad('WHAT MOST ORDER', ['Heparin', 'Cath lab'], True, 120, salida=o + '/top.png', tachar=True)
    etiqueta_mitad('WHAT KEEPS HIM ALIVE', ['BP in both arms', 'CT angio'], False, 1080, salida=o + '/bot.png')
    print('ok')
