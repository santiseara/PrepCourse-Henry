# -*- coding: utf-8 -*-
"""Tapa de Semana Resuelta Antiinflamatoria, clonada de la de Cocina Resuelta
(medida sobre el cuadro del segundo 28,6 de su creativo #1) y compuesta sobre un
cuadro REAL del pool, con sombra y una pizca de rotacion.

La foto de la tapa tambien sale de un cuadro real del pool: nada generado, nada de stock.
Uso: python3 gfx_sr.py <cuadro_mesa.jpg> <cuadro_comida.jpg> <salida.png> [seed]
"""
import os, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

DIR = os.path.dirname(os.path.abspath(__file__))
FD = os.environ.get('SR_FONTS', os.path.join(DIR, 'fonts'))
MX = os.path.join(FD, 'Montserrat-ExtraBold.ttf')
BC = os.path.join(FD, 'BarlowCondensed-ExtraBold.ttf')
SERIF = '/System/Library/Fonts/Supplemental/Didot.ttc'
SERIF_R = '/System/Library/Fonts/Supplemental/Times New Roman.ttf'

CREMA  = (238, 236, 223)
TINTA  = (38, 44, 36)
VERDE  = (104, 120, 88)
GRIS   = (146, 150, 136)
LOMO   = (74, 90, 58)

CW, CH = 760, 1080
LOMO_W = 46


def f(path, size, idx=None):
    try:
        return ImageFont.truetype(path, size, index=idx) if idx is not None else ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.truetype(MX, size)


def hoja(d, cx, cy, h, fill):
    """Hojita dibujada: dos arcos espejados y un tallo. El glifo tipografico no existe
    en estas fuentes y sale como cuadrito."""
    w = h * 0.62
    d.pieslice((cx - w, cy - h / 2, cx + w * 0.15, cy + h / 2), 300, 60, fill=fill)
    d.pieslice((cx - w * 0.15, cy - h / 2, cx + w, cy + h / 2), 120, 240, fill=fill)
    d.line((cx, cy - h / 2, cx, cy + h * 0.85), fill=fill, width=max(1, int(h * 0.07)))


def ctr(d, cx, y, txt, font, fill, sp=0):
    if sp:
        w = sum(d.textlength(c, font=font) + sp for c in txt) - sp
        x = cx - w / 2
        for c in txt:
            d.text((x, y), c, font=font, fill=fill)
            x += d.textlength(c, font=font) + sp
    else:
        d.text((cx, y), txt, font=font, fill=fill, anchor='mt')


def tapa(food_path):
    im = Image.new('RGB', (CW, CH), CREMA)
    d = ImageDraw.Draw(im)
    # lomo verde a la izquierda, como el suyo
    d.rectangle((0, 0, LOMO_W, CH), fill=LOMO)
    cx = LOMO_W + (CW - LOMO_W) / 2
    # marco fino interior
    d.rectangle((LOMO_W + 22, 22, CW - 23, CH - 23), outline=GRIS, width=2)

    # sello chico arriba
    ctr(d, cx, 58, '❧', f(SERIF_R, 26), VERDE)
    ctr(d, cx, 92, 'SEMANA', f(BC, 22), VERDE, sp=3)
    ctr(d, cx, 112, 'RESUELTA', f(BC, 22), VERDE, sp=3)

    ctr(d, cx, 160, 'COMIDAS REALES', f(BC, 24), GRIS, sp=5)
    ctr(d, cx, 186, 'PARA UNA VIDA MAS LIVIANA', f(BC, 24), GRIS, sp=5)

    # titulo serif en dos lineas
    ctr(d, cx, 232, 'SEMANA', f(SERIF, 104), TINTA)
    ctr(d, cx, 330, 'RESUELTA', f(SERIF, 104), TINTA)
    ctr(d, cx, 452, 'ANTIINFLAMATORIA', f(SERIF, 46), TINTA, sp=4)

    ctr(d, cx, 528, '+200 recetas para organizar', f(SERIF_R, 38), TINTA)
    ctr(d, cx, 572, 'y preparar tus comidas', f(SERIF_R, 38), TINTA)

    # foto real del pool, redonda abajo a la derecha
    ph = 362
    fo = Image.open(food_path).convert('RGB')
    lado = min(fo.size)
    fo = fo.crop(((fo.width - lado) // 2, (fo.height - lado) // 2,
                  (fo.width + lado) // 2, (fo.height + lado) // 2)).resize((ph, ph), Image.LANCZOS)
    mask = Image.new('L', (ph, ph), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, ph - 1, ph - 1), fill=255)
    im.paste(fo, (CW - ph - 46, 606), mask)

    # chapa redonda verde abajo a la izquierda, como la suya
    bx, by, br = LOMO_W + 52, 624, 98
    d.ellipse((bx, by, bx + br * 2, by + br * 2), fill=(176, 186, 162))
    bc = bx + br
    ctr(d, bc, by + 34, '❧', f(SERIF_R, 20), CREMA)
    for i, t in enumerate(['COME BIEN', 'SIENTETE MEJOR', 'TODOS LOS DIAS']):
        ctr(d, bc, by + 74 + i * 27, t, f(BC, 22), CREMA, sp=2)

    for i, t in enumerate(['SIMPLE', 'PRACTICO', 'REAL']):
        d.text((LOMO_W + 50, 862 + i * 38), t, font=f(BC, 23), fill=GRIS)

    d.line((LOMO_W + 60, CH - 54, cx - 132, CH - 54), fill=GRIS, width=1)
    d.line((cx + 132, CH - 54, CW - 60, CH - 54), fill=GRIS, width=1)
    ctr(d, cx, CH - 66, 'UN ESTILO DE VIDA REAL', f(BC, 22), GRIS, sp=4)
    return im


def shot(bg_path, food_path, out, seed=0):
    rnd = random.Random(seed)
    W, H = 1080, 1920
    bg = Image.open(bg_path).convert('RGB')
    esc = max(W / bg.width, H / bg.height) * 1.04
    bg = bg.resize((int(bg.width * esc), int(bg.height * esc)), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2,
                  (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = bg.filter(ImageFilter.GaussianBlur(2.2))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (0, 0, 0)), 0.18)

    tp = tapa(food_path)
    k = 0.95
    tp = tp.resize((int(CW * k), int(CH * k)), Image.LANCZOS)
    ang = rnd.uniform(-3.2, -1.6)
    msk = Image.new('L', tp.size, 255).rotate(ang, Image.BICUBIC, expand=True, fillcolor=0)
    tp = tp.rotate(ang, Image.BICUBIC, expand=True, fillcolor=(0, 0, 0))

    px, py = (W - tp.width) // 2, (H - tp.height) // 2 + 40
    sh = Image.new('L', (W, H), 0)
    sh.paste(msk, (px + 16, py + 26))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, sh.point(lambda v: int(v * 0.55)))
    bg.paste(tp, (px, py), msk)
    bg.save(out)
    print(out, bg.size)


if __name__ == '__main__':
    shot(sys.argv[1], sys.argv[2], sys.argv[3], seed=int(sys.argv[4]) if len(sys.argv) > 4 else 0)
