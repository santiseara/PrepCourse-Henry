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
 'A1': dict(src='A1.mp4', subs=(812, 934), cy=872, fs=50, maxw=640,
            top=(336, 466), tcy=(378, 428), tfs=44,
            carteles=[(2.23, 10.17, 'Crée tes tableaux électriques', '+200 composants'),
                      (10.17, 20.13, 'Guide du simulateur', 'offert')],
            logos=[], out='28-11 - 2 Regarde ça (FR).mp4'),
 'A2': dict(src='A2.mp4', subs=(766, 964), cy=862, fs=56, maxw=640,
            top=(276, 478), tcy=(372, 422), tfs=44,
            carteles=[(3.07, 10.23, 'Crée tes tableaux électriques', '+200 composants'),
                      (10.23, 26.30, 'Guide du simulateur', 'offert')],
            logos=[(48, 1160, 214, 1224, 25.2, 99)], out='28-11 - 1 Sin AutoCAD (FR).mp4'),
 'A3': dict(src='A3.mp4', subs=(862, 1030), mask='wy', estilo='caps', cy=945, fs=50, maxw=480, maxpal=3, maxlin=1,
            rects=[(30, 162, 690, 252, 0, 99)],
            barra=dict(t0=0, t1=99, cy=207, fs=40, partes=[('Ton tableau en ', 0), ('15', 1), (' minutes', 0)]),
            placas=[(72, 776, 436, 842, 17.4, 19.15, 'Paiement unique', 'pill', 36, 16),
                    (128, 856, 380, 922, 17.8, 19.15, 'Pour toujours', 'pill', 36, 16),
                    (54, 808, 453, 872, 19.2, 99, 'Découvre Quadro Studio', 'btn', 34, 14)],
            out='28-11 - 3 Un clic (FR).mp4'),
 'A4': dict(src='A4.mp4', subs=(900, 1030), mask='wy', estilo='caps', cy=945, fs=50, maxw=480, maxpal=3, maxlin=1,
            rects=[(150, 165, 590, 255, 10.6, 99)],
            barra=dict(t0=10.7, t1=99, cy=210, fs=46, partes=[('Quadro ', 0), ('Studio', 1)]),
            placas=[(148, 805, 573, 872, 11.1, 99, 'Découvre Quadro Studio', 'btn', 34, 14)],
            out='28-11 - 4 Électricien (FR).mp4'),
 'A5': dict(src='A5.mp4', subs=(888, 1018), cy=955, fs=44, maxw=600,
            rects=[(0, 150, 720, 278, 0, 99)],
            placas=[(330, 168, 390, 196, 0, 4.23, 'LE SCHÉMA UNIFILAIRE', 'pill', 26, 14),
                    (360, 248, 360, 248, 0, 4.23, 'en 3 étapes', 'none', 34),
                    (330, 168, 390, 196, 4.23, 9.53, 'ÉTAPE 1/3', 'pill', 26, 14),
                    (360, 248, 360, 248, 4.23, 9.53, 'Les appareils sur le rail DIN', 'none', 34),
                    (330, 168, 390, 196, 9.53, 11.7, 'ÉTAPE 2/3', 'pill', 26, 14),
                    (360, 248, 360, 248, 9.53, 11.7, 'Les étiquettes des circuits', 'none', 34),
                    (330, 168, 390, 196, 11.7, 16.93, 'ÉTAPE 3/3', 'pill', 26, 14),
                    (360, 248, 360, 248, 11.7, 16.93, "L'unifilaire est déjà prêt", 'none', 34),
                    (330, 168, 390, 196, 16.93, 19.27, 'UN CIRCUIT CHANGE ?', 'pill', 26, 14),
                    (360, 248, 360, 248, 16.93, 19.27, 'Le schéma se met à jour', 'none', 34),
                    (330, 168, 390, 196, 19.27, 22.8, 'EXPORT PDF', 'pill', 26, 14),
                    (360, 248, 360, 248, 19.27, 22.8, "Et tu l'envoies au client", 'none', 34),
                    (330, 168, 390, 196, 22.8, 24.87, 'PAIEMENT UNIQUE', 'pill', 26, 14),
                    (360, 248, 360, 248, 22.8, 24.87, "Tu l'utilises pour toujours", 'none', 34),
                    (330, 168, 390, 196, 24.87, 99, 'QUADRO STUDIO', 'pill', 26, 14),
                    (360, 248, 360, 248, 24.87, 99, 'Clique sur le bouton', 'none', 34)],
            out='28-11 - 5 Trois étapes (FR).mp4'),
 'A6': dict(src='A6.mp4', estilo='caja', fs=36, maxw=430, maxpal=5, maxlin=2, cy=900,
            tarjeta=dict(rect=(73, 167, 646, 426), titulo='QUADRO STUDIO', precio='23 €',
                         banda='paiement unique · pour toujours', y_tit=205, y_pre=312, y_ban=395,
                         fs_tit=26, fs_pre=112, fs_ban=24),
            tapar=[dict(tipo='fijo', y0=700, y1=820, crit='green', estilo='green', fs=29, cy=756, rad=24,
                        textos=[(0, 3.87, '✓ Appli pour concevoir tes tableaux'), (3.87, 9.77, '✓ +200 composants réalistes'),
                                (9.77, 15.03, '✓ Unifilaire et nomenclature auto'), (15.03, 18.33, '✓ PDF à envoyer sur WhatsApp'),
                                (18.33, 23.23, '✓ Guide simulateur + guides offerts'), (23.23, 27.60, '✓ Garantie 30 jours'),
                                (27.60, 99, '✓ Accès immédiat')]),
                   dict(tipo='subs', y0=830, y1=1000, crit='black', estilo='black', fs=36, cy=900, rad=10)],
            out='28-11 - 6 Vingt-trois euros (FR).mp4'),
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
def mascara(band, modo='yellow'):
    """Letra amarilla (o blanca+amarilla con modo 'wy') con borde negro cerca.
    En modo 'yellow' el blanco NO entra: la app tiene fondo blanco."""
    b, g, r = band[..., 0].astype(int), band[..., 1].astype(int), band[..., 2].astype(int)
    yel = ((r > 175) & (g > 150) & (b < 130))
    if modo == 'wy': yel = yel | ((b > 215) & (g > 215) & (r > 215))
    yel = yel.astype(np.uint8)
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

