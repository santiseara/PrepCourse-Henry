# -*- coding: utf-8 -*-
"""Planes de los 6 ads de Semana Resuelta Antiinflamatoria (LATAM neutro, 2026-12-01),
clonando la edicion de Cocina Resuelta (cocinaresuelta.cloud), medida sobre sus 17 creativos.

Su edicion, tal cual:
  - 9:16, 47 a 79 s (mediana 68), voz de mujer y cama musical por debajo, cero SFX.
  - 100 % b-roll de comida casera: manos, bandeja del horno, airfryer, emplatado. CERO caras.
  - Cortes de 2 a 6 s: los storytime cortan lento, los de demo rapido.
  - SUBTITULOS abajo, mayuscula, blancos con borde negro y la palabra que suena en AMARILLO.
    A diferencia del israeli, el color NO rota por creativo: es amarillo en todos.
  - SIN caja de hook y SIN chip de descuento: el 50 % solo se dice y se subtitula.
  - UN SOLO INSERT: la tapa del libro apoyada en la mesada, anclada a donde la voz la nombra.
  - Sin placa de cierre y sin boton: termina en el b-roll.

Uso: python3 gen_sr_plans.py <workdir>
"""
import os, re, sys, json

WK = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/Desktop/semana-resuelta/anuncios/work')
sys.path.insert(0, WK)
from vent_alivio import VENT

TOPE = 8
AMARILLO = '&H0000C8FF&'   # #FFC800, la palabra que suena
NEGRO    = '&H00000000&'

AUTOR = {}
_fa = os.path.join(WK, 'autores.json')
if os.path.exists(_fa):
    AUTOR = json.load(open(_fa))

norm = lambda w: re.sub(r'[^\w]', '', w.lower())


def pool_y_clips(seg):
    pool, clips = [], {}
    for k, v in VENT.items():
        vid, a, b = v[0], v[1], v[2]
        ex = v[3] if len(v) > 3 else {}
        clips[k] = dict(src=f'clips/{vid}.mp4', fam=AUTOR.get(vid, vid), **ex)
        tramos, t = [], a
        while t < b - 1.2:
            tramos.append([k, round(t, 2), round(min(t + seg, b), 2)])
            t += seg
        if len(tramos) > TOPE:
            paso = len(tramos) / TOPE
            tramos = [tramos[int(i * paso)] for i in range(TOPE)]
        pool += tramos
    clips['tapa'] = dict(src='gfx/tapa.png', still=True, fam='tapa')
    pool.append(['tapa', 0.0, 3.0])
    return pool, clips


def ancla_producto(n):
    """La ocurrencia de 'semana' que arranca el NOMBRE del producto: las tres palabras
    seguidas (semana resuelta antiinflamatoria). Con solo dos, V6 anclaba en
    "la semana resuelta sin cocinar" y la tapa entraba ocho segundos antes (1/12)."""
    w = [norm(x) for x in open(os.path.join(WK, 'guiones', f'V{n}.txt')).read().split()]
    occ = -1
    for i, x in enumerate(w):
        if x == 'semana':
            occ += 1
            if w[i+1:i+3] == ['resuelta', 'antiinflamatoria']:
                return occ
    raise SystemExit(f'V{n}: no encontre el nombre completo del producto en el guion')


# cortes por familia de guion: storytime lento, demo rapido (como ellos)
VIDEOS = [
    dict(n=1, seg=3.0, cut=[2.4, 2.8, 3.2]),   # tercero que nota el cambio (storytime)
    dict(n=2, seg=2.6, cut=[2.1, 2.4, 2.7]),   # futuro binario con fecha
    dict(n=3, seg=2.6, cut=[2.1, 2.4, 2.7]),   # contraste con la categoria vecina
    dict(n=4, seg=3.0, cut=[2.4, 2.8, 3.2]),   # prueba social del grupo (storytime)
    dict(n=5, seg=2.3, cut=[1.9, 2.2, 2.5]),   # pregunta + demo
    dict(n=6, seg=2.3, cut=[1.9, 2.2, 2.5]),   # espejo del problema
]

PRIMEROS = json.load(open(os.path.join(WK, 'primeros.json'))) if os.path.exists(os.path.join(WK, 'primeros.json')) else {}

for v in VIDEOS:
    pool, clips = pool_y_clips(v['seg'])
    first_k = PRIMEROS.get(str(v['n']))
    plan = dict(
        vo=f"voz_final/V{v['n']}.wav", script=f"guiones/V{v['n']}.txt", lang='es',
        speed=1.00,   # Leda ya lee al ritmo del ganador: acelerar le mete maquina (1/12) silence=[0.26, 0.12], cut=v['cut'], words=4,
        music='music/bed.wav', music_db=-11,
        hi=AMARILLO, hibox=NEGRO, hibord=0, capy=1400, pop=False, italic=False, margin=60,
        font='Montserrat ExtraBold', fsize=66, spacing=2, outline=5, shadow=3,
        hook='', hook_size=52, hook_y=210, hook_until='', hook_until_occ=0,
        seed=v['n'] * 827, usage='usage.json',
        whoosh=[], flash=0, clips=clips, pool=pool,
        anchors=[['Semana', ancla_producto(v['n']), 'tapa', 0.0]],
        overlays=[])
    if first_k:
        plan['first'] = [first_k, next(s[1] for s in pool if s[0] == first_k)]
    json.dump(plan, open(os.path.join(WK, f"V{v['n']}.json"), 'w'), ensure_ascii=False, indent=1)
    print("V%d listo - %d tramos, %d clips, ancla occ=%d" % (v['n'], len(pool), len(clips), ancla_producto(v['n'])))
