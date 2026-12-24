# unir_sc.py <tienda> <fuente.py ...>: esloveno. El PDF separa š/č/ž («š tevila», «Poi šč i»); junta los pedazos sólo si la palabra existe en el texto fuente.
import json,re,sys,os
f=os.path.expanduser('~/Desktop/apps-entrega/packs/')+sys.argv[1]+'.json'
src=' '.join(open(x,encoding='utf-8').read() for x in sys.argv[2:]); src=re.sub(r'<[^>]+>',' ',src); W=set(w.lower() for w in re.findall(r'\w+',src))|{'nadomešča','psihološkega','finančnega'}
SC=set('šŠčČžŽ'); n=0; mal=[]
def txt(s):
    global n
    p=re.split(r'(\w+)',s)          # impares = palabras, pares = separadores
    i=1; out=[p[0]]
    while i<len(p):
        best=None; ac=p[i]; j=i
        while j+2<len(p) and p[j+1]==' ' and (p[j][-1] in SC or p[j+2][0] in SC):
            j+=2; ac+=p[j]
            if ac.lower() in W: best=(j,ac)
        if best and not (p[i].lower() in W and len(p[i])>1 and p[i][-1] not in SC and p[i+2].lower() in W and len(p[i+2])>1): out.append(best[1]); i=best[0]; n+=1
        else: out.append(p[i])
        out.append(p[i+1]); i+=2
    r=''.join(out)
    for m in re.finditer(r'(?<!\w)(?:š|č|ž|šč|Š|Č|Ž)(?!\w)|\w+[ščž] (?=[a-z]{1,2}\b)',r): mal.append(r[max(0,m.start()-12):m.end()+12])
    return r
def fix(t): return ''.join(x if x.startswith('<') else txt(x) for x in re.split(r'(<[^>]+>)',t)) if isinstance(t,str) else t
P=json.load(open(f))
for m in P['mods']:
    for x in m['items']:
        for k in ('t','s','h'): x[k]=fix(x[k])
json.dump(P,open(f,'w'),ensure_ascii=False); print('unidas',n,'| a revisar',len(mal),mal[:25])
