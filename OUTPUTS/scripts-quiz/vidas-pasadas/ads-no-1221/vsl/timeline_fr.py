# UA (bulgaro): norm con \w para el cirílico (NFD saca la breve de й y la diéresis de ї en los dos lados por igual).
# CZ (checo): mismo script del PT/FR, anclas = oraciones del guion checo b1..b6.
# Montaje FR = el timeline v4 argentino (timeline2.json, 194 cortes) trasladado al tiempo de la voz francesa.
# Mapa ES->FR por anclas: arranque de cada ORACIÓN (mismo número de oraciones por párrafo en los dos guiones).
# Después las placas FR se ponen en el arranque de la palabra que las dice (igual que sync_placas.py del v4).
import json, os, re, unicodedata, difflib, bisect
import numpy as np
P = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(P)
ES = os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/vsl')
F = 25

def norm(t):
    t = unicodedata.normalize('NFD', t.lower().replace('ł','l').replace('đ','d'))   # NFD ya pasa č ř ů ě ž š á í é ý ť ď ň a ASCII; t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^\w]', '', t.replace("'", '').replace('’', ''))

def tokens(txt):
    txt = txt.replace('’', "'").replace('\u202f', ' ').replace('\u00a0', ' ')
    txt = re.sub(r'[   ]+([?!:;»])', r'\1', txt); txt = re.sub(r'(«)[   ]+', r'\1', txt)
    return txt.split()

def oraciones(base, n):
    """[(párrafo, [índices de token de arranque de cada oración])] y lista plana de tokens con texto"""
    toks = []; est = []
    for p in re.split(r'\n\s*\n', open(f'{base}/voz/b{n}.txt', encoding='utf-8').read()):
        w = [x for x in tokens(p) if norm(x)]
        if not w: continue
        starts = [len(toks)]
        for i, x in enumerate(w[:-1]):
            if re.search(r'[.?!…]["»”“)]*$', x): starts.append(len(toks) + i + 1)
        est.append(starts); toks += w
    return toks, est

def alinear(G, W):
    a = [norm(g) for g in G]; b = [norm(w[0]) for w in W]; T = [None] * len(G)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1): T[i1 + k] = (W[j1 + k][1], W[j1 + k][2])
        elif op == 'replace':
            t0, t1 = W[j1][1], W[j2 - 1][2]; L = [len(x) + 1 for x in a[i1:i2]]; s = sum(L); c = t0
            for k, l in enumerate(L): d = (t1 - t0) * l / s; T[i1 + k] = (c, c + d); c += d
    i = 0
    while i < len(G):
        if T[i] is None:
            j = i
            while j < len(G) and T[j] is None: j += 1
            t0 = T[i - 1][1] if i else 0; t1 = T[j][0] if j < len(G) else t0 + .4 * (j - i)
            L = [len(x) + 1 for x in a[i:j]]; s = sum(L); c = t0
            for k, l in enumerate(L): d = (t1 - t0) * l / s; T[i + k] = (c, c + d); c += d
            i = j
        else: i += 1
    ok = sum(1 for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op[0] == 'equal')
    return T

# --- guiones
GE, EE, GF, EF = [], [], [], []
for n in range(1, 7):
    g, e = oraciones(ES, n); EE += [[s + len(GE) for s in p] for p in e]; GE += g
    g, e = oraciones(V, n); EF += [[s + len(GF) for s in p] for p in e]; GF += g
assert len(EE) == len(EF), (len(EE), len(EF))
anc_e, anc_f = [], []
for pe, pf in zip(EE, EF):
    if len(pe) == len(pf): anc_e += pe; anc_f += pf
    else: anc_e.append(pe[0]); anc_f.append(pf[0]); print('párrafo con distinto nº de oraciones', len(pe), len(pf))
# --- tiempos
PE = json.load(open(f'{ES}/plan2/palabras.json')); assert len(PE['palabras']) == len(GE), (len(PE['palabras']), len(GE))
TE = PE['t']
WF = [w for w in json.load(open(f'{P}/words_master.json', encoding='utf-8')) if norm(w[0])]
TF = alinear(GF, WF)
json.dump(dict(palabras=GF, t=TF), open(f'{P}/palabras.json', 'w'), ensure_ascii=False)
xe = [TE[i][0] for i in anc_e]; xf = [TF[i][0] for i in anc_f]
NFE = json.load(open(f'{ES}/plan2/timeline2.json'))[-1]['f1']
import subprocess
dur_fr = float(subprocess.run([os.path.expanduser('~/bin/ffprobe'), f'{P}/master_voz.wav'], capture_output=True, text=True).stdout.strip() or 0)
xe = [0.0] + xe + [NFE / F]; xf = [0.0] + xf + [dur_fr]
for i in range(1, len(xf)):   # monótono
    if xf[i] <= xf[i - 1]: xf[i] = xf[i - 1] + 0.01
    if xe[i] <= xe[i - 1]: xe[i] = xe[i - 1] + 0.01
