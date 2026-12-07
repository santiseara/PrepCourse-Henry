# -*- coding: utf-8 -*-
"""Editor de la tanda 1 de MÉTODO GUAU (español neutro, 2026-12-07).

Formato: el avatar de HeyGen (Avatar IV, voz Gemini subida como audio) a pantalla completa,
alternando con cortes de TikTok de perros (el visual del ganador de Woof Method), subtítulos
de 1-2 palabras en mayúsculas con la palabra clave en CAJA LILA (su firma), y cierre con la
placa «HAZ EL QUIZ» con flechas sobre la frase del CTA. Música nastelbom a music_db -9,
loudnorm -14 LUFS. Sin SFX.

Uso: python3 edit_guau.py <plan.json> <salida.mp4>
plan.json:
  piezas:  [{src, s, e}]   tramos del/los avatar(es) en orden (G2 alterna dueña / entrenador)
  guion:   texto del guion (para escribir bien las palabras que oye Whisper)
  pools:   carpetas de clips preferidas, en orden
  filtros: json(s) del filtro de pool {id: [a, b]} con la ventana limpia de cada clip
  music, music_db, seed
"""
import os, re, sys, json, random, subprocess, difflib, glob
from PIL import Image, ImageDraw, ImageFont

FF = os.path.expanduser('~/bin/ffmpeg'); FP = os.path.expanduser('~/bin/ffprobe')
DIR = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(sys.argv[1])); OUT = os.path.abspath(sys.argv[2])
TMP = os.path.splitext(OUT)[0] + '_tmp'; os.makedirs(TMP, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONT = DIR + '/fonts/Montserrat-ExtraBold.ttf'
LILA = (183, 148, 246)
rnd = random.Random(P.get('seed', 7))


def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def dur(p):
    return float(subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def norm(w): return re.sub(r'[^\wáéíóúñü]', '', w.lower())


REUSE = os.environ.get('REUSE') == '1' and os.path.exists(f'{TMP}/plan_cortes.json')
# 1) A-roll: los tramos del avatar, en orden, a 1080x1920 30 fps con su audio
parts = []
for i, pz in enumerate([] if REUSE else P['piezas']):
    o = f'{TMP}/a{i:02d}.mov'
    e = pz.get('e') or dur(pz['src'])
    run([FF, '-y', '-ss', f"{pz.get('s', 0):.3f}", '-to', f'{e:.3f}', '-i', pz['src'],
         '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1', '-af', 'aresample=48000',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-c:a', 'pcm_s16le', o])
    parts.append(o)
AR = f'{TMP}/aroll.mov'
if not REUSE:
  open(f'{TMP}/al.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
  run([FF, '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/al.txt', '-c', 'copy', AR])
  run([FF, '-y', '-i', AR, '-vn', '-ac', '1', '-ar', '16000', f'{TMP}/vo16.wav'])
  run([FF, '-y', '-i', AR, '-vn', '-ac', '2', '-ar', '48000', f'{TMP}/vo.wav'])
L = dur(f'{TMP}/vo.wav')

# 2) palabras con tiempo (Whisper) escritas como en el guion
if REUSE:
    heard = [tuple(x) for x in json.load(open(f'{TMP}/words.json'))]
else:
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(f'{TMP}/vo16.wav', language='es', word_timestamps=True, vad_filter=False,
                           condition_on_previous_text=False)
    heard = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words if w.word.strip() and w.end - w.start > 0.015]
gw = P['guion'].replace('—', ' ').split()
sm = difflib.SequenceMatcher(a=[norm(x) for x in gw], b=[norm(h[0]) for h in heard], autojunk=False)
words = [list(h) for h in heard]
for tag, a0, a1, b0, b1 in reversed(sm.get_opcodes()):
    if tag == 'equal' or (tag == 'replace' and a1 - a0 == b1 - b0):
        for k in range(b1 - b0): words[b0 + k][0] = gw[a0 + k]
    elif tag == 'replace':   # Whisper partió o juntó palabras: repartir las del guion en ese mismo tramo
        t0, t1 = words[b0][1], words[b1 - 1][2]; tot = sum(len(x) for x in gw[a0:a1]) or 1; acc = t0; nw = []
        for x in gw[a0:a1]:
            d = (t1 - t0) * len(x) / tot; nw.append([x, acc, acc + d]); acc += d
        words[b0:b1] = nw
    elif tag == 'delete' and b0 > 0 and b0 < len(words):   # palabra del guion que Whisper no oyó: pegarla a la anterior
        words[b0 - 1][0] = words[b0 - 1][0] + ' ' + ' '.join(gw[a0:a1])
    elif tag == 'insert':    # Whisper oyó algo que no está en el guion: se saca
        del words[b0:b1]
json.dump(words, open(f'{TMP}/words.json', 'w'), ensure_ascii=False, indent=0)

# 3) dónde va el CTA (se queda en el avatar con la placa) y los cortes de b-roll
def find_cta():
    for i, w in enumerate(words):
        n = norm(w[0]); nxt = ' '.join(norm(x[0]) for x in words[i:i + 3])
        if (n == 'haz' and 'quiz' in nxt) or (n == 'toca' and 'pantalla' in nxt):
            return w[1]
    return L - 4.0
CTA = find_cta()
starts = [w[1] for w in words]
def snap(t):  # al comienzo de palabra más cercano, 60 ms antes
    return max(0.0, min(starts, key=lambda s: abs(s - t)) - 0.06)
if REUSE: plan = json.load(open(f'{TMP}/plan_cortes.json'))
plan, t, use_b = (plan, 0.0, False) if REUSE else ([], 0.0, False)
first = snap(P.get('hook_s', 3.0))
if not REUSE: plan.append(['A', 0.0, first]); t = first; use_b = True
while not REUSE and t < CTA - 1.2:
    d = rnd.uniform(2.1, 2.8) if use_b else rnd.uniform(2.4, 3.4)
    t1 = snap(t + d)
    if t1 <= t + 1.2: t1 = t + d
    if t1 > CTA - 1.0: t1 = CTA - 0.06
    plan.append(['B' if use_b else 'A', t, t1]); t = t1; use_b = not use_b
if not REUSE: plan.append(['A', t, L])

# 4) b-roll: clips limpios de los pools del video, sin repetir dentro del video
win = {}
for f in P['filtros']:
    if os.path.exists(f): win.update(json.load(open(f)))
used_g = json.load(open(P['usados'])) if os.path.exists(P.get('usados', '')) else {}
cands = []
for pool in P['pools']:
    ids = [os.path.basename(x)[:-4] for x in glob.glob(pool + '/*.mp4')]
    ids = [i for i in ids if i in win and win[i][1] - win[i][0] >= 2.2 and i not in P.get('excluir', [])]
    rnd.shuffle(ids); ids.sort(key=lambda i: used_g.get(i, 0))
    cands += [(pool, i) for i in ids]
seen = set()
vparts = []
for k, (kind, t0, t1, *_r) in enumerate([] if REUSE else plan):
    o = f'{TMP}/v{k:02d}.mp4'; F0 = round(t0 * FPS); F1 = round(t1 * FPS); NF = F1 - F0; d = NF / FPS
    if kind == 'A':
        run([FF, '-y', '-ss', f'{F0 / FPS:.4f}', '-i', AR, '-frames:v', str(NF), '-an', '-c:v', 'libx264', '-preset', 'veryfast',
             '-crf', '17', '-r', str(FPS), '-pix_fmt', 'yuv420p', o])
    else:
        pick = next(((p, i) for p, i in cands if i not in seen and win[i][1] - win[i][0] >= d), None)
        if pick is None: pick = next(((p, i) for p, i in cands if win[i][1] - win[i][0] >= d), cands[0])
        pool, cid = pick; seen.add(cid); used_g[cid] = used_g.get(cid, 0) + 1
        a, b = win[cid]; ss = a + rnd.uniform(0, max(0, b - a - d))
        z0, z1 = (1.0, 1.07) if k % 4 == 1 else (1.07, 1.0)
        zexpr = f"{z0}+({z1}-{z0})*on/{max(1, int(d * FPS))}"
        vf = (f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"zoompan=z='{zexpr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},setsar=1")
        run([FF, '-y', '-ss', f'{ss:.3f}', '-t', f'{d + 1:.3f}', '-i', f'{pool}/{cid}.mp4', '-frames:v', str(NF), '-an', '-vf', vf,
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-r', str(FPS), '-pix_fmt', 'yuv420p', o])
        plan[k].append(cid)
    vparts.append(o)
if P.get('usados') and not REUSE: json.dump(used_g, open(P['usados'], 'w'))
if not REUSE:
  open(f'{TMP}/vl.txt', 'w').write(''.join(f"file '{p}'\n" for p in vparts))
  run([FF, '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/vl.txt', '-c', 'copy', f'{TMP}/cat.mp4'])
json.dump(plan, open(f'{TMP}/plan_cortes.json', 'w'), indent=0)

# 5) subtítulos ASS: 1-2 palabras, mayúsculas, palabra clave sola en caja lila
KEY = set(norm(x) for x in P.get('claves', []))
def ass_t(s):
    h = int(s // 3600); mm = int(s % 3600 // 60); ss = s % 60
    return f'{h}:{mm:02d}:{ss:05.2f}'
groups, i = [], 0
sub_words = [w for w in words if w[1] < CTA - 0.02]
while i < len(sub_words):
    w = sub_words[i]
    if norm(w[0]) in KEY:
        groups.append(([w], True)); i += 1; continue
    g = [w]
    if i + 1 < len(sub_words):
        n2 = sub_words[i + 1]
        if norm(n2[0]) not in KEY and len(w[0]) + len(n2[0]) <= 13 and not re.search(r'[.?!,;:]$', w[0]):
            g.append(n2)
    groups.append((g, False)); i += len(g)
ev = []
for j, (g, key) in enumerate(groups):
    t0 = g[0][1]; t1 = groups[j + 1][0][0][1] if j + 1 < len(groups) else min(CTA, g[-1][2] + 0.3)
    t1 = min(t1, g[-1][2] + 0.6)
    txt = ' '.join(re.sub(r'[—"«»]', '', x[0]) for x in g).upper().strip(' ,;:')
    st = 'Key' if key else 'Sub'
    ev.append(f'Dialogue: 0,{ass_t(t0)},{ass_t(t1)},{st},,0,0,0,,{{\\fscx88\\fscy88\\t(0,90,\\fscx104\\fscy104)\\t(90,160,\\fscx100\\fscy100)}}{txt}')
lb = '&H00%02X%02X%02X&' % (LILA[2], LILA[1], LILA[0])
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat ExtraBold,118,&H00FFFFFF&,&H00FFFFFF&,&H00000000&,&H64000000&,-1,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1
Style: Key,Montserrat ExtraBold,118,&H00FFFFFF&,&H00FFFFFF&,{lb},{lb},-1,0,0,0,100,100,0,0,3,22,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(e.replace('{\\fscx88', '{\\pos(540,1180)\\fscx88') for e in ev) + '\n'
open(f'{TMP}/subs.ass', 'w').write(ass)

# 6) placa final: píldora lila «HAZ EL QUIZ» + flechas que rebotan (dos cuadros)
fnt = ImageFont.truetype(FONT, 104)
def placa(dy, path):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    txt = 'HAZ EL QUIZ'; bb = d.textbbox((0, 0), txt, font=fnt); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x0, y0 = (W - tw) // 2 - 70, 1180; x1, y1 = (W + tw) // 2 + 70, 1180 + th + 90
    d.rounded_rectangle((x0 + 8, y0 + 12, x1 + 8, y1 + 12), radius=60, fill=(0, 0, 0, 110))
    d.rounded_rectangle((x0, y0, x1, y1), radius=60, fill=LILA + (255,))
    d.text(((W - tw) // 2 - bb[0], y0 + 45 - bb[1]), txt, font=fnt, fill=(255, 255, 255, 255))
    for k in range(3):
        cy = y1 + 70 + k * 70 + dy; a = 255 - k * 60
        d.polygon([(W / 2 - 60, cy), (W / 2 + 60, cy), (W / 2, cy + 52)], fill=(255, 255, 255, a), outline=(0, 0, 0, a))
    im.save(path)
placa(0, f'{TMP}/p0.png'); placa(22, f'{TMP}/p1.png')
TAIL = 0.8; LT = L + TAIL

# 7) música: nastelbom en loop, a music_db bajo la voz, y mezcla
import numpy as np, soundfile as sf
mus, sr = sf.read(P['music']); vo, _ = sf.read(f'{TMP}/vo.wav')
if mus.ndim == 1: mus = np.stack([mus, mus], 1)
if sr != 48000:
    run([FF, '-y', '-i', P['music'], '-ar', '48000', '-ac', '2', f'{TMP}/m48.wav']); mus, sr = sf.read(f'{TMP}/m48.wav')
need = int((LT + 0.5) * sr)
while len(mus) < need: mus = np.concatenate([mus, mus])
mus = mus[:need]
rv = np.sqrt(np.mean(vo[np.abs(vo).max(1) > 0.01] ** 2)); rm = np.sqrt(np.mean(mus ** 2))
mus = mus * (rv / rm) * 10 ** (P.get('music_db', -9) / 20)
fo = int(1.2 * sr); mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
sf.write(f'{TMP}/music.wav', np.clip(mus, -1, 1), sr)

# 8) audio final aparte, continuo (sin saltos de tiempo): voz + música + loudnorm a WAV
run([FF, '-y', '-i', f'{TMP}/vo.wav', '-i', f'{TMP}/music.wav', '-filter_complex',
     f"[0:a]aresample=48000,apad=pad_dur={TAIL}[vo];[1:a]aresample=48000[mu];"
     f"[vo][mu]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,"
     f"aresample=48000,asetpts=N/SR/TB[a]", '-map', '[a]', '-t', f'{LT:.3f}', '-c:a', 'pcm_s16le', '-ar', '48000', f'{TMP}/final.wav'])
# 9) render final
ass_path = f'{TMP}/subs.ass'.replace(':', r'\:')
fc = (f"[0:v]tpad=stop_mode=clone:stop_duration={TAIL},ass='{ass_path}':fontsdir='{DIR}/fonts'[s];"
      f"[s][1:v]overlay=0:0:enable='gte(t,{CTA:.2f})*lt(mod(t,0.7),0.35)'[s1];"
      f"[s1][2:v]overlay=0:0:enable='gte(t,{CTA:.2f})*gte(mod(t,0.7),0.35)'[v]")
run([FF, '-y', '-i', f'{TMP}/cat.mp4', '-loop', '1', '-i', f'{TMP}/p0.png', '-loop', '1', '-i', f'{TMP}/p1.png',
     '-i', f'{TMP}/final.wav', '-filter_complex', fc, '-map', '[v]', '-map', '3:a',
     '-t', f'{LT:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS),
     '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', OUT])
# control: el audio del mp4 no puede tener saltos de tiempo
cr = subprocess.run([FF, '-v', 'error', '-i', OUT, '-map', '0:a', '-c', 'copy', '-f', 'framecrc', '-'], capture_output=True, text=True).stdout
pts = [int(l.split(',')[2]) for l in cr.splitlines() if l and not l.startswith('#')]
saltos = [(round(a / 48000, 2), round(b / 48000, 2)) for a, b in zip(pts, pts[1:]) if b - a > 1100 or b < a]
if saltos: raise SystemExit(f'AUDIO CON SALTOS en {OUT}: {saltos[:5]}')
print(json.dumps({'out': OUT, 'dur': round(LT, 2), 'cta': round(CTA, 2), 'saltos_audio': 0, 'cortes': [[x[0], round(x[1], 2), round(x[2], 2)] + x[3:] for x in plan]}, ensure_ascii=False))
