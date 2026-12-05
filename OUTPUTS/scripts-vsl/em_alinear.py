# -*- coding: utf-8 -*-
"""Tiempos por palabra sin ASR: se parte el wav por silencios reales y se reparten
las palabras de cada frase proporcionalmente a su largo en caracteres.
Uso: python3 alinear.py <vox.wav> <guion.txt> <salida.json>
"""
import json, os, re, subprocess, sys
wav, txt, out = sys.argv[1], sys.argv[2], sys.argv[3]
FF = os.path.expanduser('~/bin/ffmpeg')
dur = float(subprocess.run([os.path.expanduser('~/bin/ffprobe'),'-v','error','-show_entries',
      'format=duration','-of','csv=p=0',wav],capture_output=True,text=True).stdout.strip())
p = subprocess.run([FF,'-i',wav,'-af','silencedetect=noise=-33dB:d=0.16','-f','null','-'],
                   capture_output=True, text=True)
sil = []
ini = None
for ln in p.stderr.splitlines():
    m = re.search(r'silence_start: ([0-9.]+)', ln)
    if m: ini = float(m.group(1))
    m = re.search(r'silence_end: ([0-9.]+)', ln)
    if m and ini is not None: sil.append((ini, float(m.group(1)))); ini = None
# bloques de voz
voz, t = [], 0.0
for a,b in sil:
    if a - t > 0.25: voz.append((t, a))
    t = b
if dur - t > 0.25: voz.append((t, dur))
palabras = open(txt).read().split()
# reparto: cada bloque de voz recibe palabras en proporcion a su duracion
totv = sum(b-a for a,b in voz)
cortes, acc = [], 0.0
for a,b in voz:
    acc += (b-a)/totv*len(palabras)
    cortes.append(int(round(acc)))
res, i = [], 0
for k,(a,b) in enumerate(voz):
    j = min(cortes[k], len(palabras))
    gr = palabras[i:j]; i = j
    if not gr: continue
    pesos = [len(w)+2 for w in gr]; tot = sum(pesos); t0 = a
    for w,pe in zip(gr,pesos):
        d = (b-a)*pe/tot
        res.append({'w': w, 'a': round(t0,3), 'b': round(t0+d,3)})
        t0 += d
if i < len(palabras):
    a = res[-1]['b'] if res else 0.0
    for w in palabras[i:]:
        res.append({'w': w, 'a': round(a,3), 'b': round(a+0.28,3)}); a += 0.28
json.dump({'dur': dur, 'palabras': res}, open(out,'w'))
print(os.path.basename(wav), 'dur %.1f' % dur, 'bloques', len(voz), 'palabras', len(res))
