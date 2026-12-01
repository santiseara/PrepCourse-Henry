# -*- coding: utf-8 -*-
"""Overlays del formato AVATAR de Musicograma (clon del ad 3636861283137228).
Tres stickers que se relevan + placa de cierre con boton amarillo, todo a 1080x1920.
Medidas sacadas de su ad a 360x640 y multiplicadas por 3.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BOLD = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
REG = '/System/Library/Fonts/Supplemental/Arial.ttf'
EMOJI = '/System/Library/Fonts/Apple Color Emoji.ttc'
TINTA = (26, 26, 26, 255)
ROJO = (214, 36, 44, 255)          # su segunda linea va en rojo sobre caja blanca
AMAR = (255, 214, 0, 255)          # su sticker amarillo
BLANCO = (255, 255, 255, 255)
EMO = set('🎶😊👇👆🎵👀✨🙋🤫🎄🧠🙄✅⏱️🔊')


def f(p, s): return ImageFont.truetype(p, s)


def emoji_img(ch, px):
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    try:
        ImageDraw.Draw(im).text((0, 0), ch, font=ImageFont.truetype(EMOJI, 160), embedded_color=True)
    except Exception:
        return None
    bb = im.getbbox()
    if not bb:
        return None
    im = im.crop(bb)
    r = px / im.height
    return im.resize((max(1, int(im.width * r)), px), Image.LANCZOS)


def partir(t):
    txt, emos = '', []
    for c in t:
        (emos.append(c) if c in EMO else None)
        if c not in EMO:
            txt += c
    return txt.rstrip(), emos


def _linea(d, im, txt, fnt, color, cx, y):
    t, em = partir(txt)
    wt = d.textlength(t, font=fnt)
    we = sum(fnt.size * 1.05 for _ in em)
    x = cx - (wt + we) / 2
    d.text((x, y), t, font=fnt, fill=color)
    ex = x + wt + fnt.size * 0.16
    for ch in em:
        g = emoji_img(ch, int(fnt.size * 0.92))
        if g:
            im.alpha_composite(g, (int(ex), int(y + fnt.size * 0.14)))
            ex += g.width + fnt.size * 0.10
    return max(wt + we, 1)


def sticker_hook(l1, l2, path, y0=158, size1=46, size2=66, pad=30, alto=294):
    """Su sticker de apertura: caja blanca, primera linea en gris oscuro y la segunda en ROJO."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f1, f2 = f(BOLD, size1), f(BOLD, size2)
    w1 = d.textlength(partir(l1)[0], font=f1)
    w2 = d.textlength(partir(l2)[0], font=f2) + len(partir(l2)[1]) * size2 * 1.05
    while max(w1, w2) + 2 * pad > W - 90 and f2.size > 30:
        f1, f2 = f(BOLD, f1.size - 2), f(BOLD, f2.size - 2)
        w1 = d.textlength(partir(l1)[0], font=f1)
        w2 = d.textlength(partir(l2)[0], font=f2) + len(partir(l2)[1]) * f2.size * 1.05
    # ancho fijo de 1020 px (x 30 a 1050): su caja quemada ocupa casi todo el ancho
    # (x 39 a 1045 en 1080x1920) y con una caja al ancho del texto le asomaban los costados.
    bw = 1020.0
    # la caja tiene que TAPAR la caja quemada de ellos (y 240 a 441 en 1080x1920),
    # asi que su alto se fuerza a 294 px aunque el texto ocupe menos
    bh = max(int(f1.size * 1.34 + f2.size * 1.38 + pad * 1.1), int(alto))
    x0 = (W - bw) / 2
    d.rounded_rectangle((x0 + 3, y0 + 6, x0 + bw + 3, y0 + bh + 6), 30, fill=(0, 0, 0, 55))
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 30, fill=BLANCO)
    ty = y0 + pad * 0.52
    _linea(d, im, l1, f1, TINTA, W / 2, ty)
    _linea(d, im, l2, f2, ROJO, W / 2, ty + f1.size * 1.34)
    im.save(path)


