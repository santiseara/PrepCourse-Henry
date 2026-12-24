# -*- coding: utf-8 -*-
"""Montador de los anuncios de Retrato del Amor (formato de la tarotista a cámara, clonado de
retrato-amor.vercel.app / página "Maria de Lourdes", 3/12/2026).

Su edición, medida en sus creativos 04, 07, 12, 14, 15, 17, 20 y 22:
  - la tarotista a cámara en su mesa, plano fijo, cortado con saltos de encuadre (abierto / cerca);
  - cortes de b-roll de 2 s en las frases clave (el celular de noche, la pareja, el dibujo a lápiz);
    el audio sigue siendo la voz de ella;
  - subtítulos en el medio del cuadro, 2-3 palabras, MAYÚSCULA, blanco con borde negro y la
    palabra que suena en color;
  - en cada "clicá acá abajo" el fondo se DESENFOCA y aparece una flecha grande que rebota.

Uso: python3 montar.py N        (N = 1..10; lee heygen/aNN.mp4 y voz/gNN.txt)
"""
import os, re, sys, json, subprocess, difflib, unicodedata
from PIL import Image, ImageDraw

T = os.path.dirname(os.path.abspath(__file__))
FF = os.path.expanduser('~/bin/ffmpeg')
FUENTES = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts'
BR = os.path.join(os.path.dirname(T), '.taller', 'broll')
MUS = f'{os.path.dirname(T)}/.taller/musica/nastelbom-advertising-424209.mp3'
SALIDA = os.path.join(os.path.dirname(T), 'esloveno', 'anuncios')
W, H, FPS = 1080, 1920, 30
N = int(sys.argv[1])
B = f'{T}/build/a{N:02d}'; os.makedirs(B, exist_ok=True)

# ── la tanda: gancho, b-roll anclado a palabras y estilo de subtítulo de cada uno ──
#   br: (palabra, ocurrencia, categoría)  P=dibujo a lápiz · T=tarot · C=pareja · N=celular de noche
AD = {
 1: dict(t='Obstaja moški, čigar pot se je že križala s tvojo', br=[('zaspi',0,'N'),('telefon',0,'N'),('srečala',0,'C'),('risati',0,'P'),('joka',0,'P'),('srečale',0,'C')]),
 2: dict(t='Ne prezri tega znamenja. Danes se je tvoja pot križala s potjo tvoje sorodne duše', banner=('DUŠA DVOJČICA','kaj pravijo karte'), br=[('dvojčico',0,'T'),('telefon',0,'N'),('srečala',0,'C'),('risati',0,'P'),('joka',0,'P')]),
 3: dict(t='Če bi jutri umrla, bi želela, da veš tole', col='FF3DB8', br=[('križala',0,'C'),('zaspi',0,'N'),('telefon',0,'N'),('srečala',0,'C'),('joka',0,'P')]),
 4: dict(t='Ti, ki v nič od tega ne verjameš, ta video je zate', amarillo=True, br=[('narisati',0,'P'),('risbo',0,'P'),('trgovini',0,'C'),('papirju',0,'P'),('natalno',0,'T'),('svinčnikom',0,'P')]),
 5: dict(t='Prav zdaj nekje sedi moški, v roki drži tvojo fotografijo in joka', br=[('narisala',0,'P'),('zabavi',0,'C'),('shranil',0,'N'),('rodila',0,'T'),('svinčnikom',0,'P'),('iskati',0,'N')]),
 6: dict(t='Moški, ki je namenjen tebi, se vrača', br=[('domov',0,'C'),('telefon',0,'N'),('prihaja',0,'C'),('papirju',0,'P'),('jutro',1,'C')]),
 7: dict(t='Karte so mi pravkar pokazale, zakaj se ti moški, ki te ljubi, še vedno izogiba', br=[('pomeniš',0,'T'),('zaspi',0,'N'),('telefon',0,'N'),('srečala',0,'C'),('joka',0,'P')]),
 8: dict(t='Če si sama in se ti zdi, da je vlak že odpeljal', br=[('frizerka',0,'C'),('križala',0,'C'),('svinčnikom',0,'P'),('znamenje',0,'T')]),
 9: dict(t='Tole zadrži zase. Nikomur ne povej', br=[('potrpežljivost',0,'N'),('križala',0,'C'),('zaspi',0,'N'),('telefon',0,'N'),('srečala',0,'C'),('joka',0,'P')]),
 10: dict(t='Ustavi se za trenutek. Sinoči mi je pisala neka ženska', br=[('karte',0,'T'),('križala',0,'C'),('karte',1,'T'),('telefon',0,'N'),('narisala',0,'P'),('joka',0,'P')]),
}[N]
AD.setdefault('col','FFD400')

