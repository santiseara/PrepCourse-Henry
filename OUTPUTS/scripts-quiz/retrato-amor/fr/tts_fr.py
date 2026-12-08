# -*- coding: utf-8 -*-
"""Voz de Martine (Leda, gemini-3.1-flash-tts-preview) con el estilo en speechMetadata.style
(los 3.x leen en voz alta el estilo pegado adelante del texto) y reintento si vuelve sin audio.
Uso: python3 tts_fr.py guion.txt salida.wav estilo.txt"""
import base64, io, json, os, sys, time, urllib.error, urllib.request, wave
KEY = os.environ["GEMINI_API_KEY"]; MODEL = os.environ.get("TTS_MODEL", "gemini-3.1-flash-tts-preview"); VOICE = os.environ.get("TTS_VOICE", "Leda")
txt, out, sty = sys.argv[1], sys.argv[2], sys.argv[3]
part = {"text": open(sty).read().strip() + " Lis uniquement le texte qui suit :\n\n" + open(txt).read().strip()}  # el 3.1 no acepta speechMetadata (400) y no lee el estilo pegado adelante
safety = [{"category": c, "threshold": "BLOCK_NONE"} for c in ["HARM_CATEGORY_HARASSMENT", "HARM_CATEGORY_HATE_SPEECH", "HARM_CATEGORY_SEXUALLY_EXPLICIT", "HARM_CATEGORY_DANGEROUS_CONTENT"]]
body = {"contents": [{"parts": [part]}], "safetySettings": safety,
        "generationConfig": {"responseModalities": ["AUDIO"], "temperature": float(os.environ.get("TTS_TEMP", 1.0)),
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
for i in range(int(os.environ.get("TTS_TRIES", 3))):
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={KEY}",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e:
        m = e.read().decode("utf-8", "replace"); sys.stderr.write(f"HTTP {e.code}: {m[:400]}\n"); raise SystemExit(2 if "per day" in m else 4)
    c = d["candidates"][0]
    if "content" not in c:
        print(f"{txt}: intento {i+1} vacío, finishReason={c.get('finishReason')}", flush=True); time.sleep(20); continue
    pcm, rate = b"", 24000
    for p in c["content"]["parts"]:
        inl = p.get("inlineData") or p.get("inline_data")
        if not inl: continue
        raw = base64.b64decode(inl["data"]); mt = inl.get("mimeType", "")
        if raw[:4] == b"RIFF":
            with wave.open(io.BytesIO(raw)) as rw: rate = rw.getframerate(); pcm += rw.readframes(rw.getnframes())
        else:
            pcm += raw
            if "rate=" in mt: rate = int(mt.split("rate=")[1].split(";")[0])
    with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
    print(out, round(len(pcm) / 2 / rate, 2), "s"); break
else:
    raise SystemExit("sin audio")
