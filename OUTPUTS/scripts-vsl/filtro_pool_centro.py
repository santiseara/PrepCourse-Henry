# -*- coding: utf-8 -*-
"""Segunda pasada del filtro con RECORTE CENTRAL (regla de Barras Premium, 1/12).

Igual que filtro_pool_campo.py pero mira solo el 60 % CENTRAL del cuadro, que es donde NO
viven los carteles de TikTok (arriba el titulo, abajo el usuario y la musica). Recupera los
clips que cayeron por "texto en N de M": el texto estaba en los bordes, no sobre la imagen.
Los que cayeron por CARAS no se recuperan asi (la cara esta justo en el centro).
El clip recuperado va al VENT con zoom=1.65 para que el render haga el mismo recorte.

Mira las tres cosas juntas a 1 cuadro por segundo sobre el clip ENTERO:
  - texto quemado (OCR de Vision)
  - caras (clip con 8+ cuadros con cara se cae, regla del 23/11)
  - bandas negras internas (mas del 10 % del alto)
Devuelve, por clip, la ventana limpia continua mas larga.

Uso: python3 filtro_pool_campo.py <carpeta_clips> <salida.json> [min_ventana]
"""
import json, os, subprocess, sys, tempfile, shutil

CL, OUT = sys.argv[1], sys.argv[2]
MINV = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
DIR = os.path.dirname(os.path.abspath(__file__))
FF = os.path.expanduser('~/bin/ffmpeg'); FP = os.path.expanduser('~/bin/ffprobe')
SCAN = DIR + '/scanbin2'

def dur(p):
    r = subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                       capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except Exception: return 0.0

def bandas(jpg):
    try:
        import cv2, numpy as np
        im = cv2.imread(jpg)
        if im is None: return 0.0
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        filas = (g.mean(axis=1) < 16)
        arr = 0
        for v in filas:
            if v: arr += 1
            else: break
        ab = 0
        for v in filas[::-1]:
            if v: ab += 1
            else: break
        return (arr + ab) / len(filas)
    except Exception:
        return 0.0

clips = sorted(f for f in os.listdir(CL) if f.endswith('.mp4'))
res, fuera = {}, {}
tmp = tempfile.mkdtemp(prefix='filtro')
try:
    for n, f in enumerate(clips):
        p = os.path.join(CL, f)
        D = dur(p)
        if D < 4:
            fuera[f] = 'corto/ilegible'; continue
        d2 = os.path.join(tmp, 'f')
        shutil.rmtree(d2, ignore_errors=True); os.makedirs(d2)
        subprocess.run([FF, '-v', 'error', '-y', '-i', p, '-vf',
                        'fps=1,crop=iw:ih*0.60:0:ih*0.20,scale=720:-2,format=yuv420p', '-pix_fmt', 'yuvj420p',
                        os.path.join(d2, '%04d.jpg')], capture_output=True)
        jpgs = sorted(os.path.join(d2, x) for x in os.listdir(d2) if x.endswith('.jpg'))
        if not jpgs: fuera[f] = 'sin cuadros'; continue
        r = subprocess.run([SCAN], input='\n'.join(jpgs), capture_output=True, text=True)
        malo = {}
        ntxt = ncar = 0
        for ln in r.stdout.splitlines():
            parts = ln.split('\t')
            if len(parts) < 3: continue
            ruta, faces, txt = parts[0], parts[1], parts[2]
            i = jpgs.index(ruta) if ruta in jpgs else -1
            if i < 0: continue
            nf = int(faces.split('=')[1]) if '=' in faces else 0
            hay_txt = bool(txt.strip())
            if nf: ncar += 1
            if hay_txt: ntxt += 1
            if nf or hay_txt: malo[i] = True
        nb = 0
        for i, j in enumerate(jpgs):
            if bandas(j) > 0.10: malo[i] = True; nb += 1
        if ncar >= 8: fuera[f] = 'caras en %d cuadros' % ncar; continue
        if nb > len(jpgs) * 0.5: fuera[f] = 'bandas negras'; continue
        if ntxt > len(jpgs) * 0.22: fuera[f] = 'texto en %d de %d' % (ntxt, len(jpgs)); continue
        mejor, cur = (0, 0, 0), None
        for i in range(len(jpgs) + 1):
            if i < len(jpgs) and i not in malo:
                if cur is None: cur = i
            else:
                if cur is not None:
                    if i - cur > mejor[0] - mejor[1] if False else (i - cur) > (mejor[1] - mejor[0]):
                        mejor = (cur, i, 0)
                    cur = None
        a, b = mejor[0], mejor[1]
        if b - a < MINV: fuera[f] = 'sin ventana limpia'; continue
        res[f[:-4]] = [round(a + 0.55, 2), round(min(b, D) - 0.3, 2)]
        if n % 20 == 0: print(n, len(res), 'limpios', flush=True)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
json.dump(res, open(OUT, 'w'), indent=1)
json.dump(fuera, open(OUT.replace('.json', '_fuera.json'), 'w'), indent=1, ensure_ascii=False)
print('TOTAL', len(clips), '->', len(res), 'con ventana limpia')