def sh(c): subprocess.run(c, check=True)
def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^\w]', '', w.replace('ʼ',''))

SRC = f'{T}/heygen/a{N:02d}_c.mp4'          # el avatar con las pausas apretadas (apretar.py)
CORTES = json.load(open(f'{T}/heygen/a{N:02d}_cortes.json'))
GUION = open(f'{T}/voz/g{N:02d}.txt').read().split()
L = dur(SRC)

# ── 1 · palabras: Whisper sobre el audio del avatar, alineado contra el guion ──
PJ = f'{B}/palabras.json'
if os.path.exists(PJ):
    vw = json.load(open(PJ))
else:
    from faster_whisper import WhisperModel
    sh([FF, '-v', 'error', '-y', '-i', SRC, '-vn', '-ac', '1', '-ar', '16000', f'{B}/voz.wav'])
    m = WhisperModel('medium', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(f'{B}/voz.wav', language="sl", word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    wd = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    a, b = [norm(x[2]) for x in wd], [norm(x) for x in GUION]
    vw = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            vw += [[wd[i1 + k][0], wd[i1 + k][1], GUION[j1 + k]] for k in range(i2 - i1)]
        elif j2 > j1:
            # emparejar por parecido lo que Whisper escribió distinto (nombres, voseo)
            s0 = wd[i1][0] if i2 > i1 else (vw[-1][1] if vw else 0.0)
            e0 = wd[i2 - 1][1] if i2 > i1 else (wd[i1][0] if i1 < len(wd) else L)
            if op == 'replace' and i2 - i1 == j2 - j1:
                vw += [[wd[i1 + k][0], wd[i1 + k][1], GUION[j1 + k]] for k in range(j2 - j1)]
            else:
                st = max(0.06, (e0 - s0) / (j2 - j1))
                vw += [[s0 + k * st, s0 + (k + 1) * st, GUION[j1 + k]] for k in range(j2 - j1)]
    json.dump(vw, open(PJ, 'w'), ensure_ascii=False)
assert len(vw) == len(GUION), (len(vw), len(GUION))

def occ(word, k):
    hits = [i for i, w in enumerate(vw) if norm(w[2]) == norm(word)]
    if k >= len(hits): print(f'aviso: "{word}" n.º {k} no aparece'); return None
    return hits[k]
def fin_frase(i, tope=7.0):
    t0 = vw[i][0]
    for j in range(i, len(vw)):
        if re.search(r'[.?!]$', vw[j][2]) or vw[j][1] - t0 > tope: return j
    return len(vw) - 1

# ── 2 · línea de tiempo: desenfoques de CTA, cortes de b-roll y saltos de encuadre ──
blur = []
for i, w in enumerate(vw):
    if norm(w[2]) in ('pritisni',):
        j = fin_frase(i, 6.5); blur.append([max(0, w[0] - 0.05), vw[j][1] + 0.15 if j < len(vw) - 1 else L])
if blur and L - blur[-1][1] < 9: blur[-1][1] = L      # el último 'tocá' arrastra el desenfoque hasta el final
def libre(a, b, lista):
    return all(b <= x0 or a >= x1 for x0, x1, *_ in lista)

broll = []
for word, k, cat in AD['br']:
    i = occ(word, k)
    if i is None: continue
    t0 = max(0.0, vw[i][0] - 0.08); t1 = t0 + 2.1
    # termina al final de una palabra
    j = min((j for j in range(i, len(vw)) if vw[j][1] >= t1 - 0.3), default=len(vw) - 1)
    t1 = min(vw[j][1] + 0.05, t0 + 2.8)
    if t0 < 3.5: continue      # el gancho siempre en la cara de ella
    if libre(t0 - 1.2, t1 + 1.2, blur) and libre(t0 - 1.5, t1 + 1.5, broll):
        broll.append([t0, t1, cat])
broll.sort()
# relleno: ningún tramo de más de 12 s sin un corte (lápiz y tarot sirven en cualquier frase de esta oferta)
ROTA = ['P', 'T', 'P', 'C', 'T', 'N']; r = 0
for _ in range(12):
    ocup = sorted([(0.0, 3.5)] + [(a, b) for a, b in blur] + [(a, b) for a, b, _c in broll] + [(L, L)])
    hueco = max(((ocup[k][1], ocup[k + 1][0]) for k in range(len(ocup) - 1)), key=lambda h: h[1] - h[0])
    if hueco[1] - hueco[0] < 12: break
    mid = (hueco[0] + hueco[1]) / 2
    i = min(range(len(vw)), key=lambda i: abs(vw[i][0] - mid) - (0.6 if i and re.search(r'[.,?!]$', vw[i - 1][2]) else 0))
    t0 = vw[i][0] - 0.05
    j = min((j for j in range(i, len(vw)) if vw[j][1] >= t0 + 1.9), default=len(vw) - 1)
    broll.append([t0, min(vw[j][1] + 0.05, t0 + 2.6), ROTA[r % len(ROTA)]]); r += 1
broll.sort()

# pool de b-roll elegido a mano (broll/pool.json): {cat: [[archivo, desde], ...]}
POOL = json.load(open(f'{BR}/pool.json'))
UPATH = f'{T}/uso.json'
import fcntl; LK = open(UPATH + '.lock', 'w'); fcntl.flock(LK, fcntl.LOCK_EX)      # se montan varios a la vez
uso = json.load(open(UPATH)) if os.path.exists(UPATH) else {}
def elegir(cat, d):
    # [archivo, desde, largo_limpio opcional]: solo entra si el tramo limpio cubre el corte
    ok = [s for s in POOL[cat] if (s[2] if len(s) > 2 else 2.8) >= d] or POOL[cat]
    c = min(ok, key=lambda s: (uso.get(f'{s[0]}@{s[1]}', 0), POOL[cat].index(s)))
    k = f'{c[0]}@{c[1]}'; uso[k] = uso.get(k, 0) + 1; return c[0], c[1]

tl = []      # (t0, t1, tipo, dato)
# los bordes de b-roll y desenfoque se pegan al corte de pausa más cercano (a menos de 0,4 s): el salto queda escondido
def pegar(x):
    c = min(CORTES, key=lambda c: abs(c - x)) if CORTES else x
    return c if abs(c - x) <= 0.65 and x < L - 0.05 else x
for m in blur + broll: m[0], m[1] = pegar(m[0]), pegar(m[1])
marcas = sorted([(a, b, 'blur') for a, b in blur] + [(a, b, 'br', c) for a, b, c in broll])
t, z = 0.0, 0
def avatar_hasta(t, fin):
    global z
    while fin - t > 0.05:
        # cada corte de pausa es un salto de plano (así el corte no se ve); si no hay, un final de palabra
        cc = [c for c in CORTES if t + 0.4 <= c <= t + 4.8 and c < fin - 0.3]
        cand = [w[1] + 0.03 for w in vw if t + 2.6 <= w[1] <= t + 4.8 and w[1] < fin - 1.2]
        nt = cc[0] if cc else (min(cand, key=lambda x: abs(x - (t + 3.6))) if cand else fin)
        tl.append((t, nt, 'av', z % 2)); z += 1; t = nt
    return fin
for m in marcas:
    if m[0] > t: t = avatar_hasta(t, m[0])
    tl.append((m[0], m[1], m[2], m[3] if m[2] == 'br' else None)); t = m[1]
if t < L: avatar_hasta(t, L)
# todos los bordes a la grilla de cuadros (si no, cada tramo pierde una fracción y el video se adelanta al audio: medido −0,26 s al final)
g = lambda x: round(x * FPS) / FPS
tl[:] = [(g(a_), g(b_), tp, x) for a_, b_, tp, x in tl if g(b_) > g(a_)]
for m in blur: m[0], m[1] = g(m[0]), g(m[1])
with open(UPATH, 'w') as fu: json.dump(uso, fu, indent=0)
fcntl.flock(LK, fcntl.LOCK_UN)

# ── 3 · render de cada tramo a 1080x1920 ──
MARCA = 0.944          # la estrellita de SynthID de Nano Banana: arranca al 94,4 % del alto
def encuadre(zm, yb):
    tope = 0.75 * (MARCA * zm - 1.0) / (zm - 1.0); yb = min(yb, max(tope, 0.0))
    return (f"scale=w='ceil({W}*{zm}/2)*2':h=-2:flags=bicubic,crop={W}:{H}:(iw-{W})/2:(ih-{H})*{yb:.3f},setsar=1")
ENC = [(1.11, 0.30), (1.34, 0.16)]      # abierto (mesa y cartas) / cerca (cara y manos)
partes = []
for n, (a, b, tipo, dato) in enumerate(tl):
    o = f'{B}/s{n:02d}.mp4'; d = b - a
    if tipo == 'av':
        zm, yb = ENC[dato]
        vf = encuadre(zm, yb)
        sh([FF, '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', SRC, '-frames:v', str(round(d * FPS)), '-an', '-vf', f'fps={FPS},' + vf,
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', o])
    elif tipo == 'blur':
        vf = encuadre(*ENC[0]) + ',gblur=sigma=34,eq=brightness=-0.10:saturation=0.85'
        sh([FF, '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', SRC, '-frames:v', str(round(d * FPS)), '-an', '-vf', f'fps={FPS},' + vf,
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', o])
    else:
        f, ss = elegir(dato, d)
        vf = (f"fps={FPS},scale=w='ceil(max({W}/iw,{H}/ih)*iw*1.06*(1+0.06*t/{d:.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
              f"crop={W}:{H}:(iw-{W})/2:(ih-{H})/2,setsar=1")
        sh([FF, '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', f'{BR}/clips/{f}', '-frames:v', str(round(d * FPS)), '-an',
            '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', o])
        dato = f'{dato}:{f}@{ss}'
    partes.append(o)
open(f'{B}/lista.txt', 'w').write(''.join(f"file '{p}'\n" for p in partes))
sh([FF, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/lista.txt', '-i', SRC,
    '-map', '0:v', '-map', '1:a', '-fps_mode', 'cfr', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast',
    '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'{B}/fondo.mp4'])

# ── 4 · subtítulos (ASS): 2-3 palabras, la que suena en color; en el desenfoque van al medio ──
def ts(x):
    x = max(0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
col = AD['col']; bgr = col[4:6] + col[2:4] + col[0:2]
en_blur = lambda x: any(a <= x < b for a, b in blur)
from PIL import ImageFont
_F = ImageFont.truetype(f'{FUENTES}/Montserrat-ExtraBold.ttf', 86)
ancho = lambda idx: _F.getlength(' '.join(vw[j][2] for j in idx).upper())
cards, cur = [], []
for i, w in enumerate(vw):
    cur.append(i)
    corte = re.search(r'[.,;:?!]$', w[2]) or len(cur) == 3 or (len(cur) == 2 and len(''.join(vw[j][2] for j in cur)) > 13)
    if i + 1 < len(vw) and en_blur(vw[i + 1][0]) != en_blur(w[0]): corte = True
    if i + 1 < len(vw) and ancho(cur + [i + 1]) > 900: corte = True
    if corte: cards.append(cur); cur = []
if cur: cards.append(cur)
amar = AD.get('amarillo')
cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Montserrat ExtraBold,{86 if not amar else 92},&H00{'FFFFFF' if not amar else bgr},&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,{7 if not amar else 9},3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for ci, c in enumerate(cards):
    t_fin = vw[cards[ci + 1][0]][0] if ci + 1 < len(cards) else L
    t_fin = min(t_fin, vw[c[-1]][1] + 0.6)
    for a_, b_ in blur:      # el subtítulo de abajo no sigue en pantalla cuando ya arrancó el desenfoque (ni al revés)
        if vw[c[0]][0] < a_ < t_fin: t_fin = a_
        if vw[c[0]][0] < b_ < t_fin: t_fin = b_
    y = 900 if en_blur(vw[c[0]][0]) else 1380
    for k, j in enumerate(c):
        a = vw[j][0] if k else vw[c[0]][0]
        b = vw[c[k + 1]][0] if k + 1 < len(c) else t_fin
        txt = ' '.join(("{\\c&H00%s&}%s{\\c&H00%s&}" % (bgr if not amar else 'FFFFFF', vw[q][2].upper(), 'FFFFFF' if not amar else bgr))
                       if q == j else vw[q][2].upper() for q in c)
        txt = re.sub(r'[.,;:]', '', txt)
        ev.append(f'Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{{\\pos({W // 2},{y})\\fs{int((86 if not amar else 92) * min(1, 940 / max(1, ancho(c))))}}}{txt}')
ass_p = f'{B}/subs.ass'; open(ass_p, 'w').write(cab + '\n'.join(ev) + '\n')

# ── 5 · flecha que rebota en los desenfoques, banner opcional y el aviso de IA ──
fl = Image.new('RGBA', (300, 330)); d = ImageDraw.Draw(fl)
pts = [(105, 10), (195, 10), (195, 170), (280, 170), (150, 315), (20, 170), (105, 170)]
d.polygon([(x + 6, y + 8) for x, y in pts], fill=(0, 0, 0, 120)); d.polygon(pts, fill=(255, 212, 0, 255), outline=(0, 0, 0, 255), width=6)
fl.save(f'{B}/flecha.png')
ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
from PIL import ImageFont
fi = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 26)
d.text((W // 2, H - 70), 'Slike so ustvarjene z umetno inteligenco', font=fi, fill=(255, 255, 255, 150), anchor='mm')
ov.save(f'{B}/aviso.png')
filtros = [f"[0:v]ass={ass_p}:fontsdir={FUENTES}[v0]", "[v0][2:v]overlay=0:0[v1]"]
ins = ['-i', f'{B}/fondo.mp4', '-loop', '1', '-i', f'{B}/flecha.png', '-loop', '1', '-i', f'{B}/aviso.png']
en = '+'.join(f'between(t,{a:.2f},{b:.2f})' for a, b in blur)
filtros[0] = f"[0:v]ass={ass_p}:fontsdir={FUENTES}[v0]"
filtros = [filtros[0], f"[v0][2:v]overlay=0:0:shortest=1[v1]",
           f"[v1][1:v]overlay=x=(W-w)/2:y=1080+28*abs(sin(t*5.5)):enable='{en}':shortest=1[v2]"]
ult = 'v2'
if AD.get('banner'):
    a1, a2 = AD['banner']; bn = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(bn)
    f1 = ImageFont.truetype(f'{FUENTES}/Montserrat-ExtraBold.ttf', 60); f2 = ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Italic.ttf', 46)
    for dx, dy in [(-4, 0), (4, 0), (0, -4), (0, 4), (3, 3), (-3, -3), (3, -3), (-3, 3)]:
        d.text((W // 2 + dx, 300 + dy), a1, font=f1, fill=(0, 0, 0, 255), anchor='mm')
    d.text((W // 2, 300), a1, font=f1, fill=(255, 222, 140, 255), anchor='mm')
    d.text((W // 2, 372), a2, font=f2, fill=(255, 255, 255, 235), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, 255))
    bn.save(f'{B}/banner.png'); ins += ['-loop', '1', '-t', '12', '-i', f'{B}/banner.png']
    filtros.append(f"[v2][3:v]overlay=0:0:eof_action=pass:enable='lte(t,12)'[v3]"); ult = 'v3'
filtros.append(f'[{ult}]scale=720:1280:flags=lanczos[vf]'); ult = 'vf'
sh([FF, '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(filtros), '-map', f'[{ult}]', '-map', '0:a',
    '-t', f'{L:.3f}', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-c:a', 'copy', f'{B}/consub.mp4'])

# ── 6 · cama musical con ducking + loudnorm en dos pasadas ──
D = dur(f'{B}/consub.mp4'); mezcla = f'{B}/mezcla.wav'
sh([FF, '-v', 'error', '-y', '-i', f'{B}/consub.mp4', '-stream_loop', '-1', '-i', MUS, '-filter_complex',
    "[1:a]atrim=0:%.2f,highpass=f=70,volume=0.07,afade=t=in:st=0:d=0.8,afade=t=out:st=%.2f:d=1.0[m];"
    "[0:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[voz];"
    "[m][voz]sidechaincompress=threshold=0.028:ratio=9:attack=12:release=420[md];"
    "[voz][md]amix=inputs=2:duration=first:weights=1 1[a]" % (D, max(0.1, D - 1.0)),
    '-map', '[a]', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', mezcla])
med = subprocess.run([FF, '-hide_banner', '-i', mezcla, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                      '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(med[med.rindex('{'):med.rindex('}') + 1])
final = f"{SALIDA}/RETRATO-SL-{N:02d} - {AD['t']}.mp4"
sh([FF, '-v', 'error', '-y', '-i', f'{B}/consub.mp4', '-i', mezcla, '-map', '0:v', '-map', '1:a', '-af',
    'loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true'
    % (m['input_i'], m['input_tp'], m['input_lra'], m['input_thresh'], m['target_offset']),
    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', final])
json.dump({'tl': [[round(a, 2), round(b, 2), t_, str(x)] for a, b, t_, x in tl], 'blur': blur},
          open(f'{B}/plan.json', 'w'), ensure_ascii=False, indent=0)
vis = [c for c in CORTES if any(tp == 'av' and a_ + 0.06 < c < b_ - 0.06 for a_, b_, tp, _x in tl)]
print('cortes a la vista:', [round(c, 2) for c in vis])
print(f'FIN {final} {dur(final):.1f} s · {len(tl)} tramos · {len(broll)} b-roll · {len(blur)} desenfoques · {len(cards)} subtítulos')