NF = int(round(dur_fr * F))
def m(f): return int(round(np.interp(f / F, xe, xf) * F))

# --- trasladar el timeline v4
T = json.load(open(f'{ES}/plan2/timeline2.json'))
R = []
for e in T:
    f0, f1 = m(e['f0']), m(e['f1'])
    if f1 <= f0: continue
    n = dict(e); n['f0'], n['f1'] = f0, f1
    if e['t'] == 'pl': n = dict(f0=f0, f1=f1, t='av')          # las placas se reponen abajo en tiempo FR
    if e['t'] == 'el':
        de, df = (e['f1'] - e['f0']), (f1 - f0)
        if df > de * 1.15: n['vel'] = round(max(0.8, e['vel'] * de / df), 4)
    R.append(n)
R[0]['f0'] = 0; R[-1]['f1'] = NF
for i in range(len(R) - 1): R[i + 1]['f0'] = R[i]['f1']
R = [e for e in R if e['f1'] > e['f0']]

# --- placas en el arranque de la palabra FR que las dice (lógica de sync_placas.py)
anc = json.load(open(f'{V}/placas_ancla.json', encoding='utf-8'))
gn = [norm(x) for x in GF]
S = {}
for k, frase in anc.items():
    f = [norm(x) for x in tokens(frase) if norm(x)]
    hit = [i for i in range(len(gn)) if gn[i:i + len(f)] == f]
    assert hit, ('no encuentro', k, frase)
    S[k] = TF[hit[0]][0]
lab = [None] * NF
for i, p in enumerate(R):
    for f in range(p['f0'], p['f1']): lab[f] = ('s', i)
ks = sorted(S, key=S.get)
for n, k in enumerate(ks):
    fa = int(round((S[k] - 0.04) * F)); fb = min(NF, fa + int(2.8 * F))
    if n + 1 < len(ks): fb = min(fb, int(round((S[ks[n + 1]] - 0.04) * F)))
    for f in range(fa, fb): lab[f] = ('p', k)
runs = []; f = 0
while f < NF:
    g = f
    while g < NF and lab[g] == lab[f]: g += 1
    runs.append([f, g, lab[f]]); f = g
def entry(f0, f1, l):
    if l[0] == 'p': return dict(f0=f0, f1=f1, t='pl', asset=l[1])
    o = R[l[1]]; e = dict(o); e['f0'], e['f1'] = f0, f1
    if o['t'] == 'el': e['ini'] = round(o['ini'] + (f0 - o['f0']) / F * o['vel'], 3)
    return e
plan = [entry(*r) for r in runs]
# pedazos < 1 s (no placa) se los come el vecino
cambio = True
while cambio:
    cambio = False
    for i, e in enumerate(plan):
        if e['t'] == 'pl' or e['f1'] - e['f0'] >= F: continue
        prev = plan[i - 1] if i > 0 else None; nxt = plan[i + 1] if i + 1 < len(plan) else None
        if prev is not None and prev['t'] != 'pl':
            prev['f1'] = e['f1']; plan.pop(i); cambio = True; break
        if nxt is not None and nxt['t'] != 'pl':
            if nxt['t'] == 'el': nxt['ini'] = round(max(0, nxt['ini'] - (nxt['f0'] - e['f0']) / F * nxt['vel']), 3)
            nxt['f0'] = e['f0']; plan.pop(i); cambio = True; break
Rf = []
for e in plan:
    if Rf and Rf[-1]['t'] == e['t'] == 'av': Rf[-1]['f1'] = e['f1']
    else: Rf.append(e)
assert Rf[0]['f0'] == 0 and Rf[-1]['f1'] == NF and all(Rf[i]['f1'] == Rf[i + 1]['f0'] for i in range(len(Rf) - 1))
json.dump(Rf, open(f'{P}/timeline_fr.json', 'w'))
from collections import Counter
c = Counter(); n = Counter()
for e in Rf: c[e['t']] += (e['f1'] - e['f0']) / F; n[e['t']] += 1
print('master FR', dur_fr, '· cortes', len(Rf), dict(n), {k: round(v, 1) for k, v in c.items()})
print('anclas', len(anc_e), '· placas', len(S))
for k in ('p38', 'p39', 'p40', 'p41'): print(k, f"{int(S[k]//60)}:{S[k]%60:04.1f}")
