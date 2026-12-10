"""Espalda Libre · renovaciones R1-R5 (10/12/2026).
Hook nuevo (Orus, gemini-3.8, 1,20, sin silencios, -14 LUFS como el cuerpo) sobre b-roll del pool,
con subtitulos al estilo del ganador, + cuerpo del AD3 (EL-v03) desde 8,12 s (entra "CUANDO TUVE DOLOR").
Uso: python3 armar.py 1 2 3 4 5
"""
import os, sys, json, subprocess, re
from faster_whisper import WhisperModel

FF = os.path.expanduser('~/bin/ffmpeg')
T = os.path.dirname(os.path.abspath(__file__))
WIN = os.path.join(T, '../../winners/EL-v03.mp4')
POOL = os.path.join(T, '../../../.taller/pospagos/broll_zip/espalda-pool')
FONTS = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts'
OUTD = os.path.join(T, '..')
CUT = 8.12
W, H, FPS = 720, 1280, 25

# clips del hook: (clip, palabra donde entra, inicio dentro del clip)
PLAN = {
    1: [('tiktok-stock/lumbares-rojo', None, 0), ('flow/flow-hombre-dolor', 'por', 0)],
    2: [('tiktok-stock/extension-maniqui-mal', None, 0), ('flow/flow-hernia-nervio', 'terminar', 0),
        ('tiktok-stock/ejercicio-bien-mal', 'la', 0)],
    3: [('tiktok-stock/dolor-columna-brillo', None, 0), ('flow/flow-musculos-tension', 'yo', 0)],
    4: [('flow/flow-hombre-compu', None, 0), ('flow/flow-mujer-postura', 'el', 0),
        ('flow/flow-rx-lumbar', 'casi', 0)],
    5: [('flow/flow-pelvis-adelante', None, 0), ('flow/flow-disco-sano-gastado', 'que', 0),
        ('flow/flow-columna-sana', 'y', 0)],
}
NOMBRE = {1: 'R1 Contraintuitivo - el problema no esta en la cintura',
          2: 'R2 Miedo - ejercicio equivocado y la hernia',
          3: 'R3 Pregunta - espalda dura a la manana',
          4: 'R4 Creencia rota - no es la edad ni el colchon',
          5: 'R5 Demo visual - columna torcida y derecha'}
STOP = set('el la los las un una de del en y a que me te se lo mi no es por con como si yo tu su al mas'.split())

def run(c): subprocess.run(c, check=True)
def norm(w): return re.sub(r'[^\wáéíóúñü]', '', w.lower())

model = WhisperModel('small', compute_type='int8')
def words(f):
    seg, _ = model.transcribe(f, language='es', word_timestamps=True)
    return [dict(w=x.word.strip(), s=x.start, e=x.end) for s in seg for x in s.words]

def hook_audio(i):
    raw = os.path.join(T, f'r{i}.wav')
    first = norm(open(os.path.join(T, f'r{i}.txt')).read().split()[0])
    ws = json.load(open(raw[:-4] + '.w.json'))
    # primera palabra del guion DESPUES del bloque de estilo (que termina en "locutor")
    k = max(j for j, w in enumerate(ws) if re.search(r'tor\.$', w['w'].lower())) + 1
    assert norm(ws[k]['w']) == first, (ws[k], first)
    st = max(0, ws[k]['s'] - 0.06)
    out = os.path.join(T, f'h{i}.wav')
    af = ('atempo=1.20,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02:'
          'stop_periods=-1:stop_duration=0.18:stop_threshold=-45dB,'
          'loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000')
    run([FF, '-v', 'error', '-y', '-ss', f'{st:.3f}', '-i', raw, '-af', af, '-ac', '2', out])
    # 0,15 s de aire al final para que el corte al cuerpo respire
    run([FF, '-v', 'error', '-y', '-i', out, '-af', 'apad=pad_dur=0.12', out[:-4] + 'p.wav'])
    os.replace(out[:-4] + 'p.wav', out)
    return out

def dur(f):
    o = subprocess.run([FF, '-i', f], capture_output=True, text=True).stderr
    h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', o).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)

def ass_time(t):
    cs = int(round(t * 100)); return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'

def subs(ws, total, path):
    chunks, cur = [], []
    for w in ws:
        cur.append(w)
        txt = ' '.join(x['w'] for x in cur)
        if len(cur) == 3 or len(txt) >= 14 or re.search(r'[.,?:!]$', w['w']):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Montserrat ExtraBold,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,3.4,1.8,2,30,30,{int(H*0.165)},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for n, c in enumerate(chunks):
        a = c[0]['s'] if n else 0
        b = chunks[n + 1][0]['s'] if n + 1 < len(chunks) else total
        cand = [x for x in c if norm(x['w']) not in STOP and len(norm(x['w'])) >= 4] or c
        key = max(cand, key=lambda x: len(norm(x['w'])))
        txt = ' '.join(('{\\c&H00E6F2&}' + x['w'].upper() + '{\\c&HFFFFFF&}') if x is key else x['w'].upper() for x in c)
        ev.append(f'Dialogue: 0,{ass_time(a)},{ass_time(b)},S,,0,0,0,,{{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{txt}')
    open(path, 'w').write(hdr + '\n'.join(ev) + '\n')