def bloques(vw, font, maxw, maxpal=7, maxlin=3):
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
        while any(len(wrap([y[2] for y in c[i*len(c)//k:(i+1)*len(c)//k]])) > maxlin or
                  (i+1)*len(c)//k - i*len(c)//k > maxpal for i in range(k)): k += 1
        out += [c[i*len(c)//k:(i+1)*len(c)//k] for i in range(k)]
    # una palabrita sola ("tu", "et", "le") no queda sola en pantalla: se pega al bloque siguiente
    k = 0
    while k < len(out) - 1:
        if len(out[k]) == 1 and len(re.sub(r'[^\w]', '', out[k][0][2])) <= 3 and not re.search(r'[.,!?:;]$', out[k][0][2]):
            out[k+1] = out[k] + out[k+1]; del out[k]
        else: k += 1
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

ESTILOS = {   # fondo, texto
    'pill': ((250, 204, 21), (17, 17, 17)),
    'btn':  ((30, 108, 255), (255, 255, 255)),
    'navy': ((13, 24, 48), (255, 255, 255)),
    'white': ((255, 255, 255), (17, 17, 17)),
    'green': ((34, 160, 70), (255, 255, 255)),
    'black': ((15, 15, 15), (255, 255, 255)),
    'none':  ((0, 0, 0), (255, 255, 255)),
}
def tilde(d, x, cy, h, col=(255, 255, 255, 255)):
    d.line([(x, cy), (x+h*0.35, cy+h*0.35), (x+h*0.95, cy-h*0.45)], fill=col, width=max(3, int(h*0.2)), joint='curve')

def bbox_color(f, y0, y1, crit, minpx=600):
    b, g, r = [f[y0:y1, :, i].astype(int) for i in range(3)]
    m = ((b < 45) & (g < 45) & (r < 45)) if crit == 'black' else ((g > 120) & (r < 90) & (b < 110))
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n < 2: return None
    i = 1 + int(np.argmax(st[1:, 4]))
    if st[i, 4] < minpx: return None
    x, y, w, h = st[i, :4]
    return (x, y + y0, x + w, y + h + y0)

def tapar(d, A, t, f, subs, font):
    """Placas que se tapan cuadro a cuadro: la caja nueva = union de la original detectada y el texto nuevo."""
    for T in A.get('tapar', []):
        ob = bbox_color(f, T['y0'], T['y1'], T['crit'])
        if T['tipo'] == 'subs':
            act = [x for x in subs if x[0] <= t < x[1]]
            if not act and ob is None: continue
            if not act: act = [min(subs, key=lambda x: min(abs(x[0]-t), abs(x[1]-t)))]
            lines = act[0][2]
        else:
            lines = [tx for t0, t1, tx in T['textos'] if t0 <= t < t1]
            if not lines: continue
        fnt = ImageFont.truetype(FONT, T['fs']); lh = int(T['fs']*1.2)
        chk = lines[0].startswith('✓')
        if chk: lines = [lines[0][1:].strip()]
        extra = int(T['fs']*1.1) if chk else 0
        tw = max(d.textlength(l, font=fnt) for l in lines) + extra + 2*int(T['fs']*0.55)
        th = lh*len(lines) + int(T['fs']*0.45)
        cx, cy = 360, T['cy'] if ob is None else (ob[1]+ob[3])/2
        bx0, bx1 = cx-tw/2, cx+tw/2; by0, by1 = cy-th/2, cy+th/2
        if ob is not None:
            bx0, by0, bx1, by1 = min(bx0, ob[0]-3), min(by0, ob[1]-3), max(bx1, ob[2]+3), max(by1, ob[3]+3)
        fondo, tinta = ESTILOS[T['estilo']]
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=T.get('rad', 14), fill=fondo+(255,))
        cy = (by0+by1)/2
        for k, l in enumerate(lines):
            yk = cy - lh*(len(lines)-1)/2 + k*lh
            if chk:
                w = d.textlength(l, font=fnt) + extra; x = (bx0+bx1)/2 - w/2
                tilde(d, x, yk, T['fs']*0.8); d.text((x+extra, yk), l, font=fnt, anchor='lm', fill=tinta+(255,))
            else:
                d.text(((bx0+bx1)/2, yk), l, font=fnt, anchor='mm', fill=tinta+(255,))

def tarjeta(d, A, t):
    C = A.get('tarjeta')
    if not C: return
    x0, y0, x1, y1 = C['rect']
    d.rounded_rectangle([x0-2, y0-2, x1+2, y1+2], radius=22, fill=(255, 255, 255, 255))
    cx = (x0+x1)/2
    d.text((cx, C['y_tit']), C['titulo'], font=ImageFont.truetype(FONT, C['fs_tit']), anchor='mm', fill=(17, 17, 17, 255))
    d.text((cx, C['y_pre']), C['precio'], font=ImageFont.truetype(FONT, C['fs_pre']), anchor='mm', fill=(17, 17, 17, 255))
    fb = ImageFont.truetype(FONT, C['fs_ban']); w = d.textlength(C['banda'], font=fb)
    d.rounded_rectangle([cx-w/2-12, C['y_ban']-C['fs_ban']*0.75, cx+w/2+12, C['y_ban']+C['fs_ban']*0.75], radius=10, fill=(250, 204, 21, 255))
    d.text((cx, C['y_ban']), C['banda'], font=fb, anchor='mm', fill=(17, 17, 17, 255))
def placas(d, A, t):
    """Placa solida nueva encima de la original: la caja cubre SIEMPRE el rectangulo original."""
    for p in A.get('placas', []):
        x0, y0, x1, y1, t0, t1, txt, est, fs = p[:9]
        if not (t0 <= t < t1): continue
        rad = p[9] if len(p) > 9 else 18
        fondo, tinta = ESTILOS[est]
        font = ImageFont.truetype(FONT, fs)
        lines = txt.split('\n'); lh = int(fs*1.18)
        tw = max(d.textlength(l, font=font) for l in lines) + 2*int(fs*0.6)
        th = lh*len(lines) + int(fs*0.5)
        cx, cy = (x0+x1)/2, (y0+y1)/2
        bx0, bx1 = min(x0, cx-tw/2), max(x1, cx+tw/2); by0, by1 = min(y0, cy-th/2), max(y1, cy+th/2)
        if est != 'none':
            d.rounded_rectangle([bx0, by0, bx1, by1], radius=rad, fill=fondo+(255,))
        for k, l in enumerate(lines):
            d.text((cx, cy - lh*(len(lines)-1)/2 + k*lh), l, font=font, anchor='mm', fill=tinta+(255,))

def barra(d, A, t):
    """Titular fijo con un numero en caja amarilla: [('Ton tableau en ', 0), ('15', 1), (' minutes', 0)]."""
    B = A.get('barra')
    if not B or not (B['t0'] <= t < B['t1']): return
    font = ImageFont.truetype(FONT, B['fs'])
    tot = sum(d.textlength(tx, font=font) for tx, _ in B['partes']); x = 360 - tot/2
    for tx, caja in B['partes']:
        w = d.textlength(tx, font=font)
        if caja:
            d.rounded_rectangle([x-6, B['cy']-B['fs']*0.62, x+w+6, B['cy']+B['fs']*0.58], radius=8, fill=(250, 204, 21, 255))
            d.text((x, B['cy']), tx, font=font, anchor='lm', fill=(17, 17, 17, 255))
        else:
            d.text((x, B['cy']), tx, font=font, anchor='lm', fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
        x += w

def subs_caps(d, A, t, subs, font, vw):
    """Mayusculas blancas con borde negro y la palabra que suena en amarillo."""
    for t0, t1, lines in subs:
        if not (t0 <= t < t1): continue
        act = None
        for s0, e0, w in vw:
            if s0 - 0.03 <= t < max(e0, s0 + 0.18) and t0 <= s0 < t1: act = w.upper()
        lh = int(A['fs']*1.12); y = A['cy'] - lh*(len(lines)-1)/2
        for k, l in enumerate(lines):
            ws = l.upper().split(); sp = d.textlength(' ', font=font)
            tot = sum(d.textlength(w, font=font) for w in ws) + sp*(len(ws)-1); x = 360 - tot/2
            for w in ws:
                col = YEL if w == act else (255, 255, 255)
                d.text((x+2, y+k*lh+3), w, font=font, anchor='lm', fill=(0, 0, 0, 140), stroke_width=4, stroke_fill=(0, 0, 0, 140))
                d.text((x, y+k*lh), w, font=font, anchor='lm', fill=col+(255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
                x += d.textlength(w, font=font) + sp
        return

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
        for (y0, y1) in [x for x in (A.get('subs'), A.get('top')) if x]:
            m = mascara(f[y0:y1], A.get('mask', 'yellow'))
            if m is not None: f[y0:y1] = borrar(f[y0:y1].copy(), m)
        for x0, y0, x1, y1, t0, t1 in A.get('rects', []):
            if t0 <= t < t1:
                roi = f[y0:y1, x0:x1]; b, g_, r = [roi[..., i].astype(int) for i in range(3)]
                br = ((b > 170) & (g_ > 170) & (r > 170)) | ((r > 180) & (g_ > 150) & (b < 120))
                m = cv2.dilate(br.astype(np.uint8), K3, iterations=3) * 255
                if m.any(): f[y0:y1, x0:x1] = borrar(roi.copy(), m)
        for x0, y0, x1, y1, t0, t1 in A.get('logos', []):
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
    g = max(-9, min(9, vol(f'{W}/stems/{n}.wav') + 1.5 - vol(f'{tmp}/vo.wav')))
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.95', f'{tmp}/vo_lvl.wav'])
    print(f'   VO {d0:.2f}s -> tempo {sp:.3f}, nivel {g:+.1f} dB')

    vw = palabras(n, f'{tmp}/vo_lvl.wav', L)
    fsub = ImageFont.truetype(FONT, A['fs']); ftop = ImageFont.truetype(FONT, A.get('tfs', 40))
    subs = bloques(vw, fsub, A['maxw'], A.get('maxpal', 7), A.get('maxlin', 3))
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
        if A.get('carteles'): cartel(d, A, t, ftop)
        barra(d, A, t)
        placas(d, A, t)
        tarjeta(d, A, t)
        tapar(d, A, t, f, subs, fsub)
        if A.get('estilo') == 'caja':
            pass
        elif A.get('estilo') == 'caps':
            subs_caps(d, A, t, subs, fsub, vw)
        else:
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
    outp = f'{OUT}/{A["out"]}'
    run([FF, '-v', 'error', '-y', '-i', silent, '-i', f'{tmp}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', outp])
    print(f'[{n}] LISTO -> {outp} ({dur(outp):.2f}s)')

if __name__ == '__main__':
    for n in sys.argv[1:]: main(n)
