# -*- coding: utf-8 -*-
"""Montaje del VSL del Protocolo de la Reconquista (AR, 2026-12-03): clon plano por plano
de la edicion de protocolodelreconquista.shop, medida sobre sus 185 tramos.

Su edicion, tal cual:
  - 12:19, 9:16, avatar sentada a camara (sillon de cuero, biblioteca detras).
  - Cortes cada 10-20 s a B-ROLL A PANTALLA COMPLETA de 2 a 4 s. La mitad del VSL es B-roll.
  - SUBTITULOS abajo (y ~0,78 del alto), 2-4 palabras, MAYUSCULA, condensada ExtraBold,
    blancos con borde negro y UNA PALABRA sobre CAJA ROJA #E8192C.
  - PLACAS ROJAS centradas con el nombre de cada entregable y de cada bono.
  - Placa de PRECIO: "DE SOLO" blanco + el numero en VERDE.
  - Cierre: fondo negro con grilla roja, "FINALIZA TU INSCRIPCION ABAJO" y flecha roja.
  - Cama musical continua por debajo (no tiene un solo silencio a -32 dB).
Efectos de sonido: de ~/SFX/alias (regla del 25/11), nunca sintetizados.
Render por segmentos en paralelo (regla 4f), nunca un filtro unico.
Uso: python3 edit_reconquista.py <carpeta> <plan.json> <salida.mp4>
"""
import os, re, sys, json, math, difflib, subprocess
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.abspath(sys.argv[1])
PLAN = json.load(open(sys.argv[2]))
OUT = os.path.abspath(sys.argv[3])
TMP = os.environ.get('VSL_TMP', '/private/tmp/claude-501/s/597717648990/scratchpad/reconquista/vsl/_ed')
os.makedirs(TMP, exist_ok=True)
W, H, FPS = 1080, 1920, 30
NUCLEOS = int(os.environ.get('NUCLEOS', 8))
FONT = os.path.expanduser('~/Library/Fonts')
SFX = os.path.expanduser('~/SFX/alias')
CAJA_ROJA = '&H002C19E8'          # #E8192C en BGR
MUSICA_DB = float(os.environ.get('MUSICA_DB', -19))


def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('FALLO: ' + ' '.join(c[:12]) + '\n' + r.stderr[-1500:])
    return r


def norm(w):                       # el MISMO que usa el buscador de anclas (regla 1c)
    return re.sub(r'[^\w]', '', w.lower())


# ------------------------------------------------------------------ 1. palabras
words = json.load(open(f'{BASE}/work/words0.json'))
guion = open(f'{BASE}/guion/completo.txt').read()
gw = [w for w in re.split(r'\s+', guion) if w]
aw = [w['w'] for w in words]
sm = difflib.SequenceMatcher(a=[norm(x) for x in aw], b=[norm(x) for x in gw])
fin = []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(i2 - i1):
            fin.append({**words[i1 + k], 'w': gw[j1 + k]})
    elif op == 'replace':
        if i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                fin.append({**words[i1 + k], 'w': gw[j1 + k]})
        else:   # reparto a prorrata del largo (regla 0a-ter)
            t0, t1 = words[i1]['t0'], words[i2 - 1]['t1']
            tot = sum(len(x) for x in gw[j1:j2]) or 1
            acc = t0
            for x in gw[j1:j2]:
                d = (t1 - t0) * len(x) / tot
                fin.append({'t0': round(acc, 3), 't1': round(acc + d, 3), 'w': x})
                acc += d
    elif op == 'delete':
        fin += [words[i] for i in range(i1, i2)]
    elif op == 'insert' and fin:
        t0 = fin[-1]['t1']; t1 = words[i1]['t0'] if i1 < len(words) else t0 + 0.2
        tot = sum(len(x) for x in gw[j1:j2]) or 1
        acc = t0
        for x in gw[j1:j2]:
            d = max(0.02, (t1 - t0)) * len(x) / tot
            fin.append({'t0': round(acc, 3), 't1': round(acc + d, 3), 'w': x})
            acc += d
