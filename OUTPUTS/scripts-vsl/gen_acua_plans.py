# -*- coding: utf-8 -*-
"""Planes de los 6 ads de ATELIER BOTANICO (acuarela de flores, Argentina, 2026-11-30),
clonando el formato de Clara Hayes / floralsketch.com/pages/watercolor.

Medido sobre sus 4 videos unicos y dos hojas de contactos:
  - 9:16 a 720x1280, 30 a 51 s, voz en off femenina y cama musical por debajo.
  - 100 % manos pintando en cenital. NI UNA cara en los 4 videos.
  - Abre con la flor TERMINADA a pantalla completa y cierra pintando (sin placa de cierre).
  - SUBTITULO a y 0,687 del alto (1319 sobre 1920), BLANCO, MAYUSCULAS, 4 palabras,
    con la palabra que suena adentro de una CAJA CARMIN (#D6303F) y texto blanco.
  - SIN caja de hook arriba, SIN chips, SIN placa final, SIN precio.
  - Dos HOJAS DEL PRODUCTO a mitad de video, ancladas a la palabra que las nombra.
  - Su locucion corre a ~160 ppm; apuntamos a 185 y el speed sale de dividir (regla del 25/11).

Uso: python3 gen_acua_plans.py <workdir>
"""
import os, sys, json, wave

WK = sys.argv[1]
sys.path.insert(0, WK)
from vent_acua import VENT

SEG = 2.6          # sus cortes van de 2,2 a 3,0 s: ritmo mas calmo que el nuestro de siempre
TOPE = 8
PPM_OBJ = 185.0

BLANCO = '&H00FFFFFF&'
CARMIN = '&H003F30D6&'   # #D6303F en BGR: la caja de la palabra que suena

AUTOR = json.load(open(os.path.join(WK, 'autores.json')))

HOJAS = {'h1': 'gfx/hoja_hibisco.jpg', 'h2': 'gfx/hoja_amapola.jpg', 'h3': 'gfx/hoja_magnolia.jpg'}


def pool_y_clips():
    pool, clips = [], {}
    for k, v in VENT.items():
        vid, a, b = v[0], v[1], v[2]
        ex = v[3] if len(v) > 3 else {}
        clips[k] = dict(src='clips/%s.mp4' % vid, fam=AUTOR.get(vid, vid), **ex)
        t = a
        tramos = []
        while t < b - 1.4:
            tramos.append([k, round(t, 2), round(min(t + SEG, b), 2)])
            t += SEG
        if len(tramos) > TOPE:
            paso = len(tramos) / TOPE
            tramos = [tramos[int(i * paso)] for i in range(TOPE)]
        pool += tramos
    for k, p in HOJAS.items():           # las hojas del producto: una familia propia, sin espejar
        clips[k] = dict(src=p, still=True, fam='producto', flip=False)
        pool.append([k, 0, 3.0])
    return pool, clips


def velocidad(n):
    with wave.open(os.path.join(WK, 'vo/V%d.wav' % n)) as w:
        d = w.getnframes() / w.getframerate()
    pal = len(open(os.path.join(WK, 'V%d.txt' % n)).read().split())
    crudo = pal / d * 60
    return round(min(max(PPM_OBJ / crudo, 0.95), 1.20), 3), round(d, 1), round(crudo)


# Dos hojas por video, ancladas a la palabra que las nombra. Nunca un numero: Whisper los
# escribe como digitos y el ancla no engancha (regla del 27/11).
ANCLAS = {
    1: [('referencia', 0, 'h1'), ('capas', 0, 'h3')],
    2: [('contornos', 0, 'h2'), ('mezcla', 0, 'h1')],
    3: [('contorno', 0, 'h3'), ('laboratorio', 0, 'h1')],
    4: [('mezclas', 0, 'h2'), ('contorno', 0, 'h1')],
    5: [('contornos', 0, 'h1'), ('etapa', 0, 'h3')],
    6: [('contorno', 0, 'h2'), ('páginas', 0, 'h1')],
}
ULTIMO = {1: 'c27', 2: 'c34', 3: 'c38', 4: 'c14', 5: 'c32', 6: 'c15'}

usage = {}
for n in range(1, 7):
    pool, clips = pool_y_clips()
    sp, dcrudo, ppm = velocidad(n)
    plan = dict(
        vo='vo/V%d.wav' % n, script='V%d.txt' % n, lang='es',
        speed=sp, silence=[0.26, 0.12], cut=[2.2, 2.6, 3.0], words=4,
        music='cama.wav', music_db=-6, duck=6,
        hi=BLANCO, hibox=CARMIN, hibord=20, capy=1319, pop=True, italic=False, upper=True, margin=80,
        font='Montserrat ExtraBold', fsize=66, spacing=1, outline=7, shadow=3,
        tail=1.8, flip=True,
        seed=n * 613, usage='usage.json',
        last=ULTIMO[n],
        anchors=[(w, o, k, 0) for w, o, k in ANCLAS[n]],
        whoosh=[], flash=0, clips=clips, pool=pool, sfx=[],
        overlays=[])        # el ganador no pone una sola placa: ni hook arriba ni cierre
    json.dump(plan, open(os.path.join(WK, 'V%d.json' % n), 'w'), ensure_ascii=False, indent=1)
    print('V%d  %d tramos, %d clips - voz %ss a %s ppm, speed %s -> %.1fs'
          % (n, len(pool), len(clips), dcrudo, ppm, sp, dcrudo / sp + 1.8))

# las hojas del producto arrancan con uso alto: solo entran donde las pone el ancla (regla del 27/11)
for k in HOJAS:
    usage['%s@0' % k] = 60
json.dump(usage, open(os.path.join(WK, 'usage.json'), 'w'), indent=0)
print('usage.json sembrado con las 3 hojas en 60')
