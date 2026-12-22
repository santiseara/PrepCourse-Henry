# unir_guiones.py <tienda> <fuente.py ...>: recompone en el pack las palabras que el PDF cortó con guion al final del renglón («si - nulle»), comparando contra el texto fuente del ebook.
import json,re,sys,os
f=os.path.expanduser('~/Desktop/apps-entrega/packs/')+sys.argv[1]+'.json'
src=' '.join(open(x,encoding='utf-8').read() for x in sys.argv[2:]).lower(); src=re.sub(r'<[^>]+>','',src); W=set(re.findall(r'\w+(?:-\w+)*',src))
n=[0,0]; mal=[]
def r(m):
    a,b=m.group(1),m.group(2)
    if (a+'-'+b).lower() in W: n[1]+=1; return a+'-'+b
    if (a+b).lower() in W: n[0]+=1; return a+b
    mal.append(m.group(0)); return m.group(0)
def fix(t): return re.sub(r'(\w+) ?- (\w+)',r,t) if isinstance(t,str) else t
P=json.load(open(f))
for m in P['mods']:
    for x in m['items']:
        for k in ('t','s','h'): x[k]=fix(x[k])
json.dump(P,open(f,'w'),ensure_ascii=False); print('unidas',n[0],'con guion',n[1],'sin resolver',mal)