WORDS = fin
NW = [norm(w['w']) for w in WORDS]
DUR = WORDS[-1]['t1']
print(f'{len(WORDS)} palabras alineadas · voz hasta {DUR:.1f}s')


def buscar(frase, occ=0):
    t = [norm(x) for x in frase.split() if norm(x)]
    hits = [i for i in range(len(NW) - len(t) + 1) if NW[i:i + len(t)] == t]
    if not hits:
        raise SystemExit(f'ANCLA NO ENCONTRADA: "{frase}"')
    if occ >= len(hits):
        raise SystemExit(f'ANCLA "{frase}": pedi la {occ} y hay {len(hits)}')
    i = hits[occ]
    return WORDS[i]['t0'], WORDS[i + len(t) - 1]['t1'], len(hits)


# ------------------------------------------------------------------ 2. eventos
EV = []
for e in PLAN['eventos']:
    t0, t1, n = buscar(e['a'], e.get('occ', 0))
    e = dict(e); e['t0'] = round(t0 + e.get('off', 0), 2)
    e['t1'] = round(e['t0'] + e.get('dur', 3.0), 2)
    e['cand'] = n
    EV.append(e)
EV.sort(key=lambda x: x['t0'])
for a, b in zip(EV, EV[1:]):
    if a['t0'] > b['t0']:
        raise SystemExit('eventos desordenados')
print('eventos:', len(EV), '| anclas con mas de una aparicion:',
      sum(1 for e in EV if e['cand'] > 1))

for e in EV:
    if e['t'] in ('broll', 'cierre') and e['t'] != 'cierre':
        p = f"{BASE}/broll/{e['src']}.mp4"
        if not os.path.exists(p): print('FALTA CLIP:', p)
    if e['t'] == 'placa' and not os.path.exists(f"{BASE}/placas/{e['src']}.png"):
        print('FALTA PLACA:', e['src'])
brolls = [e for e in EV if e['t'] in ('broll', 'cierre')]
for a, b in zip(brolls, brolls[1:]):
    if b['t0'] < a['t1'] + 0.1:
        raise SystemExit(f"B-rolls encimados: {a['a']!r} y {b['a']!r}")
    if b['t0'] - a['t1'] < 6:
        print(f"  ojo: solo {b['t0']-a['t1']:.1f}s entre {a['src']} y {b['src']}")

if os.environ.get('VALIDAR') == '1':
    for e in EV:
        print(f"  {e['t0']:7.1f}  {e['t']:6s} {e.get('src',''):12s} {e['a'][:46]}")
    raise SystemExit('--- solo validacion ---')

# ------------------------------------------------------------------ 3. subtitulos
def bloques():
    out, cur = [], []
    for w in WORDS:
        cur.append(w)
        cierra = len(cur) >= 3 or re.search(r'[.,:;!?…]$', w['w'])
        if cierra:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def ass_escape(s):
    return s.replace('{', '(').replace('}', ')').replace('\\', '/')


MUDOS = [(e['t0'], e['t1']) for e in EV if e['t'] == 'cierre' or e.get('mudo')]
lineas = []
for bl in bloques():
    t0, t1 = bl[0]['t0'], bl[-1]['t1'] + 0.06
    if any(t0 < m1 and t1 > m0 for m0, m1 in MUDOS):
        continue
    pal = [ass_escape(re.sub(r'[«»"]', '', w['w'])).upper() for w in bl]
    pal = [p.rstrip('.,:;') for p in pal]
    # la palabra destacada: la mas larga del bloque si tiene 5+ letras
    i = max(range(len(pal)), key=lambda k: len(norm(pal[k])))
    txt = []
    for k, p in enumerate(pal):
        if k == i and len(norm(p)) >= 5:
            txt.append('{\\rCaja}' + p + '{\\rSub}')
        else:
            txt.append(p)
    lineas.append((t0, t1, ' '.join(txt)))


