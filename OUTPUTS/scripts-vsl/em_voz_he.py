# -*- coding: utf-8 -*-
"""Emergency Medicine HE (24/12/2026, copia de la DA): de la voz cruda de AI Studio (voces/VXX.wav) a
vox/VXX.wav (silencios recortados + atempo 1.20) y subs/VXX.json (tiempo por palabra del guion).
Tiempos: faster-whisper con word_timestamps; el texto del subtitulo sale del guion (difflib)."""
import json, os, re, subprocess, sys, difflib, unicodedata
W  = '/Users/santiagoseara/Desktop/emergency-medicine/anuncios-he/work'
FF = os.path.expanduser('~/bin/ffmpeg'); FP = os.path.expanduser('~/bin/ffprobe')
SPEED = 1.00   # DA: igual que la IT (medido 21/12)
HUECO_MAX, HUECO_DEJA, COLA = 0.26, 0.20, 0.22
_DK = str.maketrans({'æ':'ae','ø':'oe','å':'aa'})
def _base(w):
    w = unicodedata.normalize('NFKD', w.lower().translate(_DK)); w = ''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9א-ת]", '', w)
NUM = {_base(k): v for k, v in json.load(open(W + '/num_he.json', encoding='utf-8')).items()}
def norm(w):
    w = _base(w)
    return NUM.get(w, w)
def dur(f): return float(subprocess.run([FP,'-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def guion(n):
    t = open('%s/guiones/V%02d_he.txt' % (W, n), encoding='utf-8').read().replace('«','').replace('»','').replace('„','').replace('”','')
    return [p for p in t.split() if re.search(r'\w', p)]
_m = None
def asr(wav):
    global _m
    from faster_whisper import WhisperModel
    if _m is None: _m = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=5)
    # 22/12: sin condition_on_previous_text el medium se salteaba tramos enteros de la V10
    segs, _ = _m.transcribe(wav, language="he", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    out = []
    for s in segs:
        for w in s.words:
            for sub in re.split(r"[\s\-־]+", w.word.strip()):
                if not sub: continue
                # DA: el ASR escribe 180 / 149 / 2011 en cifras y el guion "hundrede og firs":
                # se parte en las mismas piezas que el guion, repartiendo el tiempo
                m = re.fullmatch(r'[^0-9]*([0-9]{2,4})[^0-9]*', sub)
                pz = []
                if m:   # HE: 180 -> 100 80, 69 -> 60 9, 2011 -> 2000 1 10 (como el guion, via num_he.json)
                    v = int(m.group(1))
                    if v >= 1000: pz.append(str(v//1000*1000)); v %= 1000
                    if v >= 100: pz.append(str(v//100*100)); v %= 100
                    if v > 10 and v < 20: pz += [str(v-10), '10']
                    elif v: pz += [str(v//10*10)] if v % 10 == 0 else ([str(v//10*10)] if v >= 20 else []) + [str(v % 10)]
                if len(pz) > 1:
                    paso = (w.end - w.start) / len(pz)
                    for q, x in enumerate(pz): out.append([x, w.start + q*paso, w.start + (q+1)*paso])
                else:
                    out.append([sub, w.start, w.end])
    return out
def alinear(g, rec):
    # el guion se compara partido igual que el ASR (guiones y apostrofos), y se vuelve a juntar
    piezas, dueno = [], []
    for i, p in enumerate(g):
        for sub in re.split(r"[\-־]+", p):
            if norm(sub): piezas.append(norm(sub)); dueno.append(i)
    r = [norm(x[0]) for x in rec]
    sm = difflib.SequenceMatcher(None, piezas, r, autojunk=False)
    t = [None]*len(g)
    for i, j, k in sm.get_matching_blocks():
        for d in range(k):
            gi = dueno[i+d]; a, b = rec[j+d][1], rec[j+d][2]
            t[gi] = (a, b) if t[gi] is None else (min(t[gi][0], a), max(t[gi][1], b))
    if t[0] is None: t[0] = (rec[0][1], rec[0][2])
    if t[-1] is None: t[-1] = (rec[-1][1], rec[-1][2])
    i = 0
    while i < len(t):
        if t[i] is not None: i += 1; continue
        j = i
        while t[j] is None: j += 1
        a, b = t[i-1][1], t[j][0]
        pes = [len(g[k])+2 for k in range(i, j)]; tot = sum(pes); cur = a
        for k, pz in zip(range(i, j), pes):
            paso = (b-a)*pz/tot; t[k] = (cur, cur+paso); cur += paso
        i = j
    cubiertas = sum(1 for x in sm.get_matching_blocks() for _ in range(x[2]))
    return [(g[k], t[k][0], t[k][1]) for k in range(len(g))], cubiertas/len(piezas)
def silencios(wav):
    r = subprocess.run([FF,'-v','info','-i',wav,'-af','silencedetect=noise=-38dB:d=%.2f' % HUECO_MAX,'-f','null','-'],capture_output=True,text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return list(zip(ini, fin))
def procesar(n):
    cruda = '%s/voces/V%02d.wav' % (W, n); D = dur(cruda)
    # 1) silencios reales (energia), no los huecos del ASR: cada uno queda en HUECO_DEJA
    sil = silencios(cruda); tramos, t = [], 0.0
    for a, b in sil:
        if a <= 0.05: t = max(0.0, b - 0.06); continue          # arranque
        if b >= D - 0.05: break                                  # cola
        tramos.append((t, a + HUECO_DEJA/2)); t = b - HUECO_DEJA/2
    fin = D
    if sil and sil[-1][1] >= D - 0.05: fin = min(D, sil[-1][0] + COLA)
    tramos.append((t, fin))
    f = ''.join('[0:a]atrim=%.3f:%.3f,asetpts=N/SR/TB[a%d];' % (a, b, i) for i, (a, b) in enumerate(tramos))
    f += ''.join('[a%d]' % i for i in range(len(tramos))) + 'concat=n=%d:v=0:a=1,atempo=%.2f[o]' % (len(tramos), SPEED)
    sal = '%s/vox/V%02d.wav' % (W, n)
    subprocess.run([FF,'-y','-v','error','-i',cruda,'-filter_complex',f,'-map','[o]','-ar','44100','-ac','1',sal], check=True)
    d = dur(sal)
    # 2) tiempos de cada palabra medidos sobre el audio FINAL
    g = guion(n); rec = asr(sal)
    pal, cob = alinear(g, rec)
    json.dump({'dur': round(d,3), 'cobertura': round(cob,3),
               'palabras': [{'w': w, 'a': round(a,3), 'b': round(b,3)} for w, a, b in pal]},
              open('%s/subs/V%02d.json' % (W, n), 'w'), ensure_ascii=False, indent=1)
    print('V%02d  cruda %.1fs -> %.1fs  cobertura del guion %.0f%%  (%d silencios recortados)' % (n, D, d, cob*100, len(tramos)-1), flush=True)
    return rec
if __name__ == '__main__':
    ns = range(1, 11) if sys.argv[1] == 'todos' else [int(x) for x in sys.argv[1:]]
    for n in ns: procesar(n)
