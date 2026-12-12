# Verifica bloques TTS contra el guion con whisper medium: cobertura, palabras de más (repeticiones) y dónde termina el guion.
# uso: LANG_W=hu python3 chequeo.py <carpeta voz> b2 b3 ...
import sys, os, re, json, difflib, unicodedata
from faster_whisper import WhisperModel
D = sys.argv[1]; LANG = os.environ.get('LANG_W', 'en')
m = WhisperModel(os.environ.get('WM', 'medium'), device='cpu', compute_type='int8')
def n(t): t = unicodedata.normalize('NFD', t.lower()); return re.sub(r'[^a-z0-9]', '', ''.join(c for c in t if unicodedata.category(c) != 'Mn'))
for b in sys.argv[2:]:
    segs, _ = m.transcribe(f'{D}/{b}.wav', language=LANG, word_timestamps=True, vad_filter=True, condition_on_previous_text=False)
    W = [[x.word.strip(), x.start, x.end] for s in segs for x in s.words]
    W = [w for w in W if n(w[0])]
    G = [n(x) for x in open(f'{D}/{b}.txt').read().split() if n(x)]
    H = [n(w[0]) for w in W]
    sm = difflib.SequenceMatcher(None, G, H, autojunk=False)
    cov = sum(bl.size for bl in sm.get_matching_blocks()) / len(G)
    extra = []; falta = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ('insert', 'replace') and j2 - j1 >= 5: extra.append((round(W[j1][1], 1), round(W[j2-1][2], 1), ' '.join(w[0] for w in W[j1:j2])[:120]))
        if op in ('delete', 'replace') and i2 - i1 >= 5: falta.append((i1, ' '.join(open(f'{D}/{b}.txt').read().split()[i1:i2])[:120]))
    last = [bl for bl in sm.get_matching_blocks() if bl.size][-1]
    fin = W[last.b + last.size - 1][2]
    json.dump(W, open(f'{D}/{b}.words.json', 'w'), ensure_ascii=False)
    print(b, 'cobertura', round(cov, 3), '· fin guion', round(fin, 2), '· fin audio', round(W[-1][2], 2), flush=True)
    for e in extra: print('   DE MÁS', e)
    for f in falta: print('   FALTA', f)