def hms(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'


ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Barlow Condensed ExtraBold,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,7,4,2,60,60,360,1
Style: Caja,Barlow Condensed ExtraBold,80,&H00FFFFFF,&H00FFFFFF,{CAJA_ROJA},{CAJA_ROJA},0,0,0,0,100,100,1,0,3,5,0,2,60,60,360,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for t0, t1, t in lineas:
    ass += f'Dialogue: 0,{hms(t0)},{hms(t1)},Sub,,0,0,0,,{t}\n'
open(f'{TMP}/subs.ass', 'w').write(ass)
print('subtitulos:', len(lineas), 'bloques')

# ------------------------------------------------------------------ 4. segmentos
cortes = {0.0, DUR + 0.6}
for e in EV:
    cortes.add(e['t0']); cortes.add(min(e['t1'], DUR + 0.6))
C = sorted(cortes)
if os.environ.get('HASTA'):
    lim=float(os.environ['HASTA']); C=[c for c in C if c<=lim]+[lim]
# Los cortes muy juntos se FUSIONAN con el anterior; descartarlos abria un hueco
# en la linea de tiempo y la voz se corria.
Cq = []
for c in C:
    if not Cq or c * FPS - Cq[-1] * FPS >= 2.5:
        Cq.append(c)
Cq[-1] = C[-1]
SEG = [(Cq[i], Cq[i + 1]) for i in range(len(Cq) - 1)]
print('segmentos:', len(SEG))

AV = f'{BASE}/work/avatar.mp4'
BR = f'{BASE}/broll'
PL = f'{BASE}/placas'


def recorte_ass(t0, t1, path):
    ev = []
    for a, b, t in lineas:
        if b <= t0 or a >= t1: continue
        ev.append(f'Dialogue: 0,{hms(max(0,a-t0))},{hms(min(t1,b)-t0)},Sub,,0,0,0,,{t}\n')
    cab = ass.split('[Events]')[0] + '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
    open(path, 'w').write(cab + ''.join(ev))
    return len(ev)


def dur_src(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', p], capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except Exception: return 5.0


def hacer(idx):
    t0, t1 = SEG[idx]
    # Los limites se cuantizan a frame y el largo se pide en FRAMES, no en segundos:
    # con -t cada segmento perdia hasta un frame y los 139 acumulaban 3,5 s de deriva
    # contra la voz (medido el 3/12). Asi la suma da exactamente round(total*FPS).
    f0, f1 = round(t0 * FPS), round(t1 * FPS)
    nf = max(1, f1 - f0)
    t0, t1 = f0 / FPS, f1 / FPS
    d = nf / FPS
    dm = d + 0.25                                   # colchon para las entradas
    sub = f'{TMP}/s{idx:04d}.ass'
    n = recorte_ass(t0, t1, sub)
    out = f'{TMP}/s{idx:04d}.mp4'
    if os.path.exists(out) and os.path.getsize(out) > 20000 and os.environ.get('REUSAR') == '1':
        return out
    act = [e for e in EV if e['t0'] <= t0 + 0.01 and e['t1'] >= t1 - 0.01]
    br = next((e for e in act if e['t'] in ('broll', 'cierre')), None)
    placas = [e for e in act if e['t'] == 'placa']
    ins, fc, maps = [], [], []
    if br and br['t'] == 'cierre':
        ins += ['-loop', '1', '-t', f'{dm:.3f}', '-i', f'{PL}/cierre.png']
        fc.append(f'[0:v]scale={W}:{H},fps={FPS},format=yuv420p[v0]')
    elif br:
        src = f"{BR}/{br['src']}.mp4"
        sd = dur_src(src)
        off = br['t0'] - (br['t0'] if True else 0)
        ss = max(0.0, min(br.get('ss', 0.0), max(0.0, sd - d)))
        if sd - ss < d + 0.05:                 # el clip es corto: lo estiro
            f = d / max(0.4, sd - ss)
            ins += ['-ss', f'{ss:.2f}', '-i', src]
            fc.append(f'[0:v]setpts={f:.4f}*PTS,scale={W}:{H},fps={FPS},format=yuv420p,trim=duration={dm:.3f},setpts=PTS-STARTPTS[v0]')
        else:
            ins += ['-ss', f'{ss:.2f}', '-t', f'{dm:.3f}', '-i', src]
            fc.append(f'[0:v]scale={W}:{H},fps={FPS},format=yuv420p,setpts=PTS-STARTPTS[v0]')
    else:
        ins += ['-ss', f'{t0:.3f}', '-t', f'{dm:.3f}', '-i', AV]
        fc.append(f'[0:v]scale={W}:{H},fps={FPS},format=yuv420p,setpts=PTS-STARTPTS[v0]')
    cur = 'v0'; k = 1
    for p in placas:
        ins += ['-loop', '1', '-t', f'{dm:.3f}', '-i', f"{PL}/{p['src']}.png"]
        fin_in = max(0.0, p['t0'] - t0)
        fc.append(f"[{k}:v]format=rgba,scale={W}:{H},fade=t=in:st=0:d=0.25:alpha=1,"
                  f"fade=t=out:st={max(0.1,d-0.3):.2f}:d=0.3:alpha=1[p{k}]")
        fc.append(f'[{cur}][p{k}]overlay=0:0:format=auto[o{k}]')
        cur = f'o{k}'; k += 1
    if n:
        fc.append(f"[{cur}]subtitles='{sub}':fontsdir='{FONT}'[vf]")
        cur = 'vf'
    run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y'] + ins +
        ['-filter_complex', ';'.join(fc), '-map', f'[{cur}]', '-an',
         '-frames:v', str(nf),
         '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
         '-r', str(FPS), '-video_track_timescale', '15360', out])
    return out


with ThreadPoolExecutor(NUCLEOS) as ex:
    list(ex.map(hacer, range(len(SEG))))
print('segmentos renderizados')

with open(f'{TMP}/concat.txt', 'w') as f:
    for i in range(len(SEG)):
        f.write(f"file '{TMP}/s{i:04d}.mp4'\n")
run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0',
     '-i', f'{TMP}/concat.txt', '-c', 'copy', f'{TMP}/video.mp4'])

