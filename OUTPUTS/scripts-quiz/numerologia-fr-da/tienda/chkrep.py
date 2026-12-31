# chkrep.py : corrimientos (texto de otro parrafo) y "vous" restantes en rep/*.json
import sys,json,difflib,re,glob,os
src=open('repasa2.py').read().split("K=list(T)")[0].replace('fz=','fz=')
from concurrent.futures import ProcessPoolExecutor as PP
def f(a):
    sys.argv=['repasa2.py',*a];g={'__file__':os.path.abspath('repasa2.py')};exec(src,g);T,C,VO=g['T'],g['C'],g['VO'];o=[]
    L,N=a;fz=f'rep/forz_{L}_{N}.json';C.update(json.load(open(fz)) if os.path.exists(fz) else {})
    for k,v in C.items():
        if k not in T: continue
        a1=re.sub(r'\W','',T[k]).lower();b1=re.sub(r'\W','',v).lower();r=difflib.SequenceMatcher(None,a1,b1,autojunk=False).ratio() if a1!=b1 else 1
        if r<.62: o.append(f'R {L} {N} {k} {r:.2f} | {T[k][:110]} => {v[:110]}')
        if L=='fr' and VO.search(v) and not(N=='U2' and 45<=int(k.split('.')[0])<=54): o.append(f'V {L} {N} {k} | {v[:260]}')
    return '\n'.join(o)
if __name__=='__main__':
    with PP(4) as p:
        for x in p.map(f,[(l,n) for l in('fr','da') for n in('P','B1','U1','U2','U3','U4')]): print(x)
