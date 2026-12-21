"""Avatares a pantalla completa: OC04 (003 rastas), OC10 (030 taxista), OC03 (002 anteojos), OC06 (007 Martin)."""
from armar import *

which = sys.argv[1]; prev = len(sys.argv) > 2


def flecha(w=60, h=120, borde=0, col=(230, 20, 28, 255)):
    pad = borde + 2
    im = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sw = w * 0.36; hh = h * 0.45
    def shape(e):
        cx = pad + w / 2
        return [(cx - sw / 2 - e, pad - e), (cx + sw / 2 + e, pad - e), (cx + sw / 2 + e, pad + h - hh),
                (pad + w + e * 1.6, pad + h - hh), (cx, pad + h + e * 1.8), (pad - e * 1.6, pad + h - hh),
                (cx - sw / 2 - e, pad + h - hh)]
    if borde: d.polygon(shape(borde), fill=(255, 255, 255, 255))
    d.polygon(shape(0), fill=col)
    return np.array(im)


def rebote(img, x, y0, amp=14, per=0.7):
    return lambda t: img, x, (lambda t: int(y0 + amp * abs(np.sin(np.pi * t / per))))


CFG = {
    'OC04': dict(n='003', g='g003', sub='cian', suby=638),
    'OC10': dict(n='030', g='g030', sub='mayus', suby=826),
    'OC03': dict(n='002', g='g002', sub='blanco', suby=930),
    'OC06': dict(n='007', g='g007', sub='caja', suby=960),
}[which]
n = CFG['n']; hgp = f'{HG}/{CFG["g"]}.mp4'; rh = Reader(hgp); D = dur_of(hgp)
orig = f'{BI}/{n}.mp4'; ro = Reader(orig); Do = dur_of(orig)
en = script_words(f'{G}/{CFG["g"]}.txt', PAL[f'en_{CFG["g"]}'])
es = es_words(n)
f = warp(es, en, Do, D)
ov = []; ins = []

