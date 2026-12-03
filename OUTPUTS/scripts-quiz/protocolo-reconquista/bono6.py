# -*- coding: utf-8 -*-
"""Bono 6: el cartel dice OBSESIONADA CONTIGO; en Argentina va CON VOS.
Se borra el renglón rojo y se retipea con Barlow Condensed ExtraBold."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, os

SRC = os.environ.get("SRC", "img")
OUT = os.environ.get("OUT", "nuevas")
FONT = os.path.expanduser("~/Library/Fonts/BarlowCondensed-ExtraBold.ttf")

im = Image.open(os.path.join(SRC, "BONO_6_-_PR.webp")).convert("RGB")
a = np.asarray(im).astype(int)

# 1. bbox de la tinta roja del renglón de abajo
zone = slice(325, 425)
r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
red = (r > 90) & (r - g > 35) & (r - b > 35)
sub = red[zone]
rows = np.where(sub.any(1))[0]; cols = np.where(sub.any(0))[0]
y0, y1 = 325 + rows.min(), 325 + rows.max()
x0, x1 = cols.min(), cols.max()
print("bbox texto:", x0, y0, x1, y1)

# 2. muestreo del degradé del relleno (fila a fila, dentro de la tinta)
grad = []
for y in range(y0, y1 + 1):
    px = a[y][red[y]]
    grad.append(tuple(px.mean(0).astype(int)) if len(px) else (150, 50, 40))

# 3. borrar: cada columna se rellena con el píxel limpio de ARRIBA del renglón
clean = im.copy()
cp = clean.load()
pad = 6
for x in range(max(0, x0 - pad), min(im.width, x1 + pad + 1)):
    src = a[y0 - 14][x]
    for y in range(max(0, y0 - pad), min(im.height, y1 + pad + 1)):
        cp[x, y] = tuple(int(v) for v in src)
clean = clean.filter(ImageFilter.GaussianBlur(0.4))
# se le devuelve el grano del original
noise = np.random.default_rng(7).normal(0, 2.2, (im.height, im.width, 1))
clean = Image.fromarray(np.clip(np.asarray(clean).astype(float) + noise, 0, 255).astype(np.uint8))

# 4. retipear
TXT = "OBSESIONADA CON VOS"
target_w, target_h = x1 - x0, y1 - y0
size = 10
while True:
    f = ImageFont.truetype(FONT, size)
    bb = f.getbbox(TXT)
    if bb[2] - bb[0] >= target_w or size > 400:
        break
    size += 1
f = ImageFont.truetype(FONT, size)
bb = f.getbbox(TXT)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
layer = Image.new("RGBA", (tw + 40, th + 40), (0, 0, 0, 0))
ImageDraw.Draw(layer).text((20 - bb[0], 20 - bb[1]), TXT, font=f, fill=(255, 255, 255, 255))
mask = layer.split()[3]

# relleno con el degradé muestreado del original
fill = Image.new("RGB", layer.size, grad[0])
fp = fill.load()
for yy in range(layer.height):
    c = grad[min(len(grad) - 1, max(0, int((yy - 20) / max(1, th) * (len(grad) - 1))))]
    for xx in range(layer.width):
        fp[xx, yy] = c

# sombra y contorno oscuro, como el original
shadow = mask.filter(ImageFilter.GaussianBlur(3))
base = clean.convert("RGBA")
px = x0 - 20 + (target_w - tw) // 2
py = y0 - 20 + (target_h - th) // 2
base.paste((0, 0, 0, 180), (px + 3, py + 4), shadow)
outline = mask.filter(ImageFilter.MaxFilter(5))
base.paste((40, 12, 8, 255), (px, py), outline)
base.paste(fill, (px, py), mask)
out = base.convert("RGB")
out.save(os.path.join(OUT, "BONO_6.png"))
print("fuente", size, "->", os.path.join(OUT, "BONO_6.png"))
