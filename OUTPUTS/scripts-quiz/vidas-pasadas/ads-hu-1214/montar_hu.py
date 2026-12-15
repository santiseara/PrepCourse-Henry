# -*- coding: utf-8 -*-
"""montar_hu.py N — Vidas Pasadas HU, tanda 14/12/2026 (HU-11 a HU-20).
11-16: hook de HeyGen (la señora del podcast, voz clonada) + el ganador HU *mindannyian-egy* (desde «Egy barátnő» o entero).
17:    presentadora de noticiero (HeyGen con la voz p17 de AI Studio) + el ganador entero.
18-20: señora a cámara (HeyGen con el principio de la voz) + b-roll de TikTok con el resto de la voz (AI Studio, Leda, ×1,2).
Subtítulos estilo ganador: Montserrat ExtraBold, mayúsculas, la palabra que suena en amarillo, a ~60 % de la altura.
Sale 720x1280, 30 fps, −16 LUFS."""
import os, re, sys, json, random, subprocess, difflib, unicodedata
TA = os.path.expanduser('~/Desktop/Vidas Pasadas/hungaro/.taller/ads-1214')
FF = os.path.expanduser('~/bin/ffmpeg'); FONTS = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts'
W, H, FPS = 720, 1280, 30
GAN = f'{TA}/src/mindannyian-egy.mp4'; CUERPO = 8.05
OUTD = os.path.expanduser('~/Desktop/Vidas Pasadas/hungaro/anuncios'); os.makedirs(OUTD, exist_ok=True)
MD = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/2026-12-14-ads-vidas-pasadas-HU-10.md'
NOMBRES = {11: 'VP-HU-11-mi-a-totemallatod', 12: 'VP-HU-12-ez-nem-balszerencse', 13: 'VP-HU-13-hatvanket-evesen',
           14: 'VP-HU-14-a-szuletesi-datumod', 15: 'VP-HU-15-nem-veletlen', 16: 'VP-HU-16-ugyanaz-tortenik',
           17: 'VP-HU-17-hirado-interju', 18: 'VP-HU-18-egy-kerdes', 19: 'VP-HU-19-valami-dontott', 20: 'VP-HU-20-keson-tudtam-meg'}
N = int(sys.argv[1]); B = f'{TA}/build/{N}'; os.makedirs(B, exist_ok=True)
def sh(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())

# guion HU del .md de OUTPUTS
md = open(MD).read(); sec = md.split(f'## HU-{N} ')[1]
TEXTO = re.search(r'^HU: (.+)$', sec, re.M).group(1).strip(); G = TEXTO.split()

def alinear(wav, G):
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(wav, language='hu', word_timestamps=True, initial_prompt=' '.join(G))
    wh = [(w.start, w.end, w.word) for s in segs for w in s.words]
    a_, b_ = [norm(g) for g in G], [norm(w[2]) for w in wh]
    t0 = [None] * len(G); t1 = [None] * len(G)
    for a, b, n in difflib.SequenceMatcher(None, a_, b_, autojunk=False).get_matching_blocks():
        for k in range(n): t0[a + k], t1[a + k] = wh[b + k][0], wh[b + k][1]
    # palabras partidas o escritas distinto: por caracteres dentro del hueco
    cob = sum(x is not None for x in t0) / len(G)
    for i in range(len(G)):
        if t0[i] is None:
            p = max([j for j in range(i) if t0[j] is not None], default=None); q = min([j for j in range(i + 1, len(G)) if t0[j] is not None], default=None)
            a = t1[p] if p is not None else wh[0][0]; b = t0[q] if q is not None else wh[-1][1]
            span = list(range(p + 1 if p is not None else 0, q if q is not None else len(G)))
            ln = [max(1, len(G[j])) for j in span]; tot = sum(ln); acc = a
            for j, l in zip(span, ln):
                t0[j] = acc; acc += (b - a) * l / tot; t1[j] = acc
    print(f'{N}: cobertura {cob:.0%}')
    return t0, t1, cob

