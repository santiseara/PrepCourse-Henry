# JP: el japonés no lleva espacios. Se segmenta con BudouX y cada bunsetsu pasa a ser una "palabra": así sirven los scripts de los otros idiomas.
import re,json,unicodedata,budoux
B=budoux.load_default_japanese_parser(); N=lambda t:re.sub(r'[\W_]','',unicodedata.normalize('NFKC',t))
def seg(p):
    o=[]
    for s in B.parse(p):
        for x in re.findall(r'[^、。？！]+[、。？！」]*|[、。？！」]+',s):
            if o and not N(x): o[-1]+=x
            elif o and len(N(o[-1]))==1 and not re.search(r'[、。？！」]$',o[-1]): o[-1]+=x
            else: o.append(x)
    return o
p=open('voz/vsl.txt',encoding='utf-8').read().strip().split('\n\n'); n=[16,18,11,14,12,8]; i=0
for k,c in enumerate(n,1): open(f'voz/b{k}.txt','w',encoding='utf-8').write('\n\n'.join(' '.join(seg(x)) for x in p[i:i+c])+'\n'); i+=c
assert i==len(p)
L=[l.split('|') for l in open('placas_datos.txt',encoding='utf-8').read().strip().split('\n')]; assert len(L)==44
json.dump({a:b.replace('\\n','\n') for a,b,c in L},open('placas.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump({a:c for a,b,c in L},open('placas_ancla.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
t=N(''.join(p)); pos=[t.find(N(c)) for a,b,c in L]; print([L[i][0] for i,x in enumerate(pos) if x<0],'orden ok' if pos==sorted(pos) else pos); print(open('voz/b1.txt').read()[:400])
