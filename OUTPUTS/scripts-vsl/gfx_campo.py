#!/usr/bin/env python3
"""Graficos de PLANOS DE CAMPO (clon LATAM de Farmstead Build Blueprint).

Dibuja, con la geometria medida sobre los ads del ganador:
  barra.png    barra inferior fija, 1080x574 (29,8 % de 1920), verde #143B19
  cierre.png   placa final 1080x1920
  ficha_N.png  hojas de producto en espanol (1080x1920, con margen 1.20x)

Uso: python3 gfx_campo.py <dir_salida> [mockup.png]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
MOCK = sys.argv[2] if len(sys.argv) > 2 else None
os.makedirs(OUT, exist_ok=True)
F = "/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts"
BAR = (20, 59, 25)          # fondo de la barra, medido
AMB = (218, 154, 39)        # ambar del titular, medido
VER = (86, 179, 109)        # verde del boton, medido
BLA = (255, 255, 255)
CREMA = (247, 243, 234)
TINTA = (40, 36, 30)

def fuente(px, fam="BarlowCondensed-ExtraBold"):
    return ImageFont.truetype(os.path.join(F, fam + ".ttf"), px)

def ancho(d, txt, f):
    a = d.textbbox((0, 0), txt, font=f)
    return a[2] - a[0], a[3] - a[1]

def ajustar(d, txt, alto_px, max_w, fam="BarlowCondensed-ExtraBold"):
    """devuelve la fuente mas grande que entra en max_w con ese alto de caja"""
    px = int(alto_px * 1.35)
    while px > 8:
        f = fuente(px, fam)
        w, h = ancho(d, txt, f)
        if w <= max_w and h <= alto_px * 1.25:
            return f
        px -= 2
    return fuente(10, fam)

def texto(d, xy, txt, f, fill, anchor="ls"):
    d.text(xy, txt, font=f, fill=fill, anchor=anchor)

# ---------------------------------------------------------------- barra
def barra(path_mock=None, w=1080, h=574):
    im = Image.new("RGBA", (w, h), BAR + (255,))
    d = ImageDraw.Draw(im)
    l1, l2 = "120 PROYECTOS LISTOS", "PARA CONSTRUIR"
    l3 = "PLANO  •  MATERIALES  •  COSTO"
    btn = "ACCESO INMEDIATO"
    f1 = ajustar(d, l1, 43, 500)
    f2 = ajustar(d, l2, 55, 500)
    f3 = ajustar(d, l3, 20, 390, "Montserrat-ExtraBold")
    texto(d, (40, 156), l1, f1, BLA)
    texto(d, (40, 228), l2, f2, AMB)
    texto(d, (45, 288), l3, f3, (225, 232, 226))
    # boton
    fb = ajustar(d, btn, 30, 255, "Montserrat-ExtraBold")
    bw = max(299, ancho(d, btn, fb)[0] + 48)
    d.rounded_rectangle([40, 329, 40 + bw, 393], radius=8, fill=VER)
    texto(d, (40 + bw / 2, 329 + 32), btn, fb, BLA, anchor="mm")
    # mockup
    if path_mock and os.path.exists(path_mock):
        mk = Image.open(path_mock).convert("RGBA")
        bw2, bh2 = 480, 360
        mk.thumbnail((bw2, bh2), Image.LANCZOS)
        x = 579 + (bw2 - mk.width) // 2
        y = 103 + (bh2 - mk.height) // 2
        marco = Image.new("RGBA", (mk.width + 10, mk.height + 10), (236, 230, 216, 255))
        im.alpha_composite(marco, (x - 5, y - 5))
        im.alpha_composite(mk, (x, y))
    im.save(os.path.join(OUT, "barra.png"))
    return im

# ---------------------------------------------------------------- cierre
def cierre(path_mock=None, w=1080, h=1920):
    im = Image.new("RGBA", (w, h), (18, 52, 22, 255))
    d = ImageDraw.Draw(im)
    l1, l2 = "120 PROYECTOS LISTOS", "PARA CONSTRUIR"
    f1 = ajustar(d, l1, 92, 960)
    f2 = ajustar(d, l2, 108, 960)
    texto(d, (w / 2, 430), l1, f1, BLA, anchor="ms")
    texto(d, (w / 2, 560), l2, f2, AMB, anchor="ms")
    if path_mock and os.path.exists(path_mock):
        mk = Image.open(path_mock).convert("RGBA")
        mk.thumbnail((940, 760), Image.LANCZOS)
        x = (w - mk.width) // 2
        marco = Image.new("RGBA", (mk.width + 14, mk.height + 14), (236, 230, 216, 255))
        im.alpha_composite(marco, (x - 7, 640 - 7))
        im.alpha_composite(mk, (x, 640))
        ybase = 640 + mk.height
    else:
        ybase = 1340
    f3 = ajustar(d, "PLANO  •  MATERIALES  •  COSTO", 40, 800, "Montserrat-ExtraBold")
    texto(d, (w / 2, ybase + 90), "PLANO  •  MATERIALES  •  COSTO", f3, BLA, anchor="ms")
    btn = "TOCA MÁS INFORMACIÓN"
    fb = ajustar(d, btn, 54, 700, "Montserrat-ExtraBold")
    bw = ancho(d, btn, fb)[0] + 110
    x0 = (w - bw) / 2
    d.rounded_rectangle([x0, ybase + 140, x0 + bw, ybase + 250], radius=12, fill=VER)
    texto(d, (w / 2, ybase + 195), btn, fb, BLA, anchor="mm")
    im.save(os.path.join(OUT, "cierre.png"))
    return im

if __name__ == "__main__":
    barra(MOCK)
    cierre(MOCK)
    print("barra.png y cierre.png en", OUT)
