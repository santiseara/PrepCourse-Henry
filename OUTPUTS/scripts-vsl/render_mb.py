# -*- coding: utf-8 -*-
"""Mini Bible Collection (Hannah Brooks, EN) -> nuestra version EN a US$21.99.
Clona los creativos del ganador con SU b-roll (imagenes IA animadas), sin la avatar:
1) Base: lista de planos (fuente, desde, hasta) anclados a una frase del guion. Cada plano dura lo que
   tarda la voz entre su frase y la siguiente; la fuente se acelera/frena entre 0,65x y 1,6x.
2) Limpieza cuadro a cuadro:
   - familia 'box' (etiquetas rosas #E2197D): NUESTRA etiqueta rosa se dibuja encima con tamano >= la suya.
   - familia 'let' (letras blancas/amarillas/verdes/naranjas con borde negro): se borran solo las letras,
     en la banda de subtitulos de esa fuente (inpaint + blur).
   - cajas negras y cajas amarillas de precio (cualquier fuente): se tapan con nuestra caja del mismo
     estilo y tamano >= la suya; si en ese instante no hay etiqueta nuestra, se borran.
3) Subtitulos nuestros alineados a la voz (Whisper + difflib contra el guion) en el estilo del ad base.
4) Audio: voz (Sulafat, tempo a ~182 ppm) + cama musical de Santiago.
Uso: python3 render_mb.py M1 [M2 ...]"""
import os, re, sys, json, glob, difflib, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

FF = os.path.expanduser('~/bin/ffmpeg')
ROOT = os.path.expanduser('~/Desktop/mini-bible/anuncios')
MAT, W = f'{ROOT}/material', f'{ROOT}/work'
VO = os.environ.get('MB_VO', f'{W}/vo')
CAMA = f'{ROOT}/musica/cama_nastelbom_balanceada.wav'
FX = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts/Montserrat-ExtraBold.ttf'
if not os.path.exists(FX): FX = os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')
PINK, WHI, BLK, YEL, GRN, RED = (226, 25, 125), (255, 255, 255), (0, 0, 0), (255, 214, 0), (46, 214, 92), (214, 32, 40)
TPM = 182.0     # palabras por minuto objetivo de la voz final

# banda de subtitulos de cada fuente de la familia 'let' (px sobre 1280)
FAM = {'r08': ('box', None), 'r27': ('box', None),
       'r04': ('let', (622, 738)), 'r21': ('let', (622, 738)), 'r24': ('let', (622, 738)),
       'r06': ('let', (796, 918)), 'r20': ('let', (796, 918)), 'r22': ('let', (796, 918)),
       'r17': ('let', (560, 722)), 'r09': ('let', (772, 915))}

def src(k): return glob.glob(f'{MAT}/{k}_*.mp4')[0]

