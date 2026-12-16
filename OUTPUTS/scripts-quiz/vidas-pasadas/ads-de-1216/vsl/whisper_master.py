import json
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8")
segs,_=m.transcribe("master16k.wav",language="de",word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
w=[]
for s in segs:
    for x in s.words: w.append([x.word.strip(),round(x.start,3),round(x.end,3)])
    print(f"{s.end:.0f}s",flush=True)
json.dump(w,open("words_master.json","w"),ensure_ascii=False); print("palabras",len(w))
