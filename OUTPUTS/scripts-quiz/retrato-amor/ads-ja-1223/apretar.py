# -*- coding: utf-8 -*-
"""Saca el aire que le queda al avatar de HeyGen: cada pausa de más de 0,30 s queda en 0,24 s
(0,12 a cada lado). Corta audio y video JUNTOS, así el lipsync no se toca.
Deja heygen/aNN_c.mp4 y heygen/aNN_cortes.json (dónde quedó cada corte, para poner ahí el salto de plano).
Uso: python3 apretar.py N"""
import os, re, sys, json, subprocess
T = os.path.dirname(os.path.abspath(__file__)); FF = os.path.expanduser('~/bin/ffmpeg')
N = int(sys.argv[1]); SRC = f'{T}/heygen/a{N:02d}.mp4'; OUT = f'{T}/heygen/a{N:02d}_c.mp4'
L = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SRC], capture_output=True, text=True).stdout)
err = subprocess.run([FF, '-hide_banner', '-i', SRC, '-vn', '-af', 'silencedetect=n=-35dB:d=0.30', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
KEEP = 0.12
keep, t = [], 0.0
for a, b in zip(st, en + [L] * (len(st) - len(en))):
    a0, b0 = (a + KEEP if a > 0.05 else a), (b - KEEP if b < L - 0.05 else b)
    if a < 0.05: a0 = a; b0 = max(a, b - 0.08)          # arranque: casi sin aire
    if b > L - 0.05: b0 = L; a0 = min(b, a + 0.25)      # final: 0,25 s
    q = 0.04; a0 = round(a0 / q) * q; b0 = min(L, round(b0 / q) * q)      # grilla de cuadros (25 fps): audio y video cortan igual
    if b0 - a0 < 0.04: continue
    if a0 > t: keep.append((t, a0))
    t = b0
if t < L: keep.append((t, L))
fps = 30
partes, cortes, acc = [], [], 0.0
for i, (a, b) in enumerate(keep):
    partes.append(f"[0:v]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={max(0, b - a - 0.008):.4f}:d=0.008[a{i}]")
    acc += b - a; cortes.append(round(acc, 3))
fc = ';'.join(partes) + ';' + ''.join(f'[v{i}][a{i}]' for i in range(len(keep))) + f'concat=n={len(keep)}:v=1:a=1[v][a]'
open(f'{T}/heygen/a{N:02d}_fc.txt', 'w').write(fc)
subprocess.run([FF, '-v', 'error', '-y', '-i', SRC, '-filter_complex_script', f'{T}/heygen/a{N:02d}_fc.txt', '-map', '[v]', '-map', '[a]',
                '-r', str(fps), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', OUT.replace('.mp4', '.mov')], check=True)
os.replace(OUT.replace('.mp4', '.mov'), OUT) if False else None
subprocess.run([FF, '-v', 'error', '-y', '-i', OUT.replace('.mp4', '.mov'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', OUT], check=True)
os.remove(OUT.replace('.mp4', '.mov'))
json.dump(cortes[:-1], open(f'{T}/heygen/a{N:02d}_cortes.json', 'w'))
L2 = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True).stdout)
print(f'a{N:02d}: {L:.1f} s → {L2:.1f} s · {len(keep) - 1} pausas apretadas')