# ---------------- configuracion por ad ----------------
# shots: (frase del guion donde arranca, fuente, desde, hasta)
# labels: (frase, hasta_frase|None, segundos, [lineas]) -> lineas: ('$21.99','yel') o ('TEXTO','blk')
# top: (segundos, texto) titular blanco arriba
ADS = {
 'M1': dict(style='box', out='29-11 - 1 Keychain de 15 dolares.mp4', shots=[
    ('a mini bible keychain', 'r08', 0.0, 7.0),
    ('mini bibles are a real hit', 'r08', 7.0, 15.0),
    ('but putting the designs', 'r08', 15.0, 21.0),
    ('and one wrong measurement', 'r08', 21.0, 24.2),
    ('so you go straight', 'r08', 24.2, 28.2),
    ('this collection comes', 'r08', 28.2, 32.2),
    ('heres what you get', 'r08', 32.2, 36.2),
    ('bonus one', 'r08', 36.2, 42.2),
    ('bonus two', 'r08', 42.2, 48.2),
    ('bonus three', 'r08', 48.2, 54.2),
    ('bonus four', 'r08', 54.2, 62.0),
    ('bonuses five and six', 'r08', 62.0, 66.2),
    ('printing and materials', 'r08', 66.2, 72.2),
    ('and bonuses seven', 'r08', 72.2, 78.2),
    ('so everything you make', 'r08', 78.2, 81.2),
    ('all of this', 'r08', 81.2, 87.2),
    ('today for just', 'r08', 87.2, 90.2),
    ('tap the button', 'r08', 90.2, 94.0)],
  labels=[('a mini bible keychain', 'mini bibles are a real hit', 0, [('I MAKE MINE AT HOME', 'blk')]),
          ('print cut assemble', None, 3.0, [('PRINT • CUT • ASSEMBLE • SELL', 'blk')]),
          ('with a commercial license', None, 3.2, [('COMMERCIAL LICENSE INCLUDED', 'blk')]),
          ('today for just', 'tap the button', 0, [('$21.99', 'yel'), ('LIFETIME ACCESS', 'blk')]),
          ('tap the button', None, 9, [('TAP THE BUTTON', 'blk'), ('GET YOUR COLLECTION', 'blk')])]),

 'M2': dict(style='caps', hl=YEL, cy=857, out='29-11 - 2 Pocos domingos antes de Navidad.mp4', shots=[
    ('there are only', 'r04', 36.2, 42.0),
    ('mini bibles are one', 'r20', 9.0, 12.0),
    ('and thats exactly why', 'r06', 4.0, 7.0),
    ('you dont need a big', 'r20', 12.0, 14.0),
    ('just pick one', 'r20', 25.0, 28.0),
    ('make a few samples', 'r20', 17.0, 19.0),
    ('when an order comes', 'r20', 19.0, 21.0),
    ('you print only', 'r20', 21.0, 22.0),
    ('and little by little', 'r20', 22.0, 25.0),
    ('this collection gives', 'r20', 28.0, 31.0),
    ('plus promise boxes', 'r20', 31.0, 32.0),
    ('prayer booklets', 'r20', 32.0, 35.0),
    ('it comes with', 'r20', 35.0, 37.0),
    ('sellready kit', 'r20', 37.0, 41.0),
    ('and the stepbystep', 'r20', 41.0, 44.0),
    ('plus you risk', 'r17', 38.0, 44.0),
    ('tap the button', 'r20', 50.0, 50.95),
    ('see everything', 'r06', 4.0, 7.0),
    ('and start turning', 'r04', 36.2, 42.0)],
  labels=[('make a few samples', 'when an order comes', 0, [('START WITH 2 SAMPLES', 'blk')]),
          ('you print only', 'this collection gives', 0, [('PRINT ONLY WHAT YOU SELL', 'blk')]),
          ('with a commercial license', 'and the stepbystep', 0, [('COMMERCIAL LICENSE INCLUDED', 'blk')]),
          ('plus you risk', 'tap the button', 0, [('7-DAY GUARANTEE', 'blk')]),
          ('tap the button', None, 12, [('$21.99', 'yel'), ('TAP THE BUTTON BELOW', 'blk')])]),

 'M3': dict(style='caps', hl=YEL, cy=845, out='29-11 - 3 Bazar de la iglesia.mp4',
  top=(3.4, 'MINI BIBLES TO SELL AT THE CHURCH BAZAAR'), shots=[
    ('tiny mini bibles', 'r20', 9.0, 12.0),
    ('yes real little', 'r04', 16.6, 20.3),
    ('all you need', 'r04', 0.0, 7.0),
    ('open the file', 'r09', 12.0, 14.0),
    ('and print just', 'r09', 14.0, 16.0),
    ('cut along the lines', 'r09', 16.0, 17.6),
    ('punch the little', 'r04', 15.0, 16.6),
    ('slide in the rings', 'r09', 19.0, 21.2),
    ('and add a keychain', 'r04', 16.6, 19.0),
    ('and look how', 'r04', 19.0, 20.3),
    ('each one costs', 'r06', 4.0, 7.0),
    ('last sunday', 'r20', 9.0, 12.0),
    ('the files i use', 'r20', 28.0, 31.0),
    ('commercial license', 'r20', 35.0, 37.0),
    ('theyre in the link', 'r04', 36.2, 42.0)],
  labels=[('and im selling', None, 3.2, [('$5 – $10 EACH', 'yel')]),
          ('with a commercial license', 'theyre in the link', 0, [('COMMERCIAL LICENSE INCLUDED', 'blk')]),
          ('theyre in the link', None, 12, [('$21.99', 'yel'), ('TAP THE LINK BELOW', 'blk')])]),

 'M4': dict(style='box', out='29-11 - 4 Tengo 68 y vendi 40.mp4',
  top=(4.0, "I'M 68 AND I SOLD 40 OF THESE"), shots=[
    ('im sixtyeight', 'r27', 5.2, 10.0),
    ('you dont need any', 'r27', 10.0, 13.2),
    ('the covers and inside', 'r08', 2.0, 7.0),
    ('mini bibles as keychains', 'r27', 13.2, 23.0),
    ('but putting the designs', 'r27', 23.0, 29.0),
    ('is a lot of work', 'r27', 29.0, 34.0),
    ('so you go straight', 'r27', 34.0, 38.0),
    ('you get eighty', 'r27', 42.0, 46.0),
    ('more than sixty gift', 'r27', 46.0, 53.0),
    ('more than twenty', 'r27', 53.0, 59.0),
    ('more than three hundred', 'r27', 59.0, 64.0),
    ('the illustrated assembly', 'r27', 72.0, 78.0),
    ('and the sellready kit', 'r27', 83.0, 90.0),
    ('suggested prices', 'r27', 64.0, 72.0),
    ('all of this', 'r27', 93.0, 98.0),
    ('for just twentyone', 'r27', 98.0, 101.0),
    ('if i could', 'r27', 38.0, 42.0),
    ('tap the button', 'r27', 101.0, 106.3)],
  labels=[('im sixtyeight', 'mini bibles as keychains', 0, [('NO DESIGN SKILLS NEEDED', 'blk')]),
          ('print cut assemble', None, 3.0, [('PRINT • CUT • ASSEMBLE • SELL', 'blk')]),
          ('with a commercial license', None, 3.0, [('COMMERCIAL LICENSE INCLUDED', 'blk')]),
          ('for just twentyone', 'if i could', 0, [('$21.99', 'yel'), ('LIFETIME ACCESS', 'blk')]),
          ('tap the button', None, 9, [('TAP THE BUTTON', 'blk'), ('GET YOUR COLLECTION', 'blk')])]),

 'M5': dict(style='caps', hl=YEL, cy=678, out='29-11 - 5 Pedido de 40 mini Biblias.mp4',
  top=(3.6, 'ORDER: 40 MINI BIBLES × $5'), shots=[
    ('a lady from', 'r04', 0.0, 2.4),
    ('so tonight', 'r04', 2.4, 7.0),
    ('im using this', 'r04', 7.0, 9.0),
    ('so i picked', 'r04', 9.0, 11.0),
    ('then i cut', 'r04', 11.0, 15.0),
    ('next i punched', 'r04', 15.0, 16.6),
    ('two little rings', 'r04', 16.6, 19.0),
    ('look how cute', 'r04', 19.0, 20.3),
    ('i found these', 'r04', 23.0, 25.2),
    ('so one mini', 'r04', 25.2, 27.2),
    ('then i printed', 'r04', 27.2, 29.4),
    ('punched a corner', 'r04', 29.4, 33.0),
    ('and i just kept', 'r04', 33.0, 36.2),
    ('forty mini bibles ready', 'r04', 36.2, 39.0),
    ('thats two hundred', 'r04', 39.0, 42.0),
    ('everything i printed', 'r04', 7.0, 11.0)],
  labels=[('thats two hundred', 'everything i printed', 0, [('$200 ORDER • $40 IN MATERIALS', 'blk')]),
          ('and its only', None, 10, [('$21.99', 'yel'), ('LINK BELOW', 'blk')])]),

 'M6': dict(style='caps', hl=GRN, cy=624, out='29-11 - 6 Que papel uso.mp4', shots=[
    ('what paper', 'r17', 0.0, 4.0),
    ('how do i cut', 'r17', 4.0, 7.0),
    ('and whos going', 'r20', 9.0, 12.0),
    ('if these questions', 'r17', 23.0, 28.0),
    ('in this collection', 'r17', 7.0, 12.0),
    ('plus the printing', 'r17', 12.0, 18.0),
    ('and the sellready kit', 'r20', 37.0, 41.0),
    ('church craft fairs', 'r06', 4.0, 7.0),
    ('just buy', 'r17', 18.0, 20.0),
    ('receive it on', 'r17', 20.0, 21.6),
    ('print and follow', 'r17', 21.6, 23.0),
    ('you get eighty', 'r17', 28.0, 34.0),
    ('plus a commercial', 'r20', 35.0, 37.0),
    ('lifetime access', 'r17', 35.0, 38.0),
    ('and a sevenday', 'r17', 38.0, 44.0),
    ('tap here', 'r17', 44.0, 49.0)],
  labels=[('in this collection', 'plus the printing', 0, [('STEP-BY-STEP ASSEMBLY', 'blk')]),
          ('and the sellready kit', 'just buy', 0, [('SELL-READY KIT INCLUDED', 'blk')]),
          ('plus a commercial', 'lifetime access', 0, [('COMMERCIAL LICENSE INCLUDED', 'blk')]),
          ('lifetime access', 'and a sevenday', 0, [('$21.99', 'yel'), ('LIFETIME ACCESS', 'blk')]),
          ('and a sevenday', 'tap here', 0, [('7-DAY GUARANTEE', 'blk')]),
          ('tap here', None, 9, [('TAP THE LINK', 'blk'), ('GET YOUR COLLECTION', 'blk')])]),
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
norm = lambda w: re.sub(r'[^\w]', '', w.lower())

def fnt(size, cache={}):
    size = int(size)
    if size not in cache: cache[size] = ImageFont.truetype(FX, size)
    return cache[size]

# ---------------- voz ----------------
def voz(n, tmp):
    raw = f'{VO}/{n}.wav'
    run([FF, '-v', 'error', '-y', '-i', raw, '-af',
         'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=48000',
         '-ac', '1', f'{tmp}/vo_trim.wav'])
    words = open(f'{VO}/{n}.txt').read().split()
    d0 = dur(f'{tmp}/vo_trim.wav')
    sp = min(1.25, max(0.95, d0 / (len(words) / TPM * 60)))
    LEAD = 0.10
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo_trim.wav', '-af',
         f'atempo={sp:.5f},adelay={int(LEAD*1000)},aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=9', '-ar', '48000', '-ac', '1', f'{tmp}/vo.wav'])
    L = dur(f'{tmp}/vo.wav')
    print(f'   voz {d0:.1f}s crudo ({len(words)/d0*60:.0f} ppm) -> tempo {sp:.3f} -> {L:.1f}s')
    return words, L

