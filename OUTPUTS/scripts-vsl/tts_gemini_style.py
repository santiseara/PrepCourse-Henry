# -*- coding: utf-8 -*-
"""Voz en off con Gemini TTS pasando el estilo por `speechMetadata.style`.

1/12/2026: los modelos 3.x (3.1, 3.8 y 3.8-lite) LEEN EN VOZ ALTA cualquier bloque de estilo
que se les ponga adelante del texto, aunque termine en dos puntos y aunque sea de una sola linea
(una frase de 4,6 s paso a 11,2 s). `systemInstruction` devuelve 400 "Developer instruction is not
enabled for this model". El campo que SI obedecen sin leerlo es **`speechMetadata.style`**, pegado
al part del texto: la misma frase volvio a durar 4,2 s con el estilo puesto.

Sin esto, los 3.x hablan en espanol NEUTRO aunque el texto este en voseo: el voseo queda en las
palabras ("tocá", "hacés") pero la fonetica no es rioplatense. Santiago lo escucho en 4 de 6 ads.

Uso: TTS_MODEL=gemini-3.8-flash-lite-tts TTS_VOICE=Despina python3 tts_gemini_style.py guion.txt salida.wav estilo.txt
"""
import base64, io, json, os, sys, urllib.error, urllib.request, wave

KEY = os.environ["GEMINI_API_KEY"]
MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-lite-tts")
VOICE = os.environ.get("TTS_VOICE", "Despina")

txt_path, out_path = sys.argv[1], sys.argv[2]
style_path = sys.argv[3] if len(sys.argv) > 3 else None
text = open(txt_path).read().strip()
style = open(style_path).read().strip() if style_path else None

part = {"text": text}
if style:
    part["speechMetadata"] = {"style": style}
body = {
    "contents": [{"parts": [part]}],
    "generationConfig": {
        "responseModalities": ["AUDIO"],
        "temperature": float(os.environ.get("TTS_TEMP", 1.0)),
        "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}},
    },
}
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={KEY}",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=int(os.environ.get("TTS_TIMEOUT", "300"))) as r:
        d = json.load(r)
except urllib.error.HTTPError as e:
    msg = e.read().decode("utf-8", "replace")
    sys.stderr.write(f"HTTP {e.code}: {msg[:400]}\n")
    # 2 = cuota del DIA agotada (son 10 pedidos por dia POR MODELO) - 3 = cuota por minuto
    raise SystemExit(2 if "per day" in msg else (3 if e.code == 429 else 4))

parts = d["candidates"][0]["content"]["parts"]
pcm, rate = b"", 24000
for p in parts:
    inl = p.get("inlineData") or p.get("inline_data")
    if not inl:
        continue
    raw = base64.b64decode(inl["data"])
    mt = inl.get("mimeType", inl.get("mime_type", ""))
    if raw[:4] == b"RIFF":
        with wave.open(io.BytesIO(raw), "rb") as rw:
            rate = rw.getframerate(); pcm += rw.readframes(rw.getnframes())
    else:
        pcm += raw
        if "rate=" in mt:
            rate = int(mt.split("rate=")[1].split(";")[0])
if not pcm:
    raise SystemExit("sin audio: " + json.dumps(d)[:600])
with wave.open(out_path, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
print(out_path, round(len(pcm) / 2 / rate, 2), "s")
