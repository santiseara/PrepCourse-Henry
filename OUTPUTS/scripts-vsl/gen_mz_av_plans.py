# -*- coding: utf-8 -*-
"""Planes de los 3 ads con AVATAR de Musicograma (AR 2026-12-01), clonando el ad
3636861283137228 de Anna Majewska: 3,2 s sin voz (b-roll + sticker + musica) y despues
la avatar de HeyGen recortada, pegada abajo a la derecha, hablando sobre el b-roll.

Medido en su ad (360x640 -> 1080x1920):
  - la voz arranca a los 3,22 s; antes solo musica.
  - su avatar va de y 960 a 1920 (la mitad de abajo) y pegada al borde derecho.
  - subtitulo blanco en mayusculas con la palabra que suena en amarillo, a y 860,
    o sea JUSTO ARRIBA de la cabeza de la avatar.
  - cortes de b-roll cada ~6 s detras de ella.
  - cierra con una caja blanca y un boton amarillo con flecha (el suyo lleva precio; el
    nuestro no, por la regla de la casa).

Uso: python3 gen_mz_av_plans.py <workdir>
"""
import os, sys, json, wave, glob, subprocess

WK = sys.argv[1]
FF = os.path.expanduser('~/bin/ffmpeg')
DESDE = 3.2          # segundo en el que entra la avatar y arranca la voz
CIERRE = 3.8         # los ultimos segundos llevan la placa de cierre
ALTO_DEST = 960.0    # alto de la silueta en 1080x1920, medido en su ad
AMARILLO = '&H0000D7FF&'


def dur_wav(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def dur_mp4(p):
    o = subprocess.run([FF, '-hide_banner', '-i', p], capture_output=True, text=True).stderr
    for l in o.splitlines():
        if 'Duration:' in l:
            h, m, s = l.split('Duration:')[1].split(',')[0].strip().split(':')
            return int(h) * 3600 + int(m) * 60 + float(s)
    return 0.0


def ubicar(n):
    """Mide la silueta recortada y la ubica como la de ellos: abajo y pegada a la derecha."""
    import numpy as np
    from PIL import Image
    ms = sorted(glob.glob(f'{WK}/key/A{n}/m/*.png'))[::15]
    tops, rights = [], []
    for p in ms:
        a = np.array(Image.open(p).convert('L')) > 128
        cols, rows = a.sum(0), a.sum(1)
        nz, nzr = np.where(cols > 5)[0], np.where(rows > 5)[0]
        if not len(nz):
            continue
        rights.append(nz.max()); tops.append(nzr.min())
    top, right = float(np.median(tops)), float(np.median(rights))
    s = ALTO_DEST / (1280 - top)
    return round(s, 4), round(1080 - right * s), round(1920 - 1280 * s)


# Ventanas del b-roll: solo su ad A, que trae la caja quemada arriba (y 240-441) y la tapa
# nuestro sticker blanco (y 158-452). El ad B no entra: su caja baja hasta y 517.
VENT = [(0.35, 6.20), (6.88, 12.72), (13.35, 19.20), (19.88, 25.72), (26.35, 32.20), (32.88, 38.80)]


def pool_y_clips():
    pool, clips = [], {}
    for i, (a, b) in enumerate(VENT):
        k = 'a%d' % (i + 1)
        clips[k] = dict(src='clips/aula.mp4', fam='aula%d' % (i + 1))
        pool.append([k, round(a, 2), round(b, 2)])
    for p in sorted(glob.glob(os.path.join(WK, 'clips', 'an_*.mp4'))):
        k = 'n_' + os.path.basename(p)[3:-4].split('_')[0]
        clips[k] = dict(src='clips/' + os.path.basename(p), fam='anim', flip=False)
        pool.append([k, 0.15, round(dur_mp4(p) - 0.15, 2)])
    return pool, clips


usage = {}
for n in (1, 2, 3):
    pool, clips = pool_y_clips()
    d = dur_wav(os.path.join(WK, 'vo', 'A%d.wav' % n))
    s, ax, ay = ubicar(n)
    L = d + 0.3
    plan = dict(
        vo='vo/A%d.wav' % n, script='A%d.txt' % n, lang='es',
        speed=1.0, no_trim=True, silence=[0.30, 0.16], cut=[5.4, 6.0, 6.8], words=3,
        music='cama.wav', music_db=-8, duck=6,
        kenburns=False,
        hi=AMARILLO, hibox=AMARILLO, hibord=0, capy=860, pop=True, italic=False, upper=True,
        margin=110, font='Montserrat ExtraBold', fsize=56, spacing=1, outline=7, shadow=3,
        tail=0.3, flip=True,
        seed=n * 1777, usage='usage.json',
        avatar=dict(src='avatar/A%d_key.mov' % n, s=s, x=ax, y=ay, **{'from': DESDE}),
        pngs=[dict(src='ov/a%d_s1.png' % n, t0=0, t1=-1),
              dict(src='ov/a%d_s2.png' % n, t0=9.0, t1=16.0, pop=True),
              dict(src='ov/a%d_s3.png' % n, t0=16.0, t1=round(L - CIERRE, 2), pop=True),
              dict(src='ov/a%d_cierre.png' % n, t0=round(L - CIERRE, 2), t1=-1, pop=True)],
        anchors=[], fixed=[], whoosh=[], flash=0, clips=clips, pool=pool, sfx=[], overlays=[])
    json.dump(plan, open(os.path.join(WK, 'A%d.json' % n), 'w'), ensure_ascii=False, indent=1)
    print('A%d  voz %.1fs -> %.1fs  | avatar escala %s en (%s, %s)' % (n, d, L, s, ax, ay))
json.dump(usage, open(os.path.join(WK, 'usage.json'), 'w'), indent=0)
print('usage.json limpio')