if which == 'OC04':
    f1 = font(MONT, 31)
    ls = [('YOUR THIRD EYE IS SWITCHED OFF', (0, 0, 0, 255)), ('THE CIA USED IT AS A WEAPON IN 1955', (0, 0, 0, 255)),
          ('IT ACTIVATES IN 3 MINUTES, BEFORE SLEEP', (225, 18, 28, 255))]
    y = 30
    for txt, bg in ls:
        ff = fit_font(MONT, txt, 650, 33 if bg[0] == 0 else 27)
        im = caja_texto([txt], ff, bg=bg, padx=12, pady=6)
        ov.append((0, f(7.67), im, (W - im.shape[1]) // 2, y)); y += im.shape[0] + 2
    ar = flecha(70, 130, borde=7)
    ov.append((f(72.23), D + 1, ar, (W - ar.shape[1]) // 2, lambda t: 0) if False else
              (f(72.23), D + 1, ar, (W - ar.shape[1]) // 2, 1030))
    # rebote
    t0a = f(72.23)
    ov[-1] = (t0a, D + 1, ar, (W - ar.shape[1]) // 2, 1030)
    BOUNCE = [(t0a, ar)]

elif which == 'OC10':
    pill = demo_pill(); ov.append((0, D + 1, pill, W - pill.shape[1] - 12, 14))
    def caja_blanca(lines):
        return caja_texto(lines, font(MONT, 31), fg=(0, 0, 0), bg=(255, 255, 255, 255), padx=18, pady=10, gap=6)
    b1 = caja_blanca(['30 YEARS DRIVING A CAB', 'AND I STARTED GETTING LOST'])
    ov.append((0, f(3.0), b1, (W - b1.shape[1]) // 2, 205))
    b2 = caja_blanca(['I WAS EMBARRASSED']); ov.append((f(13.43), f(15.5), b2, (W - b2.shape[1]) // 2, 240))
    b3 = caja_blanca(['I FELT LIKE A NEW MAN']); ov.append((f(37.9), f(40.17), b3, (W - b3.shape[1]) // 2, 240))
    te = f(52.47)
    # placa final en inglés
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    k = (yy / H)[:, :, None]
    placa = np.array([38, 10, 10]) * (1 - k) + np.array([92, 28, 27]) * k
    r = np.hypot(xx - 360, yy - 437)
    placa = placa + (np.exp(-(r / 130) ** 2)[:, :, None] * np.array([60, 80, 100]))
    pim = Image.fromarray(np.clip(placa, 0, 255).astype(np.uint8)[:, :, ::-1]).convert('RGBA'); d = ImageDraw.Draw(pim)
    for rr in (80, 114, 148, 182): d.ellipse([360 - rr, 437 - rr, 360 + rr, 437 + rr], outline=(200, 205, 255), width=4)
    d.ellipse([332, 409, 388, 465], fill=(255, 214, 130))
    d.text((360, 705), '8 minutes with headphones', font=fit_font(MONT, '8 minutes with headphones', 620, 46), fill=(255, 255, 255), anchor='mm')
    d.text((360, 755), 'The full video is available for a limited time', font=font(MONTS, 25), fill=(200, 205, 240), anchor='mm')
    d.rounded_rectangle([58, 830, 662, 922], radius=46, fill=(255, 255, 255))
    d.text((360, 876), 'WATCH THE FULL VIDEO', font=font(MONT, 42), fill=(30, 25, 90), anchor='mm')
    d.text((360, 993), 'Tap Learn More', font=font(MONTS, 34), fill=(255, 255, 255), anchor='mm')
    placa = np.array(pim)
    tp = en[-1][1] + 0.12; D = tp + 2.1
    ov.append((tp, D + 1, placa, 0, 0))
    b4 = caja_blanca(['CONFIDENCE', 'BEHIND THE WHEEL'])
    ov.append((te, D + 1, b4, (W - b4.shape[1]) // 2, 205))
    CFG['nosub_after'] = tp
    BOUNCE = []

elif which == 'OC06':
    ts = f(2.05)
    ins.append((0, ts, ro, 0, 2.05, 0, None))
    top = Image.new('RGBA', (W, 60), (0, 0, 0, 255)); d = ImageDraw.Draw(top)
    ft = font(MONTS, 36); tw = d.textlength('Opening the Third Eye', font=ft)
    d.text(((W - tw) / 2, 6), 'Opening the Third Eye', font=ft, fill=(255, 255, 255))
    ov.append((0, ts, np.array(top), 0, 0))
    cap_words = [w for w in en if w[0] < ts - 0.05]
    caps = [w[2] for w in cap_words] + ['LOOK!']
    nch = max(1, (len(caps) + 1) // 2)
    for k in range(nch):
        a = ts * k / nch; b = ts * (k + 1) / nch
        txt = ' '.join(limpio(x).upper() for x in caps[2 * k:2 * k + 2]) + ('!' if 2 * k + 2 >= len(caps) else '')
        band = caja_texto([txt.replace('!!', '!')], fit_font(MONT, txt, 680, 50), bg=(0, 0, 0, 255), width=W, pady=4)
        ov.append((a, b, band, 0, 618))
    for a, b in broll_runs('007', 2.5):
        ins.append((f(a), f(b), ro, a, b, 640, tapar_amarillo))
    t0a = f(38.27)
    ar = flecha(92, 150)
    BOUNCE = []
    ARROWS3 = (t0a, ar)
    CFG['nosub_before'] = ts

elif which == 'OC03':
    ts = f(6.6)
    ins.append((0, ts, ro, 0, 6.6, 640, None))
    l1, l2 = 'YOUR BRAIN CAN CHANGE', 'YOUR LIFE IN ONE AFTERNOON'
    ff = fit_font(IMPACT, l2, 500, 46)
    a = caja_texto([l1], ff, bg=(225, 18, 28, 255), padx=12, pady=2)
    b = caja_texto([l2], ff, bg=(225, 18, 28, 255), padx=12, pady=2)
    ov += [(0, ts, a, (W - a.shape[1]) // 2, 585), (0, ts, b, (W - b.shape[1]) // 2, 585 + a.shape[0])]
    CFG['hook_sub'] = (ts, 826)

subs = []
hs = CFG.get('hook_sub')
nb = CFG.get('nosub_before', 0)
for a, b, ws in chunks(en, 2):
    if a < nb - 0.05 or a >= CFG.get('nosub_after', 1e9): continue
    yc = hs[1] if hs and a < hs[0] else CFG['suby']
    subs.append((a, b, render_sub(ws, CFG['sub']), yc))
if hs:  # gancho de OC03: caja fija sin huecos sobre el subtítulo original
    hw = [c for c in chunks(en, 2) if c[0] < hs[0]]
    subs = [s for s in subs if s[0] >= hs[0]]
    for i, (a, b, ws) in enumerate(hw):
        subs.append((0 if i == 0 else a, hw[i + 1][0] if i + 1 < len(hw) else hs[0], caja_fija(ws, 372, 62), 827))
if which == 'OC10':  # techo limpio del original sobre el parche de la foto
    M = np.float32([[1.003, 0.004, -0.506], [-0.004, 1.003, 2.21]])
    TECHO = cv2.warpAffine(ro.get(20).copy(), M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    mk = np.zeros((H, W), np.uint8); mk[45:345] = 255
    mk[345:385, 0:110] = 255; mk[345:385, 335:] = 255
    hm = np.zeros((H, W), np.uint8); hm[338:400, 140:345] = 255  # pelo del original fuera de la placa
    TECHO = cv2.inpaint(TECHO, hm, 5, cv2.INPAINT_TELEA)
    rs = np.random.RandomState(3)
    grano = rs.normal(0, 2.2, (62, 205, 1)); TECHO[338:400, 140:345] = np.clip(TECHO[338:400, 140:345] + grano, 0, 255)
    LIMPIO = rh.get(17.7).copy()
    gk = np.zeros((H, W), np.uint8); gk[795:885, 225:485] = 255
    GK = (cv2.GaussianBlur(gk, (0, 0), 7).astype(np.float32) / 255)[:, :, None]
    MK = cv2.GaussianBlur(mk, (0, 0), 5).astype(np.float32) / 255
    mk2 = np.zeros((H, W), np.uint8)  # borde irregular sobre el pelo, en vez de un corte recto
    for x in range(100, 345):
        u = (x - 205) / 105.0
        mk2[330:int(377 + 24 * u * u + 3.5 * np.sin(x / 3.1) + 3 * np.sin(x / 7.7) + rs.uniform(-2, 2)), x] = 255
    MK = np.maximum(MK, cv2.GaussianBlur(mk2, (0, 0), 1.6).astype(np.float32) / 255)[:, :, None]
CROP_TOP = {'OC04': 200}.get(which, 0)
def base_fn(t):
    fr = rh.get(t)
    if CROP_TOP:
        hh = H - CROP_TOP; ww = int(W * hh / H); xx = W - ww
        return cv2.resize(fr[CROP_TOP:, xx:xx + ww], (W, H), interpolation=cv2.INTER_LINEAR)
    if which == 'OC10':
        out = (fr * (1 - MK) + TECHO * MK).astype(np.uint8)
        if 17.9 <= t < 19.6 and np.abs(cv2.Laplacian(fr[805:875, 240:470, 1].astype(np.float32), 5)).mean() > 12:
            out = (out * (1 - GK) + LIMPIO * GK).astype(np.uint8)  # garabato de HeyGen sobre el volante
        return out
    return fr.copy()
cfg = dict(dur=D, audio=hgp, base=[(0, D, base_fn, 0, D)], inserts=ins, overlays=ov, subs=subs)
if which == 'OC04':
    cfg['overlays'] = ov[:-1]
    ar = BOUNCE[0][1]; t0a = BOUNCE[0][0]
    def post(fr, t):
        if t >= t0a:
            pegar(fr, ar, (W - ar.shape[1]) // 2, int(1030 + 16 * abs(np.sin(np.pi * (t - t0a) / 0.6))))
    cfg['post'] = post
if which == 'OC06':
    cfg['zoomtop'] = 105
    t0a, ar3 = ARROWS3
    def post(fr, t):
        if t >= t0a:
            dy = int(14 * abs(np.sin(np.pi * (t - t0a) / 0.6)))
            for cx in (187, 360, 533):
                pegar(fr, ar3, cx - ar3.shape[1] // 2, 985 + dy)
    cfg['post'] = post

if prev:
    preview(cfg, which, [float(x) for x in sys.argv[2].split(',')])
else:
    render(cfg, f'{T}/ed/{which}.mp4')
print('ok', which, round(D, 2))
