# -*- coding: utf-8 -*-
"""Planes de MÉTODO GUAU para edit_guau.py. Uso: python3 gen_guau_plans.py <n> [<n>...]"""
import json, os, re, sys
R = '/Users/santiagoseara/PrepCourse-Henry'
WK = os.path.expanduser('~/Desktop/woof-method/anuncios/work')
POOL = '/private/tmp/claude-501/s/002685526436/scratchpad/woof/pool'
txt = open(R + '/OUTPUTS/2026-12-07-guiones-metodo-guau.md').read()
G = {int(n): b.strip() for n, b in re.findall(r'Guion (\d+)\n(.*?)(?=\nGuion \d+\n|\Z)', txt, re.S)}
PO = {  # pools por tema, en orden de preferencia
    1: ['servicedogtraining', 'dogtraining', 'leashtraining'], 2: ['dogtraining', 'leashtraining', 'puppytraining'],
    3: ['dogtraining', 'puppytraining', 'leashtraining'], 4: ['dogtraining', 'puppytraining', 'servicedogtraining'],
    5: ['dogrecall', 'dogtraining', 'leashtraining'], 6: ['servicedogtraining', 'leashtraining', 'dogtraining'],
    7: ['dogtraining', 'puppytraining', 'leashtraining'], 8: ['servicedogtraining', 'leashtraining', 'dogtraining'],
    9: ['puppytraining', 'dogtraining'], 10: ['smalldog', 'dogtraining', 'puppytraining']}
CLAVES = ['disciplina', 'autocontrol', 'siete', 'Método', 'Guau', 'servicio', 'quiz', 'timbre', 'correa', 'gritar',
          'gritarle', 'esperar', 'tranquilo', 'semanas', 'visitas', 'pastel', 'fiestas', 'parque', 'primera',
          'concentración', 'modales', 'ladrar', 'saltar', 'cachorro']
for n in map(int, sys.argv[1:]):
    g = G[n].replace('\n', ' ')
    H = WK + '/heygen'
    if n == 2:  # dueña / entrenador alternados por frase (cortes medidos en words de cada pieza)
        cortes = json.load(open(WK + '/g02_cortes.json'))
        piezas = [{'src': f"{H}/{c['f']}.mp4", 's': c['s'], 'e': c['e']} for c in cortes]
    else:
        piezas = [{'src': f'{H}/g{n:02d}.mp4', 's': 0}]
    plan = {'piezas': piezas, 'guion': g, 'pools': [f'{POOL}/clips/{p}{b}' for p in PO[n] for b in ('', '_b')],
            'filtros': [f'{POOL}/f_{p}{b}.json' for p in PO[n] for b in ('', '_b')], 'usados': WK + '/broll_usados.json',
            'music': os.path.expanduser('~/Desktop/woof-method/anuncios/musica/nastelbom-advertising-424209.mp3'),
            'music_db': -9, 'seed': n * 11, 'claves': CLAVES, 'hook_s': 14.1 if n == 2 else 3.0,
            'excluir': json.load(open(WK + '/broll_excluir.json')) if os.path.exists(WK + '/broll_excluir.json') else []}
    os.makedirs(WK + '/planes', exist_ok=True)
    json.dump(plan, open(f'{WK}/planes/g{n:02d}.json', 'w'), ensure_ascii=False, indent=1)
    print(n, len(g.split()), 'palabras')
