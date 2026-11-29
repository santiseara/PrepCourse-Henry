# -*- coding: utf-8 -*-
"""Planes de los 6 ads de Plans d'Equipement d'Atelier (FR, 2026-11-28).
Clon plano por plano de los 5 videos duplicados de shoptools.creativodigital.shop + 1 variable.

Su orden de planos (medido sobre A, B, C, D y E):
  martillo/maquina del hook -> soldadura/chispas -> MOCKUP del pack -> taller -> GRILLA de tomos y bonos
  -> TABLET pasando el plano ("A REAL PROJECT, PAGE BY PAGE") -> forja a gas, forja a carbon, prensa,
  yunque (uno por palabra) -> soldador trabajando -> PLACA FINAL.
Cortes de ~1 s. Subtitulo todo amarillo con borde negro a 0,59 del alto. Sin efectos de sonido.

Las visuales son clips de TikTok: VENT (ventanas limpias del filtro) cruzado con la curaduria a mano
de CUR (las claves de cada plano). Uso: python3 gen_atelier_plans.py <work>"""
import json, os, sys, wave

WK = sys.argv[1]
VENT = json.load(open(f'{WK}/vent.json'))          # {id: [ini, fin]}
CUR = json.load(open(f'{WK}/curaduria.json'))      # {'grupo': [id, ...]} + 'broll'
AUT = {}
for l in open(f'{WK}/pool_autores.txt'):
    if '/' in l: u, i = l.strip().split('/', 1); AUT[i.split()[0]] = u
SEG = 1.6
PPM = {1: 178, 2: 170, 3: 178, 4: 178, 5: 178, 6: 178}   # su ritmo, medido sobre cada original

def clave(i): return 'c' + i[-7:]

def pool_y_clips():
    pool, clips = [], {}
    ids = set(sum((v for k, v in CUR.items()), []))
    for i in ids:
        if i not in VENT: continue
        a, b = VENT[i]; k = clave(i)
        clips[k] = dict(src=f'clips/{i}.mp4', fam=AUT.get(i, i))
        if i not in CUR.get('broll', []):                   # los planos de ancla no entran al azar
            clips[k]['solo_ancla'] = True; pool.append([k, round(a, 2), round(b, 2)]); continue
        t, n = a, 0
        while t < b - 1.0 and n < 4:
            pool.append([k, round(t, 2), round(min(t + SEG, b), 2)]); t += SEG * 1.7; n += 1
    return pool, clips

def ancla(word, grupo, occ=0, idx=0):
    ids = [i for i in CUR[grupo] if i in VENT]
    i = ids[idx % len(ids)]
    return [word, occ, clave(i), round(VENT[i][0], 2)]

def still(clips, pool, key, path):
    clips[key] = dict(src=path, still=True, noflip=True, solo_ancla=True); pool.append([key, 0, 3])
    return key

def velocidad(n):
    with wave.open(f'{WK}/voces/V{n}.wav') as w: d = w.getnframes() / w.getframerate()
    pal = len(open(f'{WK}/guiones/V{n}.txt').read().split())
    return round(min(max(PPM[n] / (pal / d * 60), 0.95), 1.25), 3)

