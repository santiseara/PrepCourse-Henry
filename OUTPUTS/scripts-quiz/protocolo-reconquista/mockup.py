# -*- coding: utf-8 -*-
"""El mockup muestra la tapa del Bono 6: también dice CONTIGO. Se retipea igual
que el cartel grande, a su tamaño dentro de la pantalla de la notebook."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, os

SRC = os.environ.get("SRC", "img")
OUT = os.environ.get("OUT", "nuevas")
FONT = os.path.expanduser("~/Library/Fonts/BarlowCondensed-ExtraBold.ttf")

im = Image.open(os.path.join(SRC, "mockup.webp")).convert("RGBA")
rgb = im.convert("RGB")
a = np.asarray(rgb).astype(int)

VENT = (280, 406, 500, 452)          # ventana donde vive el renglón rojo
r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
red = (r > 70) & (r - g > 25) & (r - b > 25)
m = np.zeros_like(red); m[VENT[1]:VENT[3], VENT[0]:VENT[2]] = red[VENT[1]:VENT[3], VENT[0]:VENT[2]]
rows = np.where(m.any(1))[0]; cols = np.where(m.any(0))[0]
x0, y0, x1, y1 = cols.min(), rows.min(), cols.max(), rows.max()
print("renglón:", x0, y0, x1, y1)

grad = []
for y in range(y0, y1 + 1):
    px = a[y][m[y]]
    grad.append(tuple(px.mean(0).astype(int)) if len(px) else (150, 55, 45))

# fila fuente = la más OSCURA del entorno (si se toma una con tinta, deja chorreras)
cand = [(a[y, x0:x1 + 1].max(), y) for y in list(range(y0 - 22, y0 - 2)) + list(range(y1 + 3, y1 + 20))
        if 0 <= y < im.height]
fila = min(cand)[1]
print("fila limpia:", fila)
base = im.copy(); bp = base.load()
for x in range(x0 - 3, x1 + 4):
    src = a[fila][x]
    for y in range(y0 - 3, y1 + 4):
        bp[x, y] = (int(src[0]), int(src[1]), int(src[2]), 255)

TXT = "OBSESIONADA CON VOS"
size, w = 4, x1 - x0
while True:
    f = ImageFont.truetype(FONT, size); bb = f.getbbox(TXT)
    if bb[2] - bb[0] >= w or size > 120: break
    size += 1
f = ImageFont.truetype(FONT, size); bb = f.getbbox(TXT)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
layer = Image.new("RGBA", (tw + 16, th + 16), (0, 0, 0, 0))
ImageDraw.Draw(layer).text((8 - bb[0], 8 - bb[1]), TXT, font=f, fill=(255, 255, 255, 255))
mask = layer.split()[3]
fill = Image.new("RGB", layer.size, grad[0]); fp = fill.load()
for yy in range(layer.height):
    c = grad[min(len(grad) - 1, max(0, int((yy - 8) / max(1, th) * (len(grad) - 1))))]
    for xx in range(layer.width):
        fp[xx, yy] = c
px_, py_ = x0 - 8 + (w - tw) // 2, y0 - 8 + ((y1 - y0) - th) // 2
base.paste((0, 0, 0, 150), (px_ + 1, py_ + 2), mask.filter(ImageFilter.GaussianBlur(1.5)))
base.paste(fill, (px_, py_), mask)
base.save(os.path.join(OUT, "mockup.png"))
print("ok ->", os.path.join(OUT, "mockup.png"), "cuerpo", size)