def palabras(n, tmp, sw):
    js = f'{tmp}/words.json'
    if os.path.exists(js): return [tuple(x) for x in json.load(open(js))]
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(f'{tmp}/vo.wav', language='en', word_timestamps=True, beam_size=5)
    wd = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    a = [norm(x[2]) for x in wd]; b = [norm(x) for x in sw]; vw = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            vw += [(wd[i1+k][0], wd[i1+k][1], sw[j1+k]) for k in range(i2-i1)]
        elif j2 > j1:
            s0 = wd[i1][0] if i1 < len(wd) else (vw[-1][1] if vw else 0)
            e0 = wd[i2-1][1] if i2 > i1 else s0 + 0.28*(j2-j1)
            st = max(0.05, (e0-s0)/(j2-j1))
            vw += [(s0+k*st, s0+(k+1)*st, sw[j1+k]) for k in range(j2-j1)]
    ok = sum(1 for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op[0] == 'equal')
    print(f'   whisper {len(wd)} / guion {len(sw)} palabras')
    json.dump(vw, open(js, 'w'), ensure_ascii=False)
    return vw

def cue(vw, frase, desde=0):
    f = frase.split(); ws = [norm(x[2]) for x in vw]
    for i in range(desde, len(ws)-len(f)+1):
        if ws[i:i+len(f)] == f: return i
    raise SystemExit(f'frase no encontrada: {frase!r}')

