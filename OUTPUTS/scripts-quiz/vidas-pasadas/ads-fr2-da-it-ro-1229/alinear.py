# alinear.py L : tiempos por palabra de cada unidad (guion exacto) -> al/<L>.json
import sys,json,difflib,os
from guiones import G
from chk import n
from prep import load,SR
from faster_whisper import WhisperModel
L=sys.argv[1]; m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3); O={}
for u,t in G[L].items():
    p=f'unid/{L}_{u}.wav'; g=t.split(); D=len(load(p))/SR
    s,_=m.transcribe(p,language=L.lower(),word_timestamps=True,condition_on_previous_text=False)
    w=[(x.start,x.end,x.word) for q in s for x in q.words]; a=[n(x) for x in g]; b=[n(x[2]) for x in w]
    t0=[None]*len(g);t1=[None]*len(g)
    for i,j,k in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for q in range(k): t0[i+q],t1[i+q]=w[j+q][0],w[j+q][1]
    cob=sum(x is not None for x in t0)/len(g)
    i=0
    while i<len(g):
        if t0[i] is None:
            j=i
            while j<len(g) and t0[j] is None: j+=1
            A=t1[i-1] if i else 0.03; B=t0[j] if j<len(g) else D-.05; ln=[max(2,len(x)) for x in g[i:j]]; c=A
            for q,l in zip(range(i,j),ln): t0[q]=c; c+=(B-A)*l/sum(ln); t1[q]=c
            i=j
        else: i+=1
    O[u]=dict(g=g,t0=t0,t1=t1,d=D); print(L,u,f'{cob:.0%}',end=' ')
json.dump(O,open(f'al/{L}.json','w'),ensure_ascii=False); print()
