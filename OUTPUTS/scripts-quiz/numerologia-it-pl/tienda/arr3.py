# arr3.py L n.. : parrafos corregidos que cambiaron de largo, se completaron o se corrieron -> se repiten de a uno, avisando que son recortes; salen a forz_
import sys,json,re,difflib,os
L=sys.argv[1]
from concurrent.futures import ThreadPoolExecutor as TP
def libro(N):
    src=open('repasa3.py').read().split("corre([k for k in K")[0];g={'__file__':os.path.abspath('repasa3.py')};av=sys.argv
    sys.argv=['x',L,N];exec(src,g);T,C=g['T'],g['C'];VO=g['VO'];K=list(T);dig=g['dig']
    fz=f'rep/forz_{L}_{N}.json';F=json.load(open(fz)) if os.path.exists(fz) else {}
    low=lambda s:re.sub(r'\W','',s).lower()
    def mal(k,b):
        a=T[k]
        if low(a)==low(b) or len(a)<4: return ''
        r=len(b)/len(a);q=difflib.SequenceMatcher(None,low(a),low(b),autojunk=False).ratio()
        if len(a)>=25 and (r>1.18 or r<.78): return f'largo {r:.2f}'
        if a.rstrip()[-1:] in '-‐' and b.rstrip()[-1:] not in '-‐': return 'completado'
        if a[:1].islower() and b[:1].isupper(): return 'mayuscula'
        if q<.6 and re.sub(r'\s','',a).upper() not in('KEYTAKEAWAY','WATCHOUT','NOTE','TIP'): return f'otro {q:.2f}'
        return ''
    B=[k for k in K if k not in F and mal(k,C.get(k,T[k]))];o=[f'== {L} {N} marcados {len(B)}']
    def uno(k):
        g2=dict(g);p0=g['R'];f=g['ask'].__globals__
        for _ in range(3):
            r=g['ask']({k:T[k]+' '}) or {};b=str(r.get(k,T[k])).strip()
            if not mal(k,b) and dig(b)==dig(T[k]): return k,b,''
        return k,b,mal(k,b) or 'num'
    g['R']=g['R']+" IMPORTANT: this paragraph may be a FRAGMENT cut by a page break: it may start mid-sentence or end mid-sentence or mid-word with a hyphen. Never complete it, never drop or add sentences, keep the same start, the same end and the same trailing hyphen."
    with TP(4) as p:
        for k,b,m in p.map(uno,B):
            F[k]=b
            if m: o.append(f'{k} {m}\n  A {T[k][:200]}\n  B {b[:200]}')
    json.dump(F,open(fz,'w'),ensure_ascii=False,indent=0);return '\n'.join(o)
for N in sys.argv[2:]: print(libro(N),flush=True)