V = {
    1: dict(first='hammer', proy='marteau', mock='MK1', fin='A', tab=['Voici', 'illustrées.'], anc=[
        ('souder', 'soudure', 0), ('Plans', 'MK', 0), ('trentesix', 'atelier', 0), ('volumes', 'GR', 0),
        ('propane', 'propane', 0), ('charbon', 'charbon', 0), ('presse', 'presse', 0), ('denclume', 'enclume', 0),
        ('Oubliez', 'soudure', 0, 1), ('quinze', 'hammer', 1, 1)]),
    2: dict(first='presse', proy='presse24', mock='MK2', fin='B', tab=['Voici', 'illustrées,'], anc=[
        ('souder', 'soudure', 0), ('tôle', 'atelier', 0), ('Plans', 'MK', 0), ('volumes', 'GR', 0),
        ('marteaupilon', 'hammer', 0), ('propane', 'propane', 0), ('charbon', 'charbon', 0), ('denclume', 'enclume', 0),
        ('Choisissezen', 'soudure', 0, 1), ('commencez', 'atelier', 0, 1)]),
    3: dict(first='hammer', proy='portique', mock='MK1', fin='C', tab=['Voici', 'illustrées.'], anc=[
        ('fabriquer', 'soudure', 0), ('Plans', 'MK', 0), ('trentesix', 'atelier', 0), ('volumes', 'GR', 0),
        ('propane', 'propane', 0), ('charbon', 'charbon', 0), ('presse', 'presse', 0), ('denclume', 'enclume', 0),
        ('Oubliez', 'soudure', 0, 1), ('huit', 'hammer', 2, 1)]),
    4: dict(first='hammer', proy='marteau', mock='MK1', fin='D', court=True, tab=['Trente-six', 'étape.'], anc=[
        ('fabriquer', 'soudure', 0), ('Offre', 'atelier', 0), ('Plans', 'MK', 0)]),
    5: dict(first='hammer', proy='marteau', mock='MK1', fin='E', court=True, tab=['Trente-six', 'étape.'], anc=[
        ('fabriquer', 'soudure', 0), ('Profitez', 'atelier', 0), ('Plans', 'MK', 0)]),
    6: dict(first='shoppress', proy='presse20', mock='MK2', fin='F', tab=['Voici', 'illustrées.'], anc=[
        ('souder', 'soudure', 0), ('cric', 'shoppress', 0, 1), ('Plans', 'MK', 0), ('volumes', 'GR', 0),
        ('marteaupilon', 'hammer', 0), ('ponceuse', 'grinder', 0), ('propane', 'propane', 0), ('table', 'table', 0),
        ('Gardez', 'soudure', 0, 1), ('récupérez', 'atelier', 0, 1)]),
}
# 28/11, correccion de Santiago: "son todos el mismo hook". Quedan el 1 y el 2; el 3-6 son ganchos de otro angulo.
V.update({
    3: dict(first='soudure', proy='marteau', mock='MK1', fin='C', tab=['Voici', 'illustrées.'], anc=[
        ('presses', 'shoppress', 0), ('palan', 'gantry', 0), ('table', 'table', 0), ('ponceuse', 'grinder', 0),
        ('Arrêtez', 'atelier', 0), ('Plans', 'MK', 0), ('volumes', 'GR', 0), ('Téléchargement', 'hammer', 0, 1)]),
    4: dict(first='shoppress', proy='presse24', mock='MK2', fin='B', tab=['Voici', 'illustrées.'], anc=[
        ('Fabriquezles', 'soudure', 0), ('cordon', 'soudure', 0, 1), ('presse', 'shoppress', 0, 1), ('palan', 'gantry', 0),
        ('forge', 'propane', 0), ('table', 'table', 0), ('Plans', 'MK', 0), ('volumes', 'GR', 0), ('Téléchargement', 'presse', 0)]),
    5: dict(first='atelier', proy='presse20', mock='MK1', fin='G', tab=['Voici', 'illustrées.'], anc=[
        ('presse', 'shoppress', 0), ('revend', 'atelier', 0, 1), ('Plans', 'MK', 0), ('trentesix', 'GR', 0),
        ('vendre.', 'soudure', 0), ('Téléchargement', 'hammer', 0)]),
    6: dict(first='atelier', proy='table', mock='MK2', fin='F', tab=['Voici', 'illustrées.'], anc=[
        ('Dimanche', 'soudure', 0), ('trous.', 'table', 0), ('Plans', 'MK', 0), ('volumes', 'GR', 0),
        ('presse', 'presse', 0), ('forges', 'charbon', 0), ('marteaupilon', 'hammer', 0)]),
})
FIN_DUR = {1: 2.6, 2: 2.6, 3: 2.6, 4: 2.6, 5: 2.6, 6: 2.6}

for n, cfg in V.items():
    pool, clips = pool_y_clips()
    st = {k: still(clips, pool, k, f'esc/{p}') for k, p in
          [('MK', f"mockup_{cfg['mock']}.png"), ('GR', 'grille.png')]}
    anchors = []
    for a in cfg['anc']:
        word, grupo, occ = a[0], a[1], a[2]; idx = a[3] if len(a) > 3 else 0
        if grupo in st: anchors.append([word, occ, st[grupo], 0])
        else: anchors.append(ancla(word, grupo, occ, idx + n))
    # la tablet: tramo continuo, una pagina por corte
    tk = [still(clips, pool, f'tab{j}', f"esc/tab_{cfg['proy']}_{j}.png") for j in range(6)]
    tramos = [cfg['tab'] + [tk]]
    for k in tk: clips[k].update(zamp=0.035, nopunch=True)     # el titulo de arriba no se corta
    for k in st.values(): clips[k].update(zamp=0.07)
    anchors.append([cfg['tab'][0], 0, tk[0], 0])                  # mete un corte justo en la palabra
    fi = ancla('x', cfg['first'], 0, n)
    plan = dict(
        vo=f'voces/V{n}.wav', script=f'guiones/V{n}.txt', lang='fr',
        speed=velocidad(n), silence=[0.22, 0.10], cut=[0.8, 1.05, 1.4], words=3,
        music='cama.wav', music_db=-12, duck=5, nosfx=True,
        base='&H0000E0FF&', hi='&H0000E0FF&', hibox='&H0000E0FF&', hibord=0, capy=1135, pop=True,
        font='DIN Condensed', fsize=104, spacing=1, outline=7, shadow=0, margin=60,
        seed=n * 977, usage='usage.json', whoosh=[], flash=0,
        clips=clips, pool=pool, anchors=anchors, tramos=tramos, first=[fi[2], fi[3]], sfx=[],
        overlays=[dict(type='png', src=f"esc/fin_{cfg['fin']}.png", from_end=FIN_DUR[n], fin=True)],
        fixed=[f'esc/pastille_{cfg["fin"]}.png'] if cfg['fin'] in ('D', 'E') else [])
    json.dump(plan, open(f'{WK}/V{n}.json', 'w'), ensure_ascii=False, indent=1)
    print(f'V{n}: speed {plan["speed"]}, {len(pool)} tramos de b-roll, {len(anchors)} anclas')
