# -*- coding: utf-8 -*-
"""Rehace los tiempos de los subtitulos con el reconocedor de voz de macOS y
corta los silencios del wav. Reescribe vox/VXX.wav y subs/VXX.json.

5/12/2026. Antes los tiempos se estimaban repartiendo las palabras entre los
bloques de voz que daba `silencedetect`: a los 20 segundos ya iban corridos.
Ahora cada palabra trae su tiempo medido."""
import json, os, re, subprocess, sys, difflib, shutil

W   = '/Users/santiagoseara/Desktop/emergency-medicine/anuncios/work'
STT = W + '/stt_tool'
FF  = os.path.expanduser('~/bin/ffmpeg')
FP  = os.path.expanduser('~/bin/ffprobe')

HUECO_MAX = 0.26     # un silencio mas largo que esto se recorta
HUECO_DEJA = 0.11    # a esto queda (respirar, no vacio)
COLA = 0.22          # silencio que se deja al final

NUM = {'one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7',
       'eight':'8','nine':'9','ten':'10','twenty':'20','thirty':'30','forty':'40',
       'fifty':'50','sixty':'60','eighty':'80','hundred':'100','eleven':'11','twelve':'12'}

def norm(w):
    w = w.lower().strip()
    w = re.sub(r"[^a-z0-9']", '', w)
    return NUM.get(w, w)

def dur(f):
    return float(subprocess.run([FP,'-v','error','-show_entries','format=duration',
                                 '-of','csv=p=0',f],capture_output=True,text=True).stdout)


import sys as _s
NS = [int(x) for x in _s.argv[1:]] or [16,17,18,19,20]
os.makedirs(W + '/vox_orig', exist_ok=True)
# 1) voz cruda -> 1.20 (regla fija de velocidad)
for n in NS:
    k = 'V%02d' % n
    subprocess.run([FF,'-y','-loglevel','error','-i','%s/voces/%s.wav'%(W,k),'-af','atempo=1.2',
                    '-ar','44100','-ac','1','%s/vox_orig/%s.wav'%(W,k)], check=True)
# 2) ASR de macOS con tiempos por palabra
rutas = '\n'.join('%s/vox_orig/V%02d.wav' % (W, n) for n in NS) + '\n'
out = subprocess.run([STT + '/stt'], input=rutas, capture_output=True, text=True).stdout
asr = {}
for linea in out.splitlines():
    ruta, _, resto = linea.partition('\t')
    if not resto or resto.startswith('ERROR'): print('ASR fallo', ruta, resto); continue
    pal = []
    for tr in resto.split('|'):
        w, a, b = tr.rsplit(';', 2); a, b = float(a), float(b)
        if b <= a: continue
        for sub in w.split(): pal.append([sub, a, b])
    asr[os.path.basename(ruta)[:3]] = pal
def palabras_guion(n):
    t = open('%s/guiones/V%02d_en.txt' % (W, n), encoding='utf-8').read()
    t = t.replace('—', ' ').replace('…', ' ')
    return [p for p in t.split() if re.search(r'[A-Za-z0-9]', p)]

def alinear(guion, rec):
    """Devuelve [(palabra_del_guion, a, b)] con los tiempos medidos del ASR.
    Lo que el ASR oyo distinto se interpola entre los anclajes de los costados."""
    g = [norm(p) for p in guion]
    r = [norm(p[0]) for p in rec]
    sm = difflib.SequenceMatcher(None, g, r, autojunk=False)
    t = [None] * len(guion)
    for i, j, k in sm.get_matching_blocks():
        for d in range(k):
            t[i+d] = (rec[j+d][1], rec[j+d][2])
    # extremos
    if t[0] is None:  t[0]  = (0.0, rec[0][1] if rec else 0.3)
    if t[-1] is None: t[-1] = (rec[-1][2] if rec else 1.0, rec[-1][2] if rec else 1.0)
    # huecos: reparto proporcional al largo de cada palabra
    i = 0
    while i < len(t):
        if t[i] is not None: i += 1; continue
        j = i
        while j < len(t) and t[j] is None: j += 1
        a = t[i-1][1]
        b = t[j][0] if j < len(t) else a + 0.4 * (j - i)
        pesos = [len(guion[k]) + 2 for k in range(i, j)]
        tot = sum(pesos) or 1
        cur = a
        for k, pz in zip(range(i, j), pesos):
            paso = (b - a) * pz / tot
            t[k] = (cur, cur + paso)
            cur += paso
        i = j
    return [(guion[k], t[k][0], t[k][1]) for k in range(len(guion))]