# ------------------------------------------------------------------ 5. audio
voz = f'{BASE}/work/avatar.wav'
musica = PLAN.get('musica')
sfxs = [e for e in EV if e['t'] == 'sfx']
ins = ['-i', AV]
fc = [f'[0:a]aresample=48000,asplit=2[vz1][vz2]']
mix = ['[vz1]']
k = 1
if musica:
    ins += ['-stream_loop', '-1', '-i', musica]
    fc.append(f'[{k}:a]aresample=48000,atrim=duration={DUR+1.2:.2f},volume={MUSICA_DB}dB,'
              f'afade=t=in:st=0:d=2,afade=t=out:st={DUR-3:.2f}:d=3[mus]')
    fc.append('[mus][vz2]sidechaincompress=threshold=0.05:ratio=5:attack=20:release=400[musd]')
    mix.append('[musd]')
    k += 1
else:
    fc.append('[vz2]anullsink')
for e in sfxs:
    p = f"{SFX}/{e['src']}.wav"
    if not os.path.exists(p):
        print('falta sfx', p); continue
    ins += ['-i', p]
    fc.append(f"[{k}:a]aresample=48000,volume={e.get('db',-8)}dB,adelay={int(e['t0']*1000)}|{int(e['t0']*1000)}[x{k}]")
    mix.append(f'[x{k}]')
    k += 1
fc.append(''.join(mix) + f'amix=inputs={len(mix)}:duration=first:normalize=0:dropout_transition=0[a]')
run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y'] + ins +
    ['-filter_complex', ';'.join(fc), '-map', '[a]', '-c:a', 'pcm_s16le', f'{TMP}/mix.wav'])

run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'{TMP}/video.mp4', '-i', f'{TMP}/mix.wav',
     '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '21', '-maxrate', '8M', '-bufsize', '12M',
     '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', OUT])
print('LISTO ->', OUT)
