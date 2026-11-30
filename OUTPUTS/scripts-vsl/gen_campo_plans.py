# -*- coding: utf-8 -*-
"""Planes de los 6 ads de PLANOS PARA TU CAMPO (LATAM, 2026-11-29).
Clon del formato de farmstead.dgdownload.com: video en el 70,2 % de arriba, barra verde fija
abajo con el mockup, caja de hook ambar, subtitulo blanco con la palabra en amarillo y placa
final verde.

Uso: python3 gen_campo_plans.py <work>
"""
import json, os, sys, wave

WK = sys.argv[1]
VENT = json.load(open(f'{WK}/vent.json'))            # {id: [ini, fin]}
CUR = json.load(open(f'{WK}/curaduria.json'))        # {'grupo': [id,...]} + 'broll'
AUT = {}
for l in open(f'{WK}/pool_autores.txt'):
    p = l.split()
    if len(p) >= 2: AUT[p[0]] = p[1]
SEG = 2.4
PPM = 175          # el ritmo medido en sus ads

def clave(i): return 'c' + i[-7:]

def pool_y_clips():
    pool, clips = [], {}
    ids = sorted(set(sum((v for k, v in CUR.items()), [])))
    for i in ids:
        if i not in VENT: continue
        a, b = VENT[i]; k = clave(i)
        clips[k] = dict(src=f'clips/{i}.mp4', fam=AUT.get(i, i))
        if i not in CUR.get('broll', []):
            clips[k]['solo_ancla'] = True; pool.append([k, round(a, 2), round(min(a + SEG, b), 2)]); continue
        t, n = a, 0
        while t < b - 1.2 and n < 6:
            pool.append([k, round(t, 2), round(min(t + SEG, b), 2)]); t += SEG * 1.6; n += 1
    return pool, clips

def ancla(word, grupo, occ=0, idx=0):
    ids = [i for i in CUR.get(grupo, []) if i in VENT]
    if not ids: return None
    i = ids[idx % len(ids)]
    return [word, occ, clave(i), round(VENT[i][0], 2)]

def ficha(clips, pool, key, path):
    clips[key] = dict(src=path, still=True, noflip=True, solo_ancla=True, zamp=0.07)
    pool.append([key, 0, 3])
    return key

def velocidad(n):
    with wave.open(f'{WK}/voces/V{n}.wav') as w: d = w.getnframes() / w.getframerate()
    pal = len(open(f'{WK}/guiones/V{n}.txt').read().split())
    return round(min(max(PPM / (pal / d * 60), 0.95), 1.30), 3)

# hook: la caja ambar de arriba, dos lineas, igual que la de ellos
V = {
 1: dict(hook=['POR QUÉ UNA OBRA', 'TERMINA COSTANDO EL DOBLE'], hasta='adivinar',
         fichas=[('gallineros', 'gallinero'), ('galpones', 'galpon'), ('invernaderos', 'invernadero')],
         anc=[('madera', 'obra', 0), ('medida', 'obra', 0, 1), ('comprar', 'obra', 0, 2),
              ('experiencia', 'gallinero', 0), ('celular', 'gallinero', 0, 1)]),
 2: dict(hook=['LA LISTA DE OBRAS', 'QUE VIENES POSTERGANDO'], hasta='postergando',
         fichas=[('gallinero', 'gallinero'), ('cobertizos', 'deposito'), ('agua', 'agua')],
         anc=[('cabras', 'aves', 0), ('herramientas', 'obra', 0), ('corrales', 'gallinero', 0),
              ('viaje', 'obra', 0, 1), ('bonos', 'campo', 0)]),
 3: dict(hook=['TU CAMPO, PLANIFICADO', 'ANTES DE GASTAR UN PESO'], hasta='materiales',
         fichas=[('gallinero', 'gallinero'), ('planos', 'corral')],
         anc=[('cabras', 'aves', 0), ('huerta', 'campo', 0), ('ciegas', 'obra', 0),
              ('terreno', 'gallinero', 0, 1), ('medidas', 'obra', 0, 1)]),
 4: dict(hook=['EMPEZASTE CON SEIS GALLINAS', 'Y AHORA QUIEREN CABRAS'], hasta='cabras',
         fichas=[('gallineros', 'gallinero'), ('corral', 'corral'), ('deposito', 'deposito')],
         anc=[('gallinas', 'aves', 0), ('cabras', 'aves', 0, 1), ('bebederos', 'agua', 0),
              ('tamano', 'obra', 0), ('campo', 'campo', 0)]),
 5: dict(hook=['LA PRIMERA HELADA', 'SE LLEVÓ MEDIA HUERTA'], hasta='huerta',
         fichas=[('invernadero', 'invernadero'), ('apiario', 'agua')],
         anc=[('comida', 'aves', 0), ('temporada', 'campo', 0), ('abejas', 'gallinero', 0),
              ('familia', 'aves', 0, 1), ('tierra', 'gallinero', 0, 1)]),
 6: dict(hook=['EL PLANO GRATIS', 'QUE NO SIRVE PARA NADA'], hasta='comprar',
         fichas=[('gallineros', 'gallinero')],
         anc=[('gallinero', 'gallinero', 0, 1), ('medidas', 'obra', 0), ('cercas', 'obra', 0, 1)]),
}
FICHA_PNG = {'gallinero': 'gfx/ficha_gallinero.png', 'galpon': 'gfx/ficha_galpon.png',
             'corral': 'gfx/ficha_corral.png', 'deposito': 'gfx/ficha_deposito.png',
             'agua': 'gfx/ficha_agua.png', 'invernadero': 'gfx/ficha_invernadero.png'}

for n, cfg in V.items():
    pool, clips = pool_y_clips()
    st = {}
    for word, key in cfg['fichas']:
        st[key] = ficha(clips, pool, 'F' + key[:3], FICHA_PNG[key])
    anchors = []
    for word, key in cfg['fichas']:
        anchors.append([word, 0, st[key], 0])
    for a in cfg['anc']:
        w, grupo, occ = a[0], a[1], a[2]; idx = a[3] if len(a) > 3 else 0
        x = ancla(w, grupo, occ, idx + n)
        if x: anchors.append(x)
    fi = ancla('x', 'obra', 0, n) or ancla('x', 'gallinero', 0, n)
    plan = dict(
        vo=f'voces/V{n}.wav', script=f'guiones/V{n}.txt', lang='es',
        speed=velocidad(n), silence=[0.26, 0.12], cut=[1.9, 2.4, 2.9], words=3,
        music='musica/cama.wav', music_db=-8, duck=6, nosfx=True,
        barra='gfx/barra.png', barra_h=574, barra_bg='143B19',
        base='&H00FFFFFF&', hi='&H0000E0FF&', hibox='&H0000E0FF&', hibord=0,
        capy=1120, pop=True, font='Montserrat ExtraBold', fsize=62, spacing=2,
        outline=7, shadow=2, margin=70,
        hook='|'.join(cfg['hook']), hook_size=74, hook_y=250, hook_until=cfg['hasta'],
        seed=n * 977, usage='usage.json', whoosh=[], flash=0,
        clips=clips, pool=pool, anchors=anchors,
        first=[fi[2], fi[3]] if fi else None, sfx=[],
        overlays=[dict(type='png', src='gfx/cierre.png', from_end=3.6, fin=True)])
    json.dump(plan, open(f'{WK}/V{n}.json', 'w'), ensure_ascii=False, indent=1)
    print(f'V{n}: speed {plan["speed"]}, {len(pool)} tramos, {len(anchors)} anclas')
