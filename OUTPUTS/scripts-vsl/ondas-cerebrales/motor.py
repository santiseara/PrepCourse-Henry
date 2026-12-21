"""Motor de edición Onda Cerebral EN.
Base (render de HeyGen o b-roll del original re-sincronizado) + b-roll del original
mapeado por posición de texto ES->EN + gráficos en inglés + subtítulos.
"""
import cv2, numpy as np, json, subprocess, re, difflib, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 720, 1280, 30
T = os.path.expanduser('~/Desktop/ondas-cerebrales/.taller')
MONT = os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')
MONTS = os.path.expanduser('~/Library/Fonts/Montserrat-SemiBold.ttf')
IMPACT = '/System/Library/Fonts/Supplemental/Impact.ttf'
YEL = (255, 230, 0)

PAL = json.load(open(f'{T}/ed/palabras.json'))
if os.path.exists(f'{T}/ed/palabras2.json'): PAL.update(json.load(open(f'{T}/ed/palabras2.json')))


# ---------------------------------------------------------------- lectura
class Reader:
    def __init__(s, path):
        s.cap = cv2.VideoCapture(path); s.fps = s.cap.get(5); s.n = int(s.cap.get(7))
        s.idx = -1; s.fr = None

    def get(s, t):
        i = min(s.n - 1, max(0, int(t * s.fps)))
        if i == s.idx and s.fr is not None: return s.fr
        if i < s.idx or i > s.idx + 90:
            s.cap.set(1, i); s.idx = i - 1
        while s.idx < i:
            ok, f = s.cap.read()
            if not ok: s.idx = i; break
            s.idx += 1
            if f.shape[:2] != (H, W): f = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA)
            s.fr = f
        return s.fr


# ---------------------------------------------------------------- palabras
def norm(w): return re.sub(r"[^a-z0-9áéíóúñü]", "", w.lower())


def script_words(txt_path, wh):
    """Palabras del guion con los tiempos de whisper (alineadas)."""
    txt = open(txt_path).read().split()
    a = [norm(w) for w in txt]; b = [norm(x[2]) for x in wh]
    tt = [None] * len(txt)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1): tt[i1 + k] = (wh[j1 + k][0], wh[j1 + k][1])
        elif op == 'replace':
            t0, t1 = wh[j1][0], wh[j2 - 1][1]; n = i2 - i1
            for k in range(n): tt[i1 + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
    known = [i for i, x in enumerate(tt) if x]
    for i in range(len(tt)):
        if tt[i] is None:
            p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
            if p is None: tt[i] = (tt[q][0], tt[q][0])
            elif q is None: tt[i] = (tt[p][1], tt[p][1] + 0.3)
            else:
                f = (i - p) / (q - p); s = tt[p][1] + (tt[q][0] - tt[p][1]) * f
                tt[i] = (s, s + 0.2)
    # whisper estira el inicio de la primera palabra: acotar
    out = [[tt[i][0], tt[i][1], txt[i]] for i in range(len(txt))]
    for w in out:
        if w[1] - w[0] > 0.9: w[0] = w[1] - 0.6
    return out


def warp(es, en, es_end, en_end):
    """Devuelve f(t_es)->t_en por posición proporcional de caracteres."""
    def cum(ws):
        c = np.cumsum([0] + [len(w[2]) + 1 for w in ws]).astype(float); return c / c[-1]
    ce, cn = cum(es), cum(en)
    te = np.array([0.0] + [w[0] for w in es[1:]] + [es[-1][1]])
    tn = np.array([0.0] + [w[0] for w in en[1:]] + [en[-1][1]])
    te[0] = es[0][0]; tn[0] = en[0][0]
    # puntos de anclaje (tiempo, posición) + extremos
    xe = np.concatenate([[0], te, [es_end]]); pe = np.concatenate([[0], ce, [1]])
    xn = np.concatenate([[0], tn, [en_end]]); pn = np.concatenate([[0], cn, [1]])
    xe = np.maximum.accumulate(xe); xn = np.maximum.accumulate(xn)
    def f(t):
        p = np.interp(t, xe, pe)
        return float(np.interp(p, pn, xn))
    return f


# ---------------------------------------------------------------- gráficos
def font(path, size): return ImageFont.truetype(path, size)


def rgba(img): return np.array(img)


def caja_texto(lines, fnt, fg=(255, 255, 255), bg=(0, 0, 0, 255), padx=18, pady=8, radius=0,
               width=None, gap=4, align='center'):
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    sizes = [tmp.textbbox((0, 0), l, font=fnt) for l in lines]
    lw = [b[2] - b[0] for b in sizes]; asc, desc = fnt.getmetrics(); lh = asc + desc
    w = width or (max(lw) + 2 * padx); h = len(lines) * lh + (len(lines) - 1) * gap + 2 * pady
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if bg: d.rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=bg)
    y = pady
    for l, b, x in zip(lines, sizes, lw):
        xx = (w - x) // 2 - b[0] if align == 'center' else padx
        d.text((xx, y), l, font=fnt, fill=fg); y += lh + gap
    return rgba(im)


