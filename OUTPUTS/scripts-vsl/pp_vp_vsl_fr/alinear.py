# Texto exacto del guion con los tiempos de whisper (difflib sobre palabras normalizadas, interpolando huecos)
import json,re,unicodedata,difflib,sys
def nz(s): s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn'); return re.sub(r"[^a-z0-9]","",s)
for k in sys.argv[1:]:
    G=open(f'../guion/{k}.txt').read().split()
    W=json.load(open(f'{k}_whisper.json'))
    a=[nz(g) for g in G]; b=[nz(w[0]) for w in W]
    T=[None]*len(G)
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for d in range(i2-i1): T[i1+d]=[W[j1+d][1],W[j1+d][2]]
        elif tag=='replace' and j2>j1:
            s,e=W[j1][1],W[j2-1][2]; n=i2-i1
            for d in range(n): T[i1+d]=[s+(e-s)*d/n, s+(e-s)*(d+1)/n]
    ok=sum(t is not None for t in T)
    # huecos: interpolar entre vecinos
    i=0
    while i<len(T):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None: j+=1
            s=T[i-1][1] if i>0 else 0; e=T[j][0] if j<len(T) else s+0.4*(j-i); n=j-i
            for d in range(n): T[i+d]=[s+(e-s)*d/n, s+(e-s)*(d+1)/n]
            i=j
        else: i+=1
    json.dump({'palabras':G,'t':[[round(x,3),round(y,3)] for x,y in T]},open(f'{k}_palabras.json','w'),ensure_ascii=False)
    print(k,'palabras',len(G),'match',round(sm.ratio(),2),'con tiempo directo',ok)
