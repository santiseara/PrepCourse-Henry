# -*- coding: utf-8 -*-
"""VERSION HEBREA (24/12/2026, copia de la DA) de los 10 ads de Emergency Medicine: mismo b-roll plano por plano que
EM01..EM10 (detectado sobre los originales, match.json), tarjetas y subtitulos en hebreo RTL, voz Orus HE. Salida final escalada a 720x1280.
Cada plano dura lo mismo x (dur_da / dur_en) y se estira con setpts para cubrir la voz italiana.
---- original:
B-roll: tramos limpios de los creativos del ganador (720x1280 -> 1080x1920).
Encima: degradado inferior + blur de la banda donde vivia SU subtitulo, mis tarjetas
y mi pildora de subtitulo palabra por palabra. Voz Orus a 1.20 + cama musical.
Uso: python3 edit_em.py <N>   (1..10)  o  'todos'
"""
import glob, json, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import em_gfx_he as gfx

EN   = '/Users/santiagoseara/Desktop/emergency-medicine/anuncios'
RAIZ = EN + '-he'
WORK = RAIZ + '/work'
MATCH = '/Users/santiagoseara/Desktop/emergency-medicine/portugues/.taller/match'
TMP = '/private/tmp/claude-501/s/796817280579/scratchpad/emhe'
POOL = WORK + '/pool'
FF   = os.path.expanduser('~/bin/ffmpeg')
W, H = 1080, 1920
CORTE = (1.9, 2.5)          # largo de cada plano
MUS   = EN + '/work/musica.mp3'

PLANES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'em_planes_he.json')))

def ventanas():
    """Cortes disponibles. Pool principal: TikTok (tt.json). Se suma lo poco
    que quedo limpio de los creativos del ganador, si existe."""
    cortes = []
    fuentes = [(WORK + '/tt.json', WORK + '/tiktok')]
    if os.path.exists(WORK + '/ventanas_final.json'):
        fuentes.append((WORK + '/ventanas_final.json', POOL))
    for js, carpeta in fuentes:
        if not os.path.exists(js): continue
        for base, tr in json.load(open(js)).items():
            for a, b in tr:
                t = a
                while b - t >= CORTE[0]:
                    d = min(CORTE[1], b - t)
                    if d >= CORTE[0]:
                        cortes.append((os.path.join(carpeta, base + '.mp4'), round(t,2), round(d,2)))
                    t += d
    return cortes

def plan_broll(n, dur, cortes):
    """Reparte planos hasta cubrir dur. Nunca dos seguidos del mismo clip."""
    r = random.Random(1000 + n)
    pool = cortes[:]
    r.shuffle(pool)
    sec, t, ult, i = [], 0.0, None, 0
    vueltas = 0
    while t < dur:
        if i >= len(pool):
            i = 0; vueltas += 1; r.shuffle(pool)
            if vueltas > 6: break
        c = pool[i]; i += 1
        if c[0] == ult: continue
        d = min(c[2], dur - t)
        if d < 1.0: break
        sec.append((c[0], c[1], round(d,2)))
        t += d; ult = c[0]
    return sec

