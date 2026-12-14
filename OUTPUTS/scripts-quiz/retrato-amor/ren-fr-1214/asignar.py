import glob,os,sys,difflib,re,unicodedata,subprocess,shutil
from faster_whisper import WhisperModel
n_=lambda s:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace("'",' ')).encode('ascii','ignore').decode()).split()
m=WhisperModel('small',device='cpu',compute_type='int8')
G={n:n_(open(f'g{n}.txt').read()) for n in range(36,46)}
for f in sorted(glob.glob(os.path.expanduser('~/Downloads/Generated Audio December 14, 2026*.wav')),key=os.path.getmtime):
    s,i=m.transcribe(f,language='fr'); s=list(s); t=n_(' '.join(x.text for x in s))
    r={n:difflib.SequenceMatcher(None,g,t,autojunk=False).ratio() for n,g in G.items()}; n=max(r,key=r.get)
    print(n,round(r[n],3),round(i.duration,1),os.path.basename(f)); 
    if r[n]<.97: print('   ',[(' '.join(G[n][a:b]),' '.join(t[c:d])) for o,a,b,c,d in difflib.SequenceMatcher(None,G[n],t,autojunk=False).get_opcodes() if o!='equal'])
    shutil.copy(f,f'g{n}_raw.wav')
