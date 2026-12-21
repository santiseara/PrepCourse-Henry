import sys,re,html
sys.path.insert(0,'.')
from lineas import lineas
def cap_html(f):
    caps=[];cur=None
    for p in lineas(f'pdf/{f}.pdf'):
        s34=[t for (y,x,s,_,t) in p if s==34.0]
        if s34:
            cur={'t':' '.join(x.strip() for x in s34),'intro':' '.join(t.strip() for (y,x,s,_,t) in p if s==13.5),'b':[]}; caps.append(cur); continue
        if cur is None: continue
        P=[l for l in p if l[2] in (44.0,8.0,10.1,10.4,11.0,13.0,17.0)]
        q=sorted({l[0] for l in P if l[2]==17.0},reverse=True)
        # bandas separadas por la frase a todo el ancho
        cortes=[]
        for y in q:
            if not cortes or cortes[-1][-1]-y>40: cortes.append([y])
            else: cortes[-1].append(y)
        tramos=[];top=9999
        for c in cortes: tramos.append((top,c[0],c)); top=c[-1]
        tramos.append((top,-9999,None))
        for hi,lo,c in tramos:
            for col in (0,1):
                L=[l for l in P if l[2]!=17.0 and lo<l[0]<hi and (l[1]>=300)==bool(col)]
                base=57 if col==0 else 311
                # guion de corte pegado a su renglon
                R={}
                for y,x,s,_,t in L:
                    if s==44.0: R.setdefault((99999,0),[s,x,t,y]); continue
                    k=(y,0 if s!=11.0 else 1)
                    if t.strip()=='-' and k in R: R[k][2]=R[k][2].rstrip()+'\u00ad'
                    elif k in R: R[k][2]+=t
                    else: R[k]=[s,x,t,y]
                dc=''; dy=None; prev=None
                for k in sorted(R,key=lambda k:(-k[0],k[1])):
                    s,x,t,y=R[k]
                    if s==44.0: dc=t.strip(); dy=y; continue
                    if s==11.0: continue
                    tipo={8.0:'lab',10.4:'box',13.0:'h'}.get(s)
                    if tipo is None: tipo='li' if x-base>=18 and not(dy and y>dy-15) else 'p'
                    if dc: t=dc+t; dc=''
                    B=cur['b']; gap=(prev-y) if prev is not None else None
                    last=B[-1] if B else None
                    sigue=last and last[0]==tipo and ((gap is not None and gap<=(19 if tipo in('h','box') else 16.5)) or (gap is None and tipo in('p','li','box') and not re.search(r'[.:?!”)]\s*$',last[1])))
                    if sigue: last[1]=(last[1][:-1] if last[1].endswith('\u00ad') else last[1].rstrip()+' ')+t.strip() if True else ''
                    else: B.append([tipo,t.strip()])
                    # conservar el guion blando
                    prev=y
            if c: cur['b'].append(['q',' '.join(t.strip() for y in c for l in P if l[2]==17.0 and l[0]==y for t in [l[4]])])
    out=[]
    for c in caps:
        h=f'<p class="lead">{html.escape(c["intro"])}</p>'; ul=False; lab=None
        for i,(t,x) in enumerate(c['b']):
            x=html.escape(x.replace('\u00ad',''),quote=False)
            if ul and t!='li': h+='</ul>'; ul=False
            if t=='h': h+=f'<h3>{x}</h3>'
            elif t=='lab': lab={'ATENCIÓN':'Atención','CONSEJO':'Consejo','NOTA':'Nota'}.get(x.replace(' ',''),x)
            elif t=='box': h+=f'<div class="box">{"<b>"+lab+"</b>" if lab else ""}{x}</div>'; lab=None
            elif t=='q': h+=f'<blockquote>{x}</blockquote>'
            elif t=='li':
                if not ul: h+='<ul>'; ul=True
                h+=f'<li>{x}</li>'
            else: h+=(f'<p><b>{x}</b></p>' if len(x)<70 and not re.search(r'[.!?”]$',x) else f'<p>{x}</p>')
        if ul: h+='</ul>'
        out.append((c['t'],c['intro'],h))
    return out
if __name__=='__main__':
    for f in ('01','02','03'):
        C=cap_html(f); print(f,[(t,len(h)) for t,_,h in C])
        orig=re.sub(r'\W','',' '.join(t for p in lineas(f'pdf/{f}.pdf') for (y,x,s,_,t) in p if s in(10.1,10.4,13.0,17.0,13.5)))
        nue=re.sub(r'\W','',html.unescape(re.sub('<[^>]+>','',''.join(h for _,_,h in C))))
        print('letras orig/nuevo',len(orig),len(nue))
    print(cap_html('01')[0][2]); print('=======');print(cap_html('03')[2][2][:4500])