def planos_originales(n, dur_fr):
    """Planos de EMnn detectados cuadro a cuadro (match2.py): [(clip, src, d_en)] y los escala."""
    m = json.load(open(MATCH + '/m%02d.json' % n))
    dur_en = json.load(open(EN + '/work/subs/V%02d.json' % n))['dur']
    seg = []
    for t, k, src, err in m:
        off = src - t
        if seg and seg[-1]['k'] == k and abs(off - seg[-1]['offs'][-1]) < 0.7:
            seg[-1]['offs'].append(off); seg[-1]['fin'] = t
        else:
            seg.append({'k': k, 't0': t, 'fin': t, 'offs': [off]})
    # un "plano" de menos de 0,35 s es ruido del detector (tarjeta tapando): se pega al anterior
    limpio = []
    for sg in seg:
        if limpio and (sg['fin'] - sg['t0']) < 0.35:
            limpio[-1]['fin'] = sg['fin']; continue
        if limpio and limpio[-1]['k'] == sg['k'] and abs(sorted(sg['offs'])[len(sg['offs'])//2] - sorted(limpio[-1]['offs'])[len(limpio[-1]['offs'])//2]) < 0.7:
            limpio[-1]['fin'] = sg['fin']; limpio[-1]['offs'] += sg['offs']; continue
        limpio.append(sg)
    r = dur_fr / dur_en
    sec = []
    for i, sg in enumerate(limpio):
        t1 = limpio[i+1]['t0'] if i + 1 < len(limpio) else dur_en
        off = sorted(sg['offs'])[len(sg['offs'])//2]
        d_en = t1 - sg['t0']
        sec.append((os.path.join(EN + '/work/pool_tt', sg['k'] + '.mp4'), round(max(0.0, sg['t0'] + off), 2), round(d_en, 2), r))
    return sec

def armar_broll(n, sec, out):
    partes = []
    tmp = TMP + '/_b%02d' % n
    os.makedirs(tmp, exist_ok=True)
    for k,(base, a, d, r) in enumerate(sec):
        o = '%s/c%03d.mp4' % (tmp, k)
        if not os.path.exists(o):
            subprocess.run([FF,'-y','-loglevel','error','-ss',str(a),'-t',str(d),
                '-i', base, '-an',
                '-vf','scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,setpts=%.4f*PTS,fps=30'%(W,H,W,H,r),
                '-c:v','libx264','-preset','veryfast','-crf','17','-fps_mode','cfr','-r','30', o], check=True)
        partes.append(o)
    lista = tmp + '/l.txt'
    open(lista,'w').write('\n'.join("file '%s'" % p for p in partes))
    subprocess.run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',lista,
        '-c:v','libx264','-preset','veryfast','-crf','17','-fps_mode','cfr','-r','30', out], check=True)

def capa_subs(n, subs, out):
    """Secuencia de pildoras: un PNG por unidad, concatenados con duracion."""
    tmp = TMP + '/_s%02d' % n
    os.makedirs(tmp, exist_ok=True)
    vacio = tmp + '/vacio.png'
    if not os.path.exists(vacio):
        from PIL import Image; Image.new('RGBA',(W,H),(0,0,0,0)).save(vacio)
    # 5/12/2026, el error que corria los subtitulos: encadenar duraciones
    # relativas hace que cada redondeo al cuadro de 30 fps se sume, y a los 40
    # segundos la pildora iba 1,3 s ADELANTADA de la voz. Ahora cada limite se
    # calcula en cuadros absolutos desde el cero, asi no hay nada que acumular.
    FPS = 30
    marcas = []           # (png, cuadro_inicio)
    for k, u in enumerate(subs):
        p = '%s/u%03d.png' % (tmp, k)
        if not os.path.exists(p):
            gfx.subtitulo(u['t'], u.get('ac'), p)
        ini = int(round(u['a'] * FPS))
        fin = int(round(u['b'] * FPS))
        if fin <= ini: fin = ini + 1
        if marcas and ini > marcas[-1][1]:
            pass
        marcas.append((p, ini, fin))
    lineas, cuadro = [], 0
    for p, ini, fin in marcas:
        if ini > cuadro:
            lineas.append((vacio, ini - cuadro))
            cuadro = ini
        elif ini < cuadro:
            ini = cuadro
        if fin <= cuadro: fin = cuadro + 1
        lineas.append((p, fin - cuadro))
        cuadro = fin
    lista = tmp + '/l.txt'
    with open(lista,'w') as f:
        for p, nc in lineas:
            f.write("file '%s'\nduration %.6f\n" % (p, max(nc, 1) / FPS))
        f.write("file '%s'\n" % lineas[-1][0])
    subprocess.run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',lista,
        '-c:v','qtrle','-fps_mode','cfr','-r','30','-pix_fmt','argb', out], check=True)

