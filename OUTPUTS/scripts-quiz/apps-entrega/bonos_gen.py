import sys,re,html
sys.path.insert(0,'.')
from lineas import lineas
def tamanos(PG):
    from collections import Counter
    c=Counter()
    for p in PG:
        for (y,x,sz,_,t) in p: c[sz]+=len(t)
    body=max((k for k in c if 9.5<=k<=12),key=lambda k:c[k])
    hs=[k for k in c if 12.4<=k<=16.5 and k!=13.5]; H=max(hs,key=lambda k:c[k]) if hs else 13.0
    qs=[k for k in c if 16.6<=k<=24]; Q=max(qs,key=lambda k:c[k]) if qs else 17.0
    c1=Counter(sz for p in PG for (y,x,sz,_,t) in p if sz>=40 and len(t.strip())==1 and t.strip().isalpha())
    DC=c1.most_common(1)[0][0] if c1 else 44.0
    g=Counter()
    for p in PG:
        ys=sorted({y for (y,x,sz,_,t) in p if sz==body},reverse=True)
        for a,b in zip(ys,ys[1:]):
            if 8<a-b<30: g[a-b]+=1
    global LS; LS=g.most_common(1)[0][0] if g else 15
    two=sum(1 for p in PG for (y,x,sz,_,t) in p if sz==body and x>=300)>sum(1 for p in PG for (y,x,sz,_,t) in p if sz==body)*0.25
    return body,H,Q,DC,two
def cap_html(f):
    caps=[];cur=None
    PG=lineas(f); BODY,HH,QQ,DCC,TWO=tamanos(PG)
    for p in PG:
        s34=[t for (y,x,s,_,t) in p if s==34.0]
        if s34:
            cur={'t':' '.join(x.strip() for x in s34),'intro':' '.join(t.strip() for (y,x,s,_,t) in p if s==13.5),'b':[]}; caps.append(cur); continue
        if cur is None: continue
        P=[l for l in p if l[2] in (DCC,8.0,BODY,10.4,11.0,HH,QQ)]
        q=sorted({l[0] for l in P if l[2]==QQ},reverse=True)
        # bandas separadas por la frase a todo el ancho
        cortes=[]
        for y in q:
            if not cortes or cortes[-1][-1]-y>40: cortes.append([y])
            else: cortes[-1].append(y)
        tramos=[];top=9999
        for c in cortes: tramos.append((top,c[0],c)); top=c[-1]
        tramos.append((top,-9999,None))
        for hi,lo,c in tramos:
            for col in ((0,1) if TWO else (0,)):
                L=[l for l in P if l[2]!=QQ and lo<l[0]<hi and (not TWO or (l[1]>=300)==bool(col))]
                base=57 if col==0 else 311
                # guion de corte pegado a su renglon
                R={}
                for y,x,s,_,t in L:
                    if s==DCC: R.setdefault((99999,0),[s,x,t,y]); continue
                    k=(y,0 if s!=11.0 else 1)
                    if t.strip()=='-' and k in R: R[k][2]=R[k][2].rstrip()+'\u00ad'
                    elif k in R: R[k][2]+=t
                    else: R[k]=[s,x,t,y]
                dc=''; dy=None; prev=None
                for k in sorted(R,key=lambda k:(-k[0],k[1])):
                    s,x,t,y=R[k]
                    if s==DCC: dc=t.strip(); dy=y; continue
                    if s==11.0: continue
                    tipo={8.0:'lab',10.4:'box',HH:'h'}.get(s) if s!=BODY else None
                    if tipo is None: tipo='li' if x-base>=18 and not(dy and y>dy-15) else 'p'
                    if dc: t=dc+t; dc=''
                    B=cur['b']; gap=(prev-y) if prev is not None else None
                    last=B[-1] if B else None
                    sigue=last and last[0]==tipo and ((gap is not None and gap<=(HH*1.45 if tipo=='h' else (19 if tipo=='box' else LS+1.5))) or (gap is None and tipo in('p','li','box') and not re.search(r'[.:?!”)]\s*$',last[1])))
                    if sigue: last[1]=(last[1][:-1] if last[1].endswith('\u00ad') else last[1].rstrip()+' ')+t.strip() if True else ''
                    else: B.append([tipo,t.strip()])
                    # conservar el guion blando
                    prev=y
            if c: cur['b'].append(['q',' '.join(t.strip() for y in c for l in P if l[2]==QQ and l[0]==y for t in [l[4]])])
    out=[]
    for c in caps:
        h=f'<p class="lead">{html.escape(c["intro"])}</p>'; ul=False; lab=None
        for i,(t,x) in enumerate(c['b']):
            x=html.escape(x.replace('\u00ad',''),quote=False)
            if ul and t!='li': h+='</ul>'; ul=False
            if t=='h': h+=f'<h3>{x}</h3>'
            elif t=='lab': x=(x.replace(' ','').capitalize() if re.fullmatch(r'(\S )+\S',x) else x); lab={'ATENCIÓN':'Atención','CONSEJO':'Consejo','NOTA':'Nota'}.get(x.replace(' ',''),x)
            elif t=='box': h+=f'<div class="box">{"<b>"+lab+"</b>" if lab else ""}{x}</div>'; lab=None
            elif t=='q': h+=f'<blockquote>{x}</blockquote>'
            elif t=='li':
                if not ul: h+='<ul>'; ul=True
                h+=f'<li>{x}</li>'
            else: h+=(f'<p><b>{x}</b></p>' if len(x)<70 and not re.search(r'[.!?”]$',x) else f'<p>{x}</p>')
        if ul: h+='</ul>'
        out.append((c['t'],c['intro'],h))
    return out
if False:
    for f in ('01','02','03'):
        C=cap_html(f); print(f,[(t,len(h)) for t,_,h in C])
        orig=re.sub(r'\W','',' '.join(t for p in lineas(f) for (y,x,s,_,t) in p if s in(10.1,10.4,13.0,17.0,13.5)))
        nue=re.sub(r'\W','',html.unescape(re.sub('<[^>]+>','',''.join(h for _,_,h in C))))
        print('letras orig/nuevo',len(orig),len(nue))
    print(cap_html('01')[0][2]); print('=======');print(cap_html('03')[2][2][:4500])
