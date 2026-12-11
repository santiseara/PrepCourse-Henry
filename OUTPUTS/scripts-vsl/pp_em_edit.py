# -*- coding: utf-8 -*-
"""VSL de los post-pagos de Emergency Medicine: No Guesswork (6/12/2026).
Mismo estilo que los ads (em_edit_em.py): b-roll de TikTok, pildora de subtitulo
palabra por palabra, tarjetas de em_gfx, voz Orus a 1.20 y la cama de los ads.

Pasos:  python3 pp_em_edit.py voz P1     -> une bloques, 1.20, ASR, corta silencios, subs
        python3 pp_em_edit.py montar P1  -> render final
"""
import difflib, json, os, random, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import em_gfx as gfx

RAIZ = '/Users/santiagoseara/Desktop/emergency-medicine/.pospagos-trabajo'
WORK = RAIZ + '/work'
ADS  = '/Users/santiagoseara/Desktop/emergency-medicine/anuncios/work'
FF   = os.path.expanduser('~/bin/ffmpeg')
FP   = os.path.expanduser('~/bin/ffprobe')
TMP  = '/private/tmp/claude-501/s/299712169885/scratchpad/pp'
W, H, FPS = 1080, 1920, 30
CORTE = (1.9, 2.6)
SPEED = 1.20
HUECO_MAX, HUECO_DEJA, COLA = 0.26, 0.11, 0.30
NUM = {'one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7',
       'eight':'8','nine':'9','ten':'10','twenty':'20','thirty':'30','forty':'40',
       'fifty':'50','sixty':'60','eighty':'80','hundred':'100','eleven':'11','twelve':'12'}

def dur(f):
    return float(subprocess.run([FP,'-v','error','-show_entries','format=duration','-of','csv=p=0',f],
                                capture_output=True, text=True).stdout)

def norm(w):
    w = re.sub(r"[^a-z0-9']", '', w.lower().strip())
    return NUM.get(w, w)

# ── voz ───────────────────────────────────────────────────────────────────
def voz(k):
    os.makedirs(TMP, exist_ok=True); os.makedirs(WORK + '/vox', exist_ok=True); os.makedirs(WORK + '/subs', exist_ok=True)
    bloques = sorted(f for f in os.listdir(WORK + '/voces') if re.match(k + r'(_b\d)?\.wav$', f))
    ins, f = [], ''
    for i, b in enumerate(bloques):
        ins += ['-i', WORK + '/voces/' + b]
        f += '[%d:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur=0.35[a%d];' % (i, i)
    f += ''.join('[a%d]' % i for i in range(len(bloques))) + 'concat=n=%d:v=0:a=1,atempo=%.2f[o]' % (len(bloques), SPEED)
    rapida = TMP + '/%s_rapida.wav' % k
    subprocess.run([FF,'-y','-loglevel','error'] + ins + ['-filter_complex', f, '-map','[o]', rapida], check=True)
    # ASR en el dispositivo (tiempos reales por palabra)
    p = subprocess.run([WORK + '/bin/stt'], input=rapida + '\n', capture_output=True, text=True)
    resto = p.stdout.strip().partition('\t')[2]
    if resto.startswith('ERROR') or not resto: raise SystemExit('ASR fallo: ' + resto)
    rec = []
    for tr in resto.split('|'):
        w, a, b = tr.rsplit(';', 2); a, b = float(a), float(b)
        if b <= a: continue
        for s in w.split(): rec.append([s, a, b])
    txt = open(WORK + '/guiones/%s_en.txt' % k).read().replace('—', ' ')
    guion = [x for x in txt.split() if re.search(r'[A-Za-z0-9]', x)]
    g = [norm(x) for x in guion]; r = [norm(x[0]) for x in rec]
    sm = difflib.SequenceMatcher(None, g, r, autojunk=False)
    t = [None] * len(guion)
    for i, j, n in sm.get_matching_blocks():
        for d in range(n): t[i+d] = (rec[j+d][1], rec[j+d][2])
    if t[0] is None: t[0] = (0.0, rec[0][1])
    if t[-1] is None: t[-1] = (rec[-1][2], rec[-1][2] + 0.3)
    i = 0
    while i < len(t):
        if t[i] is not None: i += 1; continue
        j = i
        while j < len(t) and t[j] is None: j += 1
        a = t[i-1][1]; b = t[j][0] if j < len(t) else a + 0.4*(j-i)
        pesos = [len(guion[q]) + 2 for q in range(i, j)]; tot = sum(pesos); cur = a
        for q, pz in zip(range(i, j), pesos):
            paso = (b-a)*pz/tot; t[q] = (cur, cur+paso); cur += paso
        i = j
    pal = [(guion[q], t[q][0], t[q][1]) for q in range(len(guion))]
    match = sum(n for _,_,n in sm.get_matching_blocks()) / len(guion)
    # cortar silencios
    D = dur(rapida)
    inicio = max(0.0, pal[0][1] - 0.06); corr = inicio; ult = inicio
    tramos, nuevas = [], []
    for idx, (w, a, b) in enumerate(pal):
        if idx > 0:
            hueco = a - pal[idx-1][2]
            if hueco > HUECO_MAX:
                tramos.append((ult, pal[idx-1][2] + HUECO_DEJA/2)); ult = a - HUECO_DEJA/2
                corr += hueco - HUECO_DEJA
        nuevas.append((w, a - corr, b - corr))
    tramos.append((ult, min(D, pal[-1][2] + COLA)))
    f = ''.join('[0:a]atrim=%.3f:%.3f,asetpts=N/SR/TB[a%d];' % (a, b, i) for i, (a, b) in enumerate(tramos))
    f += ''.join('[a%d]' % i for i in range(len(tramos))) + 'concat=n=%d:v=0:a=1[o]' % len(tramos)
    sal = WORK + '/vox/%s.wav' % k
    subprocess.run([FF,'-y','-loglevel','error','-i',rapida,'-filter_complex',f,'-map','[o]','-ar','44100','-ac','1',sal], check=True)
    d = dur(sal)
    json.dump({'dur': round(d,3), 'palabras': [{'w':w,'a':round(a,3),'b':round(b,3)} for w,a,b in nuevas]},
              open(WORK + '/subs/%s.json' % k, 'w'), indent=1)
    print('%s  rapida %.1fs -> %.1fs  (%d silencios cortados)  match ASR %.0f%%' % (k, D, d, len(tramos)-1, match*100))

