# -*- coding: utf-8 -*-
"""Producto de THE FRETBOARD REVEALED dibujado por codigo (2026-11-30).

Clona lo que Il Manico Svelato muestra en sus ads: la tapa del libro, paginas interiores con el
mastil dibujado a colores y los mockups de la app. El producto todavia no existe, asi que se
dibuja (regla del 5/11 de [[guiones-y-anuncios]]).

Uso: python3 gfx_fret.py <dir_salida>
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
FD = os.path.expanduser('~/Library/Fonts/')
SYS = '/System/Library/Fonts/'
def F(name, sz):
    for p in (FD + name, SYS + name, SYS + 'Supplemental/' + name):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.truetype(SYS + 'Helvetica.ttc', sz)
BOLD = lambda s: F('Montserrat-ExtraBold.ttf', s)
COND = lambda s: F('BarlowCondensed-ExtraBold.ttf', s)
BODY = lambda s: F('Helvetica.ttc', s)

PAPER  = (252, 250, 245)
INK    = (24, 32, 48)
GREY   = (118, 126, 140)
AMBER  = (232, 150, 42)
AMBER_D= (196, 118, 24)
NAVY   = (22, 30, 48)
BLUE   = (58, 122, 204)
GREEN  = (46, 164, 110)
RED    = (208, 70, 66)
PURPLE = (126, 92, 190)
LINE   = (222, 216, 204)

# grados de la escala mayor -> color (como los usan ellos)
GCOL = {'1': RED, '2': AMBER, '3': BLUE, '4': GREEN, '5': PURPLE, '6': (210, 120, 60), '7': (90, 110, 150)}
STD  = [4, 11, 7, 2, 9, 4]            # semitonos de las 6 cuerdas (mi si sol re la mi), de aguda a grave
NOMB = ['E', 'B', 'G', 'D', 'A', 'E']


def ctr(d, t, f, y, col, W):
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=col)


def mastil(d, x0, y0, w, h, trastes=12, marcas=None, etiq='grado', nut=True, puntos=True):
    """Dibuja un mastil horizontal con sus trastes y los puntos que le pasen.
    marcas = [(cuerda 0-5 de aguda a grave, traste 0-12, texto, color), ...]"""
    paso = w / trastes
    alt = h / 5.0
    d.rectangle([x0, y0 - 14, x0 + w, y0 + h + 14], fill=(255, 253, 249), outline=LINE)
    if nut:
        d.rectangle([x0 - 7, y0 - 14, x0, y0 + h + 14], fill=INK)
    for i in range(1, trastes + 1):
        d.line([x0 + paso * i, y0 - 14, x0 + paso * i, y0 + h + 14], fill=(198, 192, 180), width=2)
    for i in range(6):
        d.line([x0, y0 + alt * i, x0 + w, y0 + alt * i], fill=(150, 146, 138), width=1 + (i >= 4))
    if puntos:
        for t in (3, 5, 7, 9):
            cx = x0 + paso * (t - 0.5)
            d.ellipse([cx - 7, y0 + h / 2 - 7, cx + 7, y0 + h / 2 + 7], fill=(226, 220, 208))
        cx = x0 + paso * 11.5
        for yy in (y0 + alt * 1.5, y0 + alt * 3.5):
            d.ellipse([cx - 7, yy - 7, cx + 7, yy + 7], fill=(226, 220, 208))
    for c, t, txt, col in (marcas or []):
        cx = x0 + (paso * (t - 0.5) if t > 0 else -22)
        cy = y0 + alt * c
        r = 19
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(255, 255, 255), width=3)
        f = BOLD(21)
        d.text((cx - d.textlength(txt, font=f) / 2, cy - 13), txt, font=f, fill=(255, 255, 255))
    # numeros de traste
    f = BODY(20)
    for i in range(1, trastes + 1):
        if i in (1, 3, 5, 7, 9, 12):
            d.text((x0 + paso * (i - 0.5) - d.textlength(str(i), font=f) / 2, y0 + h + 22), str(i), font=f, fill=GREY)
    # nombres de cuerda
    f = BODY(19)
    for i, n in enumerate(NOMB):
        d.text((x0 - 34, y0 + alt * i - 11), n, font=f, fill=GREY)


def escala_marcas(root=8, grados=(0, 2, 4, 5, 7, 9, 11), nombres=('1', '2', '3', '4', '5', '6', '7')):
    """Devuelve las marcas de una escala sobre las 6 cuerdas y 12 trastes."""
    m = []
    for c in range(6):
        for t in range(0, 13):
            nota = (STD[c] + t) % 12
            iv = (nota - root) % 12
            if iv in grados:
                g = nombres[grados.index(iv)]
                m.append((c, t, g, GCOL.get(g, AMBER)))
    return m


def pagina(nombre, modulo, titulo, bajada, dibujo, cards, nota, folio):
    W, H = 1000, 1414
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    # cabecera
    d.text((64, 70), modulo.upper(), font=BOLD(20), fill=AMBER_D)
    d.rounded_rectangle([W - 118, 60, W - 64, 104], 12, fill=AMBER)
    f = BOLD(26); n = modulo.split('·')[0].strip().split()[-1]
    d.text((W - 91 - d.textlength(n, font=f) / 2, 70), n, font=f, fill=(255, 255, 255))
    y = 126
    for ln in titulo:
        d.text((64, y), ln, font=BOLD(44), fill=INK); y += 56
    y += 8
    for ln in bajada:
        d.text((64, y), ln, font=BODY(23), fill=GREY); y += 32
    y += 26
    y = dibujo(d, y)
    # tarjetas
    if cards:
        cw = (W - 128 - 24 * (len(cards) - 1)) / len(cards)
        for i, (tit, col, l1, l2) in enumerate(cards):
            x = 64 + i * (cw + 24)
            d.rounded_rectangle([x, y, x + cw, y + 150], 14, fill=(255, 255, 255), outline=LINE)
            d.rounded_rectangle([x, y, x + cw, y + 8], 4, fill=col)
            d.text((x + 20, y + 26), tit, font=BOLD(24), fill=col)
            d.text((x + 20, y + 66), l1, font=BODY(20), fill=INK)
            d.text((x + 20, y + 94), l2, font=BODY(20), fill=GREY)
        y += 182
    # caja navy
    if nota:
        d.rounded_rectangle([64, y, W - 64, y + 132], 16, fill=NAVY)
        d.rounded_rectangle([88, y + 26, 128, y + 66], 10, fill=AMBER)
        d.text((100, y + 32), '!', font=BOLD(28), fill=(255, 255, 255))
        yy = y + 28
        for ln in nota:
            d.text((148, yy), ln, font=BODY(21), fill=(236, 232, 224)); yy += 30
        y += 164
    HH = min(H, int(y) + 128)                      # la pagina termina donde termina el contenido
    im = im.crop((0, 0, W, HH))
    d = ImageDraw.Draw(im)
    d.line([64, HH - 72, W - 64, HH - 72], fill=LINE)
    d.text((W - 64 - d.textlength(folio, font=BODY(20)), HH - 58), folio, font=BODY(20), fill=GREY)
    d.text((64, HH - 58), 'THE FRETBOARD REVEALED', font=BOLD(18), fill=(190, 184, 172))
    im.save(os.path.join(OUT, nombre))
    print(nombre)


# ---------------------------------------------------------------- paginas
def dib_escala(d, y):
    mastil(d, 110, y, 800, 230, 12, escala_marcas(8))
    return y + 300


def dib_caged(d, y):
    form = {'C': RED, 'A': AMBER, 'G': GREEN, 'E': BLUE, 'D': PURPLE}
    m = []
    for i, (nm, col) in enumerate(form.items()):
        for c in range(6):
            t = 1 + i * 2 + (c % 3)
            if t <= 12:
                m.append((c, t, nm, col))
    mastil(d, 110, y, 800, 230, 12, m)
    return y + 300


def dib_modos(d, y):
    nombres = ['IONIAN', 'DORIAN', 'PHRYGIAN', 'LYDIAN', 'MIXOLYDIAN', 'AEOLIAN', 'LOCRIAN']
    col = [RED, BLUE, PURPLE, GREEN, AMBER, (210, 120, 60), (90, 110, 150)]
    car = ['major 3rd', 'major 6th', 'flat 2nd', 'sharp 4th', 'flat 7th', 'flat 6th', 'flat 5th']
    for i in range(7):
        yy = y + i * 72
        d.rounded_rectangle([64, yy, 936, yy + 60], 12, fill=(255, 255, 255), outline=LINE)
        d.rounded_rectangle([64, yy, 76, yy + 60], 6, fill=col[i])
        d.text((104, yy + 16), nombres[i], font=BOLD(26), fill=INK)
        d.text((440, yy + 20), 'characteristic note:', font=BODY(20), fill=GREY)
        d.text((680, yy + 18), car[i], font=BOLD(22), fill=col[i])
    return y + 7 * 72 + 20


def dib_acordes(d, y):
    tipos = [('MAJOR', '1 - 3 - 5', RED), ('MINOR', '1 - b3 - 5', BLUE), ('DIM', '1 - b3 - b5', PURPLE),
             ('MAJ7', '1 - 3 - 5 - 7', GREEN), ('MIN7', '1 - b3 - 5 - b7', AMBER), ('DOM7', '1 - 3 - 5 - b7', (210, 120, 60))]
    for i, (t, f_, c) in enumerate(tipos):
        x = 64 + (i % 3) * 292
        yy = y + (i // 3) * 140
        d.rounded_rectangle([x, yy, x + 268, yy + 116], 14, fill=(255, 255, 255), outline=LINE)
        d.text((x + 22, yy + 20), t, font=BOLD(28), fill=c)
        d.text((x + 22, yy + 64), f_, font=BODY(24), fill=INK)
    y += 300
    mastil(d, 110, y, 800, 190, 12, [(0, 3, '5', PURPLE), (1, 5, '3', BLUE), (2, 5, '1', RED), (3, 5, '5', PURPLE), (4, 3, '1', RED)])
    return y + 250


def dib_octavas(d, y):
    m = [(5, 3, '1', RED), (3, 5, '1', RED), (4, 5, '1', RED), (2, 7, '1', RED), (1, 8, '1', RED), (0, 3, '1', RED)]
    mastil(d, 110, y, 800, 230, 12, m)
    return y + 300


pagina('page-scale.png', 'MODULE 03 · SCALES AND KEYS', ['The major scale', 'across the whole neck'],
       ['Every degree on the exact fret where it lives. No staff, no memorising.'], dib_escala,
       [('OPEN', RED, 'root on the', 'low E string'), ('5', PURPLE, 'the fifth', 'two frets up'),
        ('12', BLUE, 'same shape,', 'one octave up')],
       ['The scale does not change when you move it. The shape is the same,', 'you are just starting from another root.'], '41')

pagina('page-caged.png', 'MODULE 07 · CAGED', ['CAGED: the five shapes', 'that link up the neck'],
       ['The heart of the book. Twenty-two pages to get you out of your four frets.'], dib_caged,
       [('C', RED, 'shape one', 'open position'), ('A', AMBER, 'shape two', 'fret 3'), ('G', GREEN, 'shape three', 'fret 5')],
       ['Each shape begins where the previous one ends. That is the whole trick:', 'five shapes, chained, and the neck opens up.'], '96')

pagina('page-modes.png', 'MODULE 04 · THE MODES', ['The seven modes,', 'without the mysticism'],
       ['Seven colours of the same scale, each with the one note that defines it.'], dib_modos, [],
       ['You do not memorise seven scales. You memorise one, and you change', 'the note you treat as home.'], '68')

pagina('page-chords.png', 'MODULE 05 · CHORDS', ['Where chords actually', 'come from'],
       ['Every chord type, its formula and its notes on the neck.'], dib_acordes, [],
       ['Once you can see the formula, you can build any chord anywhere', 'on the neck without looking it up.'], '75')

pagina('page-octaves.png', 'MODULE 01 · THE NECK', ['One shape.', 'Every octave on the neck.'],
       ['The three anchors: how to find any note without memorising a thing.'], dib_octavas,
       [('E', RED, 'low string', 'fret 3'), ('+2', AMBER, 'two strings up,', 'two frets along'), ('12', BLUE, 'twelve frets,', 'same note')],
       ['Once you see this, you stop counting frets. The neck repeats itself,', 'and the shape travels with you.'], '19')


# ---------------------------------------------------------------- tapa
def tapa():
    W, H = 1000, 1414
    im = Image.new('RGB', (W, H), (16, 18, 24))
    d = ImageDraw.Draw(im)
    for y in range(H):      # degradado calido
        k = y / H
        d.line([0, y, W, y], fill=(int(16 + 26 * k), int(18 + 20 * k), int(24 + 14 * k)))
    d.rectangle([0, 0, W, 10], fill=AMBER)
    d.text((70, 110), 'THE', font=COND(84), fill=(236, 230, 218))
    d.text((70, 186), 'FRETBOARD', font=COND(118), fill=(245, 196, 92))
    d.text((70, 300), 'REVEALED', font=COND(118), fill=(245, 196, 92))
    d.line([70, 432, 930, 432], fill=(90, 80, 62))
    d.text((70, 456), 'The guitar theory that finally makes sense', font=BODY(30), fill=(196, 190, 178))
    # sello
    cx, cy, r = 500, 640, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=AMBER, width=5)
    d.ellipse([cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12], outline=(140, 108, 50), width=2)
    ctr(d, '2026', COND(62), cy - 52, (245, 196, 92), W)
    ctr(d, 'EDITION', COND(30), cy + 14, (196, 190, 178), W)
    # mastil decorativo
    mast = Image.new('RGB', (860, 170), (26, 28, 34))
    dm = ImageDraw.Draw(mast)
    for i in range(1, 13):
        dm.line([860 / 12 * i, 0, 860 / 12 * i, 170], fill=(64, 60, 56), width=2)
    for i in range(6):
        dm.line([0, 170 / 5 * i, 860, 170 / 5 * i], fill=(120, 112, 100), width=1)
    for c in range(6):
        for t in range(1, 13):
            nota = (STD[c] + t) % 12
            iv = (nota - 8) % 12
            if iv in (0, 2, 4, 5, 7, 9, 11):
                g = ('1', '2', '3', '4', '5', '6', '7')[(0, 2, 4, 5, 7, 9, 11).index(iv)]
                x, yy = 860 / 12 * (t - .5), 170 / 5 * c
                dm.ellipse([x - 13, yy - 13, x + 13, yy + 13], fill=GCOL[g])
    im.paste(mast, (70, 790))
    # fichas
    datos = [('225', 'PAGES'), ('11', 'MODULES'), ('55', 'EXERCISES'), ('12', 'CHEAT SHEETS')]
    for i, (n, t) in enumerate(datos):
        x = 70 + i * 220
        d.rounded_rectangle([x, 1010, x + 196, 1126], 14, outline=(96, 86, 68), width=2)
        f = COND(58); d.text((x + 98 - d.textlength(n, font=f) / 2, 1024), n, font=f, fill=(245, 196, 92))
        f = BODY(18); d.text((x + 98 - d.textlength(t, font=f) / 2, 1090), t, font=f, fill=(176, 170, 158))
    for i, t in enumerate(['Eleven visual modules', 'Fifty-five guided exercises', 'Twelve printable cheat sheets', 'A 26-week practice plan']):
        d.text((110, 1168 + i * 40), '•', font=BODY(26), fill=AMBER)
        d.text((140, 1168 + i * 40), t, font=BODY(24), fill=(214, 208, 196))
    d.rectangle([0, H - 72, W, H], fill=AMBER)
    ctr(d, 'STOP MEMORISING SHAPES', BOLD(32), H - 58, (26, 20, 10), W)
    im.save(os.path.join(OUT, 'cover.png'))
    print('cover.png')


tapa()


# ---------------------------------------------------------------- app
def telefono(nombre, pinta):
    W, H = 760, 1540
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W, H], 86, fill=(18, 18, 20))
    d.rounded_rectangle([14, 14, W - 14, H - 14], 74, fill=(250, 249, 246))
    d.rounded_rectangle([W / 2 - 70, 28, W / 2 + 70, 62], 17, fill=(18, 18, 20))
    pinta(d, W, H)
    im.save(os.path.join(OUT, nombre))
    print(nombre)


def app_rutina(d, W, H):
    d.text((54, 112), 'Good evening', font=BODY(26), fill=GREY)
    d.text((54, 150), "Today's routine", font=BOLD(40), fill=INK)
    d.rounded_rectangle([54, 222, W - 54, 352], 20, fill=AMBER)
    d.text((82, 250), '12 MINUTES', font=BOLD(24), fill=(255, 248, 236))
    d.text((82, 288), 'Day 14 · streak 14', font=BODY(26), fill=(255, 240, 220))
    d.rounded_rectangle([W - 238, 262, W - 82, 322], 16, fill=(255, 255, 255))
    d.text((W - 206, 278), 'START', font=BOLD(24), fill=AMBER_D)
    items = [('Ear training', 'intervals · 4 min', GREEN), ('Fretboard', 'major scale · 3 min', BLUE),
             ('Backing track', 'blues in A · 3 min', PURPLE), ('Chord dictionary', 'maj7 shapes · 2 min', RED)]
    y = 392
    for t, s, c in items:
        d.rounded_rectangle([54, y, W - 54, y + 118], 18, fill=(255, 255, 255), outline=LINE)
        d.rounded_rectangle([78, y + 30, 132, y + 84], 14, fill=c)
        d.text((158, y + 34), t, font=BOLD(27), fill=INK)
        d.text((158, y + 72), s, font=BODY(22), fill=GREY)
        y += 134
    d.rounded_rectangle([54, y + 10, W - 54, y + 96], 18, fill=NAVY)
    d.text((88, y + 38), 'Works offline · no subscription', font=BODY(23), fill=(226, 222, 214))


def app_afinador(d, W, H):
    d.text((54, 112), 'Tuner', font=BOLD(40), fill=INK)
    d.text((54, 168), 'Standard · E A D G B E', font=BODY(25), fill=GREY)
    cx, cy, r = W / 2, 520, 220
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=LINE, width=16)
    d.arc([cx - r, cy - r, cx + r, cy + r], 262, 278, fill=GREEN, width=16)
    a = math.radians(268)
    d.line([cx, cy, cx + math.cos(a) * (r - 44), cy + math.sin(a) * (r - 44)], fill=INK, width=8)
    f = BOLD(120); d.text((cx - d.textlength('A', font=f) / 2, cy + 20), 'A', font=f, fill=INK)
    f = BODY(28); d.text((cx - d.textlength('440.0 Hz  ·  in tune', font=f) / 2, cy + 162), '440.0 Hz  ·  in tune', font=f, fill=GREEN)
    for i, n in enumerate(['E', 'A', 'D', 'G', 'B', 'E']):
        x = 62 + i * 108
        col = GREEN if i == 1 else (255, 255, 255)
        d.rounded_rectangle([x, 846, x + 92, 938], 16, fill=col, outline=LINE)
        f = BOLD(34); d.text((x + 46 - d.textlength(n, font=f) / 2, 868), n, font=f, fill=(255, 255, 255) if i == 1 else INK)
    d.text((54, 1000), 'Interactive fretboard', font=BOLD(32), fill=INK)
    mastil(d, 108, 1080, 560, 190, 7, [(4, 0, '1', RED), (3, 2, '2', AMBER), (3, 4, '3', BLUE), (2, 2, '5', PURPLE)])
    d.rounded_rectangle([54, 1346, W - 54, 1434], 18, fill=AMBER)
    f = BOLD(28); d.text((W / 2 - d.textlength('PLAY THE SCALE', font=f) / 2, 1370), 'PLAY THE SCALE', font=f, fill=(255, 250, 240))


def app_bases(d, W, H):
    d.text((54, 112), 'Backing tracks', font=BOLD(40), fill=INK)
    d.text((54, 168), 'Nine styles, any key', font=BODY(25), fill=GREY)
    d.rounded_rectangle([54, 226, W - 54, 420], 20, fill=NAVY)
    d.text((86, 254), 'BLUES IN A', font=BOLD(34), fill=(245, 196, 92))
    d.text((86, 306), '82 bpm · shuffle', font=BODY(24), fill=(206, 202, 194))
    for i in range(26):          # onda
        h = 20 + 44 * abs(math.sin(i * 0.7))
        d.rounded_rectangle([90 + i * 22, 380 - h / 2, 102 + i * 22, 380 + h / 2], 5, fill=AMBER if i % 3 else (245, 196, 92))
    d.text((54, 460), 'Scale lit up while it plays', font=BOLD(28), fill=INK)
    mastil(d, 108, 540, 560, 200, 7, escala_marcas(9)[:14])
    estilos = [('Blues', RED), ('Rock', BLUE), ('Funk', PURPLE), ('Bossa', GREEN), ('Pop', AMBER), ('Metal', (90, 110, 150))]
    y = 820
    for i, (t, c) in enumerate(estilos):
        x = 54 + (i % 2) * 330
        yy = y + (i // 2) * 118
        d.rounded_rectangle([x, yy, x + 300, yy + 96], 18, fill=(255, 255, 255), outline=LINE)
        d.rounded_rectangle([x + 22, yy + 24, x + 70, yy + 72], 12, fill=c)
        d.text((x + 94, yy + 32), t, font=BOLD(28), fill=INK)
    d.rounded_rectangle([54, 1244, W - 54, 1340], 18, fill=AMBER)
    f = BOLD(28); d.text((W / 2 - d.textlength('FREE WITH THE BOOK', font=f) / 2, 1272), 'FREE WITH THE BOOK', font=f, fill=(255, 250, 240))


telefono('app-routine.png', app_rutina)
telefono('app-tuner.png', app_afinador)
telefono('app-tracks.png', app_bases)
print('listo ->', OUT)
