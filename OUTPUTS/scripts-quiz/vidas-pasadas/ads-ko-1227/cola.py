import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); C={}
r=lambda f:open(f,encoding='utf-8').read().strip()
for k in ('v1','v6','v3e','v2','v4','v5','v3s'): C[k+'_00']=r(f'ads/voz/{k}.txt')
P=r('vsl/voz/vsl.txt').split('\n\n'); tot=sum(map(len,P)); N=9; i=0; ac=0
G=[[] for _ in range(N)]
for p in P: G[min(N-1,int((ac+len(p)/2)/tot*N))].append(p); ac+=len(p)
q=[]
for i,g in enumerate(G): C[f'W{i}']='\n\n'.join(g); q.append([f'W{i}',C[f'W{i}']])
json.dump(q,open('vsl/voz/q_vsl9.json','w'),ensure_ascii=False)
if os.path.exists('producto/audio/a0.txt'):
    for k,ids in {'aA':(0,1),'aB':(2,3),'aC':(4,5,6)}.items(): C[k]='\n\n'.join(r(f'producto/audio/a{n}.txt') for n in ids)
json.dump(C,open('cola.json','w'),ensure_ascii=False); print({k:len(v) for k,v in C.items()})