# ── planes de tarjetas (anclas = palabras del guion; 'pal@n' = n-esima aparicion) ──
PLANES = {
 'P1': {'acentos': ["close","Congratulations.","typical.","picking","always","first,","not","sign.","once.","seven","now.","below,"],
  'overlays': [
   {'tipo':'nota_voz','ini':'EM','rotulo':'Your guide is on its way','reloj':'00:04','y':250,'desde':'close','hasta':'minutes.'},
   {'tipo':'placa','numero':'180','bajada':'cards, now in your pocket','y':640,'desde':'hundred','hasta':'night.'},
   {'tipo':'triage','rotulo':'BED 6 - 3:40 AM','items':['Female, 72','Potassium 6.4','On digoxin + apixaban','Creatinine doubled'],'y':300,'desde':'Bed','hasta':'seven?'},
   {'tipo':'nota_voz','ini':'DR','rotulo':'Attending on call','reloj':'calling...','y':250,'desde':'picking','hasta':'on what.'},
   {'tipo':'placa','numero':'1-on-1','bajada':'it always picks up','y':640,'desde':'built','hasta':'behind'},
   {'tipo':'triage','rotulo':'YOU TYPE','items':['72, female, K 6.4','On digoxin + apixaban','Creatinine doubled','What first?'],'y':300,'desde':'Seventy-two,','hasta':'first?'},
   {'tipo':'orden','titulo':'IT ANSWERS IN THIS ORDER','filas':[['What to do first','first'],['What changes for her','changes'],['What not to do','not'],['When to call','call'],['The call, written for you','written']],'y':380,'desde':'seconds,','hasta':'asleep.'},
   {'tipo':'mito','mito':'It replaces your judgment','realidad':'You sign. It is your second opinion','y':420,'desde':'clear','hasta':'trust.'},
   {'tipo':'orden','titulo':'WHAT YOU GET','filas':[['Your private assistant, 24/7','assistant'],['The 3 AM Case Prompts: 50 formats','50']],'y':420,'desde':'exactly','hasta':'need'},
   {'tipo':'cierre','viejo':'$97','nuevo':'$37','linea':'once - lifetime access','y':560,'desde':'thirty-seven','hasta':'work.'},
   {'tipo':'triage','rotulo':'7-DAY GUARANTEE','items':['Use it on real shifts','One email, full refund'],'y':330,'desde':'covered','hasta':'cent.'},
   {'tipo':'placa','numero':'$37','bajada':'tap the button below','y':640,'desde':'Tap','hasta':'again.'},
  ]},
 'P2': {'acentos': ["No.","calculation.","guess","decimal","ten","row.","red,","twenty-seven.","below"],
  'overlays': [
   {'tipo':'triage','rotulo':'BED 2 - 2 AM','items':['Child, 4 years old','Seizing for 6 minutes','Weight: a guess'],'y':330,'desde':'door','hasta':'minutes.'},
   {'tipo':'orden','titulo':'THE MATH AT 2 AM','filas':[['mg per kilo','per kilo'],['x a weight you guess','guess'],['/ the concentration','concentration'],['= ml of the ampoule','ml']],'y':400,'desde':'Milligrams','hasta':'that?'},
   {'tipo':'placa','numero':'10x','bajada':'from one wrong decimal','y':640,'desde':'misplaced','hasta':'dose.'},
   {'tipo':'orden','titulo':'PART 1 - WEIGHT-BAND CHART','filas':[['9 color bands, 3 to 36 kg','9 color'],['Every drug in mg and ml','mg and ml'],['Read across one row','one row']],'y':400,'desde':'Part','hasta':'row.'},
   {'tipo':'orden','titulo':'PART 2 - 60 PEDIATRIC CARDS','filas':[['Croup, bronchiolitis, seizures','Croup'],['Anaphylaxis, DKA, ingestions','DKA'],['Same one-page format','one-page']],'y':400,'desde':'sixty','hasta':'transfer.'},
   {'tipo':'cierre','viejo':'$79','nuevo':'$27','linea':'one payment - PDF to your inbox','y':560,'desde':'twenty-seven.','hasta':0},
  ]},
 'P3': {'acentos': ["February,","twice","twenty-five","full.","eighteen.","below,"],
  'overlays': [
   {'tipo':'triage','rotulo':'DECEMBER - FEBRUARY','items':['Flu + COVID + RSV','CO from a closed garage','Falls on ice, on thinners','Withdrawal on day 3'],'y':300,'desde':'February,','hasta':'staff.'},
   {'tipo':'orden','titulo':'THE WINTER SURGE SYSTEM','filas':[['25 winter cards, one page each','25 winter'],['1-page surge triage sheet','triage']],'y':420,'desde':'Surge','hasta':'viruses.'},
   {'tipo':'cierre','viejo':'$49','nuevo':'$18','linea':'one payment - same guarantee','y':560,'desde':'Normally','hasta':0},
  ]},
 'P4': {'acentos': ["note.","lawyer,","coder.","Bulletproof","Sixty","twelve","lawsuit-proof.","ninety-seven.","kids."],
  'overlays': [
   {'tipo':'nota_voz','ini':'EM','rotulo':'Bed 6 - your note','reloj':'4:12 AM','y':250,'desde':'One','hasta':'note.'},
   {'tipo':'orden','titulo':'WHO READS YOUR NOTE','filas':[['A lawyer','lawyer'],['The coder','coder']],'y':420,'desde':'year','hasta':'happen.'},
   {'tipo':'placa','numero':'Level 5','bajada':'work, paid like a level 3','y':640,'desde':'Since','hasta':'three.@2'},
   {'tipo':'triage','rotulo':'NEW - ONLY ON THIS PAGE','items':['The Bulletproof Chart System'],'y':330,'desde':'built','hasta':'System.'},
   {'tipo':'orden','titulo':'PART 1 - 60 READY-MADE NOTES','filas':[['The differential you ruled out','differential'],['Data reviewed + risk','data'],['Return precautions','return'],['What supports a level 5','supports']],'y':400,'desde':'Sixty','hasta':'five.'},
   {'tipo':'orden','titulo':'PART 2 - HIGH-RISK DISCHARGES','filas':[['12 moments lawsuits come from','twelve'],['Chest pain sent home','chest'],['Leaving against advice','against'],['What to say + what to write','say']],'y':400,'desde':'High-Risk','hasta':'word.@2'},
   {'tipo':'mito','mito':'It makes you lawsuit-proof','realidad':'It makes your chart show your work','y':420,'desde':'legal','hasta':'did.'},
   {'tipo':'cierre','viejo':'$297','nuevo':'$97','linea':'one payment - 30-day guarantee','y':560,'desde':'regular','hasta':0},
  ]},
}

