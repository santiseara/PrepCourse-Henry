# -*- coding: utf-8 -*-
"""Planes de los 6 ads de ANESTHESIA STUDY SYSTEM (mercado ingles, 2026-11-30),
clonando el formato de VOZ EN OFF de Labdigital (anesthesiastudysystem.dgdownload.com).

Medido sobre 19 de sus 51 videos (todos transcriptos) y 4 hojas de contactos:
  - 9:16, 25 a 58 s (la mayoria 31-41), voz en off y cama musical por debajo.
  - 100 % b-roll del nicho, nadie hablando a camara (los dos con avatar quedan afuera).
  - SUBTITULOS abajo, ITALICA, 3 palabras, blancos con borde negro, la que suena en VERDE
    #3BE36B, sin caja.
  - CHIPS VERDES arriba nombrando lo que esta en pantalla.
  - PLACA FINAL azul marino con los seis lomos, la linea amarilla y el boton verde.
  - SIN PRECIO, igual que ellos.
  - Su locucion corre a ~150 ppm; apuntamos a 172 y el speed sale de dividir (regla del 25/11).

Uso: python3 gen_anes_plans.py <workdir>
"""
import os, sys, json, wave

WK = sys.argv[1]
sys.path.insert(0, WK)
from vent_anes import VENT

SEG = 2.2          # sus cortes van de 1,8 a 2,6 s
TOPE = 8
PPM_OBJ = 172.0

VERDE = '&H006BE33B&'   # #3BE36B en BGR: la palabra que suena en sus subtitulos
NEGRO = '&H00000000&'

AUTOR = json.load(open(os.path.join(WK, 'autores.json'))) if os.path.exists(os.path.join(WK, 'autores.json')) else {}


def pool_y_clips():
    pool, clips = [], {}
    for k, v in VENT.items():
        vid, a, b = v[0], v[1], v[2]
        ex = v[3] if len(v) > 3 else {}
        clips[k] = dict(src='clips/%s.mp4' % vid, fam=AUTOR.get(vid, vid), **ex)
        tramos, t = [], a
        while t < b - 1.2:
            tramos.append([k, round(t, 2), round(min(t + SEG, b), 2)])
            t += SEG
        if len(tramos) > TOPE:
            paso = len(tramos) / TOPE
            tramos = [tramos[int(i * paso)] for i in range(TOPE)]
        pool += tramos
    return pool, clips


def velocidad(n):
    wav = os.path.join(WK, 'vo/V%d.wav' % n)
    txt = os.path.join(WK, 'V%d.txt' % n)
    with wave.open(wav) as w:
        d = w.getnframes() / w.getframerate()
    pal = len(open(txt).read().split())
    crudo = pal / d * 60
    return round(min(max(PPM_OBJ / crudo, 0.95), 1.25), 3), round(d, 1), round(crudo)


END = dict(type='end', from_end=4.2, head=['ANESTHESIA', 'STUDY SYSTEM™'],
           line1='6 CORE VOLUMES  ·  5 PRACTICAL BONUSES',
           line2='INSTANT PDF ACCESS  ·  7-DAY GUARANTEE', button='LEARN MORE')

CHIPS = {
    1: [('STUDY BETTER', 'better', 0), ('6 CORE VOLUMES', 'six', 0), ('+5 PRACTICAL BONUSES', 'bonuses', 0)],
    2: [('6 STRUCTURED VOLUMES', 'six', 0), ('+5 PRACTICAL BONUSES', 'bonuses', 0),
        ('VENTILATION + OXYGENATION', 'oxygenation', 0)],
    3: [('6 VISUAL VOLUMES', 'six', 0), ('VOL. 4 · AIRWAY ANATOMY', 'anatomy', 0),
        ('AIRWAY AND VENTILATION ATLAS', 'atlas', 0)],
    4: [('6 CORE VOLUMES', 'six', 0), ('+5 PRACTICAL BONUSES', 'bonuses', 0),
        ('DRUG QUICK REFERENCE', 'drug', 0)],
    5: [('6 STRUCTURED VOLUMES', 'six', 0), ('+5 PRACTICAL BONUSES', 'bonuses', 0),
        ('ORGANIZED IN ONE PLACE', 'organized', 1)],
    6: [('6 CORE VOLUMES', 'six', 0), ('+5 PRACTICAL BONUSES', 'bonuses', 0),
        ('UNDERSTAND · CONNECT · REVIEW', 'Understand', 0)],
}

for n in range(1, 7):
    pool, clips = pool_y_clips()
    sp, dcrudo, ppm = velocidad(n)
    ovs = [dict(type='chip', text=t, word=w, occ=o, dur=2.6) for t, w, o in CHIPS[n]] + [dict(END)]
    plan = dict(
        vo='vo/V%d.wav' % n, script='V%d.txt' % n, lang='en',
        speed=sp, silence=[0.26, 0.12], cut=[1.8, 2.2, 2.6], words=3,
        music='cama.wav', music_db=-6, duck=6,
        hi=VERDE, hibox=NEGRO, hibord=0, capy=1460, pop=True, italic=True, upper=False, margin=80,
        font='Montserrat ExtraBold', fsize=62, spacing=1, outline=6, shadow=3,
        chip_y=92, tail=4.4, flip=False,   # el quirofano esta lleno de carteles y marcas de equipo: espejar los escribe al reves
        seed=n * 977, usage='usage.json',
        whoosh=[], flash=0, clips=clips, pool=pool, sfx=[],
        overlays=ovs)
    json.dump(plan, open(os.path.join(WK, 'V%d.json' % n), 'w'), ensure_ascii=False, indent=1)
    print('V%d listo - %d tramos, %d clips - voz %ss a %s ppm, speed %s -> %.1fs'
          % (n, len(pool), len(clips), dcrudo, ppm, sp, dcrudo / sp + 4.4))
