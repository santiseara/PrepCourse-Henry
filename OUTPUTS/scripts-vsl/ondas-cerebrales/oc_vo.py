"""Voz en off sobre las imágenes del original re-sincronizadas: OC08 (012 dos tonos), OC09 (023 auriculares)."""
from armar import *

which = sys.argv[1]; prev = len(sys.argv) > 2
CFG = {'OC08': dict(n='012', g='g012'), 'OC09': dict(n='023', g='g023')}[which]
n, g = CFG['n'], CFG['g']
aud = f'{T}/voz/vo/{g}.wav'
import soundfile as sf
info = sf.info(aud); D = info.frames / info.samplerate + 0.6
orig = f'{BI}/{n}.mp4'; ro = Reader(orig); Do = dur_of(orig)
en = script_words(f'{G}/{g}.txt', PAL[f'en_{g}'])
es = es_words(n)
f = warp(es, en, Do, D)
xs = np.linspace(0, Do, 4000); ys = np.maximum.accumulate(np.array([f(x) for x in xs]))
def inv(t): return float(np.interp(t, ys, xs))

ov = []
if n == '012':
    pill = Image.new('RGBA', (690, 56), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
    d.rounded_rectangle([0, 0, 689, 55], radius=28, fill=(22, 120, 60, 255))
    ft = fit_font(MONT, 'DIGITAL PROGRAM · INSTANT ACCESS', 640, 30)
    tw = d.textlength('DIGITAL PROGRAM · INSTANT ACCESS', font=ft)
    d.text(((690 - tw) / 2, 9), 'DIGITAL PROGRAM · INSTANT ACCESS', font=ft, fill=(255, 255, 255))
    ov.append((0, D + 1, np.array(pill), 14, 26))
    BOX = (362, 62, 764); COL = (255, 255, 255)
else:
    t1 = 'PUT YOUR HEADPHONES ON'
    a = caja_texto([t1], fit_font(IMPACT, t1, 470, 50), bg=(0, 0, 0, 255), padx=12, pady=0)
    t2 = "IF THIS SHOWED UP TODAY, IT'S NO COINCIDENCE"
    b = caja_texto([t2], fit_font(IMPACT, t2, 440, 22), bg=(225, 18, 28, 255), padx=10, pady=2)
    te = f(4.17)
    ov += [(0, te, a, (W - a.shape[1]) // 2, 700), (0, te, b, (W - b.shape[1]) // 2, 700 + a.shape[0] + 2)]
    BOX = (300, 70, 939); COL = YEL


def caja_fija(ws):
    bw, bh, _ = BOX
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=6, fill=(0, 0, 0, 255))
    t = ' '.join(limpio(w) for w in ws).lower(); ff = fit_font(MONT, t, bw - 20, 32)
    d.text((bw / 2, bh / 2), t, font=ff, fill=COL, anchor='mm')
    return np.array(im)


# sin huecos: cada subtítulo dura hasta el siguiente, así la caja tapa siempre la original
ch = chunks(en, 2)
subs = [(0 if i == 0 else a, ch[i + 1][0] if i + 1 < len(ch) else D + 1, caja_fija(ws), BOX[2])
        for i, (a, b, ws) in enumerate(ch)]


def stress(fr):
    """Medidor del 012: ESTRÉS -> STRESS, con la aguja por encima."""
    red = (fr[:, :, 2] > 150) & (fr[:, :, 1] < 60) & (fr[:, :, 0] < 60)
    col = red[400:470].mean(axis=0) > 0.6
    nx = np.where(col)[0]
    m = red[470:620].copy()
    if len(nx): m[:, max(0, nx.min() - 5):nx.max() + 9] = False
    ys, xs = np.where(m)
    if len(xs) < 400: return fr
    x0, x1 = int(np.percentile(xs, .3)), int(np.percentile(xs, 99.7)); y1 = 470 + int(np.percentile(ys, 99.5))
    alto = int((x1 - x0) * 0.2)
    a, b, c, d_ = max(0, x0 - 8), x1 + 12, y1 - alto - 26, y1 + 5
    aguja = fr[c:d_, nx.min() - 1:nx.max() + 5].copy() if len(nx) else None
    fr[c:d_, a:b] = np.median(fr[c:d_, x1 + 30:x1 + 95], axis=1)[:, None, :]
    im = Image.fromarray(fr[:, :, ::-1]); d = ImageDraw.Draw(im)
    d.text((x0, y1), 'STRESS', font=fit_font(MONT, 'STRESS', x1 - x0, 80), fill=(192, 20, 24), anchor='ls')
    fr = np.array(im)[:, :, ::-1].copy()
    if len(nx):
        f0, f1 = nx.min(), nx.max() + 1; fin = min(d_, y1 + 5)
        fr[c:fin, f0:f1] = (28, 20, 200); fr[c:fin, f1:f1 + 3] = (20, 30, 60)
    return fr


def base(t):
    st = inv(min(t, D - 0.01))
    if n == '012':
        if 58.27 <= st < 61.05: st = 58.32 + (st - 58.27) / 2.78 * 1.1  # sin la transición con la toma acostada
        fr = ro.get(st).copy()
        return stress(fr) if 22.5 <= st < 24.9 else fr
    if n == '023' and 9.93 <= st < 15.63:  # plano acostado en el original: se endereza
        st = 12.4 + (st - 9.93) / 5.7 * 3.1
        fr = cv2.rotate(ro.get(st), cv2.ROTATE_90_COUNTERCLOCKWISE)
        return cv2.resize(fr[:, 108:513], (W, H), interpolation=cv2.INTER_CUBIC)
    return ro.get(st).copy()


cfg = dict(dur=D, base=[(0, D, base, 0, D)], overlays=ov, subs=subs)
outa = f'{T}/ed/audio_{which}.wav'
if not os.path.exists(outa):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', aud, '-af', 'apad=pad_dur=0.6', '-ar', '48000', outa], check=True)
cfg['audio'] = outa
if prev:
    preview(cfg, which, [float(x) for x in sys.argv[2].split(',')])
else:
    render(cfg, f'{T}/ed/{which}.mp4')
print('ok', which, round(D, 2))