def ancla(pal, palabra, cual='a', desde=0.0):
    n = 1
    if '@' in palabra: palabra, n = palabra.split('@'); n = int(n)
    obj = palabra.split()[0].lower().strip('.,:;!?')
    vistos = 0
    for p in pal:
        if p['b'] < desde: continue
        if p['w'].lower().strip('.,:;!?') == obj:
            vistos += 1
            if vistos == n: return p[cual]
    return None

def unidades(d, acentos):
    pal = d['palabras']; acc = set(w.lower().strip('.,:;!?') for w in acentos)
    U, i = [], 0
    while i < len(pal):
        k = 2 if len(' '.join(p['w'] for p in pal[i:i+2])) <= 16 else 1
        if k == 2 and i+2 < len(pal) and len(' '.join(p['w'] for p in pal[i:i+3])) <= 20: k = 3
        g = pal[i:i+k]
        for q in range(1, len(g)):
            if g[q]['a'] - g[q-1]['b'] > 0.24 or g[q-1]['w'].endswith(('.', '?', ':', ',')):
                g = g[:q]; break
        ac = None
        for p in g:
            if p['w'].strip('.,:;!?').lower() in acc: ac = p['w']
        U.append({'t': ' '.join(p['w'] for p in g), 'ac': ac, 'a': g[0]['a'], 'b': g[-1]['b']})
        i += len(g)
    for q in range(len(U)-1): U[q]['b'] = min(U[q+1]['a'], U[q]['b'] + 0.45)
    U[-1]['b'] = min(d['dur'], U[-1]['b'] + 0.30)
    return U

