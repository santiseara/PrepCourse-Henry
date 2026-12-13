# -*- coding: utf-8 -*-
"""montar_largo.py N — el formato «una frase» del AD27, estirado a 20-40 s (renovaciones 36-45, 13/12/2026).
Igual que montar_frase.py: Marta con la luz baja, lo que dice queda escrito en pantalla por tramos y al final
el retrato borroso con «SU CARA YA ESTÁ EN TU MAPA» y el botón VER SU CARA latiendo.
Lo nuevo para que 20 s de avatar no sean un plano fijo: salto de encuadre (1,08 ↔ 1,30) en cada fin de frase,
y el texto entra en tramos de hasta 5 palabras cortados en la puntuación. Sale en 720x1280.
Fuente: heygen/aNN.mp4 (Avatar 6 con el audio de ren/gNN.mp3) · guion: ren/gNN.txt"""
import os, re, sys, json, subprocess, difflib, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = os.path.dirname(os.path.abspath(__file__)); FF = os.path.expanduser('~/bin/ffmpeg')
if not os.path.exists(FF): FF = 'ffmpeg'
FUENTES = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts'
MUS = f'{T}/musica/nastelbom-advertising-424209.mp3'
NOMBRES = {36: '36-ya-paso-al-lado-tuyo', 37: '37-el-dibujante-de-la-policia', 38: '38-una-marquita-en-la-ceja',
           39: '39-sentiste-que-ya-lo-conocias', 40: '40-no-crees-en-el-tarot', 41: '41-guarda-este-video',
           42: '42-no-es-que-no-aparezca-nadie', 43: '43-hay-una-fecha-en-tu-mapa', 44: '44-tres-cosas',
           45: '45-el-tambien-te-esta-buscando'}
