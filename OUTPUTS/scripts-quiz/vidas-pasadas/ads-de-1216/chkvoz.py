import sys,re,difflib,unicodedata,json
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('ł','l')).encode('ascii','ignore').decode())
for k in sys.argv[1:]:
    G=open(f'voz/{k}.txt').read().split(); sg,_=m.transcribe(f'voz/{k}.wav',language='de',word_timestamps=True)
    W=[[w.word.strip(),w.start,w.end] for s in sg for w in s.words]; json.dump(W,open(f'voz/{k}.words.json','w'),ensure_ascii=False)
    a,b=[n(x) for x in G],[n(w[0]) for w in W]; s=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(k,round(s.ratio(),3),[(' '.join(G[i1:i2]),' '.join(w[0] for w in W[j1:j2])) for o,i1,i2,j1,j2 in s.get_opcodes() if o!='equal'])
