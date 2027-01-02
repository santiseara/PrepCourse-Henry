# textos de tienda FR y DA: productos, 4 upsells TSL y 4 downsells. Genera todo_fr.json y todo_da.json
import json,re,datetime,os,unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def red(n):
    while n>9: n=sum(map(int,str(n)))
    return n
DD={k:{} for k in range(1,10)};d=datetime.date(2027,1,1)
while d.year==2027: DD[red(red(d.day)+red(d.month)+red(2027))].setdefault(d.month,[]).append(d.day);d+=datetime.timedelta(1)
O=lambda x:f'<span class="oculto">{x}</span>'
def tsl(intro,relato,baj,ic,cs,cb,lin,campos,tipeo,cuerpo,si,abre,todo,cita,frase,pd,no): return locals()
ABC='A=1 B=2 C=3 D=4 E=5 F=6 G=7 H=8 I=9 J=1 K=2 L=3 M=4 N=5 O=6 P=7 Q=8 R=9 S=1 T=2 U=3 V=4 W=5 X=6 Y=7 Z=8'
X={};TONOS={};LIB=''
A=[11,22,33,44,88];V={c:i%9+1 for i,c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}
def norm(n):
    n=n.upper().replace('Œ','OE').replace('Æ','AE').replace('Ø','O').replace('Å','A').replace('Đ','D').replace('Ł','L')
    return [c for c in unicodedata.normalize('NFD',n) if c in V]
def red(n): return n if n<10 else red(sum(map(int,str(n))))
def ej(n):
    v=[V[c] for c in norm(n)];s=sum(v);t=f"{n}: {' + '.join(map(str,v))} = {s}"
    p=s
    while p>9: q=sum(map(int,str(p)));t+=f", {' + '.join(str(p))} = {q}";p=q
    return t
COMB=', '.join(f'{a}-{b}' for a in range(1,10) for b in range(a,10));assert COMB.count(',')==44
for l in('it','pl'): exec(open(f'tx_{l}.py').read());TONOS[l]=TONO
# ------------------------------------------------------------------ montaje
o=json.load(open('pp_orig.json'))
def uno(p,r,s,n=1):
    x,k=re.subn(p,lambda m:r(m) if callable(r) else r,s,count=n,flags=re.S);assert k>=1,p[:60];return x
