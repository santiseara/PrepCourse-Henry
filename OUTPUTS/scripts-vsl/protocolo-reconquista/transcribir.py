from faster_whisper import WhisperModel
import json
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe("work/avatar.wav", language="es", word_timestamps=True)
W=[]
for s in segs:
    for w in (s.words or []):
        W.append({"t0": round(w.start,3), "t1": round(w.end,3), "w": w.word.strip()})
json.dump(W, open("work/words0.json","w"), ensure_ascii=False)
print("palabras", len(W))