def sticker_amarillo(lineas, path, y0=480, size=40, pad=24, giro=-3.0, chips=None):
    """Su sticker amarillo, apenas rotado, arriba a la izquierda. chips = pastillas blancas abajo."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cap = Image.new('RGBA', (W, 560), (0, 0, 0, 0))
    d = ImageDraw.Draw(cap)
    fnt = f(BOLD, size)
    anchos = [d.textlength(partir(l)[0], font=fnt) + len(partir(l)[1]) * size * 1.05 for l in lineas]
    bw = max(anchos) + 2 * pad
    bh = int(size * 1.32 * len(lineas) + pad)
    x0 = 56
    d.rounded_rectangle((x0, 10, x0 + bw, 10 + bh), 10, fill=AMAR)
    ty = 10 + pad * 0.45
    for i, l in enumerate(lineas):
        t, em = partir(l)
        wt = d.textlength(t, font=fnt)
        d.text((x0 + pad, ty + i * size * 1.32), t, font=fnt, fill=TINTA)
        ex = x0 + pad + wt + size * 0.16
        for ch in em:
            g = emoji_img(ch, int(size * 0.9))
            if g:
                cap.alpha_composite(g, (int(ex), int(ty + i * size * 1.32 + size * 0.12)))
                ex += g.width + size * 0.1
    cap = cap.rotate(giro, resample=Image.BICUBIC, center=(x0 + bw / 2, 10 + bh / 2))
    im.alpha_composite(cap, (0, int(y0)))
    if chips:
        d2 = ImageDraw.Draw(im)
        fc = f(BOLD, 30)
        cx = 56
        cy = y0 + bh + 44
        for c in chips:
            t, em = partir(c)
            wt = d2.textlength(t, font=fc)
            cw = wt + 56
            d2.rounded_rectangle((cx, cy, cx + cw, cy + 52), 26, fill=BLANCO)
            d2.text((cx + 28, cy + 10), t, font=fc, fill=TINTA)
            cx += cw + 16
    im.save(path)


def placa_cierre(titulo, boton, path):
    """Su cierre: caja blanca con el entregable y boton amarillo con la flecha."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fnt = f(BOLD, 52)
    while d.textlength(titulo, font=fnt) > W - 240 and fnt.size > 30:
        fnt = f(BOLD, fnt.size - 2)
    bw = d.textlength(titulo, font=fnt) + 110
    bh = int(fnt.size * 2.0)
    x0, y0 = (W - bw) / 2, 560
    d.rounded_rectangle((x0 + 3, y0 + 7, x0 + bw + 3, y0 + bh + 7), 26, fill=(0, 0, 0, 60))
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 26, fill=BLANCO)
    d.text(((W - d.textlength(titulo, font=fnt)) / 2, y0 + (bh - fnt.size * 1.25) / 2), titulo, font=fnt, fill=TINTA)
    fb = f(BOLD, 44)
    bw2 = d.textlength(boton, font=fb) + 130
    bh2 = 104
    x1, y1 = (W - bw2) / 2, y0 + bh + 30
    d.rounded_rectangle((x1 + 3, y1 + 7, x1 + bw2 + 3, y1 + bh2 + 7), 52, fill=(0, 0, 0, 60))
    d.rounded_rectangle((x1, y1, x1 + bw2, y1 + bh2), 52, fill=AMAR)
    tw = d.textlength(boton, font=fb)
    d.text(((W - tw) / 2 - 18, y1 + (bh2 - fb.size * 1.25) / 2), boton, font=fb, fill=TINTA)
    # flecha hacia abajo, como la de ellos
    ax, ay = (W + tw) / 2 + 14, y1 + bh2 / 2
    d.line([(ax, ay - 20), (ax, ay + 18)], fill=TINTA, width=7)
    d.line([(ax - 15, ay + 4), (ax, ay + 20), (ax + 15, ay + 4)], fill=TINTA, width=7, joint='curve')
    im.save(path)


CHIPS = ['ATENCIÓN', 'RITMO', 'ESCUCHA']
ADS = {
    1: dict(hook=('POV: el ejercicio de la hoja', 'SE TRABÓ 🙄'),
            am=['Pongo 2 minutos', 'de musicograma 🎶'],
            am2=['Y vuelven a la hoja', 'enteros ✅']),
    2: dict(hook=('Así entrenamos', 'LA ESCUCHA ACTIVA 🎶'),
            am=['2 minutos y la sala', 'se concentra 😊'],
            am2=['Esto se llama', 'musicograma ✅']),
    3: dict(hook=('¿Cómo entreno la escucha activa?', 'CON MOZART 🎶'),
            am=['Dos minutos y una', 'línea de color 🎶'],
            am2=['25 musicogramas', 'listos para poner ✅']),
}

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for n, o in ADS.items():
        sticker_hook(o['hook'][0], o['hook'][1], f'{out}/a{n}_s1.png')
        sticker_amarillo(o['am'], f'{out}/a{n}_s2.png')
        sticker_amarillo(o['am2'], f'{out}/a{n}_s3.png', chips=CHIPS)
        placa_cierre('25 musicogramas listos', 'SABER MÁS', f'{out}/a{n}_cierre.png')
    print('ok')