def onset_fin(wav):
    e = subprocess.run([FF, '-hide_banner', '-i', wav, '-af', 'silencedetect=n=-38dB:d=0.15', '-f', 'null', '-'], capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', e)]; f = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', e)]
    on = f[0] if s and s[0] < 0.05 and f else 0.0
    fin = s[-1] if s and (not f or s[-1] > f[-1]) else dur(wav)
    return on, fin

def ass(G, t0, t1, fin, path, y=775):
    grupos, cur = [], []
    for i, g in enumerate(G):
        cur.append(i)
        txt = ' '.join(G[j] for j in cur)
        if re.search(r'[.,:;?!]$', g) or len(cur) == 3 or len(txt) >= 15: grupos.append(cur); cur = []
    if cur: grupos.append(cur)
    tc = lambda t: f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'
    L = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', 'WrapStyle: 2', '',
         '[V4+ Styles]', 'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
         'Style: S,Montserrat ExtraBold,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,4.2,1.5,5,30,30,0,1', '',
         '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    limpio = lambda s: s.upper().rstrip('.,:;')
    for k, gr in enumerate(grupos):
        fin_g = t0[grupos[k + 1][0]] if k + 1 < len(grupos) else fin
        for m, i in enumerate(gr):
            a = t0[i]; b = t0[gr[m + 1]] if m + 1 < len(gr) else fin_g
            if b - a < 0.02: continue
            txt = ' '.join(('{\\c&H00E6FF&}' + limpio(G[j]) + '{\\c&HFFFFFF&}') if j == i else limpio(G[j]) for j in gr)
            L.append(f'Dialogue: 0,{tc(a)},{tc(b)},S,,0,0,0,,{{\\pos({W // 2},{y})}}{txt}')
    open(path, 'w').write('\n'.join(L) + '\n')

VF = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1'
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p']
AE = ['-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2']

if N <= 17:
    SRC = f'{TA}/hg/hu_A17.mp4' if N == 17 else f'{TA}/hg/hu_H{N}.mp4'
    sh([FF, '-v', 'error', '-y', '-i', SRC, '-vn', '-ac', '1', '-ar', '16000', f'{B}/voz.wav'])
    on, fin = onset_fin(f'{B}/voz.wav')
    t0, t1, _ = alinear(f'{B}/voz.wav', G)
    t0 = [max(x, on) for x in t0]
    INI = max(0.0, on - 0.08); FIN = min(dur(SRC), max(fin, t1[-1]) + 0.22); L1 = FIN - INI
    ass(G, [x - INI for x in t0], [x - INI for x in t1], L1, f'{B}/h.ass')
    sh([FF, '-v', 'error', '-y', '-ss', f'{INI:.3f}', '-t', f'{L1:.3f}', '-i', SRC, '-vf', f"{VF},ass={B}/h.ass:fontsdir={FONTS}",
        '-af', f'aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st={L1 - 0.08:.3f}:d=0.08,loudnorm=I=-16:TP=-1.5:LRA=11', *ENC, *AE, f'{B}/p1.mp4'])
    desde = CUERPO if N in (11, 12, 13, 14, 16) else 0.0
    sh([FF, '-v', 'error', '-y', '-ss', f'{desde:.3f}', '-i', GAN, '-vf', VF,
        '-af', 'aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.04,loudnorm=I=-16:TP=-1.5:LRA=11', *ENC, *AE, f'{B}/p2.mp4'])
    partes = [f'{B}/p1.mp4', f'{B}/p2.mp4']
