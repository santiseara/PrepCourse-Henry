# -*- coding: utf-8 -*-
"""Studio Solare (IT) -> Solar Studio (mercado ingles). Generalizacion de render_sq.py para ads con varios estilos.
1) Subtitulos: se borran SOLO las letras (amarillo/blanco/rojo con borde negro) dentro de la banda de subtitulos,
   inpaint + blur difuminado sobre la mascara, y se dibujan los subtitulos ingleses alineados a la voz.
2) Carteles y etiquetas: se ubican con el OCR de Vision (work/ocr/<ID>.tsv, 6 fps) y se reemplazan por su
   traduccion en el mismo lugar: 'pill' repinta la pastilla con su color, 'plain'/'hand' borra por contraste
   y escribe encima, 'bounce' es el cartel amarillo de letras que rebotan (como Quadro Studio).
3) Audio: voz inglesa (tempo calzado al video) + la cama original separada con stems.py.
Uso: python3 render_en_ss.py S1 [S2 ...]"""
import os, re, sys, json, math, subprocess, difflib, statistics
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

FF   = os.path.expanduser('~/bin/ffmpeg')
W    = os.path.expanduser('~/Desktop/solar-studio/anuncios/work')
OUT  = os.path.expanduser('~/Desktop/solar-studio/anuncios')
FX   = os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')
FQ   = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-quiz/fonts'
FI, FH = f'{FQ}/Inter.ttf', f'{FQ}/DancingScript.ttf'
YEL, WHI, BLK, RED, DARK = (246, 240, 20), (255, 255, 255), (0, 0, 0), (232, 44, 44), (28, 28, 30)
KWY = (255, 214, 10)   # caja amarilla de palabra clave en carteles

# ---------------- configuracion por ad ----------------
# sub: band=(y0,y1) donde se borran letras · cy centro del bloque nuevo · style yel|caps|red
# labels: (regex sobre el OCR italiano, texto ingles, modo, opciones)
END = [(r'^studio solare$', 'Solar Studio', 'plain', dict(fg=WHI, kw='Studio', stroke=0, bold=1)),
       (r'controlla prima', 'Check before you order', 'pill', dict(fg=WHI)),
       (r'scopri studio', 'Discover Solar Studio →', 'pill', dict(fg=DARK))]
