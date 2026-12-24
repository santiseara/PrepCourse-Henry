# Extractor de los ebooks de Impul en HEBREO (estilo Editorial): PyMuPDF a nivel de letra + orden bidi propio.
# En estos PDF las palabras salen en orden visual; aca cada renglon se pasa a orden logico.  libro(f) -> [(titulo,'',html)]
import fitz,html,re
LTR=re.compile(r'[A-Za-z0-9\u00b5\u0370-\u03ff]'); HEB=re.compile(r'[\u0590-\u05ff]')
LAB={'KEYTAKEAWAY':'העיקר','TIP':'טיפ','NOTE':'שימו לב','WARNING':'אזהרה','IMPORTANT':'חשוב','ATTENTION':'שימו לב','PROTIP':'טיפ','EXAMPLE':'דוגמה','CAUTION':'זהירות'}
def logico(cs):
    """cs = [(x0,x1,c)] de un renglon -> texto logico RTL (los tramos latinos/numericos quedan de izquierda a derecha)"""
    cs=sorted(cs,key=lambda c:-(c[0]+c[1])/2); s=[]; ant=None
    for x0,x1,c in cs:
        if ant is not None and ant-x1>1.6 and s and s[-1]!=' ' and c!=' ': s.append(' ')
        s.append(c); ant=x0
    s=''.join(s)
    # tramos sin hebreo. Con letra latina: todo el tramo es LTR. Solo numeros: cada numero es LTR, pero el orden entre
    # numeros separados por raya (25–50) o espacio sigue siendo RTL (regla bidi), asi que NO se da vuelta el conjunto.
    N='A-Za-z0-9\u00b5\u0370-\u03ff%\u2080-\u2089\u207a\u00b2\u00b3\u00b0+'
    def tramo(m):
        t=m.group(0)
        if not LTR.search(re.sub('[0-9]','',t)): return re.sub(r'[0-9%\u00b0+](?:[0-9.,:/%\u00b0+-]*[0-9%\u00b0+])?',lambda k:k.group(0)[::-1],t)
        r=rev(t)
        # visual «mg IV 40–20» = logico «20–40 mg IV»: el numero va antes de la unidad y se lee de derecha a izquierda
        u=re.fullmatch(r'((?:mg|mcg|µg|ml|mL|kg|g|mEq|mmHg|mmol|cm|mm|IU|U|J|Hz|L|l)\b(?:.*?[A-Za-z):%])??) *((?:\d[\d.,/:]*%?)(?:\s*[–-]?\s*\d[\d.,/:]*%?)*)',r)
        if u: return ''.join(reversed(re.findall(r'\d[\d.,/:]*%?|\s+|[–-]',u.group(2))))+' '+u.group(1)
        def f(m):
            x,y=(float(q.replace(',','')) for q in (m.group(1),m.group(3)))
            return m.group(3)+m.group(2)+m.group(1) if x>y else m.group(0)
        return re.sub(r'(\d+(?:\.\d+)?)(\s?–\s?)(\d+(?:\.\d+)?)',f,r)
    s=re.sub('['+N+'](?:[^\u0590-\u05ff\n]*['+N+'])?',tramo,s)
    return re.sub(r'\s+',' ',s).strip()
def rev(t):
    return t[::-1].translate(str.maketrans('()[]',')(]['))if re.search(r'[()\[\]]',t) else t[::-1]
