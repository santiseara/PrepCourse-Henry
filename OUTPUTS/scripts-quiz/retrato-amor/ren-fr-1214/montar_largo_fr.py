# -*- coding: utf-8 -*-
"""montar_largo.py N — el formato «una frase» del AD27, estirado a 20-40 s (renovaciones 36-45, 13/12/2026).
Igual que montar_frase.py: Marta con la luz baja, lo que dice queda escrito en pantalla por tramos y al final
el retrato borroso con «SU CARA YA ESTÁ EN TU MAPA» y el botón VER SU CARA latiendo.
Lo nuevo para que 20 s de avatar no sean un plano fijo: salto de encuadre (1,08 ↔ 1,30) en cada fin de frase,
y el texto entra en tramos de hasta 5 palabras cortados en la puntuación. Sale en 720x1280.
Fuente: heygen/aNN.mp4 (Avatar 6 con el audio de ren/gNN.mp3) · guion: ren/gNN.txt"""
import os, re, sys, json, subprocess, difflib, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = os.path.dirname(os.path.abspath(__file__)); FF = os.path.expanduser('~/bin/ffmpeg')
if not os.path.exists(FF): FF = 'ffmpeg'
FUENTES = '/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts'
MUS = f'{os.path.dirname(T)}/.taller/musica/nastelbom-advertising-424209.mp3'
NOMBRES = {36: 'FR-36-il-est-deja-passe-a-cote-de-toi', 37: 'FR-37-le-dessinateur-de-la-police', 38: 'FR-38-une-petite-marque-pres-du-sourcil', 39: 'FR-39-tu-le-connaissais-deja', 40: 'FR-40-tu-ne-crois-pas-au-tarot', 41: 'FR-41-garde-cette-video', 42: 'FR-42-ce-n-est-pas-que-personne-n-arrive', 43: 'FR-43-il-y-a-une-date-dans-ton-theme', 44: 'FR-44-trois-choses', 45: 'FR-45-lui-aussi-il-te-cherche'}
N = int(sys.argv[1])
B = f'{T}/build/a{N}'; os.makedirs(B, exist_ok=True)
SRC = f'{T}/heygen/a{N}.mp4'; RET = os.path.join(os.path.dirname(T), 'subir-a-recursos/borrado.webp')
OUT = os.path.join(os.path.dirname(T), f'frances/anuncios/{NOMBRES[N]}.mp4')
W, H, FPS = 720, 1280, 30; K = W / 1080
def sh(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
norm = lambda s: re.sub(r'[^a-zñ0-9]', '', unicodedata.normalize('NFD', s.lower().replace('œ', 'oe')).encode('ascii', 'ignore').decode())

# 0 · palabras con tiempo sobre el audio de HeyGen (que agrega ~0,8 s de aire adelante)
FRASE = open(f'{T}/voz/g{N}.txt').read().strip(); G = FRASE.split()
from faster_whisper import WhisperModel
sh([FF, '-v', 'error', '-y', '-i', SRC, '-vn', '-ac', '1', '-ar', '16000', f'{B}/voz.wav'])
segs, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(f'{B}/voz.wav', language='fr', word_timestamps=True, initial_prompt=FRASE)
wh = [(w.start, w.end, w.word) for s in segs for w in s.words]
# alineación por pedazos: el francés parte las palabras en apóstrofes y guiones
def pedazos(ws): return [(norm(p), i) for i, w in enumerate(ws) for p in re.split(r"['’\-]", w) if norm(p)]
pg = pedazos(G); pw = pedazos([w[2] for w in wh])
t0 = [None] * len(G); t1 = [None] * len(G)
for a, b, n in difflib.SequenceMatcher(None, [x[0] for x in pg], [x[0] for x in pw], autojunk=False).get_matching_blocks():
    for k in range(n):
        i, j = pg[a + k][1], pw[b + k][1]
        t0[i] = wh[j][0] if t0[i] is None else min(t0[i], wh[j][0]); t1[i] = wh[j][1] if t1[i] is None else max(t1[i], wh[j][1])
# arranque y final REALES de la voz (Whisper estira la primera palabra hasta el segundo 0)
_e = subprocess.run([FF, '-hide_banner', '-i', f'{B}/voz.wav', '-af', 'silencedetect=n=-38dB:d=0.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
_s = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', _e)]; _f = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', _e)]
ONSET = _f[0] if _s and _s[0] < 0.1 else 0.0
for i in range(len(G)):
    if t0[i] is not None and t0[i] < ONSET: t0[i] = ONSET; t1[i] = max(t1[i], ONSET + 0.05)
cob = sum(x is not None for x in t0) / len(G)
for i in range(len(G)):        # interpolar las que Whisper escribió distinto
    if t0[i] is None:
        p = max([j for j in range(i) if t0[j] is not None], default=None); q = min([j for j in range(i + 1, len(G)) if t0[j] is not None], default=None)
        a = t1[p] if p is not None else 0.0; b = t0[q] if q is not None else wh[-1][1]
        span = [j for j in range(p + 1 if p is not None else 0, q if q is not None else len(G))]
        st = (b - a) / len(span); k = span.index(i); t0[i], t1[i] = a + k * st, a + (k + 1) * st
print(f'a{N}: cobertura de palabras {cob:.0%} · voz arranca en {ONSET:.2f} s')
INI = max(0.0, t0[0] - 0.12)                       # se corta el aire del arranque
FIN = min(dur(SRC), t1[-1] + 0.35)
L = FIN - INI; P2 = 4.6; TOT = L + P2
w0 = [x - INI for x in t0]; w1 = [x - INI for x in t1]
json.dump([[a, b, g] for a, b, g in zip(w0, w1, G)], open(f'{B}/palabras.json', 'w'), ensure_ascii=False)

# 1 · tramos de texto: se corta en la puntuación o a las 5 palabras; el «Tocá para ver su cara» va solo
# cortes de texto hechos a mano (14/12): cada tramo es una unidad de sentido
CORTES = {36: "L'homme de ta vie|est déjà passé à côté de toi,|et toi, tu regardais|ton téléphone.|Ce n'est pas un inconnu.|C'est quelqu'un|que tu as déjà vu|dans une file d'attente,|dans le bus,|à l'anniversaire d'une amie.|Son visage va te dire|quelque chose|dès que tu vas le voir.|Réponds à quelques questions,|dis-moi quand tu es née,|et je te le dessine.|Clique pour voir son visage.", 37: "Moi, je ne devine pas|les visages.|Je les dessine,|comme le dessinateur|de la police:|il ne connaît pas l'homme,|mais avec ce qu'on lui raconte,|il retrouve son visage exact.|Avec moi, c'est pareil.|Toi, tu ne me|décris personne.|Tu me dis comment tu aimes|et quand tu es née,|et ton thème|me dit le reste.|Clique pour voir son visage.", 38: "Il a une petite marque|près du sourcil,|et quand il rit,|ses yeux se ferment.|C'est un homme calme,|de ceux qui écoutent|plus qu'ils ne parlent,|et il est plus près de toi|que tu ne le penses.|Je ne t'en dis pas plus,|parce que je préfère|que tu le voies.|Si tu le reconnais,|tu sais déjà qui c'est.|Clique pour voir son visage.", 39: "Combien de fois|tu as regardé quelqu'un|en sentant que tu|le connaissais déjà?|Cette sensation,|ce n'est pas un hasard.|C'est ton thème|qui te prévient.|L'homme qui va|rester avec toi|a un visage|que ta mémoire a déjà gardé,|même si tu ne connais|pas encore son prénom.|Réponds à quelques questions,|et je le dessine|avec tes réponses.|Clique pour voir son visage.", 40: "Toi, tu ne crois|pas au tarot.|Parfait,|je ne te demande pas|d'y croire.|Je te demande une minute.|Tu me dis comment|tu tombes amoureuse,|ce qui t'a blessée|et quand tu es née,|et moi, je dessine|le visage de l'homme|qui arrive.|Si en le voyant,|il ne te dit rien,|tu fermes et c'est tout.|Mais si tu le reconnais,|tu vas comprendre|pourquoi cette vidéo|est arrivée jusqu'à toi.|Clique pour voir son visage.", 41: "Garde cette vidéo.|Tu vas vouloir la revoir|le jour où tu le rencontreras.|Parce que ce jour-là,|tu vas le regarder|et tu vas te dire:|ce visage,|je l'ai déjà vu.|Je l'ai vu sur le dessin|que Martine m'a fait.|Je ne sais pas si ce sera|dans une semaine|ou dans un mois,|mais il est déjà en chemin.|Clique pour voir son visage.", 42: "Ce n'est pas que|personne n'arrive.|C'est que tu le cherches|là où il n'est pas.|Pendant que tu attends|le retour de celui|qui est parti,|celui qui arrive|t'a déjà dit bonjour,|et toi, tu ne l'as|même pas remarqué.|Je ne vais pas te demander|d'être patiente.|Je vais te montrer|son visage,|pour que la prochaine fois|que tu le croises,|tu le reconnaisses.|Clique pour voir son visage.", 43: "Il y a une date|dans ton thème|où tu le rencontres,|et elle est plus proche|que tu ne le penses.|Ce n'est pas|une année lointaine,|ni une vague promesse.|C'est un jour,|et ce jour-là,|il y a un visage.|Avec ta date de naissance|et quelques réponses,|je te montre les deux:|quand, et qui.|Clique pour voir son visage.", 44: "Trois choses.|Tu me dis comment|va ton cœur.|Tu me dis ce que tu n'es|plus prête à supporter.|Et tu me donnes|ta date de naissance.|Avec ça,|je prends mon crayon|et je commence à dessiner.|D'abord apparaît le sourire,|ensuite le front,|ensuite le regard.|Et en une minute,|tu as devant toi|le visage de l'homme|qui arrive.|Clique pour voir son visage.", 45: "Je vais te dire|quelque chose|que je ne dis|à mes clientes|qu'à la toute fin.|Lui aussi, il te cherche.|Il ne connaît pas|ton prénom,|il ne sait pas|où tu habites,|mais il y a des nuits|où il se dit|qu'il doit bien y avoir|quelqu'un pour lui.|Ce quelqu'un, c'est toi.|Moi, j'ai déjà|vu son visage.|Maintenant, c'est à ton tour.|Clique pour voir son visage."}
tramos, _k = [], 0
for _t in CORTES[N].split('|'):
    _n = len(_t.split()); tramos.append(list(range(_k, _k + _n))); _k += _n
assert _k == len(G)
def lineas(idx):
    txt = ' '.join(G[i] for i in idx).upper().rstrip('.,;:')
    ws = txt.split()
    if len(txt) <= 16 or len(ws) == 1: return [txt]
    best = min(range(1, len(ws)), key=lambda k: abs(len(' '.join(ws[:k])) - len(' '.join(ws[k:]))))
    return [' '.join(ws[:best]), ' '.join(ws[best:])]

# 2 · saltos de encuadre en cada fin de frase (y alguno más si la frase es larga)
cortes = [w1[i] + 0.04 for i, g in enumerate(G[:-1]) if re.search(r'[.:?!]$', g)]
seg_ini = [0.0] + cortes; seg_fin = cortes + [L]
segs2 = []
for a, b in zip(seg_ini, seg_fin):
    if b - a > 6.0: m = (a + b) / 2; segs2 += [(a, m), (m, b)]
    else: segs2.append((a, b))
ZS = [1.08, 1.30]
expr = '1.08'
for k, (a, b) in reversed(list(enumerate(segs2))):
    z = ZS[k % 2]; expr = f"if(between(t,{a:.3f},{b:.3f}),{z}*(1+0.025*(t-{a:.3f})/{max(b - a, 0.1):.3f}),{expr})"
open(f'{B}/zoom.txt', 'w').write(expr)
sh([FF, '-v', 'error', '-y', '-ss', f'{INI:.3f}', '-t', f'{L:.3f}', '-i', SRC, '-vf',
    f"fps={FPS},scale=w='ceil({W}*({expr})/2)*2':h=-2:eval=frame,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.30,"
    "eq=brightness=-0.07:contrast=1.08:saturation=0.85,vignette=PI/4.2,setsar=1",
    '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'{B}/p1.mp4'])

# 3 · el retrato borroso a pantalla completa (igual que el 27)
im = Image.open(RET).convert('RGB')
fondo = im.resize((W, int(W * im.size[1] / im.size[0]))).filter(ImageFilter.GaussianBlur(int(28 * K)))
lienzo = Image.new('RGB', (W, H), (232, 228, 222)); fw = int(fondo.size[0] * H / fondo.size[1])
lienzo.paste(fondo.resize((fw, H)), (int((W - fw) / 2), 0))
r = im.resize((600, 800)).filter(ImageFilter.GaussianBlur(4))
marco = Image.new('RGB', (620, 820), (255, 255, 255)); marco.paste(r, (10, 10))
lienzo.paste(marco, ((W - 620) // 2, 200)); lienzo.save(f'{B}/retrato.png')
sh([FF, '-v', 'error', '-y', '-loop', '1', '-i', f'{B}/retrato.png', '-t', f'{P2:.2f}', '-vf',
    f"fps={FPS},scale=w='ceil({W}*(1.0+0.05*t/{P2:.2f})/2)*2':h=-2:eval=frame,crop={W}:{H},setsar=1",
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'{B}/p2.mp4'])

# 4 · capas: el texto por tramos (a ~66 % de la altura), el título, el botón y el aviso de IA
MB = f'{FUENTES}/Montserrat-ExtraBold.ttf'
def texto(lns, y0, col=(255, 255, 255), s0=int(70 * K)):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    for k, l in enumerate(lns):
        s = s0; f = ImageFont.truetype(MB, s)
        while d.textlength(l, font=f) > W - 70: s -= 2; f = ImageFont.truetype(MB, s)
        d.text((W // 2, y0 + k * int(s0 * 1.22)), l, font=f, fill=col, anchor='mm', stroke_width=int(8 * K), stroke_fill=(0, 0, 0))
    return im
capas = []
for k, tr in enumerate(tramos):
    a = w0[tr[0]]; b = w0[tramos[k + 1][0]] if k + 1 < len(tramos) else L
    esC = any(norm(G[i]) == 'visage' for i in tr) or norm(G[tr[0]]) == 'clique'
    texto(lineas(tr), 850, (255, 222, 140) if esC else (255, 255, 255)).save(f'{B}/t{k}.png'); capas.append((f'{B}/t{k}.png', a, b))
bt = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(bt)
d.rounded_rectangle((113, 1040, 607, 1147), radius=54, fill=(255, 212, 0), outline=(0, 0, 0), width=4)
d.text((W // 2, 1093), 'VOIR SON VISAGE', font=ImageFont.truetype(MB, 46), fill=(0, 0, 0), anchor='mm'); bt.save(f'{B}/boton.png')
texto(['SON VISAGE EST', 'DANS TON THÈME'], 110).save(f'{B}/tit.png')
av = Image.new('RGBA', (W, H)); ImageDraw.Draw(av).text((W // 2, H - 40), 'Images générées par IA', font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 18), fill=(255, 255, 255, 150), anchor='mm')
av.save(f'{B}/aviso.png')

sh([FF, '-v', 'error', '-y', '-i', f'{B}/p1.mp4', '-i', f'{B}/p2.mp4', '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]',
    '-fps_mode', 'cfr', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', f'{B}/base.mp4'])
ins = ['-i', f'{B}/base.mp4']; fc = []; last = '0:v'
for k, (p, a, b) in enumerate(capas):
    ins += ['-loop', '1', '-t', f'{TOT:.2f}', '-i', p]; fc.append(f"[{last}][{k + 1}:v]overlay=0:0:enable='between(t,{round(a * FPS) / FPS - 0.01:.3f},{round(b * FPS) / FPS - 0.02:.3f})'[c{k}]"); last = f'c{k}'
n = len(capas) + 1
ins += ['-loop', '1', '-t', f'{TOT:.2f}', '-i', f'{B}/tit.png', '-loop', '1', '-t', f'{TOT:.2f}', '-i', f'{B}/boton.png', '-loop', '1', '-t', f'{TOT:.2f}', '-i', f'{B}/aviso.png']
fc.append(f"[{last}][{n}:v]overlay=0:0:enable='gte(t,{L + 0.2:.2f})'[d0]")
fc.append(f"[{n + 1}:v]scale=w='{W}*(1+0.06*abs(sin(t*4)))':h='{H}*(1+0.06*abs(sin(t*4)))':eval=frame[bt]")
fc.append(f"[d0][bt]overlay=x='(W-w)/2':y='1093-1093*h/{H}':enable='gte(t,{L + 0.5:.2f})'[d1]")
fc.append(f"[d1][{n + 2}:v]overlay=0:0[v]")
sh([FF, '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-t', f'{TOT:.2f}', '-r', str(FPS),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{B}/video.mp4'])

# 5 · audio: voz de HeyGen (recortada igual que el video) + música (más arriba al final) y loudnorm
sh([FF, '-v', 'error', '-y', '-ss', f'{INI:.3f}', '-t', f'{L:.3f}', '-i', SRC, '-stream_loop', '-1', '-i', MUS, '-filter_complex',
    f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st={L - 0.15:.2f}:d=0.15,apad=whole_dur={TOT:.2f}[voz];"
    f"[1:a]atrim=0:{TOT:.2f},highpass=f=70,volume='if(lt(t,{L:.2f}),0.07,0.22)':eval=frame,afade=t=in:d=0.6,afade=t=out:st={TOT - 1:.2f}:d=1[m];"
    "[voz][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
    '-map', '[a]', '-ar', '48000', '-ac', '2', f'{B}/mezcla.wav'])
os.makedirs(os.path.dirname(OUT), exist_ok=True)
sh([FF, '-v', 'error', '-y', '-i', f'{B}/video.mp4', '-i', f'{B}/mezcla.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT])
print('FIN', OUT, round(dur(OUT), 2), 's ·', len(tramos), 'tramos ·', len(segs2), 'planos')