def build(i):
    ha = hook_audio(i)
    hd = dur(ha)
    ws = words(ha)
    # el TEXTO de los subtitulos sale del guion (tildes, voseo, "tenía" y no "tenías");
    # de Whisper solo se toman los tiempos
    import difflib
    gt = open(os.path.join(T, f'r{i}.txt')).read().split()
    sm = difflib.SequenceMatcher(None, [norm(w['w']) for w in ws], [norm(g) for g in gt], autojunk=False)
    al = []
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'insert':  # palabra del guion que Whisper no oyo: se pega a la anterior
            t0 = al[-1]['e'] if al else 0
            al += [dict(w=gt[k], s=t0, e=t0) for k in range(b1, b2)]; continue
        if op == 'delete':
            continue
        if a2 - a1 == b2 - b1:
            al += [dict(w=gt[b1 + k], s=ws[a1 + k]['s'], e=ws[a1 + k]['e']) for k in range(a2 - a1)]
        else:
            s, e = ws[a1]['s'], ws[a2 - 1]['e']; n = b2 - b1
            al += [dict(w=gt[b1 + k], s=s + (e - s) * k / n, e=s + (e - s) * (k + 1) / n) for k in range(n)]
    assert ' '.join(w['w'] for w in al) == ' '.join(gt), (al, gt)
    ws = al
    # cortes de b-roll anclados a palabras
    starts = [0.0]
    pos = 0
    for clip, anchor, _ in PLAN[i][1:]:
        j = next(j for j in range(pos + 1, len(ws)) if norm(ws[j]['w']) == anchor)
        starts.append(max(0, ws[j]['s'] - 0.05)); pos = j
    starts.append(hd)
    segs = []
    for k, (clip, _, off) in enumerate(PLAN[i]):
        d = starts[k + 1] - starts[k]
        o = os.path.join(T, f'_r{i}_{k}.mp4')
        run([FF, '-v', 'error', '-y', '-ss', str(off), '-i', os.path.join(POOL, clip + '.mp4'), '-t', f'{d:.3f}',
             '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}',
             '-an', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-pix_fmt', 'yuv420p', o])
        segs.append(o)
    lst = os.path.join(T, f'_r{i}.txt')
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    ass = os.path.join(T, f'r{i}.ass')
    subs(ws, hd, ass)
    hv = os.path.join(T, f'hook{i}.mp4')
    run([FF, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', ha,
         '-vf', f"subtitles={ass}:fontsdir={FONTS}", '-t', f'{hd:.3f}',
         '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-r', str(FPS),
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', hv])
    body = os.path.join(T, 'cuerpo.mp4')
    if not os.path.exists(body):
        run([FF, '-v', 'error', '-y', '-ss', str(CUT), '-i', WIN,
             '-vf', f'scale={W}:{H},setsar=1,fps={FPS}', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast',
             '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', body])
    out = os.path.join(OUTD, f'EL-{NOMBRE[i]}.mp4')
    run([FF, '-v', 'error', '-y', '-i', hv, '-i', body, '-filter_complex',
         '[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]', '-map', '[v]', '-map', '[a]',
         '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
         '-c:a', 'aac', '-b:a', '160k', out])
    print(i, f'hook {hd:.2f}s', out, f'{dur(out):.2f}s', flush=True)
    # copia liviana para el Drive (~5,2 MB), YA, antes de que iCloud la mande a la nube
    U = os.path.expanduser('~/PrepCourse-Henry/.subida/espalda-libre-ren-1012'); os.makedirs(U, exist_ok=True)
    lig = os.path.join(U, f'10-12 - Espalda Libre {NOMBRE[i]}.mp4')
    pl = os.path.join(T, f'_pass{i}')
    run([FF, '-v', 'error', '-y', '-i', out, '-c:v', 'libx264', '-b:v', '400k', '-preset', 'veryslow',
         '-pass', '1', '-passlogfile', pl, '-an', '-f', 'null', '/dev/null'])
    run([FF, '-v', 'error', '-y', '-i', out, '-c:v', 'libx264', '-b:v', '400k', '-preset', 'veryslow',
         '-pass', '2', '-passlogfile', pl, '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', lig])
    print('   liviana', round(os.path.getsize(lig) / 1e6, 2), 'MB', flush=True)

if __name__ == '__main__':
    for a in sys.argv[1:]:
        build(int(a))
