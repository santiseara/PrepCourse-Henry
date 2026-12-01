# -*- coding: utf-8 -*-
"""Planes de los 3 ads con voz en off de MUSICOGRAMA INTERACTIVO (Argentina, 2026-12-01),
clonando el montaje de Anna Majewska / muzykogram.com.

Medido sobre sus 24 creativos:
  - 9:16 a 720x1280, 22 a 40 s, locucion femenina con cama musical por debajo.
  - CORTES LENTOS: 5,1 a 8,1 s por plano (nada que ver con nuestros 2,2 s de casa).
  - CAJA-STICKER BLANCA FIJA arriba todo el video (su firma) + subtitulo blanco en
    mayusculas con la palabra que suena en AMARILLO y SIN caja.
  - El b-roll sale de SUS propios creativos (720x1280) y trae su caja quemada entre
    y 240 y y 530 (en 1080x1920): por eso el plano va QUIETO (kenburns=false) y nuestra
    caja fija la tapa. Si el plano hiciera zoom, su caja se correria y asomaria.
  - Sin precio (regla fija de la casa; ellos cierran con "od 29 zl").

Uso: python3 gen_mz_plans.py <workdir>
"""
import os, sys, json, wave, glob

WK = sys.argv[1]
SEG = 5.5                 # el corte medio de ellos
CUT = [5.0, 5.5, 6.2]
BLANCO = '&H00FFFFFF&'
AMARILLO = '&H0000D7FF&'  # #FFD700 en BGR: su palabra resaltada

# duracion objetivo = la del ad de ellos que clonamos
OBJ = {4: 32.4, 5: 36.0, 6: 37.0}
HOOKV = {4: 'ov/v4_banner.png', 5: 'ov/v5_banner.png', 6: 'ov/v6_banner.png'}


def dur_mp4(p):
    import subprocess
    o = subprocess.run([os.path.expanduser('~/bin/ffmpeg'), '-hide_banner', '-i', p],
                       capture_output=True, text=True).stderr
    for l in o.splitlines():
        if 'Duration:' in l:
            h, m, s = l.split('Duration:')[1].split(',')[0].strip().split(':')
            return int(h) * 3600 + int(m) * 60 + float(s)
    return 0.0


# --- pool ------------------------------------------------------------------
# Ad A (su POV de 39 s, multiplano): 6 ventanas, una por plano suyo. Cada una con
# familia propia, asi dos planos distintos de su mismo ad pueden ir seguidos.
VENT_AULA = [(0.35, 6.20), (6.88, 12.72), (13.35, 19.20), (19.88, 25.72), (26.35, 32.20), (32.88, 38.80)]
# Ad B: plano unico y quieto; se corta en 9,2 s porque ahi aparece su pastilla de abajo.
VENT_AULA2 = [(0.50, 9.20)]


def pool_y_clips(n):
    pool, clips = [], {}
    for i, (a, b) in enumerate(VENT_AULA):
        k = 'a%d' % (i + 1)
        clips[k] = dict(src='clips/aula.mp4', fam='aula%d' % (i + 1))
        pool.append([k, round(a, 2), round(b, 2)])
    for i, (a, b) in enumerate(VENT_AULA2):
        k = 'b%d' % (i + 1)
        clips[k] = dict(src='clips/aula2.mp4', fam='aula2')
        pool.append([k, round(a, 2), round(b, 2)])
    for p in sorted(glob.glob(os.path.join(WK, 'clips', 'an_*.mp4'))):
        k = 'n_' + os.path.basename(p)[3:-4].split('_')[0]
        d = dur_mp4(p)
        clips[k] = dict(src='clips/' + os.path.basename(p), fam='anim', flip=False)
        pool.append([k, 0.15, round(d - 0.15, 2)])
    if n == 5:   # la pantalla del desafio: 4 ventanas, una por corte de los primeros 22 s
        rp = os.path.join(WK, 'clips', 'reto.mp4')
        d = dur_mp4(rp)
        paso = (d - 0.4) / 5
        for i in range(5):
            k = 'r%d' % (i + 1)
            clips[k] = dict(src='clips/reto.mp4', fam='reto%d' % (i + 1), flip=False)
            pool.append([k, round(0.2 + i * paso, 2), round(0.2 + (i + 1) * paso, 2)])
    return pool, clips


def velocidad(n, tail):
    with wave.open(os.path.join(WK, 'vo', 'V%d.wav' % n)) as w:
        d = w.getnframes() / w.getframerate()
    sp = round(min(max(d / (OBJ[n] - tail), 0.95), 1.20), 3)
    return sp, round(d, 1)


# El desafio de ellos ocupa los primeros 28 s en pantalla oscura; aca se fuerza con
# anclas, porque la caja "reto" no puede repetirse en planos contiguos por el filtro de familia.
ANCLAS = {
    4: [],
    # 5 anclas seguidas: su desafio ocupa la pantalla oscura sin un solo corte a otra cosa.
    # Si dos anclas caen en el mismo plano el editor avisa e ignora la segunda, que es inofensivo.
    5: [('desafío', 0, 'r1'), ('despegues', 0, 'r2'), ('llegaste', 0, 'r3'),
        ('mano', 0, 'r4'), ('ritmo', 0, 'r5')],
    6: [],
}
TAIL = {4: 0.8, 5: 1.2, 6: 0.8}

usage = {}
for n in (4, 5, 6):
    pool, clips = pool_y_clips(n)
    sp, dcrudo = velocidad(n, TAIL[n])
    plan = dict(
        vo='vo/V%d.wav' % n, script='V%d.txt' % n, lang='es',
        speed=sp, silence=[0.30, 0.16], cut=CUT, words=3,
        music='cama.wav', music_db=-6, duck=6,
        kenburns=False,
        hi=AMARILLO, hibox=AMARILLO, hibord=0, capy=1380, pop=True, italic=False, upper=True, margin=70,
        font='Montserrat ExtraBold', fsize=66, spacing=1, outline=7, shadow=3,
        tail=TAIL[n], flip=True,
        seed=n * 971, usage='usage.json',
        anchors=[(w, o, k, next(s[1] for s in pool if s[0] == k)) for w, o, k in ANCLAS[n]],
        fixed=[HOOKV[n]],
        whoosh=[], flash=0, clips=clips, pool=pool, sfx=[], overlays=[])
    json.dump(plan, open(os.path.join(WK, 'V%d.json' % n), 'w'), ensure_ascii=False, indent=1)
    print('V%d  %d tramos, %d clips - voz %ss, speed %s -> %.1f s (ellos: %.1f s)'
          % (n, len(pool), len(clips), dcrudo, sp, dcrudo / sp + TAIL[n], OBJ[n]))

# las animaciones arrancan con uso 1: el b-roll real de su aula entra primero
for p in sorted(glob.glob(os.path.join(WK, 'clips', 'an_*.mp4'))):
    k = 'n_' + os.path.basename(p)[3:-4].split('_')[0]
    usage['%s@0.15' % k] = 1
json.dump(usage, open(os.path.join(WK, 'usage.json'), 'w'), indent=0)
print('usage.json sembrado: las animaciones en 1, el aula en 0')
