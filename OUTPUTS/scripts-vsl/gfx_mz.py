# -*- coding: utf-8 -*-
"""Overlays del clon de Muzykogram (PL) para Argentina.
Replica su caja-sticker blanca redondeada y su pastilla chica, en 1080x1920.
Las medidas salen de MEDIR sus videos a 720x1280 y multiplicar por 1.5.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
DIR = os.path.dirname(os.path.abspath(__file__))
BOLD = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
BOLDIT = '/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf'
EMOJI = '/System/Library/Fonts/Apple Color Emoji.ttc'
TINTA = (26, 26, 26, 255)
BLANCO = (255, 255, 255, 255)   # opaco: con 250 el texto polaco de abajo se transparentaba

def f(path, size):
    return ImageFont.truetype(path, size)

def emoji_img(ch, px):
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fe = ImageFont.truetype(EMOJI, 160)
    try:
        d.text((0, 0), ch, font=fe, embedded_color=True)
    except TypeError:
        d.text((0, 0), ch, font=fe)
    bb = im.getbbox()
    if not bb:
        return None
    im = im.crop(bb)
    r = px / im.height
    return im.resize((max(1, int(im.width * r)), px), Image.LANCZOS)

EMO = set('🎶😊👇👆🎵👀✨🙋🤫🎄🧠🫶⏱️🔊')

def partir(t):
    """Separa el texto de los emojis finales de cada linea."""
    txt, emos = '', []
    for c in t:
        if c in EMO:
            emos.append(c)
        else:
            txt += c
    return txt.rstrip(), emos

def caja(lineas, box, size, path, radio=40, italic=False, pad=34, lh=1.30, upper=False):
    """Caja blanca redondeada con texto centrado. box = (x0,y0,x1,y1) en 1080x1920."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    # sombra suave como la de ellos
    d.rounded_rectangle((x0 + 3, y0 + 7, x1 + 3, y1 + 7), radio, fill=(0, 0, 0, 55))
    d.rounded_rectangle((x0, y0, x1, y1), radio, fill=BLANCO)
    fnt = f(BOLDIT if italic else BOLD, size)
    L = [l.upper() if upper else l for l in lineas]
    anchos = []
    for l in L:
        t, em = partir(l)
        w = d.textlength(t, font=fnt) + sum(size * 1.05 for _ in em)
        anchos.append(w)
    while max(anchos) > (x1 - x0) - 2 * pad and fnt.size > 20:
        fnt = f(BOLDIT if italic else BOLD, fnt.size - 2)
        anchos = []
        for l in L:
            t, em = partir(l)
            anchos.append(d.textlength(t, font=fnt) + sum(fnt.size * 1.05 for _ in em))
    paso = fnt.size * lh
    ytot = paso * len(L)
    ty = y0 + ((y1 - y0) - ytot) / 2 + (fnt.size * 0.06)
    for i, l in enumerate(L):
        t, em = partir(l)
        wt = d.textlength(t, font=fnt)
        we = sum(fnt.size * 1.05 for _ in em)
        sx = (x0 + x1) / 2 - (wt + we) / 2
        d.text((sx, ty + i * paso), t, font=fnt, fill=TINTA)
        ex = sx + wt + fnt.size * 0.16
        for ch in em:
            g = emoji_img(ch, int(fnt.size * 0.92))
            if g:
                im.alpha_composite(g, (int(ex), int(ty + i * paso + fnt.size * 0.12)))
                ex += g.width + fnt.size * 0.10
    im.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    # V1 - clon de su POV (39,12 s): caja casi de ancho completo, 3 lineas en mayuscula
    caja(['POV: EL EJERCICIO DE LA HOJA SE TRABÓ.',
          'CONVERTÍS LA PANTALLA EN UN RECREO ACTIVO.',
          'NADA PARA IMPRIMIR. NADA PARA PREPARAR.'],
         (30, 222, 1052, 452), 37, f'{out}/v1_caja.png', radio=40, pad=26, lh=1.42)
    # V2 - clon de "Tak cwiczymy" (26,11 s): caja + dos pastillas que se relevan
    caja(['Así entrenamos', 'la escucha activa', 'con Mozart 🎶'],
         (176, 258, 904, 514), 54, f'{out}/v2_caja.png', radio=44, pad=30, lh=1.42)
    # su pastilla es mas ancha que la caja: va de x 110 a 965 en 1080, si no asoman "to" y "ej"
    caja(['2 minutos y toda la sala concentrada 😊'],
         (112, 528, 968, 612), 33, f'{out}/v2_p1.png', radio=38, pad=26)
    caja(['esto se llama musicograma 🎶 · link abajo 👇'],
         (112, 528, 968, 612), 33, f'{out}/v2_p2.png', radio=38, pad=26)
    # V3 - clon de "Jak cwiczyc" (35,31 s): su texto va en italica centrado abajo del medio
    caja(['Cómo entrenar', 'la ESCUCHA ACTIVA', 'con los chicos', 'gracias a Mozart'],
         (168, 898, 918, 1216), 50, f'{out}/v3_caja.png', radio=42, italic=True, pad=28, lh=1.34)
    # V4 / V5 / V6 - banner FIJO de los 3 ads con voz en off.
    # Va de y 218 a 534 y casi de ancho completo PORQUE tiene que TAPAR la caja quemada de
    # ellos en el b-roll: medida sobre sus 24 creativos, su caja vive entre y 240 y y 530.
    BAN = (20, 218, 1060, 534)
    caja(['¿No sabés de música', 'y no tenés tiempo?', 'No es ningún problema.'],
         BAN, 64, f'{out}/v4_banner.png', radio=44, pad=34, lh=1.34)
    caja(['DESAFÍO DE 15 SEGUNDOS 👆', 'Poné el dedo sobre el punto', 'y no lo despegues'],
         BAN, 58, f'{out}/v5_banner.png', radio=44, pad=30, lh=1.38)
    caja(['EL RITMO ORDENA', 'EL CEREBRO DEL CHICO.', '¿POR QUÉ? 🧠'],
         BAN, 62, f'{out}/v6_banner.png', radio=44, pad=32, lh=1.36)
    print('ok')