ADS = {
 'S1': dict(vo='S1_38c', sub=dict(band=(800, 948), cy=872, style='yel', fs=52, maxw=640),
            top=(326, 478), tcy=(388, 434), tfs=40,
            bounce=[(r'progetta impianti', 'Design your solar PV systems', 'in 10 minutes'),
                    (r'relazione e prev', 'Calculation report and quote', 'in one click')],
            labels=[], out='29-11 - 1 Solar PV electrician (EN).mp4'),
 'S2': dict(vo='S2_38c', sub=dict(band=(884, 1016), cy=930, style='caps', fs=56, maxw=640),
            labels=[(r'^ore 21', '9:00 PM', 'pill', dict(fg=DARK)),
                    (r'^ore 23', '11:00 PM', 'pill', dict(fg=DARK)),
                    (r'^cliente', 'Customer · Leeds', 'plain', dict(fg=(120, 120, 128), font=FI)),
                    (r'firmato con un', "I've signed with someone else,", 'plain', dict(fg=DARK, font=FI, left=1, maxw=434)),
                    (r'mandato tutto', 'he sent it all first.', 'plain', dict(fg=DARK, font=FI, left=1, maxw=346)),
                    (r'^studio solare$', 'Solar Studio', 'pill', dict(fg=DARK))],
            out='29-11 - 2 Nine in the evening (EN).mp4'),
 'S3': dict(vo='S3_38c', sub=dict(band=(486, 566), cy=525, style='red', fs=40, maxw=620),
            labels=[(r'^progetto fotovoltaico', 'Solar PV design', 'plain', dict(fg=BLK, stroke=0)),
                    (r'senza programmi', 'without overpriced CAD software', 'pill', dict(fg=WHI)),
                    (r'pagamento unico', 'one-time payment', 'plain', dict(fg=(110, 110, 110), font=FI, left=1, stroke=0)),
                    (r'^studio solare$', 'Solar Studio', 'plain', dict(fg=BLK, font=FI, left=1, stroke=0, bold=1))],
            out='29-11 - 3 No CAD (EN).mp4'),
 'S4': dict(vo='S4_38c', sub=dict(band=(800, 948), cy=872, style='yel', fs=52, maxw=640),
            top=(326, 478), tcy=(388, 434), tfs=40,
            bounce=[(r'progetta impianti', 'Design your solar PV systems', 'in 10 minutes'),
                    (r'relazione e prev', 'Calculation report and quote', 'in one click')],
            labels=[], out='29-11 - 4 Time wasted (EN).mp4'),
 'S5': dict(vo='S5_38c', sub=dict(band=(900, 1030), cy=968, style='caps', fs=52, maxw=640),
            labels=[(r'^a occhio', 'BY EYE', 'pill', dict(fg=WHI)),
                    (r"^con l.app", 'WITH THE APP', 'pill', dict(fg=DARK)),
                    (r'casa marini', 'Smith house - Leeds', 'hand', dict(fg=(70, 70, 75))),
                    (r'pannelli 440', '14 panels 440 W', 'hand', dict(fg=(70, 70, 75))),
                    (r'inverter 3 kw', 'inverter 3 kW ... enough?', 'hand', dict(fg=(70, 70, 75))),
                    (r'batteria byd', 'BYD battery 10 kWh', 'hand', dict(fg=(70, 70, 75))),
                    (r'^stringhe: b', 'strings: meh, 7 + 7', 'hand', dict(fg=(70, 70, 75))),
                    (r'due errori', 'Two mistakes before ordering', 'plain', dict(fg=WHI, kw='mistakes', stroke=0)),
                    (r'inverter troppo', 'INVERTER TOO SMALL', 'pill', dict(fg=WHI)),
                    (r'batteria non comp', 'BATTERY NOT COMPATIBLE', 'pill', dict(fg=WHI)),
                    (r'inverter 5 kw', 'Inverter 5 kW + LUNA2000', 'plain', dict(fg=WHI, kw='LUNA2000', stroke=0)),
                    (r'^corretto', 'CORRECT', 'pill', dict(fg=WHI)),
                    (r'nessun avviso', 'No warnings', 'plain', dict(fg=WHI, kw='warnings', stroke=0)),
                    *END],
            out='29-11 - 5 Left and right (EN).mp4'),
 'S6': dict(vo='S6_38c', sub=dict(band=(900, 1046), cy=968, style='caps', fs=52, maxw=640),
            labels=[(r'^prima di ordinare$', 'Before you order', 'plain', dict(fg=WHI, kw='order', stroke=0)),
                    (r'azienda greco', 'Hayes Electrical • Leeds • three-phase', 'pill', dict(fg=WHI)),
                    (r'^il modulo vero', 'The real module', 'plain', dict(fg=WHI, kw='real', stroke=0)),
                    (r"^l.inverter$", 'The inverter', 'plain', dict(fg=DARK, kw='The inverter', stroke=0)),
                    (r'^troppi kwp', 'Too many kWp', 'plain', dict(fg=WHI, kw='kWp', stroke=0)),
                    (r'^errore$', 'ERROR', 'pill', dict(fg=WHI)),
                    (r'^tensione a', 'Voltage at −10 °C', 'plain', dict(fg=WHI, kw='°C', stroke=0)),
                    (r'^corrente per ingresso', 'Current per input', 'plain', dict(fg=WHI, kw='input', stroke=0)),
                    (r'^batteria$', 'Battery', 'plain', dict(fg=DARK, kw='Battery', stroke=0)),
                    (r'^non compatibile$', 'NOT COMPATIBLE', 'pill', dict(fg=WHI)),
                    (r'^tutto verde', 'All green', 'plain', dict(fg=WHI, kw='green', stroke=0)),
                    (r'^ordina$', 'ORDER', 'pill', dict(fg=WHI)),
                    *END],
            out='29-11 - 6 Before you order (EN).mp4'),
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

# ---------------- borrado ----------------
K3 = np.ones((3, 3), np.uint8)
def mascara(band, colores):
    """Letras de color (amarillo / blanco / rojo) con borde negro cerca: solo componentes con forma de letra."""
    b, g, r = band[..., 0].astype(int), band[..., 1].astype(int), band[..., 2].astype(int)
    c = np.zeros(b.shape, bool)
    if 'yel' in colores: c |= (r > 175) & (g > 150) & (b < 130)
    if 'white' in colores: c |= (r > 205) & (g > 205) & (b > 205)
    if 'red' in colores: c |= (r > 170) & (g < 90) & (b < 90)
    dark = ((b < 80) & (g < 80) & (r < 80)).astype(np.uint8)
    cand = (c & (cv2.dilate(dark, K3, iterations=2) > 0)).astype(np.uint8)
    if not cand.any(): return None
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand, 8)
    keep = np.zeros(n, bool)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 3 <= h <= 80 and w <= 170 and a >= 6: keep[i] = True
    m = keep[lab].astype(np.uint8)
    if not m.any(): return None
    m = cv2.dilate(m, K3, iterations=3)
    m = (m | (dark & (cv2.dilate(m, K3, iterations=3) > 0))).astype(np.uint8)
    return cv2.dilate(m, K3, iterations=2) * 255

