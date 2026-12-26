# -*- coding: utf-8 -*-
"""Retrato del Amor → inglés (Portrait of Love, Martha Rivers, US$ 17,90) o húngaro (A Szerelem Portréja, Rácz Márta, 5.990 Ft).
Mismos 108 pares que fr/build_fr.py (pares_fr.json: el texto argentino que se busca), con el texto nuevo de <lg>/trad_<lg>.py.
Motor, CSS, animaciones, imágenes y videos intactos; cambian textos, precio, voces (Leda, Google AI) con sus subtítulos,
los tiempos que enganchan las manos con la voz y la hoja anotada (mesa-papel.webp).  Uso: python3 build_gen.py en|hu"""
import json, os, re, shutil, subprocess, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); LG = sys.argv[1]
spec = importlib.util.spec_from_file_location('trad', f'{H}/{LG}/trad_{LG}.py'); tr = importlib.util.module_from_spec(spec); spec.loader.exec_module(tr)
P = json.load(open(f'{H}/pares_fr.json')); A = json.load(open(f'{H}/{LG}/voz/anclas.json'))
_f = f'{H}/sitio/index.html'   # si no está en disco (limpieza del 22/12), sale del repo
d = open(_f, encoding='utf-8').read() if os.path.exists(_f) else subprocess.run(['git', '-C', H, 'show', 'HEAD:./sitio/index.html'], capture_output=True, check=True).stdout.decode()
def R(old, new, n=1):
    global d
    k = d.count(old); assert (k == n if n else k >= 1), (k, n, old[:90]); d = d.replace(old, new)
for i, p in enumerate(P):
    if i == 73:
        new = f"const VOZ_PRONTO={A['VOZ_PRONTO']:.1f}, LAPIS_INI={A['LAPIS_INI']:.1f}, LAPIS_FIM={A['LAPIS_FIM']:.1f}, VOLTA={A['VOLTA']:.1f}; /* voz {LG} (Leda, 12/12), medida con Whisper */"
    elif i == 88:
        new = f"const PRECO_T={A['PRECO_T'] - 0.1:.1f}; /* voz {LG}: el precio empieza a los {A['PRECO_T']:.2f} s */"
    else:
        new = tr.T[i]
    R(p['old'], new, p['n'])
d = d.replace('Marta Ríos', tr.NOMBRE).replace('Marta', tr.NOMBRE_CORTO)
L = json.load(open(f'{H}/{LG}/voz/leg.json'))
for k in ('desenho', 'recado'):
    m = re.search(r'^LEG\.' + k + r'=\[.*?\];$', d, re.M); assert m, k
    d = d[:m.start()] + 'LEG.' + k + '=' + json.dumps(L[k], ensure_ascii=False, separators=(',', ':')) + ';' + d[m.end():]
txt = re.sub(r'/\*.*?\*/', '', d, flags=re.S); txt = re.sub(r'^LEG\..*$', '', txt, flags=re.M)
print('castellano que queda (fuera de comentarios):', {w: txt.count(w) for w in tr.RESTO if txt.count(w)})
if hasattr(tr, 'FUENTES'): tr.FUENTES(d)
FX = f'{H}/{LG}/fuentes_{LG}.css'   # letras que no trae la fuente base (ę ł ś…)
if os.path.exists(FX): d = d.replace("@font-face{font-family:'Cormorant", open(FX).read() + "@font-face{font-family:'Cormorant", 1)
OUT = f'{H}/{LG}/sitio_{LG}'
if os.path.exists(OUT): shutil.rmtree(OUT)
for s in ('f', 'v', 'i'): shutil.copytree(f'{H}/sitio/{s}', f'{OUT}/{s}')
shutil.copy(f'{H}/{LG}/papel/mesa-papel.webp', f'{OUT}/i/w/mesa-papel.webp')
if os.path.isdir(f'{H}/{LG}/img'):   # imágenes propias del idioma (japonés: Marta asiática)
    for f in os.listdir(f'{H}/{LG}/img'): shutil.copy(f'{H}/{LG}/img/{f}', f'{OUT}/i/w/{f}')
if hasattr(tr, 'POST'): d = tr.POST(d)
os.makedirs(f'{OUT}/a')
for src, dst in (('desenho', 'dibujo-64'), ('recado', 'recado-64')):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{H}/{LG}/voz/{src}_f.wav', '-ac', '1', '-b:a', '64k', f'{OUT}/a/{dst}.mp3'], check=True)
# regla del 24/12: el quiz arranca SIEMPRE por las cartas (sin A/B)
assert d.count('let variante=ORIGEM.variante_cartas;') == 1 and d.count('CARTAS_PCT:50') == 1
d = d.replace('let variante=ORIGEM.variante_cartas;', "let variante='cartas'; ORIGEM.variante_cartas=variante;").replace('CARTAS_PCT:50', 'CARTAS_PCT:100')
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(d)
print('OK', OUT, len(d.encode()) // 1024, 'KB')
