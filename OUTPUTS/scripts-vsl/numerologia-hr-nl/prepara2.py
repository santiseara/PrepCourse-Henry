import json,os,sys
for L in('hr','nl'):
    T=os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller/');H=os.path.expanduser('~/Desktop/numerologia/numerologia-he/.taller/')
    for d in('voz/txt','heygen/sube','placas','partes','chk','quiz','tienda'): os.makedirs(T+d,exist_ok=True)
    for d in('limpio','orig'):
        if not os.path.exists(T+d): os.symlink(H+d,T+d)
    P=json.load(open(H+'pl.json'));G=dict(l.rstrip('\n').split('|',1) for l in open(T+'guion.txt'))
    for p in P: p['tx']=G[str(p['i'])].strip();p.pop('he')
    json.dump(P,open(T+'pl.json','w'),ensure_ascii=False)
    n=lambda i:len(P[i]['tx'].split());tot=sum(map(n,range(202)));K=11;B=[];c=[];ac=0
    for i in range(202):
        c.append(i);ac+=n(i)
        if len(B)<K-1 and ac>=tot*(len(B)+1)/K-12 and P[i]['tx'][-1] in '.?!' and P[i+1]['tx'][0].isupper(): B.append(c);c=[]
    B.append(c);json.dump(B,open(T+'bloques.json','w'))
    for k,b in enumerate(B): open(T+f'voz/txt/{k:02d}.txt','w').write(' '.join(P[i]['tx'] for i in b))
    print(L,tot,[(b[0],sum(map(n,b))) for b in B])