else:
    VOZ = f'{TA}/voz/v{N}_ap.wav'; AV = f'{TA}/hg/hu_A{N}.mp4'
    CORTE = json.load(open(f'{TA}/voz/cortes.json'))[f'v{N}_ap']
    # desfase del audio de HeyGen contra la voz (agrega ~0,8 s adelante): por correlación
    import numpy as np
    rd = lambda p: np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', p, '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    a, v = rd(AV), rd(VOZ)[:int(CORTE * 8000)]
    c = np.correlate(a[:int(3 * 8000)], v[:int(1.5 * 8000)], 'valid'); LAG = int(np.argmax(c)) / 8000
    print(f'{N}: desfase HeyGen {LAG:.3f} s · corte {CORTE:.2f} s')
    TOT = dur(VOZ)
    sh([FF, '-v', 'error', '-y', '-i', VOZ, '-ac', '1', '-ar', '16000', f'{B}/voz.wav'])
    t0, t1, _ = alinear(f'{B}/voz.wav', G)
    # b-roll: planos de ~2,2 s cortados en fin de palabra, por tema
    cats = json.load(open(f'{TA}/pool/elegidos.json'))
    random.seed(N); usados = set()
    def tema(txt):
        t = norm(txt)
        for k, cat in [('farkas', 'animal'), ('bagoly', 'animal'), ('medve', 'animal'), ('allat', 'animal'), ('evig', 'tiempo'), ('kora', 'tiempo'), ('perc', 'tiempo'),
                       ('hatvan', 'tiempo'), ('datum', 'calido'), ('szulet', 'calido'), ('koppints', 'calido'), ('teszt', 'calido'), ('kepernyo', 'calido')]:
            if k in t: return cat
        return 'niebla'
    planos, t = [], CORTE
    while t < TOT - 0.05:
        meta = t + 2.2
        fins = [x for x in t1 if x > t + 1.6]
        b = min(fins, key=lambda x: abs(x - meta)) + 0.04 if fins else TOT
        if TOT - b < 1.2: b = TOT
        txt = ' '.join(g for g, x in zip(G, t0) if t <= x < b)
        cat = tema(txt); pool = [p for p in cats[cat] if p not in usados] or [p for p in cats['niebla'] if p not in usados] or [p for v_ in cats.values() for p in v_ if p not in usados]
        clip = random.choice(pool); usados.add(clip); planos.append((t, b, clip)); t = b
    def recorte(p):
        e = subprocess.run([FF, '-hide_banner', '-ss', '1', '-i', p, '-t', '4', '-vf', 'cropdetect=limit=24:round=2', '-f', 'null', '-'], capture_output=True, text=True).stderr
        m = re.findall(r'crop=(\d+:\d+:\d+:\d+)', e)
        return ('crop=' + m[-1] + ',') if m else ''
    segs = [f'{B}/s0.mp4']
    sh([FF, '-v', 'error', '-y', '-ss', f'{LAG:.3f}', '-t', f'{CORTE:.3f}', '-i', AV, '-vf', VF, '-an', *ENC, f'{B}/s0.mp4'])
    for k, (a_, b_, clip) in enumerate(planos):
        p = f'{TA}/pool/clips/{clip}.mp4'; d = b_ - a_; cd = dur(p)
        ss = max(0.0, min(cd * 0.25, cd - d - 0.1))
        sh([FF, '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', f'{d:.3f}', '-i', p, '-vf',
            f"{recorte(p)}{VF},eq=saturation=0.9,zoompan=z='1.0+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}", '-an', '-frames:v', str(round(d * FPS)), *ENC, f'{B}/s{k + 1}.mp4'])
        segs.append(f'{B}/s{k + 1}.mp4')
    open(f'{B}/lista.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
    sh([FF, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/lista.txt', '-c', 'copy', f'{B}/mudo.mp4'])
    ass(G, t0, t1, TOT, f'{B}/h.ass')
    sh([FF, '-v', 'error', '-y', '-i', f'{B}/mudo.mp4', '-i', VOZ, '-vf', f"ass={B}/h.ass:fontsdir={FONTS}", '-map', '0:v', '-map', '1:a',
        '-af', 'aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11', '-t', f'{TOT:.3f}', *ENC, *AE, f'{B}/p1.mp4'])
    partes = [f'{B}/p1.mp4']
    json.dump([[a_, b_, c_] for a_, b_, c_ in planos], open(f'{B}/planos.json', 'w'))

OUT = f'{OUTD}/{NOMBRES[N]}.mp4'
if len(partes) == 1:
    sh([FF, '-v', 'error', '-y', '-i', partes[0], '-c', 'copy', '-movflags', '+faststart', OUT])
else:
    sh([FF, '-v', 'error', '-y', '-i', partes[0], '-i', partes[1], '-filter_complex', '[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]',
        '-map', '[v]', '-map', '[a]', *ENC, *AE, '-movflags', '+faststart', OUT])
print('FIN', OUT, round(dur(OUT), 2), 's', round(os.path.getsize(OUT) / 1e6, 1), 'MB')
