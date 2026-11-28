# -*- coding: utf-8 -*-
"""Studio Quadri -> Francia. Toma el ad original (italiano), borra SOLO las letras de los
subtitulos y del cartel de arriba (inpaint + blur difuminado sobre la mascara, nunca la franja
entera) y dibuja encima, en el mismo lugar y con el mismo estilo, el texto en frances.
Voz: wav ya elegido en work/vo/<ID>_final.wav, guion en work/vo/<ID>.txt. Cama: stems/htdemucs/<ID>/no_vocals.wav
Uso: python3 render_sq.py A2"""
import os, re, sys, json, math, subprocess, difflib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

FF   = os.path.expanduser('~/bin/ffmpeg')
W    = os.path.expanduser('~/Desktop/studio-quadri-fr/anuncios/work')
OUT  = os.path.expanduser('~/Desktop/studio-quadri-fr/anuncios')
FONT = os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')
YEL  = (246, 240, 20)

# subs   = banda de subtitulos (y0,y1) y centro vertical del bloque nuevo
# top    = banda del cartel de arriba; carteles = [(t0,t1,linea1,linea2)]
# logos  = rectangulos con texto blanco ajeno (x0,y0,x1,y1,t0,t1) que se borran
ADS = {
 'A2': dict(src='A2.mp4', subs=(766, 964), cy=862, fs=56, maxw=640,
            top=(276, 478), tcy=(372, 422), tfs=44,
            carteles=[(3.07, 10.23, 'Crée tes tableaux électriques', '+200 composants'),
                      (10.23, 26.30, 'Guide du simulateur', 'offert')],
            logos=[(48, 1160, 214, 1224, 25.2, 99)]),
}

def run(c): subprocess.run(c, check=True)
def dur(p):
    r = subprocess.run([FF, '-i', p], capture_output=True, text=True).stderr
    h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r).groups()
    return int(h)*3600 + int(m)*60 + float(s)
def vol(p):
    r = subprocess.run([FF, '-hide_banner', '-nostats', '-i', p, '-af', 'volumedetect', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.search(r'mean_volume: ([-\d.]+) dB', r).group(1))

K3 = np.ones((3, 3), np.uint8)
def mascara(band):
    """Letra amarilla con borde negro cerca. El blanco NO entra: la app tiene fondo blanco."""
    b, g, r = band[..., 0].astype(int), band[..., 1].astype(int), band[..., 2].astype(int)
    yel = ((r > 175) & (g > 150) & (b < 130)).astype(np.uint8)
    dark = ((b < 95) & (g < 95) & (r < 95)).astype(np.uint8)
    cand = (yel & (cv2.dilate(dark, K3, iterations=2) > 0)).astype(np.uint8)
    if not cand.any(): return None
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand, 8)
    keep = np.zeros(n, bool)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 3 <= h <= 75 and w <= 170 and a >= 6: keep[i] = True
    m = keep[lab].astype(np.uint8)
    if not m.any(): return None
    m = cv2.dilate(m, K3, iterations=3)
    m = (m | (dark & (cv2.dilate(m, K3, iterations=3) > 0))).astype(np.uint8)   # el borde negro tambien
    return cv2.dilate(m, K3, iterations=2) * 255

def borrar(band, m):
    band = cv2.inpaint(band, m, 6, cv2.INPAINT_TELEA)
    band = cv2.inpaint(band, cv2.dilate(m, K3, 1), 4, cv2.INPAINT_TELEA)
    ancho = cv2.dilate(m, np.ones((5, 5), np.uint8), iterations=2)
    suave = cv2.GaussianBlur(band, (0, 0), 6)
    alfa = np.clip(cv2.GaussianBlur(ancho.astype(np.float32)/255, (0, 0), 4)[..., None]*1.2, 0, 1)
    return (band*(1-alfa) + suave*alfa).astype(np.uint8)