# ---------------- base ----------------
def base(A, vw, L, tmp):
    shots = A['shots']; idx = []; k0 = 0
    for fr, *_ in shots:
        k0 = cue(vw, fr, k0); idx.append(k0)
    T = [0.0] + [max(0, vw[i][0] - 0.06) for i in idx[1:]] + [L + 0.35]
    segs, ins, fc, mapa = [], [], [], []
    for j, (fr, k, a, b) in enumerate(shots):
        need = T[j+1] - T[j]
        spd = min(1.6, max(0.5, (b - a) / need))
        span = min(need * spd, b - a)          # nunca pasa del final del plano (atras viene la avatar)
        ins += ['-i', src(k)]
        fc.append(f'[{j}:v]trim=start={a:.3f}:duration={span:.3f},setpts=(PTS-STARTPTS)/{spd:.4f},'
                  f'fps=30,scale=720:1280,setsar=1,tpad=stop_mode=clone:stop_duration={need:.3f},'
                  f'trim=duration={need:.4f},setpts=PTS-STARTPTS[v{j}]')
        mapa.append((T[j], T[j+1], k, a, spd))
        segs.append(f'[v{j}]')
    fc.append(''.join(segs) + f'concat=n={len(segs)}:v=1:a=0,fps=30[v]')
    run([FF, '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-fps_mode', 'cfr', '-r', '30', f'{tmp}/base.mp4'])
    json.dump(mapa, open(f'{tmp}/mapa.json', 'w'))
    for t0, t1, k, a, spd in mapa: print(f'     {t0:6.2f}-{t1:6.2f} {k} @{a:.1f} x{spd:.2f}')
    return mapa

