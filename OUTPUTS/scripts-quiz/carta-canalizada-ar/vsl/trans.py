from faster_whisper import WhisperModel; import json
m=WhisperModel('small',compute_type='int8',cpu_threads=5)
s,_=m.transcribe('voz.wav',language='es',word_timestamps=True)
W=[(w.word.strip(),round(w.start,2),round(w.end,2)) for x in s for w in x.words]; json.dump(W,open('w.json','w'),ensure_ascii=False); print(len(W))