def texto_borde(parts, fnt, stroke=4, shadow=True):
    """parts = [(texto, color)] en una línea, con borde negro."""
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    full = ''.join(p for p, _ in parts)
    b = tmp.textbbox((0, 0), full, font=fnt, stroke_width=stroke)
    w, h = b[2] - b[0] + 12, b[3] - b[1] + 14
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = 6 - b[0]; y = 6 - b[1]
    for p, c in parts:
        if shadow: d.text((x + 2, y + 3), p, font=fnt, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
        d.text((x, y), p, font=fnt, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0))
        x += tmp.textlength(p, font=fnt)
    return rgba(im)


def pegar(frame, ov, x, y, alpha=1.0):
    h, w = ov.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (o[:, :, 3:4].astype(np.float32) / 255.0) * alpha
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (roi * (1 - a) + o[:, :, 2::-1].astype(np.float32) * a).astype(np.uint8)


def demo_pill(txt='DEMO · AI CHARACTER'):
    return caja_texto([txt], font(MONTS, 17), bg=(20, 20, 20, 210), padx=10, pady=5, radius=8)


# ---------------------------------------------------------------- subtítulos
VIEJO = False


def chunks(words, n=2, maxc=18):
    out = []; cur = []
    for w in words:
        cur.append(w)
        txt = ' '.join(x[2] for x in cur)
        if len(cur) >= n or re.search(r'[.,?!:;]$', w[2]) or len(txt) > maxc:
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for i, c in enumerate(out):
        t0 = c[0][0]; t1 = out[i + 1][0][0] if i + 1 < len(out) else c[-1][1] + 0.4
        t1 = min(t1, c[-1][1] + 0.6)
        res.append((t0, max(t1, t0 + 0.15), [x[2] for x in c]))
    if VIEJO: return res
    # sin encimarse: cada uno arranca al menos 0,1 s después del anterior y termina donde empieza el que sigue
    st = [r[0] for r in res]
    for i in range(1, len(st)): st[i] = max(st[i], st[i - 1] + 0.1)
    return [(st[i], min(max(r[1], st[i] + 0.1), st[i + 1] if i + 1 < len(res) else 1e9), r[2]) for i, r in enumerate(res)]


def limpio(w): return re.sub(r'[.,;:!?"“”]', '', w)


def render_sub(words, estilo):
    if estilo == 'caja':  # negro con amarillo, minúscula
        t = ' '.join(limpio(w) for w in words).lower()
        return caja_texto([t], font(MONT, 30), fg=YEL, bg=(0, 0, 0, 255), padx=12, pady=6, radius=6)
    if estilo in ('mayus', 'cian', 'blanco'):
        ws = [limpio(w) for w in words]
        k = max(range(len(ws)), key=lambda i: len(ws[i])) if len(ws) > 1 else -1
        col = YEL if estilo == 'mayus' else (0, 220, 255)
        if estilo == 'blanco': k = -1
        up = estilo == 'mayus'
        parts = []
        for i, w in enumerate(ws):
            parts.append(((w.upper() if up else w.lower()) + (' ' if i < len(ws) - 1 else ''),
                          col if i == k else (255, 255, 255)))
        return texto_borde(parts, font(MONT, 38 if up else 32), stroke=4 if up else 3)
    raise ValueError(estilo)


