# controla que cada voz diga SU guion: python3 voz_ctl.py wav txt [...]
import sys,re,json,difflib,unicodedata,os
from faster_whisper import WhisperModel
def n(t):
    t=unicodedata.normalize('NFD',t.lower()); return re.sub(r'[^a-z0-9 ]','',''.join(c for c in t if unicodedata.category(c)!='Mn')).replace(' ','')
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
a=sys.argv[1:]
for w,t in zip(a[::2],a[1::2]):
    c=w[:-4]+'.words.json'
    if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime(w): W=json.load(open(c))
    else:
        s,_=m.transcribe(w,language='sl',word_timestamps=True,condition_on_previous_text=False); W=[[x.word.strip(),x.start,x.end] for q in s for x in q.words]; json.dump(W,open(c,'w'),ensure_ascii=False)
    g=n(open(t,encoding='utf-8').read()); h=n(' '.join(x[0] for x in W)); print(os.path.basename(w),'letras',round(difflib.SequenceMatcher(None,g,h,autojunk=False).ratio(),3),len(g),len(h),'| fin:',' '.join(x[0] for x in W[-7:]),flush=True)