def palabras(n, wav, L):
    js = f'{W}/tmp/{n}/words.json'
    if os.path.exists(js): return [tuple(x) for x in json.load(open(js))]
    from faster_whisper import WhisperModel
    m = WhisperModel('medium', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(wav, language='fr', word_timestamps=True, beam_size=5)
    wd = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    sw = open(f'{W}/vo/{n}.txt').read().split()
    norm = lambda w: re.sub(r'[^\w]', '', w.lower())
    a = [norm(x[2]) for x in wd]; b = [norm(x) for x in sw]; vw = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            vw += [(wd[i1+k][0], wd[i1+k][1], sw[j1+k]) for k in range(i2-i1)]
        elif j2 > j1:
            s0 = wd[i1][0] if i1 < len(wd) else (vw[-1][1] if vw else 0)
            e0 = wd[i2-1][1] if i2 > i1 else s0 + 0.28*(j2-j1)
            st = max(0.05, (e0-s0)/(j2-j1))
            vw += [(s0+k*st, s0+(k+1)*st, sw[j1+k]) for k in range(j2-j1)]
    print(f'   whisper {len(wd)} / guion {len(sw)} -> {len(vw)} alineadas')
    json.dump(vw, open(js, 'w'), ensure_ascii=False)
    return vw

def bloques(vw, font, maxw):
    """Frases de hasta 3 renglones, como el original; cortan en puntuacion."""
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    wid = lambda t: d.textbbox((0, 0), t, font=font)[2]
    def greedy(ws, mw):
        ls, cur = [], ''
        for w in ws:
            t = (cur+' '+w).strip()
            if cur and wid(t) > mw: ls.append(cur); cur = w
            else: cur = t
        if cur: ls.append(cur)
        return ls
    def wrap(ws):
        """Renglones parejos: la menor cantidad de renglones, y con el ancho mas chico posible."""
        n = len(greedy(ws, maxw)); best = greedy(ws, maxw)
        for mw in range(maxw, 120, -10):
            ls = greedy(ws, mw)
            if len(ls) > n: break
            best = ls
        return best
    # 1) clausulas: se corta SIEMPRE despues de puntuacion
    cl, cur = [], []
    for x in vw:
        cur.append(x)
        if re.search(r'[.,!?:;]$', x[2]): cl.append(cur); cur = []
    if cur: cl.append(cur)
    # 2) una clausula larga se parte en trozos parejos (nunca queda una palabra sola)
    out = []
    for c in cl:
        k = 1
        while any(len(wrap([y[2] for y in c[i*len(c)//k:(i+1)*len(c)//k]])) > 3 or
                  (i+1)*len(c)//k - i*len(c)//k > 7 for i in range(k)): k += 1
        out += [c[i*len(c)//k:(i+1)*len(c)//k] for i in range(k)]
    res = []
    for k, bl in enumerate(out):
        t0 = bl[0][0] - 0.04
        t1 = out[k+1][0][0] - 0.04 if k+1 < len(out) else bl[-1][1] + 0.6
        res.append((t0, t1, wrap([y[2] for y in bl])))
    return res

def texto(d, xy, t, font, sw=3):
    x, y = xy
    d.text((x+2, y+3), t, font=font, anchor='mm', fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
    d.text((x, y), t, font=font, anchor='mm', fill=YEL+(255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))

def cartel(d, A, t, font):
    for t0, t1, l1, l2 in A['carteles']:
        if not (t0 <= t < t1): continue
        for li, (line, cy) in enumerate(zip((l1, l2), A['tcy'])):
            # letras que rebotan como el original: una onda que recorre la linea cada 2,4 s
            wsum = d.textlength(line, font=font); x = 360 - wsum/2
            ph = ((t - t0) % 2.4) / 2.4 * (len(line) + 8) - 4
            for ci, ch in enumerate(line):
                cw = d.textlength(ch, font=font)
                dy = -16*math.exp(-((ci-ph)**2)/2.2) if (t - t0) > 0.3 else 0
                texto(d, (x + cw/2, cy + dy), ch, font)
                x += cw

def limpiar(src, A, out, FPS, Wd, H):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cap = cv2.VideoCapture(src)
    pipe = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{Wd}x{H}',
        '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', out + '.part.mp4'],
        stdin=subprocess.PIPE)
    fi = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        t = fi / FPS
        for (y0, y1) in (A['subs'], A['top']):
            m = mascara(f[y0:y1])
            if m is not None: f[y0:y1] = borrar(f[y0:y1].copy(), m)
        for x0, y0, x1, y1, t0, t1 in A['logos']:
            if t0 <= t < t1:
                roi = f[y0:y1, x0:x1]; b, g_, r = [roi[..., i].astype(int) for i in range(3)]
                m = cv2.dilate(((b > 150) & (g_ > 150) & (r > 150)).astype(np.uint8), K3, iterations=4) * 255
                if m.any(): f[y0:y1, x0:x1] = borrar(roi.copy(), m)
        pipe.stdin.write(f.tobytes()); fi += 1
    cap.release(); pipe.stdin.close(); pipe.wait()
    os.replace(out + '.part.mp4', out)

def main(n):
    A = ADS[n]; src = f'{W}/{A["src"]}'; tmp = f'{W}/tmp/{n}'; os.makedirs(tmp, exist_ok=True)
    cap = cv2.VideoCapture(src); FPS = cap.get(cv2.CAP_PROP_FPS); Wd = int(cap.get(3)); H = int(cap.get(4))
    L = dur(src); print(f'[{n}] {Wd}x{H} {FPS}fps {L:.2f}s')

    if os.environ.get('SOLO_BASE'):
        limpiar(src, A, f'{W}/_base/{n}_limpio.mp4', FPS, Wd, H); print('base lista'); return
    # 1) voz: se recortan bordes, el tempo se calza al video sin estirar por debajo de 0.97
    raw = f'{W}/vo/{n}_final.wav'
    run([FF, '-v', 'error', '-y', '-i', raw, '-af',
         'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=48000',
         '-ac', '1', f'{tmp}/vo_trim.wav'])
    d0 = dur(f'{tmp}/vo_trim.wav'); LEAD = 0.12; target = L - LEAD - 0.45
    sp = min(1.35, max(0.97, d0/target))
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo_trim.wav', '-af',
         f'atempo={sp:.5f},adelay={int(LEAD*1000)},apad,aresample=48000', '-ac', '1', '-t', f'{L:.3f}', f'{tmp}/vo.wav'])
    g = max(-9, min(9, vol(f'{W}/stems/A2.wav') + 1.5 - vol(f'{tmp}/vo.wav')))
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.95', f'{tmp}/vo_lvl.wav'])
    print(f'   VO {d0:.2f}s -> tempo {sp:.3f}, nivel {g:+.1f} dB')

    vw = palabras(n, f'{tmp}/vo_lvl.wav', L)
    fsub = ImageFont.truetype(FONT, A['fs']); ftop = ImageFont.truetype(FONT, A['tfs'])
    subs = bloques(vw, fsub, A['maxw'])
    json.dump(subs, open(f'{tmp}/subs.json', 'w'), ensure_ascii=False, indent=1)

    # 2a) base limpia (no depende del idioma ni del nombre): se hace una vez y queda en work/_base
    base = f'{W}/_base/{n}_limpio.mp4'
    if not os.path.exists(base):
        limpiar(src, A, base, FPS, Wd, H)
    if os.environ.get('SOLO_BASE'): print(f'[{n}] base lista -> {base}'); return
    # 2b) texto frances encima de la base
    cap.release(); cap = cv2.VideoCapture(base)
    silent = f'{tmp}/video.mp4'
    pipe = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{Wd}x{H}',
        '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent],
        stdin=subprocess.PIPE)
    fi = 0; lh = int(A['fs']*1.12)
    while True:
        ok, f = cap.read()
        if not ok: break
        t = fi / FPS
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).convert('RGBA')
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        cartel(d, A, t, ftop)
        for t0, t1, lines in subs:
            if t0 <= t < t1:
                y = A['cy'] - lh*(len(lines)-1)/2
                for k, l in enumerate(lines): texto(d, (Wd//2, y + k*lh), l, fsub)
                break
        im = Image.alpha_composite(im, lay).convert('RGB')
        pipe.stdin.write(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR).tobytes()); fi += 1
    cap.release(); pipe.stdin.close(); pipe.wait()

    # 3) audio: voz francesa + la cama original
    mus = f'{W}/stems/htdemucs/{n}/no_vocals.wav'
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo_lvl.wav', '-i', mus, '-filter_complex',
         '[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[m];'
         '[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.97[a]', '-map', '[a]', '-t', f'{L:.3f}', f'{tmp}/mix.wav'])
    outp = f'{OUT}/28-11 - 1 Sin AutoCAD (FR).mp4'
    run([FF, '-v', 'error', '-y', '-i', silent, '-i', f'{tmp}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', outp])
    print(f'[{n}] LISTO -> {outp} ({dur(outp):.2f}s)')

if __name__ == '__main__':
    for n in sys.argv[1:]: main(n)
