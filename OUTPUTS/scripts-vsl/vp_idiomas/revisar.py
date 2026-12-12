import json,sys,re,difflib,unicodedata
from faster_whisper import WhisperModel
import os; LANG=os.environ.get("LANG_W","en")
m=WhisperModel("small",device="cpu",compute_type="int8")
def n(t): t=unicodedata.normalize('NFD',t.lower()); return re.sub(r'[^a-z0-9 ]','',''.join(c for c in t if unicodedata.category(c)!='Mn'))
R={}
for b in sys.argv[1:]:
    segs,_=m.transcribe(f"{b}.wav",language=LANG,word_timestamps=True,vad_filter=True)
    W=[[x.word.strip(),x.start,x.end] for s in segs for x in s.words]
    G=n(open(f"{b}.txt").read()).split(); H=[n(w[0]) for w in W]
    r=difflib.SequenceMatcher(None,G,H,autojunk=False).ratio()
    R[b]=dict(ratio=round(r,3),palabras=len(W),fin=round(W[-1][2],1) if W else 0,ultimas=' '.join(x[0] for x in W[-6:]))
    print(b,R[b],flush=True)
json.dump(R,open('revision.json','w'),ensure_ascii=False)
