# -*- coding: utf-8 -*-
"""Placas del VSL Protocolo de la Reconquista, copiadas de la edicion del competidor:
texto ROJO #E8192C en Barlow Condensed ExtraBold, mayuscula, contorno negro grueso,
centrado en el cuadro. Mas la placa de precio (verde) y la de cierre (grilla roja)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
F = os.path.expanduser('~/Library/Fonts/BarlowCondensed-ExtraBold.ttf')
ROJO = (232, 25, 44)
VERDE = (46, 232, 106)
OUT = os.path.expanduser('~/Desktop/protocolo-de-la-reconquista/vsl/placas')
os.makedirs(OUT, exist_ok=True)


def texto(d, xy, t, fnt, fill, bord=10, anchor='mm', sombra=True):
    x, y = xy
    if sombra:
        d.text((x + 6, y + 8), t, font=fnt, fill=(0, 0, 0, 150), anchor=anchor)
    for dx in range(-bord, bord + 1, 2):
        for dy in range(-bord, bord + 1, 2):
            if dx * dx + dy * dy <= bord * bord:
                d.text((x + dx, y + dy), t, font=fnt, fill=(0, 0, 0, 255), anchor=anchor)
    d.text((x, y), t, font=fnt, fill=fill, anchor=anchor)


def placa(nombre, lineas, color=ROJO, y0=0.46, size=108, bord=10):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F, size)
    # achicar hasta que la linea mas larga entre con 80 px de margen
    while max(d.textlength(l, font=f) for l in lineas) > W - 160 and size > 40:
        size -= 4
        f = ImageFont.truetype(F, size)
    lh = int(size * 0.98)
    y = int(H * y0) - (len(lineas) - 1) * lh // 2
    for l in lineas:
        texto(d, (W // 2, y), l, f, color, bord)
        y += lh
    im.save(f'{OUT}/{nombre}.png')
    return size


ENTREGABLES = [
    ('e1', ['RUTA INFALIBLE', 'DE 15 DÍAS']),
    ('e2', ['EL MENSAJE', 'RESTAURADOR']),
    ('e3', ['TÉCNICA DEL', 'MAGNETISMO']),
    ('e4', ['FRASES HIPNÓTICAS', 'PARA EL ENCUENTRO']),
    ('e5', ['EL TRUCO DE LOS', 'CELOS INDIRECTOS']),
    ('e6', ['MENSAJES DE', 'DESEO OCULTO']),
    ('e7', ['LA DISCULPA', 'INVISIBLE']),
    ('e8', ['LAS 6 PALABRAS', 'PROHIBIDAS']),
    ('e9', ['EL TRUCO DEL', 'MISTERIO IRRESISTIBLE']),
]
for k, l in ENTREGABLES:
    placa(k, l)

BONOS = [
    ('b1', ['BONO 1', 'MENSAJES LISTOS']),
    ('b2', ['BONO 2', 'CÓMO RETOMAR EL CONTACTO']),
    ('b3', ['BONO 3', 'LECTURA DE SEÑALES']),
    ('b4', ['BONO 4', 'LOS ERRORES QUE MATAN']),
    ('b5', ['BONO 5', 'GUÍA DE TRANSFORMACIÓN']),
    ('b6', ['BONO 6', 'OBSESIONADA CON VOS']),
]
for k, l in BONOS:
    placa(k, l, y0=0.40)

placa('protocolo', ['PROTOCOLO DE LA', 'RECONQUISTA'], y0=0.42)
placa('lastime', ['NO DEJES QUE ESTE', 'CHICO TE LASTIME'], y0=0.44)
placa('mismo', ['SIGUE SIENDO EL MISMO', 'Y ESTÁ FINGIENDO', 'QUE CAMBIÓ'], y0=0.44)
placa('p79', ['$79.990'], y0=0.38, size=150)
placa('dias60', ['60 DÍAS DE GARANTÍA'], y0=0.40)
placa('cupos', ['SOLO 20 CUPOS'], y0=0.40)

# precio: "DE SOLO" blanco + el numero en VERDE, como el original
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
f1 = ImageFont.truetype(F, 100); f2 = ImageFont.truetype(F, 164)
texto(d, (W // 2, int(H * 0.37)), 'DE SOLO', f1, (255, 255, 255), 10)
texto(d, (W // 2, int(H * 0.37) + 150), '$19.990', f2, VERDE, 12)
im.save(f'{OUT}/precio.png')

# lower third con el nombre
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
f1 = ImageFont.truetype(F, 78); f2 = ImageFont.truetype(F, 46)
y = 1180
d.rectangle([70, y - 58, 70 + 760, y + 92], fill=(10, 10, 12, 215))
d.rectangle([70, y - 58, 82, y + 92], fill=ROJO)
d.text((110, y - 46), 'RENATA CAMARGO', font=f1, fill=(255, 255, 255))
d.text((112, y + 34), 'PSICÓLOGA · ESPECIALISTA EN RELACIONES', font=f2, fill=(228, 196, 196))
im.save(f'{OUT}/nombre.png')

# placa de cierre: fondo negro con grilla roja, texto blanco y flecha roja
im = Image.new('RGBA', (W, H), (8, 6, 8, 255)); d = ImageDraw.Draw(im)
for x in range(0, W + 1, 135):
    d.line([(x, 0), (x, H)], fill=(118, 14, 24, 255), width=3)
for y in range(0, H + 1, 135):
    d.line([(0, y), (W, y)], fill=(118, 14, 24, 255), width=3)
f = ImageFont.truetype(F, 128)
for i, l in enumerate(['FINALIZÁ TU', 'INSCRIPCIÓN', 'ABAJO']):
    d.text((W // 2, 640 + i * 132), l, font=f, fill=(255, 255, 255), anchor='mm')
cx, cy = W // 2, 1280
d.polygon([(cx - 46, cy), (cx + 46, cy), (cx + 46, cy + 210), (cx + 104, cy + 210),
           (cx, cy + 330), (cx - 104, cy + 210), (cx - 46, cy + 210)], fill=(226, 20, 36))
im.convert('RGB').save(f'{OUT}/cierre.png')
print('placas:', len(os.listdir(OUT)))