def ventanas():
    cortes = []
    for base, tr in json.load(open(ADS + '/tt.json')).items():
        src = WORK + '/tiktok/' + base + '.mp4'
        if not os.path.exists(src): continue
        if os.stat(src).st_flags & 0x40000000: continue  # en la nube de iCloud (dataless): no se puede leer
        for a, b in tr:
            t = a
            while b - t >= CORTE[0]:
                dd = min(CORTE[1], b - t)
                cortes.append((src, round(t,2), round(dd,2))); t += dd
    return cortes

def plan_broll(seed, D, cortes):
    r = random.Random(seed); pool = cortes[:]; r.shuffle(pool)
    sec, t, ult, i = [], 0.0, None, 0
    while t < D:
        if i >= len(pool): i = 0; r.shuffle(pool)
        c = pool[i]; i += 1
        if c[0] == ult: continue
        dd = min(c[2], D - t)
        if dd < 0.5 and sec:
            b, a, d0 = sec[-1]; sec[-1] = (b, a, round(d0 + dd, 2)); break
        sec.append((c[0], c[1], round(dd,2))); t += dd; ult = c[0]
    return sec

def montar(k):
    d = json.load(open(WORK + '/subs/%s.json' % k)); D = d['dur']; pal = d['palabras']
    P = PLANES[k]; tmp = TMP + '/' + k; os.makedirs(tmp, exist_ok=True)
    # b-roll
    sec = plan_broll({'P1':11,'P2':22,'P3':33,'P4':44}[k], D + 0.5, ventanas())
    partes = []
    for n, (src, a, dd) in enumerate(sec):
        o = '%s/c%03d.mp4' % (tmp, n)
        subprocess.run([FF,'-y','-loglevel','error','-ss',str(a),'-t',str(dd),'-i',src,'-an',
            '-vf','scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,fps=30,setsar=1' % (W,H,W,H),
            '-c:v','libx264','-preset','veryfast','-crf','17','-fps_mode','cfr','-r','30', o], check=True)
        partes.append(o)
    open(tmp + '/l.txt','w').write('\n'.join("file '%s'" % p for p in partes))
    broll = tmp + '/broll.mp4'
    subprocess.run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',tmp+'/l.txt',
        '-c:v','libx264','-preset','veryfast','-crf','17','-fps_mode','cfr','-r','30', broll], check=True)
    # subtitulos en cuadros absolutos
    U = unidades(d, P['acentos'])
    from PIL import Image
    vacio = tmp + '/vacio.png'; Image.new('RGBA',(W,H),(0,0,0,0)).save(vacio)
    lineas, cuadro = [], 0
    for q, u in enumerate(U):
        png = '%s/u%04d.png' % (tmp, q); gfx.subtitulo(u['t'], u['ac'], png)
        ini, fin = int(round(u['a']*FPS)), int(round(u['b']*FPS))
        if ini > cuadro: lineas.append((vacio, ini-cuadro)); cuadro = ini
        fin = max(fin, cuadro + 1); lineas.append((png, fin-cuadro)); cuadro = fin
    with open(tmp + '/s.txt','w') as f:
        for p, nc in lineas: f.write("file '%s'\nduration %.6f\n" % (p, nc/FPS))
        f.write("file '%s'\n" % vacio)
    subs = tmp + '/subs.mov'
    subprocess.run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',tmp+'/s.txt',
        '-c:v','qtrle','-fps_mode','cfr','-r','30','-pix_fmt','argb', subs], check=True)
    # tarjetas
    tar = []
    for q, o in enumerate(P['overlays']):
        png = '%s/o%02d.png' % (tmp, q); tp = o['tipo']
        if tp == 'nota_voz': gfx.nota_voz(o['ini'], o['rotulo'], o['reloj'], o.get('y',250), png)
        elif tp == 'triage': gfx.tarjeta_triage(o['rotulo'], o['items'], o.get('y',330), png)
        elif tp == 'orden':  gfx.tarjeta_orden(o['titulo'], [tuple(x) for x in o['filas']], o.get('y',430), png)
        elif tp == 'mito':   gfx.mito_realidad(o['mito'], o['realidad'], o.get('y',420), png)
        elif tp == 'placa':  gfx.placa(o['numero'], o['bajada'], o.get('y',620), png)
        elif tp == 'cierre': gfx.cierre(o['viejo'], o['nuevo'], o['linea'], o.get('y',560), png)
        a = ancla(pal, o['desde'])
        if a is None: raise SystemExit('ancla no encontrada: %s / %s' % (k, o['desde']))
        a = max(0.0, a - 0.25)
        if o['hasta'] in (0, '0'): b = D
        else:
            b = ancla(pal, o['hasta'], 'b', a)
            if b is None: raise SystemExit('ancla hasta no encontrada: %s / %s' % (k, o['hasta']))
            b = min(b + 0.65, D)
        if b <= a + 0.6: b = min(a + 2.2, D)
        tar.append((png, round(a,2), round(b,2)))
    # una tarjeta se apaga cuando entra la siguiente (no se pisan)
    tar.sort(key=lambda x: x[1])
    tar = [(p, a, round(min(b, tar[q+1][1] - 0.04), 2) if q+1 < len(tar) else b) for q, (p, a, b) in enumerate(tar)]
    # composicion: degradado abajo, tarjetas, subtitulo ULTIMO
    ent = [broll, subs] + [x[0] for x in tar]
    cmd = [FF,'-y','-loglevel','error']
    for e in ent: cmd += ['-i', e]
    cmd += ['-i', WORK + '/vox/%s.wav' % k, '-stream_loop','-1','-i', ADS + '/musica.mp3']
    iv = len(ent)
    f = ["color=black@1:s=%dx520:d=1[sh];[sh]format=rgba,geq=r=0:g=0:b=0:a='min(190,(Y/520)*190)'[grad];" % W,
         "[0:v][grad]overlay=0:1400:format=auto[v0];"]
    cur = 'v0'
    for q, (p, a, b) in enumerate(tar):
        f.append("[%s][%d:v]overlay=0:0:enable='between(t,%s,%s)':format=auto[v%d];" % (cur, 2+q, a, b, q+2)); cur = 'v%d' % (q+2)
    f.append("[1:v]format=rgba[sb];[%s][sb]overlay=0:0:format=auto[vS];" % cur)
    f.append("[%d:a]volume=1.0[va];[%d:a]volume=0.075,atrim=0:%s,afade=t=out:st=%s:d=1.5[ma];[va][ma]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[aout]" % (iv, iv+1, D, D-1.5))
    sal = RAIZ + '/%s.mp4' % k
    cmd += ['-filter_complex', ''.join(f), '-map','[vS]','-map','[aout]','-t',str(D),
            '-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p',
            '-c:a','aac','-b:a','160k','-movflags','+faststart', sal]
    subprocess.run(cmd, check=True)
    print('OK %s  %.1fs  %d planos  %d tarjetas' % (sal, D, len(sec), len(tar)))
    for p, a, b in tar: print('   %6.1f-%6.1f  %s' % (a, b, os.path.basename(p)))

if __name__ == '__main__':
    {'voz': voz, 'montar': montar}[sys.argv[1]](sys.argv[2])
