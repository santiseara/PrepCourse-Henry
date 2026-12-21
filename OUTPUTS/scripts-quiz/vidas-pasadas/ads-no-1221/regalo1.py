# Gave 1 NO: une aA+aB+aC (Orus) y estira las pausas como en el PT:
#   pausas < 0,5 s (comas) quedan como vienen; fin de oración -> 1,6 s; fin de párrafo -> 3,4 s.
# La clasificación sale del texto (a0..a6.txt) alineado con whisper (faster_whisper medium, cs).
# Sin música (el PT tampoco tenía). Salida: MP3 + MP4 con la tapa fija, igual que geschenk1.py.
import os, re, json, subprocess, difflib, unicodedata, sys
import numpy as np, wave
D = os.path.dirname(os.path.abspath(__file__)); A = f'{D}/audio'
C = os.path.expanduser('~/Desktop/Vidas Pasadas/noruego'); S = f'{C}/producto'
FF = os.path.expanduser('~/bin/ffmpeg'); SR = 24000
N = 'Gave 1 - Den første nattens lettelse'
GR = {'aA': (0, 1), 'aB': (2, 3), 'aC': (4, 5, 6)}

def norm(t):
    t = unicodedata.normalize('NFD', t.lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^\w]', '', t.replace('’', '').replace("'", ''))

def rd(f):
    w = wave.open(f); assert w.getframerate() == SR and w.getnchannels() == 1
    return np.frombuffer(w.readframes(w.getnframes()), np.int16)

def silencios(f):
    lg = subprocess.run([FF, '-hide_banner', '-i', f, '-af', 'silencedetect=noise=-40dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r'silence_start: ([-\d.]+)', lg)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', lg)]
    return list(zip(ss, se))

def palabras(f):
    cache = f[:-4] + '.words.json'
    if os.path.exists(cache): return json.load(open(cache))
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(f, language='no', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    w = [[x.word.strip(), x.start, x.end] for s in segs for x in s.words]
    json.dump(w, open(cache, 'w'), ensure_ascii=False); return w

def tokens(ids):
    """tokens del texto con su tipo de final: 'P' párrafo, 'O' oración, '' nada"""
    T = []
    for n in ids:
        pars = [p for p in re.split(r'\n\s*\n', open(f'{A}/a{n}.txt', encoding='utf-8').read()) if p.strip()]
        for p in pars:
            w = [x for x in p.split() if norm(x)]
            for i, x in enumerate(w):
                fin = 'P' if i == len(w) - 1 else ('O' if re.search(r'[.?!…:]["“”»)]*$', x) else '')
                T.append([x, fin])
    return T

out = []; rep = {'corta': 0, 'O': 0, 'P': 0, 'otra': 0}
for k, ids in GR.items():
    f = f'{A}/{k}.wav'; B = rd(f); dur = len(B) / SR
    T = tokens(ids); W = [w for w in palabras(f) if norm(w[0])]
    a = [norm(t[0]) for t in T]; b = [norm(w[0]) for w in W]; fin_t = [None] * len(W)   # para cada palabra de whisper, el final del token
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print(k, 'alineado', round(sm.ratio(), 3))
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ('equal', 'replace'):
            for jj in range(j1, j2):
                ii = i1 + min(jj - j1, i2 - i1 - 1) if i2 > i1 else None
                # en un 'replace' el último token de whisper hereda el final del último token del texto
                if op == 'replace' and jj == j2 - 1: ii = i2 - 1
                elif op == 'replace': ii = None
                fin_t[jj] = T[ii][1] if ii is not None else ''
    sil = silencios(f); pos = 0; piezas = []
    for s0, s1 in sil:
        if s0 < 0.05 or s1 > dur - 0.05: continue           # bordes: se recortan abajo
        L = s1 - s0
        prev = [j for j in range(len(W)) if W[j][1] < s0]   # la última palabra que arrancó antes del silencio (whisper suele estirar el final dentro de la pausa)
        tipo = fin_t[prev[-1]] if prev else ''
        if L < 0.5: rep['corta'] += 1; continue
        if tipo == 'P': nueva = 3.4
        elif tipo == 'O': nueva = 1.6
        else: rep['otra'] += 1; continue                    # pausa larga a mitad de oración: queda como viene
        rep[tipo] += 1
        c0 = s0 + 0.12; c1 = s1 - 0.12                         # se reemplaza el centro del silencio, dejando las colas naturales
        piezas.append((int(c0 * SR), int(c1 * SR), nueva - 0.24))
    # recorte de bordes
    lg = silencios(f); ini = 0; fin = len(B)
    if lg and lg[0][0] < 0.05: ini = max(0, int((lg[0][1] - 0.1) * SR))
    if lg and lg[-1][1] > dur - 0.05: fin = int((lg[-1][0] + 0.25) * SR)
    c = ini
    for i0, i1, nd in piezas:
        out.append(B[c:i0]); out.append(np.zeros(int(nd * SR), np.int16)); c = i1
    out.append(B[c:fin])
    if k != 'aC': out.append(np.zeros(int(3.4 * SR), np.int16))   # entre archivos siempre hay cambio de párrafo
out.append(np.zeros(int(2.0 * SR), np.int16))
M = np.concatenate(out)
os.makedirs(f'{D}/audio', exist_ok=True); tw = f'{A}/todo.wav'
w = wave.open(tw, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(M.tobytes()); w.close()
print('pausas', rep, '· duración', round(len(M) / SR, 1), 's')
if '--solo-wav' in sys.argv: sys.exit()
subprocess.run([FF, '-v', 'error', '-y', '-i', tw, '-af', 'loudnorm=I=-18:TP=-2', '-ar', '44100', '-ac', '1', '-b:a', '128k', f'{S}/{N}.mp3'], check=True)
subprocess.run([FF, '-v', 'error', '-y', '-loop', '1', '-framerate', '1', '-i', f'{S}/tapa - {N}.jpg', '-i', f'{S}/{N}.mp3', '-vf', 'scale=840:1190,setsar=1',
                '-c:v', 'libx264', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-t', f'{len(M) / SR:.2f}',   # -t: con -shortest solo, el video quedaba 1 min más largo (pasó en el PT)
                '-movflags', '+faststart', f'{S}/{N}.mp4'], check=True)
print('listo', f'{S}/{N}.mp3', f'{S}/{N}.mp4')