def borrar(band, m):
    band = cv2.inpaint(band, m, 6, cv2.INPAINT_TELEA)
    band = cv2.inpaint(band, cv2.dilate(m, K3, 1), 4, cv2.INPAINT_TELEA)
    ancho = cv2.dilate(m, np.ones((5, 5), np.uint8), iterations=2)
    suave = cv2.GaussianBlur(band, (0, 0), 6)
    alfa = np.clip(cv2.GaussianBlur(ancho.astype(np.float32)/255, (0, 0), 4)[..., None]*1.2, 0, 1)
    return (band*(1-alfa) + suave*alfa).astype(np.uint8)

def anillo(f, x0, y0, x1, y1, pad=5):
    H, Wd = f.shape[:2]
    X0, Y0, X1, Y1 = max(0, x0-pad), max(0, y0-pad), min(Wd, x1+pad), min(H, y1+pad)
    roi = f[Y0:Y1, X0:X1].reshape(-1, 3).astype(int)
    inner = np.zeros((Y1-Y0, X1-X0), bool); inner[y0-Y0:y1-Y0, x0-X0:x1-X0] = True
    ring = f[Y0:Y1, X0:X1][~inner]
    return np.median(ring, 0) if len(ring) else np.median(roi, 0)

def fondo(f, box):
    """Color de la pastilla: el mas frecuente en un anillo fino alrededor del texto. RGB."""
    H, Wd = f.shape[:2]
    x0, y0, x1, y1 = box
    X0, Y0, X1, Y1 = max(0, x0-5), max(0, y0-5), min(Wd, x1+5), min(H, y1+5)
    m = np.ones((Y1-Y0, X1-X0), bool)
    m[max(0, y0-1-Y0):y1+1-Y0, max(0, x0-1-X0):x1+1-X0] = False     # anillo de 2-5 px por fuera del texto
    roi = f[Y0:Y1, X0:X1][m].reshape(-1, 3) // 12
    v, c = np.unique(roi, axis=0, return_counts=True)
    b, g, r = np.clip(v[c.argmax()].astype(int) * 12 + 6, 0, 255).tolist()   # int: en uint8 252 -> 258 da la vuelta
    return (r, g, b)

def borrar_caja(f, x0, y0, x1, y1):
    """Borra el texto de una caja por contraste contra el color de su borde."""
    H, Wd = f.shape[:2]
    x0, y0, x1, y1 = max(0, x0-4), max(0, y0-4), min(Wd, x1+4), min(H, y1+4)
    bg = anillo(f, x0, y0, x1, y1, 4)
    roi = f[y0:y1, x0:x1]
    m = (np.abs(roi.astype(int) - bg).max(2) > 60).astype(np.uint8)
    if not m.any(): return
    m = cv2.dilate(m, K3, iterations=2) * 255
    f[y0:y1, x0:x1] = borrar(roi.copy(), m)

# ---------------- OCR -> apariciones de cada etiqueta ----------------
def ocr_rows(n):
    rows = []
    for ln in open(f'{W}/ocr/{n}.tsv', encoding='utf-8'):
        p = ln.rstrip('\n').split('\t')
        if len(p) < 7: continue
        fi = int(re.search(r'f_(\d+)', p[0]).group(1))
        rows.append(((fi-1)/6, *map(float, p[1:5]), p[6]))
    return rows

def intervalos(rows, rx, union=False):
    """Muestras donde aparece la etiqueta -> intervalos (t0,t1,caja mediana). Une huecos de hasta 0,6 s."""
    hits = sorted([r for r in rows if re.search(rx, r[5].lower().strip())], key=lambda r: r[0])
    out, cur = [], []
    for h in hits:
        if cur and h[0] - cur[-1][0] > 0.6: out.append(cur); cur = []
        cur.append(h)
    if cur: out.append(cur)
    res = []
    for c in out:
        box = [int(statistics.median([h[k] for h in c])) for k in range(1, 5)]
        if union:
            box[0] = int(np.percentile([h[1] for h in c], 10)); box[2] = int(np.percentile([h[3] for h in c], 90))
        res.append((c[0][0] - 0.12, c[-1][0] + 0.12, box, [(h[0], [int(v) for v in h[1:5]]) for h in c]))
    return res