# ---------------- deteccion / borrado ----------------
K3 = np.ones((3, 3), np.uint8)
def suave(region, m):
    """borra la mascara: inpaint + blur difuminado"""
    region = cv2.inpaint(region, m, 7, cv2.INPAINT_TELEA)
    bl = cv2.GaussianBlur(region, (0, 0), 7)
    a = np.clip(cv2.GaussianBlur((cv2.dilate(m, K3, iterations=4) > 0).astype(np.float32), (0, 0), 5)[..., None] * 1.3, 0, 1)
    return (region * (1 - a) + bl * a).astype(np.uint8)

def borrar_rect(f, box, pad=6):
    x0, y0, x1, y1 = box; H, Wd = f.shape[:2]
    X0, Y0, X1, Y1 = max(0, x0-30), max(0, y0-30), min(Wd, x1+30), min(H, y1+30)
    reg = f[Y0:Y1, X0:X1].copy(); m = np.zeros(reg.shape[:2], np.uint8)
    m[max(0, y0-pad-Y0):y1+pad-Y0, max(0, x0-pad-X0):x1+pad-X0] = 255
    sm = cv2.resize(reg, None, fx=0.25, fy=0.25); mm = cv2.resize(m, (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST)
    sm = cv2.inpaint(sm, mm, 5, cv2.INPAINT_TELEA)
    up = cv2.GaussianBlur(cv2.resize(sm, (reg.shape[1], reg.shape[0])), (0, 0), 4)
    a = cv2.GaussianBlur(m.astype(np.float32)/255, (0, 0), 3)[..., None]
    f[Y0:Y1, X0:X1] = (reg*(1-a) + up*a).astype(np.uint8)

def cajas(f, cond, band, minw, hr, txt=None):
    y0, y1 = band
    m = cond(f[y0:y1]).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w >= minw and hr[0] <= h <= hr[1] and a >= 0.55*w*h:
            roi = f[y+y0:y+y0+h, x:x+w]
            if txt is not None:
                fr = txt(roi).mean()
                if not (0.04 <= fr <= 0.5): continue
            out.append([x, y+y0, x+w, y+y0+h])
    return out

def rosa(c): b, g, r = [c[..., i].astype(int) for i in range(3)]; return (abs(r-226) < 45) & (g < 90) & (abs(b-125) < 55)
def negro(c): return (c.max(2) < 32)
def amar(c): b, g, r = [c[..., i].astype(int) for i in range(3)]; return (r > 225) & (g > 185) & (b < 70)

def cajas_txt(f, band=(950, 1150)):
    """Sus cajas negras de abajo, encontradas por la LETRA (blanca o amarilla) pegada a negro puro.
    Agarra tambien las que se pegan a un fondo oscuro, que por componente no se separan."""
    y0, y1 = band; c = f[y0:y1]
    b, g, r = [c[..., i].astype(int) for i in range(3)]
    neg = (c.max(2) < 26).astype(np.uint8)
    letra = ((c.min(2) > 205) | ((r > 220) & (g > 170) & (b < 80))) & (cv2.dilate(neg, K3, iterations=2) > 0)
    m = cv2.morphologyEx(letra.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 25), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w >= 40 and 10 <= h <= 150 and a >= 120:
            out.append([max(0, x-18), y+y0-13, min(f.shape[1], x+w+18), y+y0+h+13])
    return out

def union(bs):
    return [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]

def letras(band):
    b, g, r = [band[..., i].astype(int) for i in range(3)]
    c = ((r > 205) & (g > 205) & (b > 205)) | ((r > 200) & (g > 150) & (b < 120)) | \
        ((g > 160) & (r < 160) & (b < 170) & (g - r > 50)) | ((r > 200) & (g > 110) & (g < 215) & (b < 90))
    dark = (band.max(2) < 75).astype(np.uint8)
    sat = ((r > 215) & (g > 165) & (b < 70)) | ((g > 170) & (r < 130) & (b < 140) & (g - r > 70)) | ((r > 215) & (g > 120) & (g < 200) & (b < 60))
    cand = ((c & (cv2.dilate(dark, K3, iterations=2) > 0)) | sat).astype(np.uint8)
    if not cand.any(): return None
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand, 8)
    keep = np.zeros(n, bool)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 16 <= h <= 95 and w <= 190 and a >= 10: keep[i] = True
    m = keep[lab].astype(np.uint8)
    if not m.any(): return None
    m = cv2.dilate(m, K3, iterations=3)
    m = (m | (dark & (cv2.dilate(m, K3, iterations=3) > 0))).astype(np.uint8)
    return cv2.dilate(m, K3, iterations=3) * 255

