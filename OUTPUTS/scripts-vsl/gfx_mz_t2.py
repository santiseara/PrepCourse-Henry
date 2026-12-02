# -*- coding: utf-8 -*-
"""Overlays de la TANDA 2 de Musicograma (2026-12-02), alineada a la landing.

Reusa el esqueleto del formato avatar (gfx_mz_av) y agrega UNA pieza nueva:
`caja_mono`, que es la caja blanca del ESTATICO GANADOR calcada (texto
monoespaciado en MAYUSCULA alineado a la izquierda). El A2 es el clon hablado
de ese estatico, asi que su sticker de apertura tiene que ser su misma caja.

Uso: python3 gfx_mz_t2.py <carpeta_ov>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from gfx_mz_av import (W, H, BOLD, TINTA, BLANCO, AMAR, f,
                       sticker_hook, sticker_amarillo)

MONO = '/System/Library/Fonts/Supplemental/Andale Mono.ttf'
# la caja quemada de ellos ocupa x 39..1045 e y 240..441 en 1080x1920:
# el sticker va de x 30 a 1050 y su alto minimo es 294 para taparla entera.
BOX_X0, BOX_X1, BOX_Y0, BOX_ALTO_MIN = 30, 1050, 158, 294
PAD_L, PAD_T, PAD_B = 44, 52, 58


def caja_mono(lineas, path, y0=BOX_Y0):
    """La caja del estatico ganador: blanca, mono en MAYUSCULA, a la izquierda."""
    lineas = [l.upper() for l in lineas]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = 54
    while s > 26:
        fnt = ImageFont.truetype(MONO, s)
        if max(d.textlength(l, font=fnt) for l in lineas) <= BOX_X1 - BOX_X0 - 2 * PAD_L:
            break
        s -= 1
    fnt = ImageFont.truetype(MONO, s)
    paso = int(s * 1.52)
    # el offset se toma UNA sola vez: medido linea por linea, las que llevan tilde
    # (ATENCION, MEMORIA no, pero ATENCIÓN si) se alinean por el acento y se corren.
    off = fnt.getbbox('A')
    cap = off[3] - off[1]
    alto = max(PAD_T + cap + (len(lineas) - 1) * paso + PAD_B, BOX_ALTO_MIN)
    d.rounded_rectangle((BOX_X0 + 3, y0 + 7, BOX_X1 + 3, y0 + alto + 7), 26, fill=(0, 0, 0, 55))
    d.rounded_rectangle((BOX_X0, y0, BOX_X1, y0 + alto), 26, fill=BLANCO)
    for i, l in enumerate(lineas):
        d.text((BOX_X0 + PAD_L - off[0], y0 + PAD_T + i * paso - off[1]), l, font=fnt, fill=TINTA)
    im.save(path)
    return alto


def placa_cierre2(titulo, sub, boton, path):
    """Como la de ellos, con un renglon mas chico abajo del titulo (precio / garantia)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ft = f(BOLD, 54)
    while d.textlength(titulo, font=ft) > W - 250 and ft.size > 30:
        ft = f(BOLD, ft.size - 2)
    fs = f(BOLD, 40)
    while d.textlength(sub, font=fs) > W - 250 and fs.size > 24:
        fs = f(BOLD, fs.size - 2)
    bw = max(d.textlength(titulo, font=ft), d.textlength(sub, font=fs)) + 120
    bh = int(ft.size * 1.35 + fs.size * 1.45 + 44)
    x0, y0 = (W - bw) / 2, 540
    d.rounded_rectangle((x0 + 3, y0 + 7, x0 + bw + 3, y0 + bh + 7), 26, fill=(0, 0, 0, 60))
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 26, fill=BLANCO)
    ty = y0 + 24
    d.text(((W - d.textlength(titulo, font=ft)) / 2, ty), titulo, font=ft, fill=TINTA)
    d.text(((W - d.textlength(sub, font=fs)) / 2, ty + ft.size * 1.35), sub, font=fs, fill=TINTA)
    fb = f(BOLD, 44)
    bw2, bh2 = d.textlength(boton, font=fb) + 130, 104
    x1, y1 = (W - bw2) / 2, y0 + bh + 30
    d.rounded_rectangle((x1 + 3, y1 + 7, x1 + bw2 + 3, y1 + bh2 + 7), 52, fill=(0, 0, 0, 60))
    d.rounded_rectangle((x1, y1, x1 + bw2, y1 + bh2), 52, fill=AMAR)
    tw = d.textlength(boton, font=fb)
    d.text(((W - tw) / 2 - 18, y1 + (bh2 - fb.size * 1.25) / 2), boton, font=fb, fill=TINTA)
    ax, ay = (W + tw) / 2 + 14, y1 + bh2 / 2
    d.line([(ax, ay - 20), (ax, ay + 18)], fill=TINTA, width=7)
    d.line([(ax - 15, ay + 4), (ax, ay + 20), (ax + 15, ay + 4)], fill=TINTA, width=7, joint='curve')
    im.save(path)


ADS = {
    1: dict(hook=('Terminó el recreo', 'Y NADIE SE ENTERÓ 🙄'),
            am=['Pongo 2 minutos', 'de musicograma 🎶'],
            am2=['Y vuelven a la sala', 'enteros ✅'],
            chips=['ATENCIÓN', 'RITMO', 'CALMA'],
            cierre=('25 videos listos', 'desde $17.990 · acceso al instante', 'SABER MÁS')),
    2: dict(mono=['El ritmo ordena el cerebro.',
                  'El ritmo regula la atención.',
                  'El ritmo fortalece la memoria.'],
            am=['Atención, seguimiento', 'visual y memoria 🧠'],
            am2=['No hace falta', 'saber una nota ✅'],
            chips=['PIZARRA', 'TELE', 'CELULAR'],
            cierre=('25 musicogramas', 'desde $17.990 · acceso al instante', 'SABER MÁS')),
    3: dict(hook=('25 videos listos', 'CERO PREPARACIÓN ✅'),
            am=['Vivaldi · Mozart', 'Beethoven · Bach 🎶'],
            am2=['Y 8 bonos para', 'imprimir ✨'],
            chips=['ACCESO PARA SIEMPRE'],
            cierre=('7 días de garantía', 'desde $17.990 · te devuelven todo', 'SABER MÁS')),
}

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for n, o in ADS.items():
        if 'mono' in o:
            a = caja_mono(o['mono'], f'{out}/a{n}_s1.png')
            print('a%d caja mono alto %d' % (n, a))
        else:
            sticker_hook(o['hook'][0], o['hook'][1], f'{out}/a{n}_s1.png')
        sticker_amarillo(o['am'], f'{out}/a{n}_s2.png')
        sticker_amarillo(o['am2'], f'{out}/a{n}_s3.png', chips=o['chips'])
        placa_cierre2(*o['cierre'], f'{out}/a{n}_cierre.png')
        print('a%d ok' % n)
