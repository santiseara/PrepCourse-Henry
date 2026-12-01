# -*- coding: utf-8 -*-
"""Musicogramas animados por codigo: la linea de color que se dibuja sobre fondo oscuro.
Es el asset propio del ganador (sus ads lo muestran a pantalla completa y adentro de la pizarra).
Salida: clips 1080x1920 a 30 fps, sin texto, sin audio.
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30
FF = '/Users/santiagoseara/bin/ffmpeg'
FONDO = (11, 16, 32)

COLS = {
    'violeta': (168, 85, 247), 'verde': (34, 220, 120), 'cian': (56, 200, 255),
    'rojo': (255, 72, 88), 'naranja': (255, 158, 30), 'amarillo': (255, 214, 60),
    'rosa': (255, 90, 190), 'azul': (90, 130, 255),
}

def pts_forma(forma, n=1400):
    """Devuelve la trayectoria normalizada (x en 0..1, y en -1..1)."""
    t = np.linspace(0, 1, n)
    if forma == 'ola':
        y = np.sin(t * 2 * math.pi * 2.2)
    elif forma == 'zigzag':
        y = 2 * np.abs(((t * 5) % 1) - 0.5) * 2 - 1
    elif forma == 'montanas':
        y = np.sin(t * 2 * math.pi * 3.1) * (0.45 + 0.55 * np.sin(t * math.pi))
    elif forma == 'bucles':
        k = t * 2 * math.pi * 3
        y = np.sin(k) + 0.42 * np.sin(3 * k)
    elif forma == 'escalera':
        y = np.floor(t * 6) / 2.5 - 1.1
        y = np.convolve(y, np.ones(28) / 28, mode='same')
    elif forma == 'espiral':
        y = np.sin(t * 2 * math.pi * 1.6) * (1 - 0.72 * t)
    elif forma == 'picos':
        y = np.sign(np.sin(t * 2 * math.pi * 4)) * (0.5 + 0.5 * np.abs(np.sin(t * 2 * math.pi * 4)))
        y = np.convolve(y, np.ones(16) / 16, mode='same')
    else:  # 'suave'
        y = np.sin(t * 2 * math.pi * 1.3) * 0.9
    y = y / (np.abs(y).max() + 1e-9)
    return t, y

def dibujar(forma, color, dur, out, grosor=16, lineas=1, sep=0.0, cola=True):
    n_f = int(dur * FPS)
    t, y = pts_forma(forma)
    col = COLS[color]
    x0, x1 = int(W * 0.085), int(W * 0.915)
    tmp = out + '_fr'
    os.makedirs(tmp, exist_ok=True)
    for f in range(n_f):
        prog = min(1.0, (f + 1) / (n_f * 0.88))
        k = max(2, int(len(t) * prog))
        base = Image.new('RGB', (W, H), FONDO)
        glow = Image.new('RGB', (W, H), (0, 0, 0))
        dg = ImageDraw.Draw(glow)
        db = ImageDraw.Draw(base)
        for li in range(lineas):
            cy = H * (0.5 + (li - (lineas - 1) / 2) * (sep or 0.17))
            amp = H * (0.115 if lineas > 1 else 0.17)
            pts = [(x0 + (x1 - x0) * t[i], cy - y[i] * amp) for i in range(k)]
            if len(pts) < 2:
                continue
            dg.line(pts, fill=col, width=grosor + 10, joint='curve')
            db.line(pts, fill=col, width=grosor, joint='curve')
        glow = glow.filter(ImageFilter.GaussianBlur(26))
        im = Image.fromarray(np.clip(np.asarray(base, np.int16) + (np.asarray(glow, np.int16) * 0.85).astype(np.int16), 0, 255).astype(np.uint8))
        if cola and k >= 2:
            d2 = ImageDraw.Draw(im)
            cx, cyy = x0 + (x1 - x0) * t[k - 1], (H * 0.5 - y[k - 1] * (H * 0.17)) if lineas == 1 else None
            if cyy is not None:
                r = grosor + 8
                d2.ellipse((cx - r, cyy - r, cx + r, cyy + r), fill=(255, 255, 255))
        im.save(f'{tmp}/{f:04d}.png')
    subprocess.run([FF, '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%04d.png',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', out], check=True)
    subprocess.run(['rm', '-rf', tmp])
    print(out)

if __name__ == '__main__':
    d = sys.argv[1]
    os.makedirs(d, exist_ok=True)
    recetas = [
        ('ola', 'violeta', 6.4, 1), ('bucles', 'verde', 6.4, 1), ('zigzag', 'cian', 6.4, 3),
        ('montanas', 'rojo', 6.4, 1), ('escalera', 'naranja', 6.4, 1), ('espiral', 'rosa', 6.4, 1),
        ('picos', 'amarillo', 6.4, 2), ('suave', 'azul', 6.4, 1),
    ]
    for forma, color, dur, lin in recetas:
        dibujar(forma, color, dur, f'{d}/an_{forma}_{color}.mp4', lineas=lin)

def reto(dur, out, ciclos=2.0):
    """La pantalla del desafio del ganador: linea guia gris, punto que la recorre y un dedo
    que lo sigue. Acelera sobre el final, igual que el suyo ('a teraz szybciej')."""
    n_f = int(dur * FPS)
    t, y = pts_forma('ola', 2000)
    x0, x1 = int(W * 0.09), int(W * 0.91)
    cy, amp = H * 0.52, H * 0.15
    pts = [(x0 + (x1 - x0) * t[i], cy - y[i] * amp) for i in range(len(t))]
    dedo = None
    try:
        fe = ImageFont.truetype('/System/Library/Fonts/Apple Color Emoji.ttc', 160)
        im0 = Image.new('RGBA', (220, 220), (0, 0, 0, 0))
        ImageDraw.Draw(im0).text((10, 10), '👆', font=fe, embedded_color=True)
        bb = im0.getbbox()
        if bb:
            im0 = im0.crop(bb); r = 120 / im0.height
            dedo = im0.resize((int(im0.width * r), 120), Image.LANCZOS)
    except Exception:
        pass
    tmp = out + '_fr'; os.makedirs(tmp, exist_ok=True)
    for f in range(n_f):
        u = f / max(1, n_f - 1)
        # avance con aceleracion: arranca tranquilo y termina rapido
        prog = (u ** 1.0) * 0.55 + (u ** 2.4) * 0.45
        k = min(len(t) - 1, int((prog * ciclos % 1.0) * (len(t) - 1)))
        im = Image.new('RGB', (W, H), FONDO)
        d = ImageDraw.Draw(im)
        d.line(pts, fill=(118, 126, 150), width=9, joint='curve')
        cxp, cyp = pts[k]
        glow = Image.new('RGB', (W, H), (0, 0, 0))
        ImageDraw.Draw(glow).ellipse((cxp - 44, cyp - 44, cxp + 44, cyp + 44), fill=(255, 255, 255))
        glow = glow.filter(ImageFilter.GaussianBlur(30))
        im = Image.fromarray(np.clip(np.asarray(im, np.int16) + (np.asarray(glow, np.int16) * 0.9).astype(np.int16), 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im)
        d.ellipse((cxp - 19, cyp - 19, cxp + 19, cyp + 19), fill=(255, 255, 255))
        if dedo is not None:
            im_r = im.convert('RGBA')
            im_r.alpha_composite(dedo, (int(cxp - dedo.width * 0.26), int(cyp + 16)))
            im = im_r.convert('RGB')
        im.save(f'{tmp}/{f:04d}.png')
    subprocess.run([FF, '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%04d.png',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', out], check=True)
    subprocess.run(['rm', '-rf', tmp])
    print(out)