# ---------------- dibujo ----------------
def caja_txt(d, cx, ytop, lines, font, fill, fg, minbox=None, padx=14, pady=8, lh=None):
    lh = lh or int(font.size * 1.18)
    tw = max(d.textlength(l, font=font) for l in lines)
    w = tw + 2*padx; h = lh*len(lines) + 2*pady - (lh - font.size)
    x0, y0, x1, y1 = cx - w/2, ytop, cx + w/2, ytop + h
    if minbox:
        x0, y0 = min(x0, minbox[0]-4), min(y0, minbox[1]-4); x1, y1 = max(x1, minbox[2]+4), max(y1, minbox[3]+4)
    d.rectangle([x0, y0, x1, y1], fill=fill+(255,))
    yc = (y0 + y1)/2 - lh*(len(lines)-1)/2
    for i, l in enumerate(lines):
        d.text(((x0+x1)/2, yc + i*lh), l, font=font, anchor='mm', fill=fg+(255,))
    return [x0, y0, x1, y1]

def texto(d, xy, t, font, fill, sw=4, anchor='mm'):
    x, y = xy
    d.text((x+2, y+3), t, font=font, anchor=anchor, fill=(0, 0, 0, 140), stroke_width=sw, stroke_fill=(0, 0, 0, 140))
    d.text((x, y), t, font=font, anchor=anchor, fill=fill+(255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))

