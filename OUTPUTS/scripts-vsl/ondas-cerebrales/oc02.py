"""OC02 = 001: intro 'la entrevista que intentaron enterrar' + marco con ventana y palabra suelta."""
from armar import *

prev = len(sys.argv) > 1
INTRO = 13.0
orig = f'{BI}/001.mp4'; ro = Reader(orig)
hg = f'{HG}/g001.mp4'; rh = Reader(hg); Dg = dur_of(hg)
D = INTRO + Dg
en = [[a + INTRO, b + INTRO, w] for a, b, w in script_words(f'{G}/g001.txt', PAL['en_g001'])]
es = [w for w in es_words('001') if w[0] >= INTRO - 0.2]
f = warp(es, en, dur_of(orig), D)
xs = np.linspace(INTRO, dur_of(orig), 3000); ys = np.array([f(x) for x in xs])
ys = np.maximum.accumulate(ys)
def inv(t): return float(np.interp(t, ys, xs))

# Martin en la ventana (Vision, 4 fps)
lab = []
for l in open(f'{T}/ed/caras_001.txt').read().split('\n'):
    if not l: continue
    p = l.split(); lab.append(p[1] != '-' and float(p[3]) > 0.28)
lab = np.array(lab)
# runs cortos fuera
runs = []; i = 0
while i < len(lab):
    j = i
    while j < len(lab) and lab[j] == lab[i]: j += 1
    if lab[i] and j - i < 3: lab[i:j] = False
    i = j
def martin_at(tes):
    k = int(tes * 4)
    return 0 <= k < len(lab) and lab[k]

WX0, WX1, WY0, WY1 = 60, 659, 370, 906
CROP = (30, 30 + (WY1 - WY0), 61, 61 + (WX1 - WX0))


def base(t):
    if t < INTRO:
        return ro.get(t).copy()
    tes = max(13.45, inv(t))  # hasta 13.4 el original sigue con la placa en español
    fr = ro.get(tes).copy()
    if martin_at(tes):
        hf = rh.get(t - INTRO)
        fr[WY0:WY1, WX0:WX1] = hf[CROP[0]:CROP[1], CROP[2]:CROP[3]]
    fr[WY1:1045, WX0 + 2:WX1 - 1] = 0  # banda del rótulo
    return fr


# intro: tapar textos
top = caja_texto(['THE INTERVIEW', 'THEY TRIED', 'TO BURY:'], font(MONT, 40), bg=(0, 0, 0, 255),
                 width=W, pady=8, gap=14)
bot = caja_texto(['HIMALAYAN MONK', 'REVEALS THE ONLY', 'THING THAT OPENS', 'YOUR THIRD EYE.'],
                 font(MONT, 40), bg=(0, 0, 0, 255), width=W, pady=10, gap=12)
ov = [(0, INTRO, top, 0, 165), (0, INTRO, bot, 0, 925)]

# rótulo de una palabra
CAP = font(IMPACT, 56)
subs = []
for a, b, ws in chunks(en, 1):
    w = limpio(ws[0]).upper()
    im = caja_texto([w], CAP, bg=None, padx=4, pady=0)
    subs.append((a, b, im, 968))

cfg = dict(dur=D, base=[(0, D, base, 0, D)], overlays=ov, subs=subs)
# audio: intro original + voz
aud = f'{T}/ed/audio_OC02.wav'
if not os.path.exists(aud):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', orig, '-i', hg, '-filter_complex',
                    f'[0:a]atrim=0:{INTRO},asetpts=N/SR/TB,aresample=48000[a0];[1:a]aresample=48000[a1];[a0][a1]concat=n=2:v=0:a=1[a]',
                    '-map', '[a]', aud], check=True)
cfg['audio'] = aud
if prev:
    preview(cfg, 'OC02', [float(x) for x in sys.argv[1].split(',')])
else:
    render(cfg, f'{T}/ed/OC02.mp4')
print('ok OC02', round(D, 2))
