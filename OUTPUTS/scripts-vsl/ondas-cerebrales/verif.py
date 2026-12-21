"""Transcribe el MP4 final y lo compara con el guion."""
import sys,os,re,glob,difflib
from faster_whisper import WhisperModel
T=os.path.expanduser('~/Desktop/ondas-cerebrales/');G=T+'.taller/guiones/'
r=lambda n:open(G+n+'.txt').read()
M={'OC01':['martin_body'],'OC02':['g001'],'OC03':['g002'],'OC04':['g003'],'OC05':['hook_podcast','martin_body'],'OC06':['g007'],'OC07':['hook_noticiero','martin_body'],'OC08':['g012'],'OC09':['g023'],'OC10':['g030']}
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3)
n=lambda s:re.findall(r"[a-z0-9']+",s.lower())
for c in sys.argv[1:]:
    p=glob.glob(T+f'anuncios/{c} - *.mp4')[0]
    a=n(' '.join(r(x) for x in M[c]));t=' '.join(s.text for s in m.transcribe(p,beam_size=1)[0]);b=n(t)
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(c,round(sm.ratio(),3),'fin:',' '.join(b[-7:]),'|',[(' '.join(a[i:j]),' '.join(b[k:l])) for o,i,j,k,l in sm.get_opcodes() if o!='equal'][:9],flush=True)