def unidades(n):
    """Agrupa las palabras en unidades de 1-3 palabras, como el ganador."""
    d = json.load(open(WORK + '/subs/V%02d.json' % n))
    pal = d['palabras']
    acentos = set(w.lower() for w in PLANES[str(n)].get('acentos', []))
    U, i = [], 0
    while i < len(pal):
        k = 2 if len(' '.join(p['w'] for p in pal[i:i+2])) <= 16 else 1
        if k == 2 and i+2 < len(pal) and len(' '.join(p['w'] for p in pal[i:i+3])) <= 20: k = 3
        g = pal[i:i+k]
        # 5/12/2026: no agrupar a traves de una pausa, y cortar en el punto final
        for q in range(1, len(g)):
            if g[q]['a'] - g[q-1]['b'] > 0.24 or g[q-1]['w'].endswith(('.', '?', ':')):
                g = g[:q]; break
        txt = ' '.join(p['w'] for p in g)
        ac = None
        for p in g:
            if p['w'].strip('.,:;!?').lower() in acentos: ac = p['w']
        U.append({'t': txt, 'ac': ac, 'a': g[0]['a'], 'b': g[-1]['b']})
        i += len(g)
    # cada unidad vive hasta que entra la siguiente: sin parpadeo entre palabras,
    # pero se apaga si lo que viene es un silencio de verdad.
    for q in range(len(U) - 1):
        U[q]['b'] = min(U[q+1]['a'], U[q]['b'] + 0.45)
    U[-1]['b'] = min(d['dur'], U[-1]['b'] + 0.30)
    return U, d['dur']

def ancla(n, palabra, cual='a', desde=0.0):
    """Tiempo de la primera aparicion de `palabra` despues de `desde`."""
    d = json.load(open(WORK + '/subs/V%02d.json' % n))
    nth = 1
    if '#' in palabra: palabra, nth = palabra.split('#'); nth = int(nth)
    obj = palabra.strip().lower().strip('.,:;!?')
    for p in d['palabras']:
        if p['b'] < desde: continue
        if p['w'].strip().lower().strip('.,:;!?') == obj:
            nth -= 1
            if nth == 0: return p[cual]
    return None

def tarjetas(n, dur):
    """Genera los PNG de las tarjetas del plan y devuelve [(png, a, b)]."""
    tmp = TMP + '/_t%02d' % n
    os.makedirs(tmp, exist_ok=True)
    out = []
    for k, o in enumerate(PLANES[str(n)]['overlays']):
        p = '%s/o%02d.png' % (tmp, k)
        tipo = o['tipo']
        if not os.path.exists(p):
            if tipo == 'nota_voz':   gfx.nota_voz(o['ini'], o['rotulo'], o['reloj'], o.get('y',250), p)
            elif tipo == 'triage':   gfx.tarjeta_triage(o['rotulo'], o['items'], o.get('y',330), p)
            elif tipo == 'orden':    gfx.tarjeta_orden(o['titulo'], [(f[0], f[1]) for f in o['filas']], o.get('y',430), p)
            elif tipo == 'mito':     gfx.mito_realidad(o['mito'], o['realidad'], o.get('y',420), p)
            elif tipo == 'nota':     gfx.nota_puntaje(o['valor'], o['etiqueta'], o.get('y',380), p)
            elif tipo == 'placa':    gfx.placa(o['numero'], o['bajada'], o.get('y',620), p)
            elif tipo == 'pagina':   gfx.pagina(o['titulo'], o['reconoces'], o['gravedad'], o['orden'], o['nunca'], o['antes'], o.get('y',180), p)
            elif tipo == 'cierre':   gfx.cierre(o['viejo'], o['nuevo'], o['linea'], o.get('y',560), p)
        a = ancla(n, o['desde'], 'a')
        if a is None: a = 0.0
        a = max(0.0, a - 0.25)
        if o['hasta'] == 0 or o['hasta'] == '0':
            b = dur
        else:
            b = ancla(n, o['hasta'], 'b', a)
            b = dur if b is None else min(b + 0.65, dur)
        if b <= a + 0.6: b = min(a + 2.2, dur)
        out.append((p, round(a,2), round(b,2)))
    # DA 21/12: una tarjeta se apaga cuando entra la siguiente (en la IT se pisaban ~0,7 s
    # y en el danes, mas rapido, se veian dos notas/tarjetas superpuestas)
    for k in range(len(out) - 1):
        if out[k][2] > out[k+1][1]:
            out[k] = (out[k][0], out[k][1], out[k+1][1])
    return out

