"""Alinea el guion con la voz: por tramo, inicio/fin; y subtítulos cortos con tiempo por palabra."""
import json,re,difflib,unicodedata
from guion import G
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
W=[w for w in json.load(open('w.json')) if n(w[0])]
S=[(i,w) for i,g in enumerate(G) for w in g[2].split() if n(w)]
a=[n(w) for _,w in S]; b=[n(w[0]) for w in W]
T=[None]*len(a); sm=difflib.SequenceMatcher(None,a,b,autojunk=False); fall=[]
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal':
        for k in range(i2-i1): T[i1+k]=(W[j1+k][1],W[j1+k][2])
    else: fall.append((op,' '.join(w for _,w in S[i1:i2]),'|',' '.join(w[0] for w in W[j1:j2]),round(W[min(j1,len(W)-1)][1],1)))
for i,t in enumerate(T):   # interpola lo que whisper oyó distinto
    if t is None:
        p=i-1; q=i
        while q<len(T) and T[q] is None: q+=1
        s=T[p][1] if p>=0 else 0; e=T[q][0] if q<len(T) else s+.3*(q-p); m=q-i
        for k in range(m): T[i+k]=(s+(e-s)*k/m,s+(e-s)*(k+1)/m)
if __name__=='__main__':
    for f in fall: print(*f)
seg=[]; 
for i in range(len(G)):
    x=[T[k] for k in range(len(S)) if S[k][0]==i]; seg.append([x[0][0],x[-1][1]])
subs=[]
for i in range(len(G)):
    c=[]; 
    for k in [k for k in range(len(S)) if S[k][0]==i]:
        c.append(k); t=' '.join(S[j][1] for j in c); w=S[k][1]
        nxt=S[k+1][1] if k+1<len(S) and S[k+1][0]==i else None
        if nxt is None or w[-1] in '.?!:' or (w[-1]==',' and len(t)>16) or len(t)+1+len(nxt)>38:
            subs.append([T[c[0]][0],T[c[-1]][1],t]); c=[]
for a_,b_ in zip(subs,subs[1:]): a_[1]=max(a_[1],min(b_[0],a_[1]+.35)); a_[1]=min(a_[1],b_[0]) if b_[0]>a_[0] else a_[1]
json.dump({'seg':seg,'subs':subs},open('t.json','w'),ensure_ascii=False,indent=0)
if __name__=='__main__': print(len(subs),seg[-1],max(len(s[2]) for s in subs)); print([ (i,round(s[1]-s[0],1)) for i,s in enumerate(seg)])
