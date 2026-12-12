# -*- coding: utf-8 -*-
"""Voz del quiz: pausas de más de 0,45 s quedan en 0,36 s, después atempo y volumen al de la voz argentina.
Uso: python3 apretar_voz.py entrada.wav salida.wav TEMPO LUFS"""
import re, sys, subprocess
SRC, OUT, TEMPO, LUFS = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
L = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',SRC],capture_output=True,text=True).stdout)
err = subprocess.run(['ffmpeg','-hide_banner','-i',SRC,'-af','silencedetect=n=-38dB:d=0.45','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',err)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',err)]
K=0.18; keep=[]; t=0.0
for a,b in zip(st,en+[L]*(len(st)-len(en))):
    a0=a+K if a>0.05 else a; b0=b-K if b<L-0.05 else b
    if a<0.05: b0=max(a,b-0.10)
    if b>L-0.05: b0=L; a0=min(b,a+0.30)
    if b0-a0<0.03: continue
    if a0>t: keep.append((t,a0))
    t=b0
if t<L: keep.append((t,L))
parts=';'.join(f"[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,b-a-0.01):.4f}:d=0.01[a{i}]" for i,(a,b) in enumerate(keep))
fc=parts+';'+''.join(f'[a{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,atempo={TEMPO},loudnorm=I={LUFS}:TP=-1.5:LRA=11[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',fc,'-map','[o]','-ar','24000',OUT],check=True)
L2=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',OUT],capture_output=True,text=True).stdout)
print(f'{SRC}: {L:.1f} s → {L2:.1f} s ({len(keep)-1} pausas)')