def bloques(vw, maxw, maxwords, font):
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    cl, cur = [], []
    for x in vw:
        cur.append(x)
        if re.search(r'[.,!?:;]$', x[2]): cl.append(cur); cur = []
    if cur: cl.append(cur)
    out = []
    for c in cl:
        k = 1
        while any((i+1)*len(c)//k - i*len(c)//k > maxwords or
                  d.textlength(' '.join(y[2] for y in c[i*len(c)//k:(i+1)*len(c)//k]).upper(), font=font) > maxw
                  for i in range(k)): k += 1
        out += [c[i*len(c)//k:(i+1)*len(c)//k] for i in range(k)]
    res = []
    for j, bl in enumerate(out):
        t0 = bl[0][0] - 0.04
        t1 = out[j+1][0][0] - 0.04 if j+1 < len(out) else bl[-1][1] + 0.8
        res.append((t0, t1, ' '.join(re.sub(r'[",]', '', y[2]) for y in bl).rstrip('.!?:;').upper()))
    return res

def clave(line):
    ws = sorted(line.split(), key=lambda w: -len(re.sub(r'\W', '', w)))
    return ws[0] if ws and len(re.sub(r'\W', '', ws[0])) >= 4 else None

# ---------------- main ----------------
def main(n):
    A = ADS[n]; tmp = f'{W}/tmp/{n}'; os.makedirs(tmp, exist_ok=True)
    print(f'[{n}]')
    sw, L = voz(n, tmp)
    vw = palabras(n, tmp, sw)
    mapa = base(A, vw, L, tmp)
    box = A['style'] == 'box'
    fsub = fnt(30 if box else 46)
    subs = bloques(vw, 560 if box else 600, 4 if box else 3, fsub)
    # etiquetas nuestras
    labs = []
    for fr, hasta, secs, lines in A['labels']:
        i = cue(vw, fr); t0 = vw[i][0] - 0.05
        t1 = (vw[cue(vw, hasta, i)][0] - 0.05) if hasta else t0 + secs
        labs.append((t0, min(t1, L + 0.35), lines))
    json.dump(dict(subs=subs, labs=labs), open(f'{tmp}/overlays.json', 'w'), ensure_ascii=False, indent=1)
    flab, fyel, ftop = fnt(24), fnt(40), fnt(34)

    cap = cv2.VideoCapture(f'{tmp}/base.mp4'); FPS = cap.get(5)
    silent = f'{tmp}/video.mp4'
    pipe = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '720x1280', '-r', str(FPS),
                             '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    fi = 0; tapados = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        t = fi / FPS
        k = next((m[2] for m in mapa if m[0] <= t < m[1]), mapa[-1][2])
        fam, band = FAM[k]
        sub = next((s for s in subs if s[0] <= t < s[1]), None)
        lab = next((l for l in labs if l[0] <= t < l[1]), None)
        # 1) sus cajas
        rosas = cajas(f, rosa, (540, 780), 60, (24, 140)) if fam == 'box' else []
        negras = cajas(f, negro, (930, 1160), 90, (35, 85), txt=lambda r: r.min(2) > 200) + cajas_txt(f)
        amars = []
        if fam == 'let':
            y0, y1 = band; m = letras(f[y0:y1])
            if m is not None: f[y0:y1] = suave(f[y0:y1].copy(), m)
        if rosas and not sub: borrar_rect(f, union(rosas)); rosas = []
        if negras or amars:
            for bx in negras + amars: borrar_rect(f, bx)
            if not lab: tapados += 1
            negras, amars = [], []
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).convert('RGBA')
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        # 2) titular de arriba
        if A.get('top') and t < A['top'][0]:
            ft = ftop; txt = A['top'][1]
            ls = [txt]
            if d.textlength(txt, font=ft) > 600:
                w = txt.split(); h = len(w)//2 + len(w) % 2; ls = [' '.join(w[:h]), ' '.join(w[h:])]
            while max(d.textlength(l, font=ft) for l in ls) > 600 and ft.size > 20: ft = fnt(ft.size - 1)
            caja_txt(d, 360, 250, ls, ft, WHI, PINK if box else RED, padx=18, pady=12, lh=int(ft.size*1.25))
        # 3) subtitulo
        if sub:
            if box:
                ytop = 600
                caja_txt(d, 360, ytop, [sub[2]], fsub, PINK, WHI, minbox=union(rosas) if rosas else None, padx=12, pady=11)
            else:
                cy = A['cy']; line = sub[2]; kw = clave(line)
                tw = d.textlength(line, font=fsub); x = 360 - tw/2
                for w in line.split(' '):
                    texto(d, (x, cy), w, fsub, A['hl'] if w == kw else WHI, sw=4, anchor='lm')
                    x += d.textlength(w + ' ', font=fsub)
        # 4) etiquetas abajo (tapan las suyas)
        if lab:
            y = 1000
            yb = [l for l in lab[2] if l[1] == 'yel']; bb = [l for l in lab[2] if l[1] == 'blk']
            if yb:
                mb = union(amars) if amars else None
                r = caja_txt(d, 360, y, [yb[0][0]], fyel, BLK, YEL, minbox=mb, padx=16, pady=6); y = r[3] + 6
            if bb:
                mb = union(negras) if negras else None
                if mb and yb: mb = [mb[0], max(mb[1], y), mb[2], mb[3]]
                caja_txt(d, 360, y, [l[0] for l in bb], flab, BLK, WHI, minbox=mb, padx=14, pady=7, lh=34)
        im = Image.alpha_composite(im, lay).convert('RGB')
        pipe.stdin.write(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR).tobytes()); fi += 1
    cap.release(); pipe.stdin.close(); pipe.wait()
    print(f'   {len(subs)} subtitulos, {len(labs)} etiquetas, {tapados} cuadros con caja suya borrada')

    # audio: voz + cama
    V = dur(silent)
    g = vol(f'{tmp}/vo.wav') - 17 - vol(CAMA)
    run([FF, '-v', 'error', '-y', '-i', f'{tmp}/vo.wav', '-stream_loop', '-1', '-i', CAMA, '-filter_complex',
         f'[1:a]volume={g:.2f}dB,afade=t=out:st={V-1.2:.2f}:d=1.2,aformat=sample_rates=48000:channel_layouts=stereo[m];'
         '[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];'
         '[v][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]',
         '-map', '[a]', '-t', f'{V:.3f}', f'{tmp}/mix.wav'])
    outp = f'{ROOT}/{A["out"]}'
    run([FF, '-v', 'error', '-y', '-i', silent, '-i', f'{tmp}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', outp])
    print(f'[{n}] LISTO -> {outp} ({dur(outp):.1f}s)')

if __name__ == '__main__':
    for n in sys.argv[1:]: main(n)
