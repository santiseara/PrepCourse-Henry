# -*- coding: utf-8 -*-
"""Plans d'Equipement d'Atelier (FR, 2026-11-28): traduce al frances las paginas del plano P15 y
las 6 tapas de tomo de Workshop Equipment Build Plans (las imagenes de su landing).
Paginas blancas: se tapa el encabezado con el color de fondo y se redibuja en frances.
Tapas oscuras: se desenfoca y oscurece la zona del titulo y se redibuja encima.
Uso: python3 fr_paginas_atelier.py <ref_dir> <salida_dir>"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REF, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
DIDOT = '/System/Library/Fonts/Supplemental/Bodoni 72.ttc'   # Didot no tiene la raya y usa cifras antiguas
AVN = '/System/Library/Fonts/Avenir Next.ttc'
OR = (198, 84, 34); OR_L = (232, 150, 110)

def f(path, sz, idx=0): return ImageFont.truetype(path, sz, index=idx)
def sans(sz): return f(AVN, sz, 2)        # Avenir Next Demi Bold
def track(d, xy, t, font, fill, sp=2.2, anchor_right=False):
    w = sum(d.textlength(c, font=font) + sp for c in t) - sp
    x, y = xy
    if anchor_right: x -= w
    for c in t:
        d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + sp
    return x
def fit(d, lines, path, sz, maxw):
    while sz > 20 and max(d.textlength(l, font=f(path, sz)) for l in lines) > maxw: sz -= 2
    return f(path, sz)

def encabezado(d, bg):
    d.rectangle((40, 30, 1062, 64), fill=bg)
    fh = sans(17)
    x = track(d, (45, 37), "PLANS D'ÉQUIPEMENT D'ATELIER™", fh, OR)
    track(d, (1055, 37), 'VOL. 03', fh, OR, anchor_right=True)
    d.line((x + 18, 47, 963, 47), fill=OR, width=2)

PAGES = {
    1: dict(lines=['— MARTEAU-PILON', 'À PNEU'], x=172, box=(160, 80, 1062, 205), pie=('UNE SEMAINE DE MARTELAGE ', 'EN UNE HEURE.')),
    2: dict(lines=['P15 — PLAN COTÉ EN TROIS VUES.'], x=45, box=(40, 80, 1062, 160)),
    3: dict(lines=['P15 — LISTE COMPLÈTE', 'DES MATÉRIAUX.'], x=45, box=(40, 80, 1062, 200)),
    4: dict(lines=['P15 — MONTAGE EN 8 ÉTAPES.'], x=45, box=(40, 80, 1062, 165), pie=('SOCLE. COLONNE. ENCLUME. ', 'MOUTON. RESSORT. PNEU.')),
}
for n, o in PAGES.items():
    im = Image.open(f'{REF}/ws3-p15-{n}.png').convert('RGB'); d = ImageDraw.Draw(im)
    bg = im.getpixel((1080, 20))
    encabezado(d, bg)
    d.rectangle(o['box'], fill=bg)
    ft = fit(d, o['lines'], DIDOT, 64, 1050 - o['x'])
    y = 92 if len(o['lines']) == 2 else 100
    for i, l in enumerate(o['lines']):
        body = l.rstrip('.')
        lh = int(ft.size * 0.86)
        d.text((o['x'], y + i * lh), body, font=ft, fill=(20, 20, 20))
        if l.endswith('.'):
            d.text((o['x'] + d.textlength(body, font=ft), y + i * lh), '.', font=ft, fill=OR)
    if 'pie' in o:   # pie de pagina centrado, con la parte final en naranja
        d.rectangle((40, 1295, 1062, 1345), fill=bg)
        a, b = o['pie']; fp = sans(22)
        wa = sum(d.textlength(c, font=fp) + 2.4 for c in a); wb = sum(d.textlength(c, font=fp) + 2.4 for c in b)
        x0 = (1100 - wa - wb) / 2
        track(d, (x0, 1305), a, fp, (25, 25, 25), sp=2.4); track(d, (x0 + wa, 1305), b, fp, OR, sp=2.4)
    im.save(f'{OUT}/plan_p15_{n}.png')

VOLS = {1: ['PONÇAGE &', 'FINITION.'], 2: ['PRESSES &', 'FORMAGE.'], 3: ['FORGE &', 'FERRONNERIE.'],
        4: ['ATELIER DE', 'SOUDURE.'], 5: ['LEVAGE &', 'MANUTENTION.'], 6: ['ÉQUIPEMENT &', 'RANGEMENT.']}
for n, lines in VOLS.items():
    im = Image.open(f'{REF}/ws3-vol-{n}.png').convert('RGB')
    for box in [(30, 40, 1070, 390), (30, 1210, 1070, 1350)]:
        reg = im.crop(box).filter(ImageFilter.GaussianBlur(28))
        reg = Image.blend(reg, Image.new('RGB', reg.size, (12, 11, 10)), 0.55)
        m = Image.new('L', reg.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, reg.size[0], reg.size[1]), 40, fill=255)
        im.paste(reg, box[:2], m.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    x = track(d, (60, 62), "PLANS D'ÉQUIPEMENT D'ATELIER™", sans(19), OR_L, sp=3)
    d.line((x + 20, 72, 1040, 72), fill=OR, width=2)
    fv = f(DIDOT, 44)
    tv = f'VOL. 0{n}'; w = d.textlength(tv, font=fv)
    d.rectangle((60, 126, 60 + w + 30, 182), fill=OR); d.text((75, 128), tv, font=fv, fill=(255, 245, 235))
    d.text((60 + w + 46, 128), 'SUR 6', font=fv, fill=(240, 236, 230))
    ft = fit(d, lines, DIDOT, 120, 960)
    for i, l in enumerate(lines):
        body = l.rstrip('.')
        d.text((60, 192 + i * int(ft.size * 0.9)), body, font=ft, fill=(246, 242, 236))
        if l.endswith('.'): d.text((60 + d.textlength(body, font=ft), 192 + i * int(ft.size * 0.9)), '.', font=ft, fill=OR)
    track(d, (60, 1232), '6 PLANS COMPLETS · VUES COTÉES · LISTES DE MATÉRIAUX · 8 ÉTAPES', sans(23), (245, 242, 238), sp=1.6)
    d.line((60, 1282, 1040, 1282), fill=OR, width=2)
    track(d, (60, 1300), '3E ÉDITION 2026 · REVUE ET CORRIGÉE', f(AVN, 19, 0), (205, 200, 195), sp=2.4)
    track(d, (1040, 1300), 'MILLIMÈTRES', f(AVN, 19, 0), (205, 200, 195), sp=2.4, anchor_right=True)
    im.save(f'{OUT}/tome_{n}.png')
print('listo')
