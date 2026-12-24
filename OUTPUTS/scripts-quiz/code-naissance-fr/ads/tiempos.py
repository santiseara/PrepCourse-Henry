# tiempos por palabra del audio final F0n, con el texto del guion
import json,re,difflib,unicodedata,sys
from faster_whisper import WhisperModel
NU={'mille':'1000'}
N=lambda s:re.findall(r'\w+',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
G=json.load(open('guiones.json')); D=json.load(open('pos.json'))['dur']; M=WhisperModel('small',compute_type='int8',cpu_threads=4)
for n in map(int,sys.argv[1:]):
    dur=D[str(n)]; ws=[(x.word,x.start,x.end) for s in M.transcribe(f'voz/F{n:02d}.wav',language='fr',word_timestamps=True)[0] for x in s.words]
    ht=[(z,x[1],x[2]) for x in ws for z in N(x[0])]; W=[[p,N(p),None,None] for p in G[str(n)].split() if N(p) or 1]
    # signos sueltos ( ? : ) pegados a la palabra anterior
    V=[]
    for w in W:
        if not w[1] and V: V[-1][0]+='\u00a0'+w[0]
        else: V.append(w)
    W=V; st=[(z,i) for i,x in enumerate(W) for z in x[1]]
    for a0,b0,k in difflib.SequenceMatcher(None,[a for a,_ in st],[a for a,_,_ in ht],autojunk=False).get_matching_blocks():
        for j in range(k):
            w=W[st[a0+j][1]]; h=ht[b0+j]; w[2]=h[1] if w[2] is None else w[2]; w[3]=h[2]
    miss=sum(w[2] is None for w in W); i=0
    while i<len(W):
        if W[i][2] is None:
            e=i
            while e<len(W) and W[e][2] is None: e+=1
            a=W[i-1][3] if i else 0; b=W[e][2] if e<len(W) else dur
            tot=sum(len(W[q][0]) for q in range(i,e)); c=0
            for q in range(i,e): W[q][2]=a+(b-a)*c/tot; c+=len(W[q][0]); W[q][3]=a+(b-a)*c/tot
            i=e
        else: i+=1
    for q in range(1,len(W)): W[q][2]=max(W[q][2],W[q-1][2]+.04)
    json.dump([[w[0],round(w[2],2),round(w[3],2)] for w in W],open(f'voz/T{n:02d}.json','w'),ensure_ascii=False)
    print(n,'sin tiempo propio',miss,'/',len(W),'\n  ',' '.join(f"{w[0]}@{w[2]:.1f}" for w in W))
