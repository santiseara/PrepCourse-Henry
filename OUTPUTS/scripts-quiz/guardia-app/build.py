# build.py <lang> <tienda> : arma out/<tienda>.html (fragmento para la landing del área) con la app de guardia.
import json,sys,re,os
B=os.path.dirname(os.path.abspath(__file__))+'/'
J=lambda p:json.load(open(B+p,encoding='utf8'))
FILES={'cards':['v1a','v1b','v2a','v2b','v3a','v3b','v4a','v4b'],'drugs':['drugs_a','drugs_b'],'inf':['infusions'],'scores':['scores'],'sheets':['sheets'],'nosend':['nosend']}
RTL=('he','ar')
def load(d,k): return [x for f in FILES[k] for x in J(f'{d}/{f}.json')]
def links():
    "vínculos tarjeta-fármaco-goteo, calculados sobre el inglés"
    C,D,I=load('en','cards'),load('en','drugs'),load('en','inf')
    key=lambda n:re.sub(r'\s*\(.*','',n).lower().strip()
    cd,ci,dc,di={},{},{},{}
    for d in D:
        for i in I:
            if key(i['n'])==key(d['n']): di[d['id']]=i['id']
    for c in C:
        txt=' | '.join(' | '.join(s.get('d') or []) for s in c['steps']).lower()
        cd[c['id']]=[d['id'] for d in D if re.search(r'\b'+re.escape(key(d['n']))+r'\b',txt)][:10]
        for d in cd[c['id']]: dc.setdefault(d,[]).append(c['id'])
        pumps=' | '.join((' '.join(s.get('d') or [])+' '+(s.get('n') or '')) for s in c['steps'] if re.search(r'/(kg/)?(min|h)\b',(' '.join(s.get('d') or [])+' '+(s.get('n') or '')))).lower()
        ci[c['id']]=[i['id'] for i in I if re.search(r'\b'+re.escape(key(i['n']))+r'\b',pumps)][:3]
    return cd,ci,dc,di
def data(lang,store,loc,title,ups,d=None,pdf=None):
    d=d or ('en' if lang=='en' else 'trad/'+lang)
    cd,ci,dc,di=links(); idx={x['id']:x['vol'] for x in J('en/index.json')}
    C=sorted(load(d,'cards'),key=lambda c:c['id'])
    for c in C: c['vol']=idx[c['id']]; c['dr']=cd[c['id']]; c['inf']=ci[c['id']]
    D=load(d,'drugs')
    ex=json.load(open(B+'trad/extra.json')).get(lang,{})   # avisos propios de cada pais
    for x in D: x['warn']+=ex.get(x['id'],''); x['cards']=dc.get(x['id'],[])[:6]; x['inf']=di.get(x['id'],'')
    UI=J(d+'/ui.json'); ups=[dict(u,intro=UI.get(u['intro'][1:],'') if u['intro'][:1]=='@' else u['intro']) for u in ups]
    for n,b in enumerate(json.load(open(B+'trad/bonos_tienda.json')).get(lang,[]),1): UI['b%d'%n]=UI['pdf%d'%(n+1)]=b   # nombres que muestra la tienda
    return {'id':store,'lang':lang,'loc':loc,'dir':'rtl' if lang in RTL else 'ltr','title':title,'cur':'USD','L':UI,'cards':C,'drugs':D,'inf':load(d,'inf'),'scores':load(d,'scores'),'sheets':load(d,'sheets'),'nosend':load(d,'nosend'),'ups':ups,'pdf':pdf}
def pega(x):
    "derecha a izquierda: que un rango (20-30) no se parta en dos renglones"
    if isinstance(x,str): return re.sub(r'(\d)-(?=\d)','\\1-\u2060',x)
    if isinstance(x,list): return [pega(v) for v in x]
    return {k:pega(v) for k,v in x.items()} if isinstance(x,dict) else x
def html(D):
    if D['dir']=='rtl': D=dict(D,**{k:pega(D[k]) for k in ('cards','drugs','inf','scores','sheets','nosend')})
    js=json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    assert '{{' not in js
    css=open(B+'app.css').read(); app=open(B+'app.js').read()
    assert '{{' not in css+app
    font='Heebo:wght@400;500;600;700' if D['dir']=='rtl' else 'Roboto+Condensed:wght@400;500;600;700'
    if D['dir']=='rtl': css=css.replace("'Roboto Condensed',",'')
    return ('<!-- App de guardia '+D['id']+' (motor guardia-app) -->\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">'
     '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family='+font+'&display=swap" rel="stylesheet">'
     '<style>'+css+'</style><div id="g"></div><div id="gp"></div><script>window.G_D='+js+';</script><script>'+app+'</script>')
if __name__=='__main__':
    T=J('tiendas.json')
    for s in sys.argv[1:]:
        t=T[s]; h=html(data(t['lang'],s,t['loc'],t['title'],t['ups'],pdf=t.get('pdf')))
        open(B+'out/'+s+'.html','w',encoding='utf8').write(h); print(s,len(h),len(h.encode()))
