# -*- coding: utf-8 -*-
"""Editor de la tanda 1 de VOLLEY READY (inglés, 2026-12-10). 720x1280, 30 fps.

Dos formatos, clonados del ganador de Base Volley:
  split: avatar HeyGen arriba (medio cuerpo, reencuadre cada 4-6 s), b-roll de cancha abajo,
         banner rojo de papel rasgado «465 VOLLEYBALL DRILLS» en la costura del medio.
  vo:    voz en off Leda sobre clips de drills a pantalla completa, banner rojo arriba
         los primeros ~12 s.
Subtítulos de 3 palabras con la palabra activa en amarillo, a ~75 % de la altura.
Música nastelbom a music_db bajo la voz, loudnorm -14 LUFS. Sin SFX.

Uso: python3 vr_armar.py <modo split|vo> <voz: wav o mp4 del avatar> <guion.txt> <salida.mp4> [seed]
"""
import os, re, sys, json, random, subprocess, difflib, glob
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

FF = os.path.expanduser('~/bin/ffmpeg'); FP = os.path.expanduser('~/bin/ffprobe')
DIR = os.path.dirname(os.path.abspath(__file__))
MODE, SRC, GUION, OUT = sys.argv[1], os.path.abspath(sys.argv[2]), open(sys.argv[3]).read().strip(), os.path.abspath(sys.argv[4])
SEED = int(sys.argv[5]) if len(sys.argv) > 5 else 7
T = '/Users/santiagoseara/Desktop/Volley Ready/.taller'
POOL = T + '/pool/limpio'; WIN = json.load(open(T + '/pool/ventanas.json'))
MUSIC = '/Users/santiagoseara/Desktop/emergency-medicine/anuncios/musica/nastelbom-advertising-424209.mp3'
TMP = os.path.splitext(OUT)[0] + '_tmp'; os.makedirs(TMP, exist_ok=True)
W, H, FPS, HALF = 720, 1280, 30, 640
FONT = DIR + '/fonts/Montserrat-ExtraBold.ttf'
rnd = random.Random(SEED)


def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def dur(p):
    return float(subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def norm(w): return re.sub(r'[^\w]', '', w.lower())


# 1) voz: del wav (vo) o del mp4 del avatar (split)
run([FF, '-y', '-i', SRC, '-vn', '-ac', '2', '-ar', '48000', f'{TMP}/vo.wav'])
run([FF, '-y', '-i', SRC, '-vn', '-ac', '1', '-ar', '16000', f'{TMP}/vo16.wav'])
L = dur(f'{TMP}/vo.wav')

# 2) palabras con tiempo de Whisper, escritas como en el guion (465 queda en cifra)
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(f'{TMP}/vo16.wav', language='en', word_timestamps=True, vad_filter=False,
                       condition_on_previous_text=False)
heard = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words if w.word.strip() and w.end - w.start > 0.015]
gw = GUION.replace('—', ' ').split()
sm = difflib.SequenceMatcher(a=[norm(x) for x in gw], b=[norm(h[0]) for h in heard], autojunk=False)
words = [list(h) for h in heard]
for tag, a0, a1, b0, b1 in reversed(sm.get_opcodes()):
    if tag == 'equal' or (tag == 'replace' and a1 - a0 == b1 - b0):
        for k in range(b1 - b0): words[b0 + k][0] = gw[a0 + k]
    elif tag == 'replace':
        t0, t1 = words[b0][1], words[b1 - 1][2]; tot = sum(len(x) for x in gw[a0:a1]) or 1; acc = t0; nw = []
        for x in gw[a0:a1]:
            d = (t1 - t0) * len(x) / tot; nw.append([x, acc, acc + d]); acc += d
        words[b0:b1] = nw
    elif tag == 'delete' and 0 < b0 < len(words):
        words[b0 - 1][0] = words[b0 - 1][0] + ' ' + ' '.join(gw[a0:a1])
    elif tag == 'insert':
        del words[b0:b1]
json.dump(words, open(f'{TMP}/words.json', 'w'), ensure_ascii=False, indent=0)
starts = [w[1] for w in words]
def snap(t): return max(0.0, min(starts, key=lambda s: abs(s - t)) - 0.05)

TAIL = 0.6; LT = L + TAIL


