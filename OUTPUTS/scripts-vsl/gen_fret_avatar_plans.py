# -*- coding: utf-8 -*-
"""Planes de los 2 ads con AVATAR de THE FRETBOARD REVEALED (EN, 2026-11-30).

Clona el cuerpo D de Il Manico Svelato: el presentador sostiene el libro y habla a camara todo el
video, con cortes cortos al b-roll y a las hojas del producto, banner de gancho los primeros
segundos y la pastilla amarilla de la app en el ultimo tercio.
Editor: edit_fret_avatar.py

Uso: python3 gen_fret_avatar_plans.py <workdir>
"""
import os, sys, json

WK = sys.argv[1]
sys.path.insert(0, WK)
try:
    from vent_fret import VENT
except Exception:
    VENT = {}
AUTOR = json.load(open(os.path.join(WK, 'autores.json'))) if os.path.exists(os.path.join(WK, 'autores.json')) else {}
BROLL = [k for k in sorted(VENT) if k.startswith('c')][:8]

C = {}
for k in BROLL:
    v = VENT[k]
    C[k] = dict(src='clips/%s.mp4' % v[0], fam=AUTOR.get(v[0], v[0]), ini=v[1])
for k, f in [('P_cover', 'cover.png'), ('P_scale', 'page-scale.png'), ('P_caged', 'page-caged.png'),
             ('P_modes', 'page-modes.png'), ('P_oct', 'page-octaves.png'), ('P_chords', 'page-chords.png'),
             ('A_rout', 'app-routine.png'), ('A_tune', 'app-tuner.png'), ('A_trax', 'app-tracks.png')]:
    esFoto = k.startswith('P_')
    C[k] = dict(src='stills/' + f, still=True, fit=True, fam=k,
                bg='0xF4F2EE' if esFoto else '0x12100E',
                fit_w=0.86 if esFoto else 0.52, fit_y=390 if esFoto else 350)

APP = dict(type='app', text='+ FREE APP', sub='12-MINUTE DAILY ROUTINE', word='app', occ=0, dur=3.4)

# cutaways: [palabra, aparicion, clave, inicio dentro del clip, duracion]
PLANES = {
    'A1': dict(
        hook='Play by ear? Look at this.', hook_until='this.',
        cut=[['memory.', 0, 'B0', 1.2, 2.3], ['neck', 0, 'P_oct', 0, 2.6],
             ['connects.', 0, 'P_scale', 0, 2.5], ['app', 0, 'A_rout', 0, 2.6],
             ['tuner.', 0, 'A_tune', 0, 2.4]],
        ovs=[APP]),
    'A2': dict(
        hook="You don't count notes. You see them.", hook_until='this.',
        cut=[['song,', 0, 'B1', 1.0, 2.2], ['neck,', 0, 'P_scale', 0, 2.6],
             ['positions.', 0, 'P_caged', 0, 2.6], ['guessing.', 0, 'B2', 1.4, 2.2],
             ['app', 0, 'A_rout', 0, 2.8]],
        ovs=[APP]),
}

for n, (name, p) in enumerate(PLANES.items(), 1):
    cut = []
    for w, occ, key, st, du in p['cut']:
        if key.startswith('B'):      # B0, B1, B2 -> el enesimo clip limpio del pool
            i = int(key[1:])
            if i >= len(BROLL):
                continue
            key = BROLL[i]
            st = max(C[key].get('ini', 0) + st, 0)
        cut.append([w, occ, key, st, du])
    plan = dict(avatar=['heygen/%s_limpio.mp4' % name], script='V%d.txt' % n, lang='en',
                music='cama.wav', music_db=-11, progress=False, fit_w=0.86, fit_y=300,
                clips=C, cutaways=cut, overlays=p['ovs'],
                hook=p['hook'], hook_until=p['hook_until'],
                gap=0.9, whoosh=[], sfx=[], capy=1580, words=3,
                font='Barlow Condensed ExtraBold', fsize=118,
                hi='&H0000D7FB&')
    json.dump(plan, open(os.path.join(WK, '%s.json' % name), 'w'), ensure_ascii=False, indent=1)
    print(name, 'listo -', len(cut), 'cortes,', len(BROLL), 'clips de b-roll')
