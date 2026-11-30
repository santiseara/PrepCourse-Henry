# -*- coding: utf-8 -*-
"""Pega la tapa del libro sobre el libro en blanco que sostiene el avatar (2026-11-30).

El ganador muestra al presentador con el libro impreso en la mano todo el video. El nuestro no
existe, asi que la foto se genera con un libro liso y aca se le estampa la tapa dibujada por
gfx_fret.py, respetando la perspectiva, la luz y los dedos que lo tapan.

Uso: python3 libro_en_mano.py <foto.png> <tapa.png> <salida.png> x0,y0 x1,y1 x2,y2 x3,y3
  (las cuatro esquinas del frente del libro: arriba-izq, arriba-der, abajo-der, abajo-izq)
"""
import sys
from PIL import Image, ImageFilter, ImageChops

foto, tapa, out = sys.argv[1], sys.argv[2], sys.argv[3]
Q = [tuple(float(v) for v in a.split(',')) for a in sys.argv[4:8]]

im = Image.open(foto).convert('RGB')
W, H = im.size
cov = Image.open(tapa).convert('RGB')

# --- 1) warp de la tapa al cuadrilatero, en PERSPECTIVA.
# PIL pide los coeficientes del mapeo DESTINO -> ORIGEN, no al reves (si se le pasa QUAD con las
# esquinas del destino, lo que sale es un recorte de la tapa, no la tapa entera: 30/11/2026).
import numpy as np
cw, ch = cov.size
dst = Q                                   # esquinas en la foto
src = [(0, 0), (cw, 0), (cw, ch), (0, ch)]   # esquinas de la tapa
A, B = [], []
for (x, y), (u, v) in zip(dst, src):
    A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
    A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
co = np.linalg.solve(np.array(A, dtype=float), np.array(B, dtype=float))
warp = cov.transform((W, H), Image.PERSPECTIVE, tuple(co), resample=Image.BICUBIC)

# --- 2) mascara del cuadrilatero
m = Image.new('L', (W, H), 0)
from PIL import ImageDraw
ImageDraw.Draw(m).polygon([Q[0], Q[1], Q[2], Q[3]], fill=255)

# --- 3) la luz de la foto manda: se multiplica la tapa por la luminancia local del libro original
# la tapa impresa se lee: solo se le baja un poco la luz y se le pone el degrade de la lampara
x0 = int(min(q[0] for q in Q)); x1 = int(max(q[0] for q in Q))
y0 = int(min(q[1] for q in Q)); y1 = int(max(q[1] for q in Q))
wp = warp.load()
for y in range(y0, y1 + 1):
    gy = 1.02 - 0.16 * ((y - y0) / max(1, y1 - y0))          # mas oscuro abajo
    for x in range(x0, x1 + 1):
        if 0 <= x < W and 0 <= y < H:
            gx = 1.04 - 0.12 * ((x - x0) / max(1, x1 - x0))  # la lampara entra por la izquierda
            k = 0.90 * gy * gx
            r, g, b = wp[x, y]
            wp[x, y] = (min(255, int(r * k)), min(255, int(g * k * 0.99)), min(255, int(b * k * 0.95)))

# --- 4) los dedos vuelven: donde el original es piel, gana el original
orig = im.load()
mk = m.load()
for y in range(int(min(q[1] for q in Q)), int(max(q[1] for q in Q)) + 1):
    for x in range(int(min(q[0] for q in Q)), int(max(q[0] for q in Q)) + 1):
        if 0 <= x < W and 0 <= y < H and mk[x, y]:
            r, g, b = orig[x, y]
            if r > 88 and r > g + 12 and g >= b - 6 and (r - b) > 18:     # piel
                mk[x, y] = 0
m = m.filter(ImageFilter.GaussianBlur(1.2))

res = Image.composite(warp, im, m)

# --- 5) tapar la marca de agua de Gemini de abajo a la derecha con un parche vecino
src = res.crop((W - 430, H - 180, W - 230, H - 10)).transpose(Image.FLIP_LEFT_RIGHT)
msk = Image.new('L', src.size, 0)
ImageDraw.Draw(msk).ellipse([-30, -30, src.size[0] + 30, src.size[1] + 30], fill=255)
msk = msk.filter(ImageFilter.GaussianBlur(16))
res.paste(src, (W - 210, H - 180), msk)
res.save(out)
print(out, res.size)