# 3) b-roll: tramos de 1.9-2.9 s anclados a palabras, clips sin repetir
def broll_plan():
    plan, t = [], 0.0
    while t < LT - 0.05:
        t1 = snap(t + rnd.uniform(1.9, 2.9))
        if t1 <= t + 1.4: t1 = t + rnd.uniform(1.9, 2.9)
        if t1 > LT - 1.2: t1 = LT
        plan.append([t, t1]); t = t1
    return plan


ids = list(WIN); rnd.shuffle(ids)
def cut(k, t0, t1, w, h, tag):
    o = f'{TMP}/{tag}{k:02d}.mp4'; NF = round(t1 * FPS) - round(t0 * FPS); d = NF / FPS
    cid = next((i for i in ids if WIN[i][1] - WIN[i][0] >= d + 0.2), ids[0]); ids.remove(cid); ids.append(cid)
    a, b = WIN[cid]; ss = a + rnd.uniform(0, max(0, b - a - d))
    z0, z1 = (1.0, 1.08) if k % 2 else (1.08, 1.0)
    vf = (f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
          f"zoompan=z='{z0}+({z1}-{z0})*on/{max(1, NF)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={FPS},setsar=1")
    run([FF, '-y', '-ss', f'{ss:.3f}', '-t', f'{d + 1:.3f}', '-i', f'{POOL}/{cid}.mp4', '-frames:v', str(NF), '-an', '-vf', vf,
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-r', str(FPS), '-pix_fmt', 'yuv420p', o])
    return o, cid


def concat(parts, o):
    open(o + '.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
    run([FF, '-y', '-f', 'concat', '-safe', '0', '-i', o + '.txt', '-c', 'copy', o])


bp = broll_plan(); usados = []
bh = HALF if MODE == 'split' else H
bparts = []
for k, (t0, t1) in enumerate(bp):
    o, cid = cut(k, t0, t1, W, bh, 'b'); bparts.append(o); usados.append([round(t0, 2), round(t1, 2), cid])
concat(bparts, f'{TMP}/broll.mp4')

# 4) avatar (split): medio cuerpo, reencuadre cada 4-6 s anclado a palabra
if MODE == 'split':
    ap, t, k = [], 0.0, 0
    while t < LT - 0.05:
        t1 = snap(t + rnd.uniform(4.0, 6.0))
        if t1 <= t + 2.5 or t1 > LT - 2.0: t1 = LT if t + 6.5 >= LT or t1 > LT - 2.0 else t + 5.0
        ap.append([t, t1, k % 2]); t = t1; k += 1
    aparts = []
    for k, (t0, t1, z) in enumerate(ap):
        o = f'{TMP}/a{k:02d}.mp4'; F0 = round(t0 * FPS); NF = round(t1 * FPS) - F0
        # z=0: medio cuerpo (escala 1.0, recorte desde y=150); z=1: más cerrado (escala 1.22)
        sc, y0 = (1.0, 40) if z == 0 else (1.2, 105)
        vf = (f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"scale=iw*{sc}:-2,crop={W}:{HALF}:(iw-{W})/2:{y0},tpad=stop_mode=clone:stop_duration=2,setsar=1")
        run([FF, '-y', '-ss', f'{F0 / FPS:.4f}', '-i', SRC, '-frames:v', str(NF), '-an', '-vf', vf,
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-r', str(FPS), '-pix_fmt', 'yuv420p', o])
        aparts.append(o)
    concat(aparts, f'{TMP}/avatar.mp4')

# 5) banner rojo de papel rasgado
def banner(path, l1, l2):
    im = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = random.Random(3); top, bot = 40, 220
    pts = [(x, top + r.randint(-9, 9)) for x in range(-10, W + 20, 18)]
    pts += [(x, bot + r.randint(-9, 9)) for x in range(W + 10, -20, -18)]
    sh = [(x + 5, y + 8) for x, y in pts]
    d.polygon(sh, fill=(0, 0, 0, 90)); d.polygon(pts, fill=(214, 28, 36, 255))
    f1 = ImageFont.truetype(FONT, 47); f2 = ImageFont.truetype(FONT, 30)
    for txt, f, y in ((l1, f1, 66), (l2, f2, 146)):
        bb = d.textbbox((0, 0), txt, font=f); tw = bb[2] - bb[0]
        d.text(((W - tw) / 2 - bb[0], y - bb[1]), txt, font=f, fill=(255, 255, 255, 255))
    im = im.rotate(-2, resample=Image.BICUBIC, expand=False)
    im.save(path)
banner(f'{TMP}/banner.png', '465 VOLLEYBALL DRILLS', 'ON VIDEO · WITH PROGRESSIONS')
BY = HALF - 130 if MODE == 'split' else 150
B_END = LT if MODE == 'split' else snap(12.0)

# 6) subtítulos ASS: 3 palabras, la activa en amarillo, a ~75 % de la altura
def ass_t(s):
    return f'{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}'
groups, i = [], 0
while i < len(words):
    g = [words[i]]
    while len(g) < 3 and i + len(g) < len(words) and not re.search(r'[.?!,:]$', g[-1][0]):
        g.append(words[i + len(g)])
    groups.append(g); i += len(g)
ev = []
clean = lambda x: re.sub(r'[—"«»]', '', x).upper()
for j, g in enumerate(groups):
    gend = groups[j + 1][0][1] if j + 1 < len(groups) else min(LT, g[-1][2] + 0.4)
    gend = min(gend, g[-1][2] + 0.5)
    for a, w in enumerate(g):
        t0 = w[1] if a else g[0][1]; t1 = g[a + 1][1] if a + 1 < len(g) else gend
        if t1 <= t0: continue
        txt = ' '.join(('{\\c&H00E6FF&}' + clean(x[0]) + '{\\c&HFFFFFF&}') if b == a else clean(x[0]) for b, x in enumerate(g))
        pop = '\\fscx90\\fscy90\\t(0,80,\\fscx100\\fscy100)' if a == 0 else ''
        ev.append(f'Dialogue: 0,{ass_t(t0)},{ass_t(t1)},Sub,,0,0,0,,{{\\pos({W // 2},{int(H * 0.75)}){pop}}}{txt}')
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat ExtraBold,54,&H00FFFFFF&,&H00FFFFFF&,&H00000000&,&H78000000&,-1,0,0,0,100,100,0,0,1,4,2,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(ev) + '\n'
open(f'{TMP}/subs.ass', 'w').write(ass)

# 7) música bajo la voz y mezcla
run([FF, '-y', '-i', MUSIC, '-ar', '48000', '-ac', '2', f'{TMP}/m48.wav'])
mus, sr = sf.read(f'{TMP}/m48.wav'); vo, _ = sf.read(f'{TMP}/vo.wav')
need = int((LT + 0.5) * sr)
while len(mus) < need: mus = np.concatenate([mus, mus])
off = rnd.randint(0, max(0, len(mus) - need)); mus = mus[off:off + need]
rv = np.sqrt(np.mean(vo[np.abs(vo).max(1) > 0.01] ** 2)); rm = np.sqrt(np.mean(mus ** 2))
mus = mus * (rv / rm) * 10 ** (-16 / 20)
fo = int(0.8 * sr); mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
sf.write(f'{TMP}/music.wav', np.clip(mus, -1, 1), sr)
run([FF, '-y', '-i', f'{TMP}/vo.wav', '-i', f'{TMP}/music.wav', '-filter_complex',
     f"[0:a]aresample=48000,apad=pad_dur={TAIL}[vo];[1:a]aresample=48000[mu];"
     f"[vo][mu]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,asetpts=N/SR/TB[a]",
     '-map', '[a]', '-t', f'{LT:.3f}', '-c:a', 'pcm_s16le', '-ar', '48000', f'{TMP}/final.wav'])

# 8) render
ass_path = f'{TMP}/subs.ass'.replace(':', r'\:')
if MODE == 'split':
    ins = ['-i', f'{TMP}/avatar.mp4', '-i', f'{TMP}/broll.mp4']
    base = f"[0:v]tpad=stop_mode=clone:stop_duration=3[av];[1:v]tpad=stop_mode=clone:stop_duration=3[br];[av][br]vstack=inputs=2[bg];"
else:
    ins = ['-i', f'{TMP}/broll.mp4', '-i', f'{TMP}/broll.mp4']
    base = "[0:v]tpad=stop_mode=clone:stop_duration=3[bg];"
fc = (base + f"[bg][2:v]overlay=0:{BY}:enable='lt(t,{B_END:.2f})'[b1];"
      f"[b1]ass='{ass_path}':fontsdir='{DIR}/fonts'[v]")
run([FF, '-y'] + ins + ['-i', f'{TMP}/banner.png', '-i', f'{TMP}/final.wav', '-filter_complex', fc,
     '-map', '[v]', '-map', '3:a', '-t', f'{LT:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
     '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', OUT])
print(json.dumps({'out': OUT, 'dur': round(LT, 2), 'banner_hasta': round(B_END, 2), 'broll': usados}, ensure_ascii=False))
