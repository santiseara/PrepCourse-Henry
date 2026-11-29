# -*- coding: utf-8 -*-
"""Voces EN (britanico): (1) corta el bloque de estilo que el 3.8 lee en voz alta (Whisper, busca el arranque del guion),
(2) mide F0 por cepstrum, (3) juez de acento britanico con gemini-3.5-flash.
Uso: python3 voz_en_control.py cortar S3_a.wav S3.txt S3_cut.wav | f0 x.wav | juez x.wav"""
import sys, os, re, json, base64, difflib, subprocess, urllib.request
import numpy as np, soundfile as sf
FF = os.path.expanduser('~/bin/ffmpeg')
norm = lambda w: re.sub(r'[^\w]', '', w.lower())

def cortar(wav, txt, out):
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(wav, language='en', word_timestamps=True, beam_size=3)
    wd = [(w.start, w.end, norm(w.word)) for s in segs for w in s.words]
    sc = [norm(x) for x in open(txt).read().split()][:6]
    best, bi = 0, 0
    for i in range(len(wd)):
        r = difflib.SequenceMatcher(None, [x[2] for x in wd[i:i+6]], sc).ratio()
        if r > best: best, bi = r, i
    t0 = max(0, wd[bi][0] - 0.08)
    # el estilo termina en 'that follows:' -> si quedo detras del corte, se corta despues de 'follows'
    su = [w for w in wd if w[2] == 'follows' and w[0] < t0 + 6]
    if su and su[-1][1] + 0.12 > t0: t0 = su[-1][1] + 0.12
    subprocess.run([FF, '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-i', wav, out], check=True)
    print(f'{os.path.basename(wav)}: guion arranca en {t0:.2f}s (match {best:.2f}) -> {out}')

def f0(wav):
    x, sr = sf.read(wav)
    if x.ndim > 1: x = x.mean(1)
    fr = int(0.04*sr); hop = int(0.01*sr); vals = []
    for i in range(0, len(x)-fr, hop):
        s = x[i:i+fr] * np.hanning(fr)
        if np.sqrt((s**2).mean()) < 0.02: continue
        c = np.fft.irfft(np.log(np.abs(np.fft.rfft(s, 4096)) + 1e-9))
        lo, hi = int(sr/300), int(sr/70)
        q = lo + np.argmax(c[lo:hi]); vals.append(sr/q)
    print(f'{os.path.basename(wav)}: F0 mediana {np.median(vals):.0f} Hz')

def juez(wav):
    key = os.environ['GEMINI_API_KEY']
    subprocess.run([FF, '-v', 'error', '-y', '-i', wav, '-ac', '1', '-ar', '16000', '/tmp/_j.mp3'], check=True)
    b = base64.b64encode(open('/tmp/_j.mp3', 'rb').read()).decode()
    q = ('You are a casting director for TV and social adverts in the United Kingdom. '
         'Listen to this voice-over and answer in strict JSON: '
         '{"variety":"...","native_or_ai":"...","naturalness_out_of_10":n,"misread_words":["..."],"sex":"...","comment":"..."}. '
         'Be demanding: a Londoner has to believe it is a native British man - not American, '
         'not Australian, not Irish, and not synthetic.')
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mp3", "data": b}}, {"text": q}]}],
            "generationConfig": {"responseMimeType": "application/json"}}
    req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{os.environ.get("JUEZ","gemini-3.5-flash")}:generateContent?key={key}',
                                 data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    d = json.load(urllib.request.urlopen(req, timeout=180))
    print(os.path.basename(wav), d['candidates'][0]['content']['parts'][0]['text'])

if __name__ == '__main__':
    {'cortar': cortar, 'f0': f0, 'juez': juez}[sys.argv[1]](*sys.argv[2:])