for L,c in X.items():
    R={}
    for k,u in c['UP'].items():
        s=o[k];a=s.index('<div id="tsl-intro"');sc=s[s.index('<script>'):];sc=uno(r'var frases=\[.*?\]',lambda m:'var frases='+json.dumps(u['tipeo'],ensure_ascii=False),sc)
        b=f'''<div id="tsl-intro" aria-hidden="true"><div class="carga"></div><p>{u['intro']}</p></div>
<div id="tsl" lang="{L}"><main class="col">
  <div class="marca">{c['marca']}</div>
  <div class="relato" id="tsl-relato">{''.join(f'<p>{x}</p>' for x in u['relato'])}</div>
  <div class="flecha fade">↓</div>
  <p class="eyebrow fade">{c['eye']}</p>
  <h1 class="h1 fade">{c['h1']}</h1>
  <p class="bajada fade">{u['baj']}</p>
  <div class="ficha fade">
    <div class="cab"><span class="icono" aria-hidden="true">{u['ic']}</span><div><small>{u['cs']}</small><b>{u['cb']}</b></div></div>
    <div class="linea">{''.join(f'<div><i></i>{x}<small>{y}</small></div>' for x,y in u['lin'])}</div>
    {''.join(f'<div class="campo"><small>{x}</small><span>{y}</span></div>' for x,y in u['campos'])}
    <p class="candado">{c['cand']}</p>
  </div>
  <p class="escribe fade"><span class="sp"></span><span id="tsl-tipeo"></span><span class="cur"></span></p>
  <section class="texto fade">{''.join(f'<p>{x}</p>' for x in u['cuerpo'])}</section>
  <div class="cta-medio"><button type="button" class="btn" data-pp-accept="">{u['si']}</button></div>
  <section class="fade"><div class="abre">{''.join(f'<div><h3>{x}</h3><p>{y}</p></div>' for x,y in u['abre'])}<div class="todo">{u['todo']}</div></div></section>
  <section class="texto fade"><p class="cita">{u['cita']}</p></section>
  <div class="cierre">
    <p class="frase">{c['fin'][0]}{u['frase']}{c['fin'][1]}</p>
    <button type="button" class="btn" data-pp-accept="">{u['si']}</button>
  </div>
  <div class="pd fade"><b>{c['pd']}</b> {u['pd']}</div>
  <p class="legal">{c['legal']}</p>
  <button type="button" class="no" data-pp-decline="">{u['no']}</button>
</main></div>
'''
        R[k]=s[:a].replace('direction:rtl;','').replace('text-align:right','text-align:left')+b+sc
    for k,(h,l,no) in c['DS'].items():
        n=int(k[2]);s=o[k];st=c['steps'].format(n=n)
        s=uno(r'<div class="brand">.*?</div>',f'<div class="brand">{c["brand"]}</div>',s);s=uno(r'<h1>.*?</h1>',f'<h1>{h}</h1>',s);s=uno(r'<p class="lead">.*?</p>',f'<p class="lead">{l}</p>',s)
        q=re.search(r'<div class="steps">(.*?)</div>',s,re.S)[1];sp=re.findall(r'<span class="([^"]*)">|<span>',q);nums=re.findall(r'<span(?: class="([^"]*)")?>(.*?)</span>',q)
        t=''
        for cl,tx in nums:
            m=re.search(r'\d',tx);d_=re.findall(r'\d',tx)
            if cl=='now': tx=f"🎁 {n} {c['de']} 4"
            elif '✓' in tx and not d_: tx=re.search('✓[^<]*',c['steps'])[0]
            elif d_: tx=('✓ ' if '✓' in tx else '')+c['etapa']+' '+d_[0]
            t+=f'<span{" class="+chr(34)+cl+chr(34) if cl else ""}>{tx}</span>'
        s=s.replace(q,t)
        s=uno(r'(<button class="spin"[^>]*>).*?(</button>)',lambda m:m[1]+c['spin']+m[2],s);s=uno(r'<p class="ln">.*?</p>',f'<p class="ln">{c["ln"]}</p>',s)
        s=uno(r'(<button class="yes"[^>]*>).*?(</button>)',lambda m:m[1]+c['yes']+m[2],s);s=uno(r'(<button class="no"[^>]*>).*?(</button>)',lambda m:m[1]+no+m[2],s);s=uno(r'<p class="safe">.*?</p>',f'<p class="safe">{c["safe"]}</p>',s)
        s=uno(r"r\.textContent = GANA \+ .*?;",lambda m:f"r.textContent = GANA + {json.dumps(c['res'][0],ensure_ascii=False)} + (GANA === MAX ? {json.dumps(c['res'][1],ensure_ascii=False)} : '.') + {json.dumps(c['res'][2],ensure_ascii=False)};",s)
        R[k]=s.replace('direction:rtl','direction:ltr')
    for k,v in R.items():
        m=re.search('[\u0590-\u05ff].{0,60}',v);assert not m,(L,k,m and m.group())
    for p in c['PROD']: p['c']='';p['d']+='\n\n'+TONOS[L]
    json.dump(dict(prod=c['PROD'],pp=R,lib=json.load(open('todo_hr.json')).get('lib') or LIB),open(f'todo_{L}.json','w'),ensure_ascii=False)
    print(L,[(p['n'],len(p['d'])) for p in c['PROD']],{k:len(v) for k,v in R.items()},re.search(r'<div class="steps">.*?</div>',R['DS3'],re.S)[0])
