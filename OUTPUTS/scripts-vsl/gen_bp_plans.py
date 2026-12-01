# -*- coding: utf-8 -*-
"""Planes de los 6 ads de BARRAS PREMIUM (chocolate, Argentina, 2026-12-01),
clonando el formato de Gemas Digitales / barraspremium.gemasdigitales.com.

Medido sobre sus 162 videos transcriptos uno por uno:
  - 9:16, 21 s de mediana (92 % entre 18 y 25 s), 65 palabras, 183 WPM, voz de MUJER.
  - 8 oraciones de ~8 palabras. Hook de 8 palabras. CERO caras: 100 % b-roll de chocolateria.
  - TITULAR de arranque de dos renglones arriba, en mayusculas, que se apaga a los pocos segundos.
  - SUBTITULOS abajo, mayusculas, 3 palabras, la que suena en AMARILLO SIN caja (hibord=0).
  - PASTILLAS negras con texto corto ancladas a la palabra que las nombra ('EL CALENDARIO', 'DURAN SEMANAS').
  - SIN banner fijo de oferta, SIN barra de progreso, SIN placa de cierre y SIN precio: el CTA es hablado.
  - Un solo CTA en el 83 % de sus videos; aca se clona igual en los 6 (decision del 1/12).

Uso: python3 gen_bp_plans.py <workdir>
"""
import os, sys, json, wave

WK = sys.argv[1]
sys.path.insert(0, WK)
from vent_bp import VENT

SEG = 2.1          # sus cortes van de 1,7 a 2,4 s
TOPE = 8
PPM = 183.0        # el ritmo medido de sus 156 videos con locucion

AMARILLO = '&H0000D4FD&'      # #FDD400 en BGR: el amarillo de su palabra resaltada

AUTOR = json.load(open(os.path.join(WK, 'autores.json'))) if os.path.exists(os.path.join(WK, 'autores.json')) else {}


def velocidad(n):
    """Speed por video para que el montaje final caiga en PPM (regla del 25/11:
    el 1.20 no es fijo, es un objetivo de ritmo). A speed 1.00 el final sale a 0.988 del crudo."""
    w = wave.open(os.path.join(WK, 'voces', 'V%d.wav' % n))
    crudo = len(open(os.path.join(WK, 'guiones', 'V%d.txt' % n)).read().split()) / (w.getnframes() / w.getframerate()) * 60
    return round(min(1.30, max(0.84, PPM / (crudo * 0.988))), 2)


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


# Los seis angulos que el ganador tiene escalados, uno por video, con su titular clonado y en voseo.
VIDEOS = [
    # V1 - precio ancla (su angulo #1: 16 ads activos)
    dict(n=1, hook='¿CUÁNTO SALE ESTA CAJA|EN UNA CHOCOLATERÍA?', hasta=('cocina', 0),
         overlays=[
             dict(type='chip', text='la planilla te dice cuánto cobrar', icon='💰', word='planilla', occ=0, dur=2.6),
             dict(type='chip', text='48 sabores, un solo molde', icon='🍫', word='sabores', occ=0, dur=2.6),
         ]),
    # V2 - calendario argentino (su angulo #2: 15 ads activos)
    dict(n=2, hook='NAVIDAD ES UNA|SOLA FECHA', hasta=('semanas', 0),
         overlays=[
             dict(type='chip', text='el calendario de fechas que venden', icon='📅', word='calendario', occ=0, dur=2.8),
             dict(type='chip', text='las barras duran semanas', icon='📦', word='duran', occ=0, dur=2.6),
         ]),
    # V3 - antes de comprar el molde (su angulo #3: 14 ads activos)
    dict(n=3, hook='ANTES DE COMPRAR|EL MOLDE, MIRÁ ESTO', hasta=('chocolate', 0),
         overlays=[
             dict(type='chip', text='la guía de compras, país por país', icon='🛒', word='compras', occ=0, dur=2.8),
             dict(type='chip', text='tu primera caja el fin de semana', icon='📦', word='receta', occ=0, dur=2.6),
         ]),
    # V4 - el pedido de empresa (su angulo #4: 10 ads activos)
    dict(n=4, hook='DOCE CAJAS PARA UN|REGALO DE EMPRESA', hasta=('mesa', 0),
         overlays=[
             dict(type='chip', text='seis barras por caja', icon='🎁', word='barras', occ=0, dur=2.6),
             dict(type='chip', text='el precio sale de la planilla', icon='💰', word='planilla', occ=0, dur=2.6),
         ]),
    # V5 - la objecion del templado (su angulo #5: 7 ads activos)
    dict(n=5, hook='CHOCOLATE QUE BRILLA|SIN TEMPLAR', hasta=('cobertura', 0),
         overlays=[
             dict(type='chip', text='sin termómetro y sin mármol', icon='🚫', word='mármol', occ=0, dur=2.6),
             dict(type='chip', text='48 sabores con este método', icon='🍫', word='sabores', occ=0, dur=2.6),
         ]),
    # V6 - la caja vende, no la barra (su angulo #6: 6 ads activos)
    dict(n=6, hook='NO CAMBIES LA RECETA|CAMBIÁ LA CAJA', hasta=('casera', 0),
         overlays=[
             dict(type='chip', text='etiquetas listas para imprimir', icon='🏷️', word='etiquetas', occ=0, dur=2.8),
             dict(type='chip', text='misma barra, el doble de precio', icon='💰', word='doble', occ=0, dur=2.6),
         ]),
]

PRIMEROS = json.load(open(os.path.join(WK, 'primeros.json'))) if os.path.exists(os.path.join(WK, 'primeros.json')) else {}

for v in VIDEOS:
    pool, clips = pool_y_clips()
    plan = dict(
        vo='voces/V%d.wav' % v['n'], script='guiones/V%d.txt' % v['n'], lang='es',
        speed=velocidad(v['n']), silence=[0.26, 0.12], cut=[1.7, 2.0, 2.3], words=3,
        music='music/bed.wav', music_db=-6, duck=6.0,
        hi=AMARILLO, hibord=0, capy=1440, pop=True, italic=False, margin=60,
        font='Montserrat ExtraBold', fsize=68, spacing=2, outline=5, shadow=3,
        hook=v['hook'], hook_size=98, hook_y=430,
        hook_until=v['hasta'][0], hook_until_occ=v['hasta'][1],
        chip_y=1180, step_size=112, progress=False,
        seed=v['n'] * 1877, usage='usage.json',
        sfx=[], whoosh=[], flash=0, clips=clips, pool=pool,
        overlays=v['overlays'])
    fk = PRIMEROS.get(str(v['n']))
    if fk:
        plan['first'] = [fk, next(s[1] for s in pool if s[0] == fk)]
    json.dump(plan, open(os.path.join(WK, 'V%d.json' % v['n']), 'w'), ensure_ascii=False, indent=1)
    print('V%d listo - speed %.2f, %d tramos, %d clips' % (v['n'], plan['speed'], len(pool), len(clips)))
