# -*- coding: utf-8 -*-
"""Renovaciones del 10/12/2026 de Emergency Medicine: No Guesswork (AD16-AD20).
Mismo cuerpo validado (C01, el de AD01) y la misma voz, cinco FORMATOS que la tanda no tenia:
  16 chat de guardia · 17 reloj en cuenta regresiva · 18 monitor de signos vitales
  19 respuesta a un comentario · 20 pantalla dividida (lo que piden / lo que lo salva)
B-roll: pool de TikTok de la tanda 1 (pool_tt), sin repetir clip seguido.
Uso: python3 em_edit_renov2.py <N>|todos
"""
import json, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import em_gfx as gfx
import em_gfx2 as g2
from PIL import Image

RAIZ = '/Users/santiagoseara/Desktop/emergency-medicine/anuncios'
WORK = RAIZ + '/work'
POOL = WORK + '/pool_tt'
TMP  = '/private/tmp/claude-501/s/528749402588/scratchpad/em2'
FF   = os.path.expanduser('~/bin/ffmpeg')
W, H = 1080, 1920
CORTE = (1.9, 2.5)
MUS = WORK + '/musica.mp3'
FPS = 30
VETO = {'7596810228499254550', '7668260203996990728'}
VETO |= set(l.strip() for l in open(WORK + '/veto_extra.txt')) if os.path.exists(WORK + '/veto_extra.txt') else set()
APERTURA = {16: '7480527911041158442', 17: '7500978293865205014', 18: '7618264323701493013',
            19: None, 20: '7463466524464991510'}

def pal(n):
    return json.load(open(WORK + '/subs/V%02d.json' % n))

def ancla(n, palabra, cual='a', desde=0.0):
    obj = palabra.strip().lower().strip('.,:;!?')
    for p in pal(n)['palabras']:
        if p['b'] < desde: continue
        if p['w'].strip().lower().strip('.,:;!?') == obj:
            return p[cual]
    raise KeyError('%s no aparece en V%02d' % (palabra, n))

# ── b-roll ──────────────────────────────────────────────────────────
def cortes():
    out = []
    for base, tr in json.load(open(WORK + '/tt.json')).items():
        if base in VETO: continue
        for a, b in tr:
            t = a
            while b - t >= CORTE[0]:
                d = min(CORTE[1], b - t)
                out.append((POOL + '/' + base + '.mp4', round(t, 2), round(d, 2)))
                t += d
    return out

def plan_broll(n, dur, semilla, apertura=None, evitar=()):
    r = random.Random(semilla)
    pool = [c for c in cortes() if os.path.basename(c[0])[:-4] not in evitar]
    r.shuffle(pool)
    if apertura:
        ap = [c for c in pool if os.path.basename(c[0]) == apertura + '.mp4']
        if ap: pool.remove(ap[0]); pool.insert(0, ap[0])
    sec, t, ult, i, vueltas = [], 0.0, None, 0, 0
    while t < dur:
        if i >= len(pool):
            i = 0; vueltas += 1; r.shuffle(pool)
            if vueltas > 6: break
        c = pool[i]; i += 1
        if c[0] == ult: continue
        d = min(c[2], dur - t)
        if d < 0.6: d = dur - t
        sec.append((c[0], c[1], round(d, 2))); t += d; ult = c[0]
    return sec

