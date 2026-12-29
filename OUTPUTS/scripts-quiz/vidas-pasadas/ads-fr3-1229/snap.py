import json,re,numpy as np
from scipy.io import wavfile
cola={x[0][-2:]:x[2] for x in json.load(open('voz/cola.json'))}
for v in('01','02','03','04','05'):
    J=json.load(open(f'gfx/{v}.json')); sr,y=wavfile.read(f'wav/{v}.wav'); h=sr//100; e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); q=e<.012; S=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]: j+=1
        if q[i] and j-i>=13: S.append((i/100,j/100))
        i=j
    P=[]
    for t in cola[v].split():
        if re.search(r'\w',t): P.append(t)
        elif t not in '«»': P[-1]+=t
    a,b=J['t0'],J['t1']; o=[]
    for k in range(1,len(a)):
        nx=a[k+1] if k+1<len(a) else J['d']; fin=re.search(r'[.,?!:]$',P[k-1])
        C=[(s,z) for s,z in S if (s<=a[k]<z) or (fin and not any(abs(z2-a[k])<.12 for _,z2 in S) and a[k]<=s and z<nx+.05 and s-a[k]<.6)]
        if C and C[0][1]-.02>a[k]:
            n=C[0][1]-.02
            if n<nx+.3: o.append(f'{P[k]} {a[k]:.2f}>{n:.2f}'); a[k]=round(n,3); b[k-1]=min(b[k-1],C[0][0]+.05); b[k]=max(b[k],n+.12)
    for k in range(1,len(a)): a[k]=max(a[k],a[k-1]+.03)
    json.dump(J,open(f'wav/{v}.json','w'),ensure_ascii=False); print(v,' | '.join(o)); print('   ',' '.join(f'{p}@{a[k+1]:.2f}→{P[k+1]}' for k,p in enumerate(P[:-1]) if re.search(r'[.?!:]$',p)))