# ---------------------------------------------------------------- tapar subs de ellos
def tapar_amarillo(fr, y0, y1=H):
    reg = fr[y0:y1]
    b, g, r = reg[:, :, 0].astype(int), reg[:, :, 1].astype(int), reg[:, :, 2].astype(int)
    m = ((r > 170) & (g > 150) & (b < 120) & (r - b > 90)).astype(np.uint8)
    if m.sum() < 40: return
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    rows = {}
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 6 <= h <= 48 and w <= 60 and a >= 8:
            rows.setdefault((y + h // 2) // 30, []).append((x, y, w, h))
    for k, cs in rows.items():
        if len(cs) < 3: continue
        x0 = min(c[0] for c in cs) - 28; x1 = max(c[0] + c[2] for c in cs) + 28
        yy0 = min(c[1] for c in cs) - 22; yy1 = max(c[1] + c[3] for c in cs) + 22
        x0, yy0 = max(0, x0), max(0, yy0); x1, yy1 = min(W, x1), min(reg.shape[0], yy1)
        gr = reg.max(axis=2).astype(np.float32)
        def dark(v): return v.size == 0 or np.percentile(v, 70) < 70
        for _ in range(40):
            moved = False
            if x0 > 0 and dark(gr[yy0:yy1, x0 - 1]): x0 -= 2; moved = True
            if x1 < W - 1 and dark(gr[yy0:yy1, x1]): x1 += 2; moved = True
            if yy0 > 0 and dark(gr[yy0 - 1, x0:x1]): yy0 -= 2; moved = True
            if yy1 < reg.shape[0] - 1 and dark(gr[yy1, x0:x1]): yy1 += 2; moved = True
            if not moved: break
        x0, yy0 = max(0, x0 - 4), max(0, yy0 - 4); x1, yy1 = min(W, x1 + 4), min(reg.shape[0], yy1 + 4)
        m2 = np.zeros(reg.shape[:2], np.uint8); m2[yy0:yy1, x0:x1] = 255
        if yy0 < 12:  # caja cortada por el borde de la división
            loose = ((r > 110) & (g > 100) & (b < 120) & (r - b > 45)).astype(np.uint8) * 255
            loose[yy1 + 30:] = 0
            m2 |= cv2.dilate(loose, np.ones((9, 9), np.uint8), 2)
            m2[0:yy1, x0:x1] = 255
        py0, py1 = max(0, yy0 - 30), min(reg.shape[0], yy1 + 30); px0, px1 = max(0, x0 - 30), min(W, x1 + 30)
        sub = cv2.inpaint(reg[py0:py1, px0:px1].copy(), m2[py0:py1, px0:px1], 7, cv2.INPAINT_TELEA)
        sub[yy0 - py0:yy1 - py0, x0 - px0:x1 - px0] = cv2.GaussianBlur(sub, (0, 0), 6)[yy0 - py0:yy1 - py0, x0 - px0:x1 - px0]
        reg[py0:py1, px0:px1] = sub


def tapar_blanco(fr, y0, y1):
    """Inpaint de texto blanco (subs sin caja) en una banda."""
    reg = fr[y0:y1]
    m = (reg.min(axis=2) > 205).astype(np.uint8) * 255
    if m.sum() < 255 * 30: return
    m = cv2.dilate(m, np.ones((5, 5), np.uint8), 2)
    fr[y0:y1] = cv2.inpaint(reg, m, 3, cv2.INPAINT_TELEA)


# ---------------------------------------------------------------- render
def render(cfg, out_path, preview=None):
    """cfg:
      dur, audio (ruta), base: [(t0,t1, Reader|callable, src_t0, src_t1)] tramos de video base
      inserts: [(t0,t1, Reader, s0, s1, y0, tapar)]  b-roll en la parte de abajo
      overlays: [(t0,t1, img, x, y)]
      subs: [(t0,t1,img,y_center)]
      post: callable(frame,t) opcional
    """
    dur = cfg['dur']; nfr = int(round(dur * FPS))
    frames = range(nfr) if preview is None else [int(t * FPS) for t in preview]
    if preview is None:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
               '-i', '-', '-i', cfg['audio'], '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium',
               '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', f'{dur:.3f}',
               '-movflags', '+faststart', out_path]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    shots = []
    for fi in frames:
        t = fi / FPS
        fr = None
        for b0, b1, rd, s0, s1 in cfg['base']:
            if b0 <= t < b1 or (t >= b1 and (b0, b1) == cfg['base'][-1][:2]):
                st = s0 + (min(t, b1) - b0) / max(1e-6, b1 - b0) * (s1 - s0)
                fr = rd(st) if callable(rd) else rd.get(st).copy(); break
        if fr is None: fr = np.zeros((H, W, 3), np.uint8)
        for i0, i1, rd, s0, s1, y0, tap in cfg.get('inserts', []):
            if i0 <= t < i1:
                st = s0 + (t - i0) / max(1e-6, i1 - i0) * (s1 - s0)
                src = rd.get(st)
                if y0 == 640 and cfg.get('zoomtop'):
                    off = cfg['zoomtop']; hh = H - y0 - off; ww = int(W * hh / (H - y0)); xx = (W - ww) // 2
                    fr[y0:] = cv2.resize(src[y0 + off:, xx:xx + ww], (W, H - y0), interpolation=cv2.INTER_LINEAR)
                else:
                    fr[y0:] = src[y0:]
                if tap: tap(fr, y0)
        for o0, o1, img, x, y in cfg.get('overlays', []):
            if o0 <= t < o1:
                pegar(fr, img(t) if callable(img) else img, x if not callable(x) else x(t), y)
        if cfg.get('post'): cfg['post'](fr, t)
        for s0, s1, img, yc in cfg.get('subs', []):
            if s0 <= t < s1:
                pegar(fr, img, (W - img.shape[1]) // 2, int(yc - img.shape[0] / 2))
        if preview is None: p.stdin.write(fr.tobytes())
        else: shots.append(fr)
    if preview is None:
        p.stdin.close(); p.wait()
    return shots


def hoja(shots, path, scale=0.3):
    sm = [cv2.resize(s, (int(W * scale), int(H * scale))) for s in shots]
    cv2.imwrite(path, np.hstack(sm), [cv2.IMWRITE_JPEG_QUALITY, 85])


def segmentar(n, umbral=15):
    """Tramos del original: [(t0,t1,'S'|'F', y)] a partir de ed/ins_n.json"""
    d = json.load(open(f'{T}/ed/ins_{n}.json'))['rows']
    segs = []
    for t, y, s, m in d:
        lab = 'F' if s <= umbral else ('Sa' if y < 620 else 'S')
        if segs and segs[-1][2] == lab: segs[-1][1] = t + 0.1; segs[-1][3].append(y)
        else: segs.append([t, t + 0.1, lab, [y]])
    # absorber tramos de <0.35s
    out = []
    for s in segs:
        if out and s[1] - s[0] < 0.35: out[-1][1] = s[1]; out[-1][3] += s[3]; continue
        if out and out[-1][2] == s[2]: out[-1][1] = s[1]; out[-1][3] += s[3]; continue
        out.append(s)
    return [(a, b, l, int(np.median(ys))) for a, b, l, ys in out]


def broll_runs(n, t_from=0, gap=0.6, minlen=0.5):
    """Tramos con división a ~640 (b-roll abajo), tolerando parpadeos."""
    d = json.load(open(f'{T}/ed/ins_{n}.json'))['rows']
    hits = [t for t, y, s, m in d if s > 15 and t >= t_from and (630 <= y <= 650 or 700 <= y <= 760)]
    split = [t for t, y, s, m in d if s > 15 and t >= t_from and 630 <= y <= 650]
    runs = []
    for t in hits:
        if runs and t - runs[-1][1] <= gap: runs[-1][1] = t + 0.1
        else: runs.append([t, t + 0.1])
    # cada run tiene que contener divisiones reales a 640
    out = []
    for a, b in runs:
        ss = [t for t in split if a <= t <= b]
        if len(ss) < 3: continue
        a, b = min(ss), max(ss) + 0.1
        if b - a >= minlen: out.append((a, b))
    return out


def tapar_blanco(fr, y0, y1):
    """Texto blanco con borde negro (sin caja): componentes tipo letra en fila -> inpaint del rectángulo."""
    reg = fr[y0:y1]
    m = (reg.min(axis=2) > 200).astype(np.uint8)
    if m.sum() < 30: return
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    rows = {}
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 8 <= h <= 46 and w <= 70 and a >= 10:
            rows.setdefault((y + h // 2) // 34, []).append((x, y, w, h))
    mask = np.zeros(reg.shape[:2], np.uint8)
    for k, cs in rows.items():
        if len(cs) < 3: continue
        cs.sort()
        # agrupar letras contiguas (palabras de una misma línea)
        x0 = cs[0][0]; x1 = max(c[0] + c[2] for c in cs)
        yy0 = min(c[1] for c in cs); yy1 = max(c[1] + c[3] for c in cs)
        mask[max(0, yy0 - 12):yy1 + 12, max(0, x0 - 14):min(W, x1 + 14)] = 255
    if mask.any():
        fr[y0:y1] = cv2.inpaint(reg, mask, 9, cv2.INPAINT_TELEA)
        sm = cv2.GaussianBlur(fr[y0:y1], (0, 0), 5)
        mm = (cv2.GaussianBlur(mask, (0, 0), 4).astype(np.float32) / 255)[:, :, None]
        fr[y0:y1] = (fr[y0:y1] * (1 - mm) + sm * mm).astype(np.uint8)
