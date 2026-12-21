import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
from motor import *

G = f'{T}/guiones'; HG = f'{T}/heygen'; BI = f'{T}/biblioteca/hd'
OUT = os.path.expanduser('~/Desktop/ondas-cerebrales/anuncios')
os.makedirs(OUT, exist_ok=True)
RED = (225, 18, 28, 255)


def dur_of(path):
    c = cv2.VideoCapture(path); return c.get(7) / c.get(5)


def fit_font(path, text, maxw, size):
    while size > 10:
        f = font(path, size)
        if ImageDraw.Draw(Image.new('RGBA', (5, 5))).textlength(text, font=f) <= maxw: return f
        size -= 1
    return font(path, size)


def titular_cia(stepped):
    t1 = 'THE CIA SEALED YOUR THIRD EYE IN 1954'
    l2 = ['SYNCING YOUR HEMISPHERES GIVES YOU INTUITION AND EXTREME CLARITY', 'IT TAKES 8 MINUTES']
    a = caja_texto([t1], fit_font(IMPACT, t1, 600, 44), bg=(0, 0, 0, 255), padx=12, pady=2)
    if stepped:
        f2 = fit_font(IMPACT, l2[0], 640, 24)
        bs = [caja_texto([l], f2, bg=RED, padx=10, pady=4) for l in l2]
    else:
        f2 = fit_font(IMPACT, l2[0], 630, 23)
        bs = [caja_texto(l2, f2, bg=RED, padx=12, pady=3, gap=0)]
    return a, bs


def subs_de(words, estilo, yc, n=2):
    return [(a, b, render_sub(ws, estilo), yc) for a, b, ws in chunks(words, n)]


def caja_fija(ws, bw, bh, col=(255, 255, 255)):
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=6, fill=(0, 0, 0, 255))
    t = ' '.join(limpio(w) for w in ws).lower()
    d.text((bw / 2, bh / 2), t, font=fit_font(MONT, t, bw - 20, 32), fill=col, anchor='mm')
    return np.array(im)


def es_words(n):
    return PAL[f'es_{n}']


def inserts_de(n, f, rd, filtro, y0fn):
    """inserts mapeados desde el original n con el warp f."""
    out = []
    for a, b, lab, y in segmentar(n):
        if not lab.startswith('S') or not filtro(a, b, y): continue
        out.append((0 if a < 0.3 else f(a), f(b), rd, a, b, y0fn(y), tapar_amarillo))
    return out


def preview(cfg, name, ts):
    hoja(render(cfg, None, preview=ts), f'{T}/ed/prev_{name}.jpg', 0.28)
