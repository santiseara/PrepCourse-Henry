# Parser de los PDF angostos (diseño Vidas Pasadas: palabra por palabra, una columna).
import re,html
from collections import Counter
from lineas import lineas
def unir(ws):
    s=' '.join(w.strip() for w in ws if w.strip())
    s=re.sub(r'\s+([,.;:!?)\]»”%])',r'\1',s); s=re.sub(r'([(\[«“¿¡])\s+',r'\1',s)
    return re.sub(r'\s{2,}',' ',s)
def filas(p):
    R={}
    for (y,x,sz,f,t) in p: R.setdefault((y,sz),[]).append((x,t))
    return [(y,sz,unir(t for x,t in sorted(v))) for (y,sz),v in sorted(R.items(),key=lambda k:(-k[0][0],k[0][1]))]
def es_angosto(f):
    PG=lineas(f); xs=[x for p in PG for (y,x,sz,_,t) in p]
    return max(xs or [0])<420
def secciones(f):
    PG=lineas(f); c=Counter(sz for p in PG for (y,x,sz,_,t) in p for _ in t)
    body=max((k for k in c if 9.8<=k<=10.9 and k!=10.6),key=lambda k:c[k])
    g=Counter()
    for p in PG:
        ys=sorted({y for (y,x,sz,_,t) in p if sz==body},reverse=True)
        for a,b in zip(ys,ys[1:]):
            if 8<a-b<30: g[a-b]+=1
    LS=g.most_common(1)[0][0]
    S=[];cur=None
    for n,p in enumerate(PG):
        if n==0: continue
        F=[r for r in filas(p) if r[0]>45]
        tit=[r for r in F if r[1]>=17 and r[1]<30]
        kick=' '.join(r[2] for r in F if r[1]==7.6)
        big=[r[2] for r in F if r[1]>=40]
        if tit:
            cur={'t':(big[0]+' · ' if big else '')+' '.join(r[2] for r in tit),'s':kick,'b':[]}; S.append(cur)
        if cur is None: continue
        prev=None;bul=False
        for y,sz,t in F:
            if sz>=17 or sz==7.6 or sz>=40: prev=None; continue
            B=cur['b']
            if sz==8.0 and t.strip() in('✦','•','·','✓','★'): bul=True; prev=None; continue
            tipo={11.5:'h',10.6:'q',13.0:'sig',8.6:'sm',9.5:'sm',6.8:'lab',7.0:'lab'}.get(sz,'p' if sz==body else 'sm')
            gap=(prev[0]-y) if prev else None
            if tipo=='p' and bul: tipo='li'
            elif tipo=='p' and B and B[-1][0]=='li' and prev and prev[1]=='li' and gap<=LS+1.5: tipo='li'; bul=False
            elif bul and tipo!='p': bul=False
            if B and prev and B[-1][0]==tipo and gap is not None and gap<=(LS+1.5 if tipo!='h' else 19) and not (tipo=='li' and bul):
                B[-1][1]+=' '+t
            else:
                B.append([tipo,t])
            if tipo=='li': bul=False
            prev=(y,tipo,False)
            # despues de un ✦ arranca item nuevo
    out=[]
    for c in S:
        h='';ul=False
        for t,x in c['b']:
            x=html.escape(x,quote=False)
            if ul and t!='li': h+='</ul>';ul=False
            if t=='h': h+=f'<h3>{x}</h3>'
            elif t=='q': h+=f'<blockquote>{x}</blockquote>'
            elif t=='sig': h+=f'<p><b><i>{x}</i></b></p>'
            elif t=='lab': h+=f'<p class="k">{x}</p>'
            elif t=='sm': h+=f'<p style="font-size:.88em;opacity:.85">{x}</p>'
            elif t=='li':
                if not ul: h+='<ul>';ul=True
                h+=f'<li>{x}</li>'
            else: h+=f'<p>{x}</p>'
        if ul: h+='</ul>'
        out.append((c['t'],c['s'],h))
    return out
if __name__=='__main__':
    import sys
    for t,s,h in secciones(sys.argv[1])[:int(sys.argv[2]) if len(sys.argv)>2 else 99]: print('##',t,'|',s,'\n',h[:700],'\n')
