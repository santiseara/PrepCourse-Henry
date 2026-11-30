# -*- coding: utf-8 -*-
"""Planes de los 4 ads de VOZ EN OFF de THE FRETBOARD REVEALED (EN, 2026-11-30).

Clona el montaje de Il Manico Svelato, cohorte de noviembre (medido sobre 22 de sus 298 videos):
  - 9:16, 26 a 50 s (mediana 31). Nuestros cuatro: 35 a 39 s.
  - b-roll de guitarra alternado con PAGINAS REALES del producto y el mockup de la app.
  - subtitulos abajo en y=1580, MAYUSCULA, blancos con borde negro, 3 palabras,
    la que suena en AMARILLO #FBD700 (muestreado de su creativo 274), sin caja.
  - pastilla amarilla "+ FREE APP" cuando nombra la app.
  - SIN placa de cierre y SIN precio, igual que ellos.
  - su locucion corre a 153-177 ppm segun el cuerpo; el speed sale de dividir (regla del 25/11).

Uso: python3 gen_fret_plans.py <workdir>
"""
import os, sys, json, wave

WK = sys.argv[1]
sys.path.insert(0, WK)
from vent_fret import VENT

SEG = 2.2
TOPE = 8
PPM = {3: 153, 4: 174, 5: 167, 6: 174}      # el ppm del cuerpo de ellos que clona cada guion

AMARILLO = '&H0000D7FB&'     # #FBD700 en BGR
NEGRO = '&H00000000&'

AUTOR = json.load(open(os.path.join(WK, 'autores.json'))) if os.path.exists(os.path.join(WK, 'autores.json')) else {}
ST = 'stills/'


def pool_y_clips():
    pool, clips = [], {}
    for k, v in VENT.items():
        vid, a, b = v[0], v[1], v[2]
        ex = v[3] if len(v) > 3 else {}
        clips[k] = dict(src='clips/%s.mp4' % vid, fam=AUTOR.get(vid, vid), **ex)
        t = a
        tramos = []
        while t < b - 1.2:
            tramos.append([k, round(t, 2), round(min(t + SEG, b), 2)])
            t += SEG
        if len(tramos) > TOPE:
            paso = len(tramos) / TOPE
            tramos = [tramos[int(i * paso)] for i in range(TOPE)]
        pool += tramos
    # las hojas del producto y el telefono: foto fija, centrada sobre su propia copia desenfocada
    for k, f in [('P_cover', 'cover.png'), ('P_scale', 'page-scale.png'), ('P_caged', 'page-caged.png'),
                 ('P_modes', 'page-modes.png'), ('P_chords', 'page-chords.png'), ('P_oct', 'page-octaves.png'),
                 ('A_rout', 'app-routine.png'), ('A_tune', 'app-tuner.png'), ('A_trax', 'app-tracks.png')]:
        esFoto = k.startswith('P_')
        clips[k] = dict(src=ST + f, still=True, fit=True, fam=k,
                        bg='0xF4F2EE' if esFoto else '0x12100E',
                        fit_w=0.86 if esFoto else 0.52, fit_y=390 if esFoto else 350)
        pool.append([k, 0, 2.6])
    return pool, clips


def velocidad(n):
    with wave.open(os.path.join(WK, 'vo/V%d.wav' % n)) as w:
        d = w.getnframes() / w.getframerate()
    pal = len(open(os.path.join(WK, 'V%d.txt' % n)).read().split())
    crudo = pal / d * 60
    return round(PPM[n] / crudo, 3), round(d, 1), round(crudo)


APP = lambda y=0.052: dict(type='app', text='+ FREE APP', sub='EAR TRAINING · BACKING TRACKS · TUNER',
                           word='app', occ=0, dur=3.2, y=y)

# anchors: (palabra, aparicion, clave del plano, inicio del tramo)
ANCHORS = {
    3: [('book', 0, 'P_cover', 0), ('color', 0, 'P_scale', 0), ('modes', 0, 'P_modes', 0),
        ('positions', 0, 'P_caged', 0), ('exercises', 0, 'P_chords', 0), ('pages', 0, 'P_cover', 0)],
    4: [('neck', 1, 'P_oct', 0), ('drawn', 0, 'P_scale', 0), ('pages', 0, 'P_cover', 0),
        ('app', 0, 'A_rout', 0)],
    5: [('notes', 0, 'P_oct', 0), ('key', 0, 'P_modes', 0), ('module', 0, 'P_caged', 0),
        ('pages', 0, 'P_cover', 0)],
    6: [('frets', 1, 'P_oct', 0), ('modules', 0, 'P_modes', 0), ('exercises', 0, 'P_chords', 0),
        ('bonuses', 0, 'P_cover', 0)],
}
OVER = {3: [], 4: [APP()], 5: [], 6: []}

# El primer plano NO se sortea: abre con la escena del gancho (c22 atril, c23 sala de ensayo,
# c24 patio con guirnaldas). Es lo que hace el ganador: la primera imagen es el gancho.
FIRST = {3: None, 4: ['c24', 0.25], 5: ['c22', 0.25], 6: ['c23', 0.25]}

for n in (3, 4, 5, 6):
    pool, clips = pool_y_clips()
    sp, dcrudo, ppm = velocidad(n)
    plan = dict(
        vo='vo/V%d.wav' % n, script='V%d.txt' % n, lang='en',
        speed=sp, silence=[0.26, 0.12], cut=[1.8, 2.2, 2.6], words=3,
        music='cama.wav', music_db=-9, duck=6,
        hi=AMARILLO, hibox=NEGRO, hibord=0, capy=1580, pop=True, italic=False, upper=True, margin=70,
        font='Barlow Condensed ExtraBold', fsize=118, spacing=0, outline=7, shadow=4,
        chip_y=92, tail=0.6, flip=True,
        seed=n * 613, usage='usage.json',
        whoosh=[], flash=0, clips=clips, pool=pool, sfx=[],
        anchors=[list(a) for a in ANCHORS[n]],
        **({'first': FIRST[n]} if FIRST.get(n) else {}),
        overlays=OVER[n])
    json.dump(plan, open(os.path.join(WK, 'V%d.json' % n), 'w'), ensure_ascii=False, indent=1)
    print('V%d listo - %d tramos, %d clips - voz %ss a %s ppm, speed %s -> %.1f s'
          % (n, len(pool), len(clips), dcrudo, ppm, sp, dcrudo / sp + 0.6))
