# lotes.py -> voz/txt/L*.txt : cada lote junta sesiones completas (<=250 palabras), una frase por parrafo
import re,json,os
S=[];
for l in open('seg.txt'):
    l=l.strip()
    if not l or l[0]=='#': continue
    if l[0]=='@': a=l[1:].split('|');S.append(dict(id=a[0],t=a[1],L=int(a[2]),n=int(a[3]),c=[]))
    else: k,t=l.split('|',1);S[-1]['c'].append([int(k),t])
json.dump(S,open('sesiones.json','w'),ensure_ascii=False,indent=0)
w=lambda s:sum(len(t.split()) for _,t in s['c'])
os.makedirs('voz/txt',exist_ok=True);lot=[[]]
dia=[s for s in S if not re.match('nuit|dormir',s['id'])];noc=[s for s in S if re.match('nuit|dormir',s['id'])]
for g in(dia,noc):
    if lot[-1]: lot.append([])
    for s in g:
        if sum(map(w,lot[-1]))+w(s)>250: lot.append([])
        lot[-1].append(s)
for i,l in enumerate(lot): open(f'voz/txt/L{i}.txt','w').write('\n\n'.join(t for s in l for _,t in s['c']));print(i,[s['id'] for s in l],sum(map(w,l)))
print(len(S),'sesiones',round(sum(s['L']*s['n'] for s in S)/60,1),'min')
json.dump([[s['id'] for s in l] for l in lot],open('lotes.json','w'))
