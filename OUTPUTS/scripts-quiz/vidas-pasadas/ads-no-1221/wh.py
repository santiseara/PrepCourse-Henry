import json,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
for k in sys.argv[1:]:
    sg,_=m.transcribe(f'voz/{k}.wav',language='no',word_timestamps=True)
    W=[[w.word.strip(),float(w.start),float(w.end)] for s in sg for w in s.words]; json.dump(W,open(f'voz/{k}.words.json','w'),ensure_ascii=False); print(k,len(W),flush=True)
