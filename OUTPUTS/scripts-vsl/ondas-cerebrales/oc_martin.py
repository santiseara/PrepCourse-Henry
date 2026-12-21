"""OC01 (000), OC05 (004 podcast + cuerpo), OC07 (008 noticiero + cuerpo)."""
from armar import *

which = sys.argv[1]; prev = len(sys.argv) > 2
body = f'{HG}/martin_body.mp4'
Db = dur_of(body)
wb = script_words(f'{G}/martin_body.txt', PAL['en_martin_body'])
rb = Reader(body)


def ensure_audio(name, parts):
    out = f'{T}/ed/{name}.wav'
    if not os.path.exists(out):
        args = []
        for p in parts: args += ['-i', p]
        fc = ''.join(f'[{i}:a]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=0:a=1[a]'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-map', '[a]', '-ar', '48000', out], check=True)
    return out


if which == 'OC01':
    es = es_words('000'); ro = Reader(f'{BI}/000.mp4')
    en = wb; D = Db
    f = warp(es, en, dur_of(f'{BI}/000.mp4'), D)
    ins = inserts_de('000', f, ro, lambda a, b, y: b - a >= 0.4, lambda y: 596 if y < 620 else 640)
    class Recorte:  # tramo del titular: se recorta la franja sin titular ni subtítulo en español
        def get(s, t):
            r = ro.get(t); fr = np.zeros_like(r)
            fr[640:] = cv2.resize(r[700:1092, 139:581], (W, 640), interpolation=cv2.INTER_CUBIC); return fr
    ins = [(a, b, Recorte(), s0, s1, 641, None) if a < f(15.2) - 0.1 else (a, b, rd, s0, s1, y0, tp)
           for a, b, rd, s0, s1, y0, tp in ins]
    a, bs = titular_cia(False)
    t_end = f(15.2)
    ov = [(0, t_end, a, (W - a.shape[1]) // 2, 582)]
    ov += [(0, t_end, bs[0], (W - bs[0].shape[1]) // 2, 640)]
    cfg = dict(zoomtop=105, dur=D, audio=body, base=[(0, D, rb, 0, D)], inserts=ins, overlays=ov,
               subs=subs_de(en, 'caja', 960))
    name = 'OC01'

else:
    hook = f'{HG}/hook_podcast.mp4' if which == 'OC05' else f'{HG}/hook_noticiero.mp4'
    hk = 'hook_podcast' if which == 'OC05' else 'hook_noticiero'
    n = '004' if which == 'OC05' else '008'
    Dh = dur_of(hook); D = Dh + Db
    wh = script_words(f'{G}/{hk}.txt', PAL[f'en_{hk}'])
    en = wh + [[a + Dh, b + Dh, w] for a, b, w in wb]
    es = es_words(n); ro = Reader(f'{BI}/{n}.mp4')
    f = warp(es, en, dur_of(f'{BI}/{n}.mp4'), D)
    segs = segmentar(n)
    # comienzo del cuerpo en el original = primer tramo con el titular (S ~695/746)
    hs = 9.2 if n == '004' else 9.0; he = 23.8 if n == '004' else 23.6
    ins = [(f(a), f(b), ro, a, b, 640, tapar_amarillo) for a, b in broll_runs(n, he - 0.5)]
    a, bs = titular_cia(True)
    t0, t1 = Dh, f(he)
    ov = [(t0, t1, a, (W - a.shape[1]) // 2, 698)]
    y = 698 + a.shape[0] + 2
    for b in bs:
        ov.append((t0, t1, b, (W - b.shape[1]) // 2, y)); y += b.shape[0]
    pill = demo_pill()
    if n == '004':
        ov.append((0, Dh, pill, W - pill.shape[1] - 12, 12))
    else:
        pb = Image.new('RGBA', (244, 38), (0, 0, 0, 0)); d = ImageDraw.Draw(pb)
        d.rounded_rectangle([0, 0, 260, 37], radius=8, fill=(18, 18, 22, 255))
        d.text((12, 8), 'DEMO · AI CHARACTER', font=font(MONTS, 17), fill=(255, 255, 255))
        ov.append((0, Dh, np.array(pb), W - 244, 67))
    if n == '004':
        box = caja_texto(['KEPT HIDDEN', 'SINCE 1954'], font(MONT, 34), fg=(0, 0, 0), bg=(255, 255, 255, 255),
                         padx=20, pady=26, width=330, gap=10)
        ov.insert(0, (0, Dh, box, (W - 330) // 2, 220))
        sub_hook_y = 830
    else:
        bar = np.zeros((56, W, 4), np.uint8); bar[:] = (205, 16, 28, 255)
        im = Image.fromarray(bar); d = ImageDraw.Draw(im)
        d.text((14, 2), 'BREAKING NEWS', font=font(MONT, 40), fill=(255, 255, 255))
        d.ellipse([W - 56, 8, W - 22, 42], fill=(255, 255, 255))
        ov.insert(0, (0, Dh, np.array(im), 0, 0))
        lt = Image.new('RGBA', (W, 108), (245, 245, 245, 255)); d = ImageDraw.Draw(lt)
        d.text((6, 10), '1954 REPORT REVEALED', font=font(MONT, 34), fill=(20, 20, 30))
        d.text((6, 62), 'What almost nobody knows about your brain', font=font(MONTS, 24), fill=(200, 16, 28))
        ov.append((0, Dh, np.array(lt), 0, 885))
        tick = Image.new('RGBA', (W * 3, 58), (12, 12, 20, 255)); d = ImageDraw.Draw(tick)
        tt = '|  1954 REPORT · HEMISPHERES · THIRD EYE · 8 MINUTES  ' * 3
        d.text((10, 12), tt, font=font(MONTS, 26), fill=(255, 255, 255))
        tick = np.array(tick)
        ov.append((0, Dh, lambda t: tick[:, int(t * 90) % W: int(t * 90) % W + W], 0, 993))
        sub_hook_y = 795
    hook_words = [w for w in en if w[0] < Dh - 0.05]
    body_words = [w for w in en if w[0] >= Dh - 0.05]
    subs = subs_de(hook_words, 'mayus', sub_hook_y) + subs_de(body_words, 'caja', 960)
    audio = ensure_audio(f'audio_{which}', [hook, body])
    rh = Reader(hook)
    cfg = dict(zoomtop=135, dur=D, audio=audio, base=[(0, Dh, rh, 0, Dh), (Dh, D, rb, 0, Db)], inserts=ins,
               overlays=ov, subs=subs)
    name = which

json.dump({'inserts': [(round(a, 2), round(b, 2), s0, s1) for a, b, _, s0, s1, *_ in cfg['inserts']]},
          open(f'{T}/ed/plan_{name}.json', 'w'))
if prev:
    ts = [float(x) for x in sys.argv[2].split(',')]
    preview(cfg, name, ts)
else:
    render(cfg, f'{T}/ed/{name}.mp4')
print('ok', name, round(cfg['dur'], 2), len(cfg['inserts']))