# ── corte de silencios ────────────────────────────────────────────────────
def recortar(n, pal, wav):
    """Arma los tramos a conservar y devuelve (tramos, palabras con tiempo nuevo)."""
    D = dur(wav)
    tramos, nuevas = [], []
    # el arranque
    inicio = max(0.0, pal[0][1] - 0.06)
    corr = inicio            # cuanto se corrio el reloj hasta ahora
    ult = inicio
    for idx, (w, a, b) in enumerate(pal):
        if idx > 0:
            hueco = a - pal[idx-1][2]
            if hueco > HUECO_MAX:
                corte = hueco - HUECO_DEJA
                tramos.append((ult, pal[idx-1][2] + HUECO_DEJA/2))
                ult = a - HUECO_DEJA/2
                corr += corte
        nuevas.append((w, a - corr, b - corr))
    fin = min(D, pal[-1][2] + COLA)
    tramos.append((ult, fin))
    return tramos, nuevas

def aplicar(wav, tramos, sal):
    f = ''.join('[0:a]atrim=%.3f:%.3f,asetpts=N/SR/TB[a%d];' % (a, b, i)
                for i, (a, b) in enumerate(tramos))
    f += ''.join('[a%d]' % i for i in range(len(tramos)))
    f += 'concat=n=%d:v=0:a=1[out]' % len(tramos)
    subprocess.run([FF,'-y','-loglevel','error','-i',wav,'-filter_complex',f,
                    '-map','[out]','-ar','44100','-ac','1',sal], check=True)

# ── unidades de subtitulo (1-3 palabras, como el ganador) ─────────────────
def unidades(pal, acentos):
    acc = set(a.lower() for a in acentos)
    us, i = [], 0
    while i < len(pal):
        # una palabra sola si es corta y la siguiente tambien
        n = 3 if len(pal[i][0]) <= 4 else 2
        if i + n > len(pal): n = len(pal) - i
        grupo = pal[i:i+n]
        # no cruzar un silencio grande
        for k in range(1, len(grupo)):
            if grupo[k][1] - grupo[k-1][2] > 0.30:
                grupo = grupo[:k]; break
        txt = ' '.join(g[0] for g in grupo)
        us.append({'txt': txt, 't0': round(grupo[0][1], 3), 't1': round(grupo[-1][2], 3),
                   'rojo': any(re.sub(r"[^a-z']", '', g[0].lower()) in acc for g in grupo)})
        i += len(grupo)
    # que cada unidad llegue hasta la siguiente (sin parpadeo)
    for k in range(len(us) - 1):
        us[k]['t1'] = max(us[k]['t1'], min(us[k+1]['t0'], us[k]['t1'] + 0.5))
    return us


for n in NS:
    k = 'V%02d' % n
    orig = '%s/vox_orig/%s.wav' % (W, k)
    pal = alinear(palabras_guion(n), asr[k])
    tramos, nuevas = recortar(n, pal, orig)
    aplicar(orig, tramos, '%s/vox/%s.wav' % (W, k))
    d = dur('%s/vox/%s.wav' % (W, k))
    json.dump({'dur': round(d, 3),
               'palabras': [{'w': w, 'a': round(a, 3), 'b': round(b, 3)} for w, a, b in nuevas]},
              open('%s/subs/%s.json' % (W, k), 'w'), indent=1)
    print('%s  %.1fs -> %.1fs  %d silencios cortados  %d/%d palabras oidas' % (k, dur(orig), d, len(tramos)-1, len(asr[k]), len(nuevas)))
