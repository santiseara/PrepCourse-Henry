import json,sys,re,unicodedata,difflib
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3); N=lambda t:re.sub(r'[\W_]','',unicodedata.normalize('NFKC',t))
for k in sys.argv[1:]:
    s,_=m.transcribe(f'voz/{k}.wav',language='ja',beam_size=2,word_timestamps=True,condition_on_previous_text=False)
    W=[[w.word.strip(),float(w.start),float(w.end)] for x in s for w in x.words]; json.dump(W,open(f'voz/{k}.words.json','w'),ensure_ascii=False)
    a,b=N(open(f'voz/{k}.txt').read()),N(''.join(w[0] for w in W)); S=difflib.SequenceMatcher(None,a,b,autojunk=False); print(k,'%.3f'%S.ratio(),[(a[p:q],b[r:u]) for o,p,q,r,u in S.get_opcodes() if o!='equal' and max(q-p,u-r)>2],flush=True)
