import json
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
for k in ['v1','v2','v3e','v3s','v4','v5','v6']:
    sg,_=m.transcribe(f'voz/{k}.wav',language='sk',word_timestamps=True)
    W=[[w.word.strip(),float(w.start),float(w.end)] for s in sg for w in s.words]; json.dump(W,open(f'voz/{k}.words.json','w'),ensure_ascii=False); print(k,len(W),flush=True)