def renglones(p):
    R=[]
    for b in p.get_text('rawdict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                z=round(s['size'],1)
                for c in s['chars']:
                    y=c['origin'][1]; x0,_,x1,_=c['bbox']
                    for r in R:
                        if r['z']==z and abs(r['y']-y)<2.2 : r['c'].append((x0,x1,c['c'])); break
                    else: R.append({'z':z,'y':y,'c':[(x0,x1,c['c'])]})
    for r in R:
        v=[c for c in r['c'] if c[2].strip()]
        # letras dibujadas dos veces (texto invisible encima)
        u={}
        for c in r['c']: u.setdefault((round(c[0]),c[2]),c)
        r['c']=list(u.values())
        r['x1']=max([c[1] for c in v] or [0]); r['x0']=min([c[0] for c in v] or [0]); r['t']=logico(r['c'])
    return sorted([r for r in R if r['t']],key=lambda r:(r['y'],-r['x1']))
def libro_he(f):
    caps=[];cur=None
    for p in fitz.open(f):
        R=renglones(p); W=p.rect.width
        t=[r for r in R if r['z']==34.0]
        if t:
            cur={'t':' '.join(r['t'] for r in t),'i':' '.join(r['t'] for r in R if r['z']==13.5),'b':[]}; caps.append(cur); continue
        if cur is None: continue
        B=cur['b']; cuerpo=[r for r in R if r['z']==10.8]
        borde=max([r['x1'] for r in cuerpo] or [0]); borde=max(borde,p.rect.width-58) if borde>p.rect.width-70 else borde
        nums=[r for r in R if r['z']==11.0]; dc=[r for r in R if r['z']>=40 and len(r['t'])==1]
        ult=None
        for r in R:
            z=r['z']; x=r['t']
            if z==7.5 or z==9.0 or z==11.0 or z>=40 or r['y']>p.rect.height-30: continue
            if z==30.0:
                ns=[]; 
                for c in sorted(r['c'],key=lambda c:c[0]):
                    if not c[2].strip(): continue
                    if ns and c[0]-ns[-1][1]<26: ns[-1][1]=c[1]; ns[-1][2].append(c)
                    else: ns.append([c[0],c[1],[c]])
                et=[q for q in R if q['z']==7.5 and 0<q['y']-r['y']<45]
                # cada letra del rotulo va a la columna cuyo borde derecho la contiene
                def col(c): return min((q for q in ns if q[1]>=c[1]-8),key=lambda q:q[1],default=ns[-1])
                for q0 in reversed(ns):
                    n=logico(q0[2]); m=re.fullmatch(r'(\d+)([–-])(\d+)',n)
                    if m and int(m.group(1))>int(m.group(3)): n=m.group(3)+m.group(2)+m.group(1)
                    e=' '.join(x for x in (logico([c for c in q['c'] if c[2].strip() and col(c) is q0]) for q in et) if x)
                    B.append(['st',f'{n}|{e}',None])
                ult=None; continue
            tipo={16.0:'h',19.0:'q',10.4:'box',8.0:'lab',15.0:'big',13.5:'big'}.get(z,'p')
            num=None
            if tipo=='p' and z==10.8:
                k=[n for n in nums if abs(n['y']-r['y'])<8]
                if k: num=k[0]['t']; tipo='ol'
                elif borde-r['x1']>14 and not any(-70<r['y']-d['y']<48 for d in dc): tipo='li'
            if dc and tipo=='p' and dc[0] is not None and not cur.get('dc%d'%p.number): x=dc[0]['t']+x; cur['dc%d'%p.number]=1
            L=B[-1] if B else None; gap=r['y']-ult[1] if ult else None
            if L and ult and tipo!='lab':
                junto={'h':24,'q':28,'box':19,'big':25}.get(tipo,18.5)
                if (tipo==L[0] or (tipo=='li' and L[0]=='ol')) and num is None and gap<=junto: L[1]+=' '+x; ult=(tipo,r['y']); continue
            elif L and tipo in('p','li') and L[0] in ('p','li','ol') and num is None and not re.search(r'[.:?!״")]$',L[1]) and not ult:
                L[1]+=' '+x; ult=(tipo,r['y']); continue
            B.append([tipo,x,num]); ult=(tipo,r['y'])
    out=[]
    for c in caps:
        h=f'<p class="lead">{html.escape(c["i"])}</p>' if c['i'] else ''; ab=None; lab=None
        for t,x,n in c['b']:
            x=re.sub(r'([\u0590-\u05ff])- (?=[\u0590-\u05ff])',r'\1-',x); x=x.replace('\u00ad','').replace('־ ','־'); x=html.escape(x,quote=False)
            q={'li':'ul','ol':'ol','st':'ul'}.get(t)
            if ab and (q!=ab or (t=='ol' and n=='1')): h+=f'</{ab}>'; ab=None
            if q and not ab: h+=f'<{q}>'; ab=q
            if t=='h': h+=f'<h3>{x}</h3>'
            elif t=='lab': lab=LAB.get(re.sub(r'[^A-Z]','',x.upper()),x if HEB.search(x) else None)
            elif t=='box': h+=f'<div class="box">{"<b>"+lab+"</b>" if lab else ""}{x}</div>'; lab=None
            elif t=='q': h+=f'<blockquote>{x}</blockquote>'
            elif t=='st': a,b=x.split('|',1); h+=f'<li><b>{a if HEB.search(a) else chr(60)+"bdi dir="+chr(34)+"ltr"+chr(34)+">"+a+"</bdi>"}</b> {b}</li>'
            elif q: h+=f'<li>{x}</li>'
            elif t=='big': h+=f'<p><b>{x}</b></p>'
            else: h+=(f'<p><b>{x}</b></p>' if len(x)<60 and x.endswith(':') else f'<p>{x}</p>')
        if ab: h+=f'</{ab}>'
        out.append((c['t'],'',h))
    return out
