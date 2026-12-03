import sys, json, difflib, unicodedata, re
from faster_whisper import WhisperModel
V='/private/tmp/claude-501/s/221717872305/scratchpad/retrato/voz/'
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
m=WhisperModel('small',device='cpu',compute_type='int8')
res={}
for n in ['desenho','recado']:
    segs,_=m.transcribe(V+n+'_f.wav',language='es',word_timestamps=True,vad_filter=False)
    W=[w for s in segs for w in s.words]
    G=open(V+n+'.txt').read().split()
    a=[norm(w.word) for w in W]; b=[norm(g) for g in G]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    T=[None]*len(G)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal' or (op=='replace' and i2-i1==j2-j1):
            for k in range(j2-j1): T[j1+k]=(W[i1+k].start,W[i1+k].end)
        elif op=='replace' and i2>i1:
            s,e=W[i1].start,W[i2-1].end; L=j2-j1
            for k in range(L): T[j1+k]=(s+(e-s)*k/L, s+(e-s)*(k+1)/L)
    # rellenar huecos interpolando
    for k in range(len(G)):
        if T[k] is None:
            p=next((T[j] for j in range(k-1,-1,-1) if T[j]),(0,0)); q=next((T[j] for j in range(k+1,len(G)) if T[j]),(p[1]+.3,p[1]+.3))
            T[k]=(p[1],q[0] if q[0]>p[1] else p[1]+.2)
    miss=sum(1 for op in sm.get_opcodes() if op[0]!='equal')
    res[n]=[{'w':g,'s':round(t[0],2),'e':round(t[1],2)} for g,t in zip(G,T)]
    print(n,len(G),'palabras, tramos no iguales:',miss, 'fin',res[n][-1]['e'])
    print(' '.join(w.word.strip() for w in W)[:3000])
json.dump(res,open(V+'leg.json','w'),ensure_ascii=False)
