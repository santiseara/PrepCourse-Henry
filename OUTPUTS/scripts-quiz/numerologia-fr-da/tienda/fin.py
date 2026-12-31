import json
exec(open('arregla.py').read().split('IMP=')[0])
def ed(L,N,f):
    p=f'rep/{L}_{N}.json';C=json.load(open(p));T=carga(L,N)['T'];f(C,T);json.dump(C,open(p,'w'),ensure_ascii=False,indent=0)
def vuelve(*ks):
    def f(C,T):
        for k in ks:
            C[k]=T[k];n=list(T)[list(T).index(k)+1];print(k,'sig',T[n][:70],'=>',C[n][:70])
    return f
ed('da','P',vuelve('0.1'));ed('da','U1',vuelve('0.1'));ed('da','U2',vuelve('0.1','65.0'));ed('da','U3',vuelve('54.0'));ed('da','U4',vuelve('0.1','9.15','39.23'))
def u2(C,T):
    i=C['64.13'].index('demande-toi');n=list(T)[list(T).index('64.13')+1];C['64.13']=C['64.13'][:i]+'demande-toi :'
    print('ANTES',n,C[n]);v=C[n];C[n]=v[v.index('«'):];print('AHORA',C['64.13'][-40:],'|',C[n][:80])
ed('fr','U2',u2)
def u1(C,T): C['27.18']=C['27.18'].replace('(ordonne les mots : reçois,','(ordonner les mots : recevoir,');print(C['27.18'])
ed('fr','U1',u1)
