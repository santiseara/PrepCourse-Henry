# -*- coding: utf-8 -*-
"""Filtro del pool de TikTok: fuera caras, texto quemado y bandas negras.
1 cuadro/s, OCR .accurate a 480 px.
Uso: python3 filtro_tt.py <dir> <salida.json>
"""
import glob, json, os, subprocess, sys
D, SAL = sys.argv[1], sys.argv[2]
SCAN = '/private/tmp/claude-501/s/953580961375/scratchpad/scanY3'
FF = os.path.expanduser('~/bin/ffmpeg')
ALTO = 0.014
MIN = 2.0
tmp = '/private/tmp/claude-501/s/953580961375/scratchpad/_tt'
os.makedirs(tmp, exist_ok=True)
res = {}
for mp4 in sorted(glob.glob(D + '/*.mp4')):
    base = os.path.splitext(os.path.basename(mp4))[0]
    d = os.path.join(tmp, base); os.makedirs(d, exist_ok=True)
    if not glob.glob(d + '/*.jpg'):
        subprocess.run([FF,'-loglevel','error','-i',mp4,'-vf','fps=1,scale=480:-2','-q:v','4',d+'/f%04d.jpg'], check=False)
    fotos = sorted(glob.glob(d+'/*.jpg'))
    if not fotos: continue
    p = subprocess.run([SCAN], input='\n'.join(fotos), capture_output=True, text=True)
    sucio = {}
    for ln in p.stdout.splitlines():
        q = ln.split('\t')
        if len(q) < 3: continue
        n = int(os.path.basename(q[0])[1:5]) - 1
        mal = q[1].startswith('FACES=') and int(q[1][6:]) > 0
        if not mal:
            for bb in q[2].split('||'):
                if not bb: continue
                pr = bb.split(';')
                if len(pr) < 5: continue
                try: h = float(pr[0])
                except: continue
                if h >= ALTO: mal = True; break
        sucio[n] = mal
    tramos, ini = [], None
    N = (max(sucio)+1) if sucio else 0
    for i in range(N+1):
        if sucio.get(i, True) or i == N:
            if ini is not None and (i-ini) >= MIN:
                tramos.append([float(ini), float(i)])
            ini = None
        elif ini is None: ini = i
    if tramos: res[base] = tramos
    print('%s %4.0fs de %3ds  %d tramos' % (base[-6:], sum(b-a for a,b in tramos), N, len(tramos)), flush=True)
json.dump(res, open(SAL,'w'), indent=1)
print('TOTAL %.0f s en %d clips' % (sum(sum(b-a for a,b in t) for t in res.values()), len(res)))
