import json,re,sys,os
sys.path.insert(0,'.')
src=open('arregla.py').read().split('IMP=')[0];exec(src)
for L in('fr','da'):
    for N in('P','B1','U1','U2','U3','U4'):
        T=carga(L,N)['T'];C=json.load(open(f'rep/{L}_{N}.json'));K=list(T)
        for i,k in enumerate(K):
            a,b=T[k],C.get(k,T[k]);
            if len(a)<25 or a==b: continue
            r=len(b)/len(a)
            if r>1.2 or r<.8 or (a.rstrip()[-1:] in '-‐' and b[-1:] not in '-‐'): print(f'{L} {N} {k} {r:.2f}\n  A …{a[-90:]}\n  B …{b[-150:]}\n  sig {T[K[i+1]][:60] if i+1<len(K) else ""}')