def montar(n):
    U, dur = unidades(n)
    sec = planos_originales(n, dur)
    tmp = TMP
    broll = '%s/_broll%02d.mp4' % (tmp, n)
    subsv = '%s/_subs%02d.mov' % (tmp, n)
    armar_broll(n, sec, broll)
    capa_subs(n, U, subsv)
    tar = tarjetas(n, dur)
    ent = [broll, subsv] + [t[0] for t in tar]
    cmd = [FF,'-y','-loglevel','error']
    for e in ent: cmd += ['-i', e]
    cmd += ['-i', WORK + '/vox/V%02d.wav' % n]
    hay_mus = os.path.exists(MUS)
    if hay_mus: cmd += ['-stream_loop','-1','-i', MUS]
    iv = len(ent)                      # indice de la voz
    # filtro: degradado abajo + blur de la banda de SU pildora + capas
    f = []
    f.append("[0:v]split=2[bg][bl];"
             "[bl]crop=%d:260:0:1258,boxblur=22:2[blur];"
             "[bg][blur]overlay=0:1258[b1];" % W)
    f.append("color=black@1:s=%dx520:d=1[sh];[sh]format=rgba,geq=r=0:g=0:b=0:a='min(190,(Y/520)*190)'[grad];" % W)
    f.append("[b1][grad]overlay=0:1400:format=auto[v0];")
    cur = 'v0'
    # 5/12/2026: primero las tarjetas, el SUBTITULO ULTIMO. Al reves, la pagina del
    # protocolo tapaba la pildora y el 7 se veia sin un solo subtitulo.
    for k,(p,a,b) in enumerate(tar):
        f.append("[%s][%d:v]overlay=0:0:enable='between(t,%s,%s)':format=auto[v%d];" % (cur, 2+k, a, b, k+2))
        cur = 'v%d' % (k+2)
    f.append("[%d:v]format=rgba[sb];[%s][sb]overlay=0:0:format=auto,scale=720:1280:flags=lanczos,setsar=1[vS];" % (1, cur)); cur='vS'
    if hay_mus:
        f.append("[%d:a]volume=1.0[va];[%d:a]volume=0.085,atrim=0:%s,afade=t=out:st=%s:d=1.2[ma];[va][ma]amix=inputs=2:duration=first:dropout_transition=0[aout]" % (iv, iv+1, dur, dur-1.2))
        amap = '[aout]'
    else:
        f.append("[%d:a]volume=1.0[aout]" % iv); amap = '[aout]'
    salida = RAIZ + '/EM%02d_HE.mp4' % n
    cmd += ['-filter_complex', ''.join(f), '-map', '[%s]'%cur, '-map', amap,
            '-t', str(dur), '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',
            '-c:a','aac','-b:a','160k','-movflags','+faststart', salida]
    subprocess.run(cmd, check=True)
    print('OK EM%02d_HE.mp4  %.1fs  %d planos' % (n, dur, len(sec)), flush=True)

if __name__ == '__main__':
    arg = sys.argv[1]
    for n in (range(1,11) if arg == 'todos' else [int(arg)]):
        try: montar(n)
        except subprocess.CalledProcessError as e:
            print('FALLO EM%02d_HE' % n, flush=True); raise
