# Whisper JP por tramo del master (2 procesos, 2 hilos) + control del texto por caracter
import json,os,subprocess,sys,re,unicodedata,difflib
P=os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
N=lambda t:re.sub(r'[\W_]','',unicodedata.normalize('NFKC',t))
if len(sys.argv)>1:
    k=sys.argv[1]; from faster_whisper import WhisperModel
    m=WhisperModel(os.environ.get('WM','small'),device='cpu',compute_type='int8',cpu_threads=2)
    s,_=m.transcribe(f'tr/{k}c.wav',language='ja',beam_size=1,word_timestamps=True,condition_on_previous_text=False)
    w=[[x.word.strip(),round(float(x.start),3),round(float(x.end),3)] for q in s for x in q.words]; json.dump(w,open(f'tr/{k}.words.json','w'),ensure_ascii=False)
    a=N(dict(json.load(open('../voz/q_vsl9.json')))[k]); b=N(''.join(x[0] for x in w)); S=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(k,'%.3f'%S.ratio(),[(a[p:q],b[r:u]) for o,p,q,r,u in S.get_opcodes() if o!='equal' and max(q-p,u-r)>2],flush=True); sys.exit()
M=json.load(open('mapa_tramos.json'))
from concurrent.futures import ThreadPoolExecutor
r=list(ThreadPoolExecutor(2).map(lambda k:subprocess.run([sys.executable,os.path.abspath(__file__),k]).returncode,[k for k in sorted(M) if not os.path.exists(f'tr/{k}.words.json')])); assert not any(r)
w=[[a,round(b+M[k],3),round(c+M[k],3)] for k in sorted(M) for a,b,c in json.load(open(f'tr/{k}.words.json'))]
json.dump(w,open('words_master.json','w'),ensure_ascii=False); print('LISTO',len(w))
