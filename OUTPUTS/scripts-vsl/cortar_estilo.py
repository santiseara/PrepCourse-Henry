#!/usr/bin/env python3
"""Corta el bloque de estilo que algunos TTS leen en voz alta al principio del wav.

Uso: python3 cortar_estilo.py <wav> <guion.txt> [salida.wav]
Busca con Whisper la ULTIMA aparicion de las primeras 5 palabras del guion y corta 0,18 s antes.
"""
import sys, os, re, subprocess, unicodedata
from faster_whisper import WhisperModel

wav, gui = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else wav

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9ñ ]', ' ', s).split()

guion = norm(open(gui).read())[:5]
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe(wav, language='es', word_timestamps=True)
pal = [(w.word, w.start) for s in segs for w in (s.words or [])]
seq = [norm(p[0])[0] if norm(p[0]) else '' for p in pal]
pos = []
for i in range(len(seq) - len(guion) + 1):
    if seq[i:i+len(guion)] == guion:
        pos.append(pal[i][1])
if not pos:
    print("NO ENCONTRADO, se deja igual:", wav); sys.exit(0)
t0 = max(0, pos[-1] - 0.18)
if t0 < 0.3:
    print("arranque limpio (%.2f s), sin cortar" % t0); sys.exit(0)
tmp = out + ".tmp.wav"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-ss', '%.3f' % t0, tmp], check=True)
os.replace(tmp, out)
print("cortado en %.2f s ->" % t0, out)
