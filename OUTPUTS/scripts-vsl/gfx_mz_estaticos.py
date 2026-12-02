# -*- coding: utf-8 -*-
"""Estaticos del Musicograma Interactivo (AR) — clon del formato que ya funciono.

Esqueleto medido sobre el estatico ganador de Santiago (1122x1402, 4:5):
  - caja blanca redondeada  x 114..1006, alto segun lineas, texto mono en MAYUSCULA
    (pad izq 40, cap 37 px -> cuerpo ~46, paso de linea 79)
  - pastilla amarilla #FAD646  x 165..957, alto 104, radio completo, texto Montserrat ExtraBold
Lo unico que cambia entre variables es la FOTO, el TEXTO y la ALTURA de cada pieza.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1122, 1402
MONO = '/System/Library/Fonts/Supplemental/Andale Mono.ttf'
PILLF = os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')
TINTA = (26, 26, 26, 255)
BLANCO = (255, 255, 255, 255)
AMARILLO = (250, 214, 70, 255)

BOX_X0, BOX_X1 = 114, 1006
BOX_PAD_L, BOX_PAD_T, BOX_PAD_B = 40, 55, 65
PASO = 79
PILL_X0, PILL_X1, PILL_H = 165, 957, 104


def fondo(path):
    """Mete cualquier foto en 1122x1402 cubriendo (crop centrado)."""
    im = Image.open(path).convert('RGB')
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - W) // 2
    y = (im.height - H) // 2
    return im.crop((x, y, x + W, y + H)).convert('RGBA')


def ajustar(lineas, font_path, ancho_max, arranque, minimo=22):
    """Baja el cuerpo hasta que la linea mas larga entra."""
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    s = arranque
    while s > minimo:
        f = ImageFont.truetype(font_path, s)
        if max(d.textlength(l, font=f) for l in lineas) <= ancho_max:
            return f
        s -= 1
    return ImageFont.truetype(font_path, minimo)


def cap_alto(f):
    bb = f.getbbox('AÉ')
    return bb[3] - bb[1]


def sombra(base, caja, radio):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle(
        (caja[0] + 2, caja[1] + 8, caja[2] + 2, caja[3] + 8), radio, fill=(0, 0, 0, 70))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))


def caja_texto(base, lineas, y0):
    lineas = [l.upper() for l in lineas]
    f = ajustar(lineas, MONO, BOX_X1 - BOX_X0 - BOX_PAD_L - 33, 52)
    ch = cap_alto(f)
    alto = BOX_PAD_T + ch + (len(lineas) - 1) * PASO + BOX_PAD_B
    caja = (BOX_X0, y0, BOX_X1, y0 + alto)
    sombra(base, caja, 18)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle(caja, 18, fill=BLANCO)
    # el offset se toma UNA vez: si se mide linea por linea, las que llevan tilde
    # (MUSICA, PREPARACION) se alinean por el acento y quedan corridas hacia abajo.
    off = f.getbbox('A')
    for i, l in enumerate(lineas):
        d.text((BOX_X0 + BOX_PAD_L - off[0], y0 + BOX_PAD_T + i * PASO - off[1]),
               l, font=f, fill=TINTA)
    return caja


def pastilla(base, texto, y0):
    caja = (PILL_X0, y0, PILL_X1, y0 + PILL_H)
    f = ajustar([texto], PILLF, PILL_X1 - PILL_X0 - 72, 58)
    sombra(base, caja, PILL_H // 2)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle(caja, PILL_H // 2, fill=AMARILLO)
    bb = f.getbbox(texto)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((PILL_X0 + PILL_X1) / 2 - tw / 2 - bb[0], y0 + PILL_H / 2 - th / 2 - bb[1]),
           texto, font=f, fill=TINTA)


def armar(bg, lineas, box_y, pill_txt, pill_y, out):
    im = fondo(bg)
    caja_texto(im, lineas, box_y)
    pastilla(im, pill_txt, pill_y)
    im.convert('RGB').save(out, quality=95)
    print('OK', out)


if __name__ == '__main__':
    D = os.path.expanduser('~/Desktop/muzykogram/imagenes')
    BASE = os.path.expanduser('~/Downloads/Foto 3 (1).png')
    F1 = f'{D}/fondos/fondo_circulo.png'
    F2 = f'{D}/fondos/fondo_dedo.png'

    # 1 — objecion: no saber musica (misma foto ganadora)
    armar(BASE,
          ['No hace falta que sepas', 'ni una nota de música.', 'Ponés el video y arranca.'],
          605, '25 musicogramas · desde $17.990', 1230, f'{D}/estatico-1-sin-saber-musica.jpg')

    # 2 — cero preparacion (misma foto, pastilla sin precio)
    armar(BASE,
          ['Cero fotocopias.', 'Cero preparación.', 'Dos minutos y vuelven enteros.'],
          605, '25 videos listos · acceso para siempre', 1230, f'{D}/estatico-2-cero-fotocopias.jpg')

    # 3 — resultado en la sala (foto nueva: la sala entera sentada)
    armar(F1,
          ['Dos minutos de música', 'y la sala entera, en silencio.', 'Sin levantar la voz ni una vez.'],
          120, '25 musicogramas · desde $17.990', 1240, f'{D}/estatico-3-sala-en-silencio.jpg')

    # 4 — que te llevas (foto nueva: el dedo siguiendo la linea)
    armar(F2,
          ['25 videos listos para poner', 'en la pizarra, la tele,', 'la compu o el celular.'],
          980, 'Acceso al instante · desde $17.990', 90, f'{D}/estatico-4-25-videos-listos.jpg')