def armar_broll(tag, sec, out):
    tmp = '%s/_b%s' % (TMP, tag); os.makedirs(tmp, exist_ok=True)
    partes = []
    for k, (base, a, d) in enumerate(sec):
        o = '%s/c%03d.mp4' % (tmp, k)
        subprocess.run([FF, '-y', '-loglevel', 'error', '-ss', str(a), '-t', str(d), '-i', base, '-an',
            '-vf', 'scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,fps=30' % (W, H, W, H),
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-r', '30', o], check=True)
        partes.append(o)
    lista = tmp + '/l.txt'
    open(lista, 'w').write('\n'.join("file '%s'" % p for p in partes))
    subprocess.run([FF, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lista,
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-r', '30', out], check=True)
    json.dump(sec, open(out + '.json', 'w'))

# ── capas de PNG con tiempo (subtitulos y formato) ─────────────────
def capa(tramos, dur, out):
    """tramos = [(png, a, b)] sin solaparse; arma un .mov con alfa que dura dur."""
    vacio = TMP + '/vacio.png'
    if not os.path.exists(vacio): Image.new('RGBA', (W, H), (0, 0, 0, 0)).save(vacio)
    lineas, cuadro = [], 0
    total = int(round(dur * FPS))
    for p, a, b in sorted(tramos, key=lambda x: x[1]):
        ini, fin = int(round(a * FPS)), int(round(b * FPS))
        if ini > cuadro: lineas.append((vacio, ini - cuadro)); cuadro = ini
        ini = max(ini, cuadro)
        if fin <= cuadro: fin = cuadro + 1
        lineas.append((p, fin - cuadro)); cuadro = fin
    if cuadro < total: lineas.append((vacio, total - cuadro))
    lista = out + '.txt'
    with open(lista, 'w') as f:
        for p, nc in lineas: f.write("file '%s'\nduration %.6f\n" % (p, nc / FPS))
        f.write("file '%s'\n" % lineas[-1][0])
    subprocess.run([FF, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lista,
        '-c:v', 'qtrle', '-r', '30', '-pix_fmt', 'argb', out], check=True)

def subtitulos(n, acentos, tmp):
    d = pal(n); P = d['palabras']; acc = set(a.lower() for a in acentos)
    U, i = [], 0
    while i < len(P):
        k = 2 if len(' '.join(p['w'] for p in P[i:i+2])) <= 16 else 1
        if k == 2 and i + 2 < len(P) and len(' '.join(p['w'] for p in P[i:i+3])) <= 20: k = 3
        g = P[i:i+k]
        for q in range(1, len(g)):
            if g[q]['a'] - g[q-1]['b'] > 0.24 or g[q-1]['w'].endswith(('.', '?', ':')):
                g = g[:q]; break
        ac = None
        for p in g:
            if p['w'].strip('.,:;!?').lower() in acc: ac = p['w']
        U.append([' '.join(p['w'] for p in g), ac, g[0]['a'], g[-1]['b']]); i += len(g)
    for q in range(len(U) - 1):
        U[q][3] = min(U[q+1][2], U[q][3] + 0.45)
    U[-1][3] = min(d['dur'], U[-1][3] + 0.30)
    tr = []
    for k, (t, ac, a, b) in enumerate(U):
        p = '%s/s%03d.png' % (tmp, k); gfx.subtitulo(t, ac, p); tr.append((p, a, b))
    return tr

# ── las tarjetas del cuerpo C01 (iguales a AD01) ───────────────────
def tarjetas_cuerpo(n, tmp, dur, con_orden=True, con_triage=True):
    out = []
    def pon(nombre, img, a, b):
        p = '%s/%s.png' % (tmp, nombre); img.save(p); out.append((p, max(0, a - 0.25), min(dur, b)))
    if con_triage:
        pon('triage', gfx.tarjeta_triage('BED 4', ['Male, 68', 'Tearing chest pain', 'Radiating to the back'], 300),
            ancla(n, 'Nobody'), ancla(n, 'left.', 'b') + 0.6)
    if con_orden:
        pon('orden', gfx.tarjeta_orden('IN THIS ORDER', [('Rate first', 'Rate'), ('Then pressure', 'pressure'),
            ('CT angio now', 'CT angio')], 420), ancla(n, 'Rate'), ancla(n, 'now.', 'b') + 0.6)
    pon('placa', gfx.placa('180', 'protocols, one page each', 640), ancla(n, 'protocols'), ancla(n, 'call.', 'b') + 0.5)
    pon('cierre', gfx.cierre('$97', '$27', 'one payment - PDF instantly', 560), ancla(n, 'Twenty-seven'), dur)
    return out

# ── el formato de cada uno ─────────────────────────────────────────
def formato(n, tmp, dur):
    """Devuelve (tramos de la capa de formato, extras) segun el video."""
    tr, ex = [], {}
    def png(nombre, img):
        p = '%s/%s.png' % (tmp, nombre); img.save(p); return p
    stop = ancla(n, 'Stop.')
    fin_caso = ancla(n, 'phone.', 'b')
    if n == 16:   # chat de guardia: la duda entra como mensaje; el STOP es la respuesta
        cab = 'Bed 4 · ER'
        m1 = ('in', 'Chest pain tearing straight through to the back')
        m2 = ('in', 'Okay to start the heparin?')
        m3 = ('in', 'EKG: inferior MI. Cath lab on the phone')
        a0 = 0.0; a1 = ancla(n, 'chest'); a2 = ancla(n, 'Okay'); a3 = ancla(n, 'EKG'); a4 = stop
        tr += [(png('c0', g2.chat(cab, [], escribiendo=True)), a0, a1),
               (png('c1', g2.chat(cab, [m1], escribiendo=True)), a1, a2),
               (png('c2', g2.chat(cab, [m1, m2])), a2, a3),
               (png('c3', g2.chat(cab, [m1, m2, m3])), a3, a4),
               (png('c4', g2.chat(cab, [m1, m2, m3, ('out', 'STOP. Not yet.', 'rojo')])), a4, ancla(n, 'Nobody'))]
    elif n == 17:  # reloj: de 1:30 para abajo; en el STOP se congela en rojo y titila
        s, t = 90, 0.0
        while t < stop:
            b = min(stop, t + 1.0)
            tr.append((png('r%02d' % s, g2.reloj(s)), t, b)); s -= 1; t = b
        rojo = png('rr', g2.reloj(s + 1, rojo=True)); vac = None
        t = stop; k = 0
        fin = ancla(n, 'Nobody')
        while t < fin:
            b = min(fin, t + 0.35)
            if k % 2 == 0: tr.append((rojo, t, b))
            t = b; k += 1
        ex['flash'] = (stop, stop + 0.12)
    elif n == 18:  # monitor: los numeros aparecen cuando la voz los dice
        filas0 = [('HR', '112', 'verde'), ('SpO2', '97', 'cian')]
        f_r = ('NIBP  R ARM', '180/96', 'ambar'); f_l = ('NIBP  L ARM', '110/64', 'rojo')
        t_r = ancla(n, 'right.', 'a') - 0.5; t_l = ancla(n, 'left.', 'a') - 0.5
        fin = ancla(n, 'dissection,', 'b') + 0.4
        t, k = 0.0, 0
        while t < fin:
            b = min(fin, t + 1 / 10)
            filas = list(filas0)
            if t >= t_r: filas = filas[:1] + [f_r]
            if t >= t_l: filas = filas[:1] + [f_r, f_l]
            fase = (t % 1.6) / 1.6
            p = png('m%04d' % k, g2.monitor(filas, fase))
            tr.append((p, t, b)); t = b; k += 1
        ex['grade'] = True
    elif n == 19:  # respuesta a comentario
        p = png('com', g2.comentario('@nightshift_md', 'every doctor knows this. basic stuff'))
        tr.append((p, 0.0, fin_caso + 0.3))
    elif n == 20:  # pantalla dividida
        t_bot = ancla(n, 'Bottom:')
        t_fin = ancla(n, 'now.', 'b') + 0.5
        top = png('top', g2.etiqueta_mitad('WHAT MOST ORDER', ['Heparin', 'Cath lab'], True, 110))
        topx = png('topx', g2.etiqueta_mitad('WHAT MOST ORDER', ['Heparin', 'Cath lab'], True, 110, tachar=True))
        div = g2.divisor()
        def junto(nombre, *capas):
            base = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            for c in capas: base.alpha_composite(c if isinstance(c, Image.Image) else Image.open(c))
            return png(nombre, base)
        b1 = g2.etiqueta_mitad('WHAT KEEPS HIM ALIVE', [], False, 1000)
        b2 = g2.etiqueta_mitad('WHAT KEEPS HIM ALIVE', ['BP in both arms'], False, 1000)
        b3 = g2.etiqueta_mitad('WHAT KEEPS HIM ALIVE', ['BP in both arms', 'CT angio'], False, 1000)
        t_bp = ancla(n, 'Nobody'); t_ct = ancla(n, 'CT')
        tr += [(junto('s0', div, top), 0.0, t_bot),
               (junto('s1', div, top, b1), t_bot, stop),
               (junto('s2', div, topx, b1), stop, t_bp),
               (junto('s3', div, topx, b2), t_bp, t_ct),
               (junto('s4', div, topx, b3), t_ct, t_fin)]
        ex['split'] = (0.0, t_fin)
    return tr, ex

ACENTOS = ['dissection,', 'Stop.', 'kill', 'first,', '180', 'Twenty-seven']
USADOS = {}

def montar(n):
    tmp = '%s/v%02d' % (TMP, n); os.makedirs(tmp, exist_ok=True)
    d = pal(n); dur = d['dur']
    ap = APERTURA.get(n)
    if ap is None:
        # la apertura no repite la de ningun otro de la tanda
        ap = None
    sec = plan_broll(n, dur, 2000 + n, ap)
    broll = '%s/broll.mp4' % tmp; armar_broll('%02d' % n, sec, broll)
    fmt, ex = formato(n, tmp, dur)
    con_cartas = n != 20          # en el 20 la pantalla dividida ya cuenta el orden
    cartas = tarjetas_cuerpo(n, tmp, dur, con_orden=con_cartas, con_triage=con_cartas and n != 18)
    subs = subtitulos(n, ACENTOS + (['test'] if n == 17 else []), tmp)
    capa(fmt, dur, tmp + '/fmt.mov')
    capa(subs, dur, tmp + '/subs.mov')
    ent = [broll, tmp + '/fmt.mov', tmp + '/subs.mov'] + [c[0] for c in cartas]
    if 'split' in ex:
        sec2 = plan_broll(n, ex['split'][1] + 0.5, 3000 + n, None,
                          evitar=set(os.path.basename(s[0])[:-4] for s in sec[:8]))
        b2 = '%s/broll2.mp4' % tmp; armar_broll('%02db' % n, sec2, b2); ent.append(b2)
    cmd = [FF, '-y', '-loglevel', 'error']
    for e in ent: cmd += ['-i', e]
    cmd += ['-i', WORK + '/vox/V%02d.wav' % n, '-stream_loop', '-1', '-i', MUS]
    iv = len(ent)
    f = ["[0:v]split=2[bg][bl];[bl]crop=%d:260:0:1258,boxblur=22:2[blur];[bg][blur]overlay=0:1258[b0];" % W]
    cur = 'b0'
    if ex.get('grade'):
        f.append("[%s]colorbalance=rs=-0.07:gs=0.03:bs=0.09,eq=saturation=0.85:contrast=1.06[bg1];" % cur); cur = 'bg1'
    if 'split' in ex:
        a, b = ex['split']; k2 = len(ent) - 1
        f.append("[%s]split=2[full][fa];[fa]crop=%d:%d:0:%d[top];[%d:v]crop=%d:%d:0:%d,setpts=PTS-STARTPTS[bot];"
                 "[top][bot]vstack[spl];[full][spl]overlay=0:0:enable='between(t,%.2f,%.2f)'[bs];"
                 % (cur, W, H // 2, H // 4, k2, W, H // 2, H // 4, a, b)); cur = 'bs'
    f.append("color=black@1:s=%dx520:d=1[sh];[sh]format=rgba,geq=r=0:g=0:b=0:a='min(190,(Y/520)*190)'[grad];"
             "[%s][grad]overlay=0:1400:format=auto[v0];" % (W, cur)); cur = 'v0'
    if 'flash' in ex:
        a, b = ex['flash']
        f.append("color=c=0xF0452B@0.55:s=%dx%d:d=%.2f[fl];[%s][fl]overlay=0:0:enable='between(t,%.2f,%.2f)'[vf];"
                 % (W, H, dur, cur, a, b)); cur = 'vf'
    f.append("[1:v]format=rgba[fm];[%s][fm]overlay=0:0:format=auto[v1];" % cur); cur = 'v1'
    for k, (p, a, b) in enumerate(cartas):
        f.append("[%s][%d:v]overlay=0:0:enable='between(t,%.2f,%.2f)':format=auto[c%d];" % (cur, 3 + k, a, b, k)); cur = 'c%d' % k
    f.append("[2:v]format=rgba[sb];[%s][sb]overlay=0:0:format=auto[vS];" % cur); cur = 'vS'
    f.append("[%d:a]volume=1.0[va];[%d:a]volume=0.085,atrim=0:%s,afade=t=out:st=%s:d=1.2[ma];"
             "[va][ma]amix=inputs=2:duration=first:dropout_transition=0[aout]" % (iv, iv + 1, dur, dur - 1.2))
    salida = '%s/_V%02d.mp4' % (TMP, n)
    cmd += ['-filter_complex', ''.join(f), '-map', '[%s]' % cur, '-map', '[aout]', '-t', str(dur),
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', salida]
    subprocess.run(cmd, check=True)
    print('OK V%02d  %.1fs  %d planos  apertura %s' % (n, dur, len(sec), os.path.basename(sec[0][0])), flush=True)

if __name__ == '__main__':
    os.makedirs(TMP, exist_ok=True)
    a = sys.argv[1]
    for n in ([16, 17, 18, 19, 20] if a == 'todos' else [int(x) for x in a.split(',')]):
        montar(n)