N = int(sys.argv[1])
B = f'{T}/build/a{N}'; os.makedirs(B, exist_ok=True)
SRC = f'{T}/heygen/a{N}.mp4'; RET = os.path.join(os.path.dirname(T), 'subir-a-recursos/borrado.webp')
OUT = os.path.join(os.path.dirname(T), f'anuncios/{NOMBRES[N]}.mp4')
W, H, FPS = 720, 1280, 30; K = W / 1080
def sh(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
norm = lambda s: re.sub(r'[^a-zñ0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())

# 0 · palabras con tiempo sobre el audio de HeyGen (que agrega ~0,8 s de aire adelante)
FRASE = open(f'{T}/ren/g{N}.txt').read().strip(); G = FRASE.split()
from faster_whisper import WhisperModel
sh([FF, '-v', 'error', '-y', '-i', SRC, '-vn', '-ac', '1', '-ar', '16000', f'{B}/voz.wav'])
segs, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(f'{B}/voz.wav', language='es', word_timestamps=True, initial_prompt=FRASE)
wh = [(w.start, w.end, w.word) for s in segs for w in s.words]
sm = difflib.SequenceMatcher(None, [norm(g) for g in G], [norm(w[2]) for w in wh], autojunk=False)
t0 = [None] * len(G); t1 = [None] * len(G)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): t0[a + k], t1[a + k] = wh[b + k][0], wh[b + k][1]
cob = sum(x is not None for x in t0) / len(G)
for i in range(len(G)):        # interpolar las que Whisper escribió distinto
    if t0[i] is None:
        p = max([j for j in range(i) if t0[j] is not None], default=None); q = min([j for j in range(i + 1, len(G)) if t0[j] is not None], default=None)
        a = t1[p] if p is not None else 0.0; b = t0[q] if q is not None else wh[-1][1]
        span = [j for j in range(p + 1 if p is not None else 0, q if q is not None else len(G))]
        st = (b - a) / len(span); k = span.index(i); t0[i], t1[i] = a + k * st, a + (k + 1) * st
print(f'a{N}: cobertura de palabras {cob:.0%}')
INI = max(0.0, t0[0] - 0.12)                       # se corta el aire del arranque
FIN = min(dur(SRC), t1[-1] + 0.35)
L = FIN - INI; P2 = 4.6; TOT = L + P2
w0 = [x - INI for x in t0]; w1 = [x - INI for x in t1]
json.dump([[a, b, g] for a, b, g in zip(w0, w1, G)], open(f'{B}/palabras.json', 'w'), ensure_ascii=False)

# 1 · tramos de texto: se corta en la puntuación o a las 5 palabras; el «Tocá para ver su cara» va solo
tramos, cur = [], []
for i, g in enumerate(G):
    if norm(g) == 'toca' and cur: tramos.append(cur); cur = []
    cur.append(i)
    if norm(G[cur[0]]) == 'toca': continue
    if re.search(r'[,.:?!;]$', g) or len(cur) >= 5: tramos.append(cur); cur = []
if cur: tramos.append(cur)
# sin tramos de una palabra suelta (se pegan al anterior si entra)
fix = []
for tr in tramos:
    if fix and len(tr) == 1 and len(fix[-1]) < 6 and norm(G[tr[0]]) != 'toca': fix[-1] += tr
    else: fix.append(tr)
tramos = fix
def lineas(idx):
    txt = ' '.join(G[i] for i in idx).upper().rstrip('.,;:')
    ws = txt.split()
    if len(txt) <= 16 or len(ws) == 1: return [txt]
    best = min(range(1, len(ws)), key=lambda k: abs(len(' '.join(ws[:k])) - len(' '.join(ws[k:]))))
    return [' '.join(ws[:best]), ' '.join(ws[best:])]

# 2 · saltos de encuadre en cada fin de frase (y alguno más si la frase es larga)
cortes = [w1[i] + 0.04 for i, g in enumerate(G[:-1]) if re.search(r'[.:?!]$', g)]
seg_ini = [0.0] + cortes; seg_fin = cortes + [L]
segs2 = []
for a, b in zip(seg_ini, seg_fin):
    if b - a > 6.0: m = (a + b) / 2; segs2 += [(a, m), (m, b)]
    else: segs2.append((a, b))
ZS = [1.08, 1.30]
expr = '1.08'
for k, (a, b) in reversed(list(enumerate(segs2))):
    z = ZS[k % 2]; expr = f"if(between(t,{a:.3f},{b:.3f}),{z}*(1+0.025*(t-{a:.3f})/{max(b - a, 0.1):.3f}),{expr})"
open(f'{B}/zoom.txt', 'w').write(expr)
sh([FF, '-v', 'error', '-y', '-ss', f'{INI:.3f}', '-t', f'{L:.3f}', '-i', SRC, '-vf',
    f"fps={FPS},scale=w='ceil({W}*({expr})/2)*2':h=-2:eval=frame,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.30,"
    "eq=brightness=-0.07:contrast=1.08:saturation=0.85,vignette=PI/4.2,setsar=1",
    '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'{B}/p1.mp4'])

# 3 · el retrato borroso a pantalla completa (igual que el 27)
im = Image.open(RET).convert('RGB')
fondo = im.resize((W, int(W * im.size[1] / im.size[0]))).filter(ImageFilter.GaussianBlur(int(28 * K)))
lienzo = Image.new('RGB', (W, H), (232, 228, 222)); fw = int(fondo.size[0] * H / fondo.size[1])
lienzo.paste(fondo.resize((fw, H)), (int((W - fw) / 2), 0))
r = im.resize((600, 800)).filter(ImageFilter.GaussianBlur(4))
marco = Image.new('RGB', (620, 820), (255, 255, 255)); marco.paste(r, (10, 10))
lienzo.paste(marco, ((W - 620) // 2, 200)); lienzo.save(f'{B}/retrato.png')
sh([FF, '-v', 'error', '-y', '-loop', '1', '-i', f'{B}/retrato.png', '-t', f'{P2:.2f}', '-vf',
    f"fps={FPS},scale=w='ceil({W}*(1.0+0.05*t/{P2:.2f})/2)*2':h=-2:eval=frame,crop={W}:{H},setsar=1",
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'{B}/p2.mp4'])

# 4 · capas: el texto por tramos (a ~66 % de la altura), el título, el botón y el aviso de IA
MB = f'{FUENTES}/Montserrat-ExtraBold.ttf'
def texto(lns, y0, col=(255, 255, 255), s0=int(70 * K)):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    for k, l in enumerate(lns):
        s = s0; f = ImageFont.truetype(MB, s)
        while d.textlength(l, font=f) > W - 70: s -= 2; f = ImageFont.truetype(MB, s)
        d.text((W // 2, y0 + k * int(s0 * 1.22)), l, font=f, fill=col, anchor='mm', stroke_width=int(8 * K), stroke_fill=(0, 0, 0))
    return im
capas = []
for k, tr in enumerate(tramos):
    a = w0[tr[0]]; b = w0[tramos[k + 1][0]] if k + 1 < len(tramos) else L
    esC = any(norm(G[i]) == 'cara' for i in tr) or norm(G[tr[0]]) == 'toca'
    texto(lineas(tr), 850, (255, 222, 140) if esC else (255, 255, 255)).save(f'{B}/t{k}.png'); capas.append((f'{B}/t{k}.png', a, b))
bt = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(bt)
d.rounded_rectangle((113, 1040, 607, 1147), radius=54, fill=(255, 212, 0), outline=(0, 0, 0), width=4)
d.text((W // 2, 1093), 'VER SU CARA', font=ImageFont.truetype(MB, 56), fill=(0, 0, 0), anchor='mm'); bt.save(f'{B}/boton.png')
texto(['SU CARA YA', 'ESTÁ EN TU MAPA'], 110).save(f'{B}/tit.png')
av = Image.new('RGBA', (W, H)); ImageDraw.Draw(av).text((W // 2, H - 40), 'Imágenes generadas con IA', font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 18), fill=(255, 255, 255, 150), anchor='mm')
av.save(f'{B}/aviso.png')

sh([FF, '-v', 'error', '-y', '-i', f'{B}/p1.mp4', '-i', f'{B}/p2.mp4', '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]',
    '-fps_mode', 'cfr', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', f'{B}/base.mp4'])
ins = ['-i', f'{B}/base.mp4']; fc = []; last = '0:v'
for k, (p, a, b) in enumerate(capas):
    ins += ['-loop', '1', '-t', f'{TOT:.2f}', '-i', p]; fc.append(f"[{last}][{k + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b - 0.001:.3f})'[c{k}]"); last = f'c{k}'
n = len(capas) + 1
ins += ['-loop', '1', '-t', f'{TOT:.2f}', '-i', f'{B}/tit.png', '-loop', '1', '-t', f'{TOT:.2f}', '-i', f'{B}/boton.png', '-loop', '1', '-t', f'{TOT:.2f}', '-i', f'{B}/aviso.png']
fc.append(f"[{last}][{n}:v]overlay=0:0:enable='gte(t,{L + 0.2:.2f})'[d0]")
fc.append(f"[{n + 1}:v]scale=w='{W}*(1+0.06*abs(sin(t*4)))':h='{H}*(1+0.06*abs(sin(t*4)))':eval=frame[bt]")
fc.append(f"[d0][bt]overlay=x='(W-w)/2':y='1093-1093*h/{H}':enable='gte(t,{L + 0.5:.2f})'[d1]")
fc.append(f"[d1][{n + 2}:v]overlay=0:0[v]")
sh([FF, '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-t', f'{TOT:.2f}', '-r', str(FPS),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{B}/video.mp4'])

# 5 · audio: voz de HeyGen (recortada igual que el video) + música (más arriba al final) y loudnorm
sh([FF, '-v', 'error', '-y', '-ss', f'{INI:.3f}', '-t', f'{L:.3f}', '-i', SRC, '-stream_loop', '-1', '-i', MUS, '-filter_complex',
    f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st={L - 0.15:.2f}:d=0.15,apad=whole_dur={TOT:.2f}[voz];"
    f"[1:a]atrim=0:{TOT:.2f},highpass=f=70,volume='if(lt(t,{L:.2f}),0.07,0.22)':eval=frame,afade=t=in:d=0.6,afade=t=out:st={TOT - 1:.2f}:d=1[m];"
    "[voz][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
    '-map', '[a]', '-ar', '48000', '-ac', '2', f'{B}/mezcla.wav'])
os.makedirs(os.path.dirname(OUT), exist_ok=True)
sh([FF, '-v', 'error', '-y', '-i', f'{B}/video.mp4', '-i', f'{B}/mezcla.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT])
print('FIN', OUT, round(dur(OUT), 2), 's ·', len(tramos), 'tramos ·', len(segs2), 'planos')
