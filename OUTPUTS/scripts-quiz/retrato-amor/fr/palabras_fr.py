import sys, json, difflib, unicodedata, re
from faster_whisper import WhisperModel
V=sys.argv[1]
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
m=WhisperModel('small',device='cpu',compute_type='int8')
res={}
for n in ['desenho','recado']:
    segs,_=m.transcribe(f'{V}/{n}.wav',language='fr',word_timestamps=True,vad_filter=False)
    W=[w for s in segs for w in s.words]
    G=open(f'{V}/{n}.txt').read().strip().replace(' :','\u00a0:').replace(' ?','\u00a0?').split(' ')
    a=[norm(w.word) for w in W]; b=[norm(g) for g in G]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    T=[None]*len(G); diffs=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': diffs.append((op,' '.join(w.word for w in W[i1:i2]),' '.join(G[j1:j2])))
        if op=='equal' or (op=='replace' and i2-i1==j2-j1):
            for k in range(j2-j1): T[j1+k]=(W[i1+k].start,W[i1+k].end)
        elif op=='replace' and i2>i1:
            s,e=W[i1].start,W[i2-1].end; L=j2-j1
            for k in range(L): T[j1+k]=(s+(e-s)*k/L, s+(e-s)*(k+1)/L)
    for k in range(len(G)):
        if T[k] is None:
            p=next((T[j] for j in range(k-1,-1,-1) if T[j]),(0,0)); q=next((T[j] for j in range(k+1,len(G)) if T[j]),(p[1]+.3,p[1]+.3))
            T[k]=(p[1],q[0] if q[0]>p[1] else p[1]+.2)
    R=[{'w':g,'s':round(t[0],2),'e':round(t[1],2)} for g,t in zip(G,T)]
    # el precio se muestra en cifras, como en AR ($16.990)
    for i in range(len(R)-3):
        if R[i]['w']=='quatorze' and R[i+2]['w'].startswith('quatre-vingt-dix'):
            R[i:i+3]=[{'w':'14,90\u00a0€.','s':R[i]['s'],'e':R[i+2]['e']}]; break
    res[n]=R
    if 0: res[n]=[{'w':g,'s':round(t[0],2),'e':round(t[1],2)} for g,t in zip(G,T)]
    print(n,len(G),'palabras; diferencias:',diffs,'fin',res[n][-1]['e'])
json.dump(res,open(f'{V}/leg.json','w'),ensure_ascii=False)
