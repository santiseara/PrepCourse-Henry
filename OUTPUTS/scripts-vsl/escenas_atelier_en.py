# -*- coding: utf-8 -*-
"""Workshop Build Plans (EN, 2026-11-29): escenas fijas del formato de shoptools, en ingles. Todo sale de imagenes propias o de la landing traducida (fr_paginas_atelier.py).

  tablet_<proy>.mp4   manos con la tablet pasando las paginas del plano ("UN VRAI PLAN, PAGE PAR PAGE")
  mockup_<k>.png      el mockup del pack con resplandor sobre un cuadro del oficio desenfocado
  grille.png          los 6 tomos en 3x2 + tira de los 5 bonos (su plano "volumes plus five bonuses")
  fin_<k>.png         placa final: mockup + titular + "36 PLANS · 6 VOLUMES · 5 BONUS" + boton

Uso: python3 escenas_atelier_en.py <work>   (lee <work>/escenas.json)"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WK = sys.argv[1]; C = json.load(open(f'{WK}/escenas_en.json'))
OUT = f'{WK}/esc'; os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
FF = os.path.expanduser('~/bin/ffmpeg')
DIN = '/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'
BOD = '/System/Library/Fonts/Supplemental/Bodoni 72.ttc'
AVN = '/System/Library/Fonts/Avenir Next.ttc'
YEL = (255, 224, 0); OR = (198, 84, 34)
def fnt(p, s, i=0): return ImageFont.truetype(p, s, index=i)

def contorno(d, xy, t, f, fill, sw=7, anchor='mm'):
    d.text(xy, t, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))

def cuadro(src, t, blur=0, dark=0.0):
    """un cuadro de un clip (o una imagen) recortado a 9:16, con desenfoque y oscurecido"""
    if src.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        im = Image.open(src).convert('RGB')
    else:
        p = f'{OUT}/_f.png'
        subprocess.run([FF, '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', '1', p], check=True)
        im = Image.open(p).convert('RGB')
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark: im = Image.blend(im, Image.new('RGB', im.size, (8, 7, 6)), dark)
    return im

MK = Image.open(C['mockup']).convert('RGBA')
def mockup_sobre(fondo, ancho, cy):
    im = fondo.convert('RGBA')
    mk = MK.resize((ancho, int(MK.height * ancho / MK.width)), Image.LANCZOS)
    gl = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(gl); r = int(ancho * 0.6)
    for k in range(26, 0, -1):
        rr = int(r * k / 26)
        gd.ellipse((W / 2 - rr, cy - rr * 0.9, W / 2 + rr, cy + rr * 0.9), fill=(255, 170, 40, int(60 * (1 - k / 26) ** 1.6)))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)))
    im.alpha_composite(mk, ((W - mk.width) // 2, cy - mk.height // 2))
    return im

# ---------- 1) tablet ----------
TAB = Image.open(C['tablet']).convert('RGB')
TAB = TAB.resize((W, int(TAB.height * W / TAB.width)), Image.LANCZOS).crop((0, 0, W, H))
g = np.asarray(TAB).astype(int)
verde = (g[:, :, 1] > 150) & (g[:, :, 1] > g[:, :, 0] + 60) & (g[:, :, 1] > g[:, :, 2] + 60)
ys, xs = np.where(verde); bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
mask = Image.fromarray((verde * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
# despill: los bordes verdes que quedan fuera de la mascara se pasan a gris
gg = g.copy(); sp = (g[:, :, 1] > g[:, :, 0] + 25) & (g[:, :, 1] > g[:, :, 2] + 25)
gg[sp, 1] = np.maximum(gg[sp, 0], gg[sp, 2]); TABD = Image.fromarray(gg.astype('uint8'))

def pagina1(proy):
    p = Image.open(f"{C['paginas']}/plan_p15_1.png").convert('RGB')
    if proy.get('foto'):
        inset = p.crop((760, 905, 1085, 1228))
        ft = proy['foto']; src = cuadro(ft['src'], ft.get('t', 1.0))
        fw, fh = 1100, 910; s = max(fw / src.width, fh / src.height)
        src = src.resize((int(src.width * s) + 1, int(src.height * s) + 1), Image.LANCZOS)
        y0 = int((src.height - fh) * ft.get('y', 0.5))
        p.paste(src.crop(((src.width - fw) // 2, y0, (src.width - fw) // 2 + fw, y0 + fh)), (0, 330))
        p.paste(inset, (760, 905))
    if proy.get('titulo'):
        d = ImageDraw.Draw(p); bg = p.getpixel((1080, 20))
        d.rectangle((160, 80, 1062, 205), fill=bg)
        lines = proy['titulo']; sz = 64
        while sz > 30 and max(d.textlength(l, font=fnt(BOD, sz)) for l in lines) > 870: sz -= 2
        for i, l in enumerate(lines): d.text((172, 92 + i * int(sz * 0.86)), l, font=fnt(BOD, sz), fill=(20, 20, 20))
        if proy.get('code'):
            d.rectangle((45, 88, 150, 155), fill=OR); d.text((97, 121), proy['code'], font=fnt(BOD, 54), fill=(255, 245, 235), anchor='mm')
        pie(p, *C.get('pie1', ('ONE WEEKEND OF WELDING, ', 'A TOOL FOR LIFE.')))
    return p

def pie(p, a, b):
    d = ImageDraw.Draw(p); bg = p.getpixel((1080, 20)); d.rectangle((40, 1295, 1062, 1345), fill=bg)
    f = fnt(AVN, 22, 2); wa, wb = d.textlength(a, font=f), d.textlength(b, font=f); x = (1100 - wa - wb) / 2
    d.text((x, 1305), a, font=f, fill=(25, 25, 25)); d.text((x + wa, 1305), b, font=f, fill=OR)

def pagina(n, proy):
    p = Image.open(f"{C['paginas']}/plan_p15_{n}.png").convert('RGB')
    if n == 4 and proy.get('titulo'): pie(p, *C.get('pie4', ('CUT. DRILL. WELD. ', 'ASSEMBLE.')))
    if proy.get('code') and proy['code'] != 'P15':     # el numero de proyecto en el titulo
        d = ImageDraw.Draw(p); bg = p.getpixel((1080, 20)); f = fnt(BOD, 64)
        w15 = d.textlength('P15', font=f); d.rectangle((44, 92, 48 + w15, 160), fill=bg)
        d.text((45, 100), proy['code'], font=f, fill=(20, 20, 20))
    return p

def tablet_con(page):
    scr = Image.new('RGB', (bx1 - bx0, by1 - by0), (250, 250, 248))
    sw = int((bx1 - bx0) * 1.07)      # la pagina llena la pantalla (se comen solo los margenes blancos)
    pg = page.resize((sw, int(page.height * sw / page.width)), Image.LANCZOS)
    scr.paste(pg, (-(sw - (bx1 - bx0)) // 2, 0))
    full = TABD.copy(); lay = Image.new('RGB', (W, H)); lay.paste(scr, (bx0, by0))
    full.paste(lay, (0, 0), mask)
    d = ImageDraw.Draw(full)
    contorno(d, (W // 2, 205), C.get('tablet_titre', 'A REAL PLAN, PAGE BY PAGE'), fnt(DIN, 78), YEL)
    return full

for key, proy in C['proyectos'].items():
    pages = [pagina1(proy)] + [pagina(n, proy) for n in (2, 3, 4)]
    seq = proy.get('orden', [0, 1, 1, 2, 3, 3])
    lst = []
    for i, k in enumerate(seq):
        pth = f'{OUT}/tab_{key}_{i}.png'; tablet_con(pages[k]).save(pth)
        lst.append(f"file '{pth}'\nduration {proy.get('paso', 0.95)}\n")

# ---------- 2) mockups sobre el oficio ----------
for k, m in C.get('mockups', {}).items():
    mockup_sobre(cuadro(m['src'], m.get('t', 1.0), blur=m.get('blur', 14), dark=m.get('dark', 0.35)), m.get('ancho', 900), m.get('cy', 900)).convert('RGB').save(f'{OUT}/mockup_{k}.png')

# ---------- 3) grilla de tomos + bonos ----------
gr = Image.new('RGB', (W, H), (10, 9, 8)); d = ImageDraw.Draw(gr)
for y in range(H): d.line((0, y, W, y), fill=(int(14 + 22 * np.exp(-((y - 760) / 520) ** 2)), int(10 + 9 * np.exp(-((y - 760) / 520) ** 2)), 8))
tw, th, gap = 330, 413, 16; x0 = (W - 3 * tw - 2 * gap) // 2; y0 = 300
for i in range(6):
    t = Image.open(f"{C['paginas']}/tome_{i + 1}.png").convert('RGB').resize((tw, th), Image.LANCZOS)
    gr.paste(t, (x0 + (i % 3) * (tw + gap), y0 + (i // 3) * (th + gap)))
BON = C['bonus']
bw, bh = 196, 250; bx = (W - 5 * bw - 4 * 10) // 2; byy = y0 + 2 * th + gap + 60
for i, tit in enumerate(BON):
    b = Image.open(f"{C['ref']}/ws-bonus-{i + 1}-s.png").convert('RGB')
    s = max(bw / b.width, bh / b.height); b = b.resize((int(b.width * s) + 1, int(b.height * s) + 1), Image.LANCZOS)
    b = b.crop(((b.width - bw) // 2, (b.height - bh) // 2, (b.width - bw) // 2 + bw, (b.height - bh) // 2 + bh))
    b = Image.blend(b, Image.new('RGB', b.size, (12, 11, 10)), 0.62); bd = ImageDraw.Draw(b)
    bd.rectangle((0, 0, bw - 1, bh - 1), outline=OR, width=3)
    bd.text((bw // 2, 22), f'BONUS {i + 1}', font=fnt(DIN, 26), fill=YEL, anchor='mt')
    yy = 62
    for l in tit:
        bd.text((bw // 2, yy), l, font=fnt(DIN, 30), fill=(250, 248, 244), anchor='mt'); yy += 33
    gr.paste(b, (bx + i * (bw + 10), byy))
gr.save(f'{OUT}/grille.png')

# ---------- 4) placas finales ----------
for k, f_ in C.get('fins', {}).items():
    im = mockup_sobre(cuadro(f_['src'], f_.get('t', 1.0), blur=22, dark=0.55), 760, 760)
    d = ImageDraw.Draw(im)
    sz = 58
    while d.textlength(f_['titre'], font=fnt(AVN, sz, 2)) > 980: sz -= 2
    d.text((W // 2, 1180), f_['titre'], font=fnt(AVN, sz, 2), fill=(255, 255, 255), anchor='mm')
    sub = f_.get('sous', '36 BUILDS  ·  6 VOLUMES  ·  5 BONUSES')
    d.text((W // 2, 1262), sub, font=fnt(AVN, 34, 2), fill=(225, 225, 225), anchor='mm')
    d.text((W // 2, 1312), f_.get('sous2', 'DIGITAL PDF PLANS'), font=fnt(AVN, 32, 2), fill=(240, 240, 240), anchor='mm')
    bt = f_.get('bouton', 'GET THE PLANS'); fb = fnt(AVN, 38, 2); tw2 = d.textlength(bt, font=fb); bw_ = tw2 + 170
    d.rounded_rectangle(((W - bw_) / 2, 1390, (W + bw_) / 2, 1480), 45, outline=(40, 110, 255), width=4, fill=(6, 10, 30))
    xt = (W - tw2 - 60) / 2; d.text((xt, 1435), bt, font=fb, fill=(255, 255, 255), anchor='lm')
    ax = xt + tw2 + 22   # la flecha se dibuja: Avenir no trae el glifo
    d.line((ax, 1435, ax + 36, 1435), fill=(255, 255, 255), width=5)
    d.polygon([(ax + 40, 1435), (ax + 26, 1424), (ax + 26, 1446)], fill=(255, 255, 255))
    im.convert('RGB').save(f'{OUT}/fin_{k}.png')
print('escenas listas en', OUT)

# ---------- 5) pildoras de temporada (arriba, todo el video) ----------
for k, txt in C.get('pastilles', {}).items():
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); f = fnt(DIN, 54)
    tw_ = d.textlength(txt, font=f) + 70; y = 318
    d.rounded_rectangle(((W - tw_) / 2 - 5, y - 5, (W + tw_) / 2 + 5, y + 79), 42, fill=(20, 18, 10))
    d.rounded_rectangle(((W - tw_) / 2, y, (W + tw_) / 2, y + 74), 37, fill=YEL)
    d.text((W // 2, y + 40), txt, font=f, fill=(18, 16, 8), anchor='mm')
    im.save(f'{OUT}/pastille_{k}.png')