def caja_en(lab, t):
    """Caja de la etiqueta en el instante t: la muestra de OCR mas cercana (sigue carteles que se mueven)."""
    box, hits, mode = lab[2], lab[6], lab[4]
    ht, hb = min(hits, key=lambda h: abs(h[0] - t))
    if abs(ht - t) > 0.34: return box
    if mode == 'pill':
        w = max(hb[2] - hb[0], box[2] - box[0])
        cx = (hb[0] + hb[2]) / 2 if hb[2] - hb[0] >= 0.8 * (box[2] - box[0]) else hb[0] + w / 2
        return [int(cx - w/2), hb[1], int(cx + w/2), hb[3]]
    return hb

# ---------------- texto ----------------
def fnt(path, size, cache={}):
    k = (path, int(size))
    if k not in cache: cache[k] = ImageFont.truetype(path, int(size))
    return cache[k]

def texto(d, xy, t, font, fill=YEL, sw=3, anchor='mm', sombra=True):
    x, y = xy
    if sombra and sw:
        d.text((x+2, y+3), t, font=font, anchor=anchor, fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
    d.text((x, y), t, font=font, anchor=anchor, fill=fill+(255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))

def dibujar_label(d, f, txt, mode, o, box):
    x0, y0, x1, y1 = box; h = y1 - y0; cx, cy = (x0+x1)/2, (y0+y1)/2
    caps = txt.upper() == txt
    path = FH if mode == 'hand' else o.get('font', FX)
    fs = h * (1.18 if caps else 0.98) * (1.25 if mode == 'hand' else 1)
    font = fnt(path, fs)
    lim = o.get('maxw', 690)     # 29/11: el ingles es mas largo que el italiano y se salia del globo
    while d.textlength(txt, font=font) > lim and fs > 12:
        fs -= 1; font = fnt(path, fs)
    tw = d.textlength(txt, font=font)
    sw = o.get('stroke', 0)
    if mode == 'pill':
        col = fondo(f, box)
        padx, pady = max(10, h*0.35), max(3, h*0.12)
        w = max(tw, x1-x0) + 2*padx
        d.rounded_rectangle([cx-w/2, y0-pady, cx+w/2, y1+pady], radius=int(h*0.35), fill=col+(255,))
        texto(d, (cx, cy), txt, font, fill=o['fg'], sw=0)
        return
    left = o.get('left')
    xs = x0 if left else cx - tw/2
    kw = o.get('kw')
    if kw and kw in txt:
        a, b = txt.split(kw, 1)
        xa = xs + d.textlength(a, font=font); xb = xa + d.textlength(kw, font=font)
        d.rounded_rectangle([xa-8, y0-6, xb+8, y1+6], radius=6, fill=KWY+(255,))
        if a.strip(): texto(d, (xs, cy), a, font, fill=o['fg'], sw=sw, anchor='lm', sombra=False)
        texto(d, (xa, cy), kw, font, fill=DARK, sw=0, anchor='lm', sombra=False)
        if b.strip(): texto(d, (xb, cy), b, font, fill=o['fg'], sw=sw, anchor='lm', sombra=False)
        return
    texto(d, (xs, cy), txt, font, fill=o['fg'], sw=sw, anchor='lm', sombra=False)

def cartel(d, A, t, font, inter):
    for (t0, t1, l1, l2) in inter:
        if not (t0 <= t < t1): continue
        for line, cy in zip((l1, l2), A['tcy']):
            fz = font.size
            while d.textlength(line, font=fnt(FX, fz)) > 660 and fz > 20: fz -= 1
            font_l = fnt(FX, fz)
            wsum = d.textlength(line, font=font_l); x = 360 - wsum/2
            ph = ((t - t0) % 2.4) / 2.4 * (len(line) + 8) - 4
            for ci, ch in enumerate(line):
                cw = d.textlength(ch, font=font_l)
                dy = -16*math.exp(-((ci-ph)**2)/2.2) if (t - t0) > 0.3 else 0
                texto(d, (x + cw/2, cy + dy), ch, font_l)
                x += cw

# ---------------- voz -> palabras -> bloques ----------------
def palabras(n, wav):
    js = f'{W}/tmp/{n}/words.json'
    if os.path.exists(js): return [tuple(x) for x in json.load(open(js))]
    from faster_whisper import WhisperModel
    m = WhisperModel('medium', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(wav, language='en', word_timestamps=True, beam_size=5)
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

def bloques(vw, font, maxw, maxlines, maxwords):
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
        n = len(greedy(ws, maxw)); best = greedy(ws, maxw)
        for mw in range(maxw, 120, -10):
            ls = greedy(ws, mw)
            if len(ls) > n: break
            best = ls
        return best
    cl, cur = [], []
    for x in vw:
        cur.append(x)
        if re.search(r'[.,!?:;»]$', x[2]): cl.append(cur); cur = []
    if cur: cl.append(cur)
    out = []
    for c in cl:
        k = 1
        while any(len(wrap([y[2] for y in c[i*len(c)//k:(i+1)*len(c)//k]])) > maxlines or
                  (i+1)*len(c)//k - i*len(c)//k > maxwords for i in range(k)): k += 1
        out += [c[i*len(c)//k:(i+1)*len(c)//k] for i in range(k)]
    res = []
    for k, bl in enumerate(out):
        t0 = bl[0][0] - 0.04
        t1 = out[k+1][0][0] - 0.04 if k+1 < len(out) else bl[-1][1] + 0.6
        res.append((t0, t1, wrap([y[2] for y in bl])))
    return res

LIMPIA = lambda s: re.sub(r'[«»"]', '', s)
def clave(lines):
    """Palabra destacada del bloque: la mas larga de 4+ letras."""
    ws = [w for l in lines for w in l.split()]
    ws = sorted(ws, key=lambda w: -len(re.sub(r'\W', '', w)))
    return ws[0] if ws and len(re.sub(r'\W', '', ws[0])) >= 4 else None

def dibujar_sub(d, S, lines, Wd, font):
    st = S['style']; lh = int(S['fs']*1.12)
    if st == 'caps': lines = [LIMPIA(l).upper() for l in lines]
    y = S['cy'] - lh*(len(lines)-1)/2
    if st == 'yel':
        for k, l in enumerate(lines): texto(d, (Wd//2, y + k*lh), l, font)
        return
    kw = clave(lines)
    hi = YEL if st == 'caps' else RED
    for k, l in enumerate(lines):
        ws = l.split(' '); tw = d.textlength(l, font=font); x = Wd/2 - tw/2
        for w in ws:
            col = hi if w == kw else WHI
            texto(d, (x, y + k*lh), w, font, fill=col, sw=4 if st == 'caps' else 3, anchor='lm')
            x += d.textlength(w + ' ', font=font)

# ---------------- main ----------------
def main(n):
    A = ADS[n]; S = A['sub']; src = f'{W}/{n}.mp4'; tmp = f'{W}/tmp/{n}'; os.makedirs(tmp, exist_ok=True)
    cap = cv2.VideoCapture(src); FPS = cap.get(cv2.CAP_PROP_FPS); Wd = int(cap.get(3)); H = int(cap.get(4))
    L = dur(src); print(f'[{n}] {Wd}x{H} {FPS}fps {L:.2f}s')

    # 1) voz
    raw = f'{W}/vo/{A["vo"]}.wav'
    run([FF, '-v', 'error', '-y', '-i', raw, '-af',
         'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=48000',
         '-ac', '1', f'{tmp}/vo_trim.wav'])
    d0 = dur(f'{tmp}/vo_trim.wav'); LEAD = 0.12; target = L - LEAD - 0.45
    sp = min(1.35, max(0.97, d0/target))
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo_trim.wav', '-af',
         f'atempo={sp:.5f},adelay={int(LEAD*1000)},apad,aresample=48000', '-ac', '1', '-t', f'{L:.3f}', f'{tmp}/vo.wav'])
    g = max(-9, min(9, vol(f'{W}/stems/{n}.wav') + 1.5 - vol(f'{tmp}/vo.wav')))
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.95', f'{tmp}/vo_lvl.wav'])
    print(f'   VO {d0:.2f}s -> tempo {sp:.3f}, nivel {g:+.1f} dB')

    vw = palabras(n, f'{tmp}/vo_lvl.wav')
    fsub = fnt(FX, S['fs'])
    if S['style'] == 'yel': subs = bloques(vw, fsub, S['maxw'], 3, 7)
    elif S['style'] == 'caps':
        vwc = [(a, b, LIMPIA(w).upper()) for a, b, w in vw]
        subs = bloques(vwc, fsub, S['maxw'], 1, 3)
    else: subs = bloques(vw, fsub, S['maxw'], 1, 5)
    json.dump(subs, open(f'{tmp}/subs.json', 'w'), ensure_ascii=False, indent=1)

    # 2) carteles / etiquetas desde el OCR
    rows = ocr_rows(n)
    labs = []
    for rx, fr, mode, o in A['labels']:
        for t0, t1, box, hits in intervalos(rows, rx, union=(mode == 'pill')):
            labs.append([t0, t1, box, fr, mode, dict(o), hits])
    # dos carteles en el mismo lugar no conviven: el que entra corta al anterior
    labs.sort(key=lambda l: l[0])
    for i, a in enumerate(labs):
        for b in labs[i+1:]:
            ov = min(a[2][3], b[2][3]) - max(a[2][1], b[2][1])
            ox = min(a[2][2], b[2][2]) - max(a[2][0], b[2][0])
            if ov > 0.4 * (a[2][3] - a[2][1]) and ox > 0.3 * (a[2][2] - a[2][0]) and a[0] < b[0] < a[1]: a[1] = b[0]
    # carteles amarillos: el OCR solo dice CUAL va (desde su primera aparicion); si hay cartel en pantalla
    # lo dice la mascara amarilla de la banda de arriba (las letras que rebotan engañan al OCR)
    bnc = []
    for rx, l1, l2 in A.get('bounce', []):
        iv = intervalos(rows, rx)
        if iv: bnc.append((iv[0][0] + 0.12, l1, l2))
    bnc.sort()
    json.dump([(l[0], l[1], l[2], l[3], l[4]) for l in labs], open(f'{tmp}/labels.json', 'w'), ensure_ascii=False, indent=1)
    print(f'   {len(subs)} subtitulos, {len(labs)} etiquetas, {len(bnc)} carteles')
    colores = {'yel': ['yel'], 'caps': ['white', 'yel'], 'red': ['white', 'red']}[S['style']]
    ftop = fnt(FX, A.get('tfs', 40))

    silent = f'{tmp}/video.mp4'
    pipe = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{Wd}x{H}',
        '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent],
        stdin=subprocess.PIPE)
    fi = 0; bnc_on = []
    while True:
        ok, f = cap.read()
        if not ok: break
        t = fi / FPS
        y0, y1 = S['band']
        m = mascara(f[y0:y1], colores)
        if m is not None: f[y0:y1] = borrar(f[y0:y1].copy(), m)
        hay_cartel = False
        if 'top' in A:
            y0, y1 = A['top']
            m = mascara(f[y0:y1], ['yel'])
            if m is not None:
                hay_cartel = (m > 0).sum() > 2500
                f[y0:y1] = borrar(f[y0:y1].copy(), m)
            ult = bnc_on[-1] if bnc_on else None
            if hay_cartel: bnc_on.append(t)
            elif ult is not None and t - ult < 0.4: hay_cartel = True   # un cuadro sin mascara no corta
        act = [(l, caja_en(l, t)) for l in labs if l[0] <= t < l[1]]
        for l, box in act:
            if l[4] != 'pill': borrar_caja(f, *box)
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).convert('RGBA')
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for l, box in act: dibujar_label(d, f, l[3], l[4], l[5], box)
        if hay_cartel and bnc:
            cur = [b for b in bnc if b[0] <= t + 0.5] or bnc[:1]
            t0c, l1, l2 = cur[-1]
            cartel(d, A, t, ftop, [(min(t0c, t), 1e9, l1, l2)])
        for t0, t1, lines in subs:
            if t0 <= t < t1: dibujar_sub(d, S, lines, Wd, fsub); break
        im = Image.alpha_composite(im, lay).convert('RGB')
        pipe.stdin.write(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR).tobytes()); fi += 1
    cap.release(); pipe.stdin.close(); pipe.wait()

    # 3) audio: voz inglesa + cama original
    mus = f'{W}/stems/{n}_cama.wav'
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo_lvl.wav', '-i', mus, '-filter_complex',
         '[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[m];'
         '[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.97[a]', '-map', '[a]', '-t', f'{L:.3f}', f'{tmp}/mix.wav'])
    outp = f'{OUT}/{A["out"]}'
    run([FF, '-v', 'error', '-y', '-i', silent, '-i', f'{tmp}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', outp])
    print(f'[{n}] LISTO -> {outp} ({dur(outp):.2f}s)')

if __name__ == '__main__':
    for n in sys.argv[1:]: main(n)
