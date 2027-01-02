import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
PO={'hr':'9393','nl':'9394'}[IDI]
import json,subprocess,time,urllib.request,base64,websocket,tempfile
R='‎'
def g(t): return f'<div class="g">{t}</div>'
def pyr(on):
    o=''
    for r in (['3','9','4','6','*8'],['2','*5','7','1'],['9','3','*1'],['4','8'],['5']): o+='<div class="r">'+''.join(f'<i class="{"on" if x[0]=="*" and on else ""}">{x[-1]}</i>' for x in r)+'</div>'
    return f'<div class="py">{o}</div>'
T={
'hr':dict(rec='Što dobivaš',L=['3 broja koja te blokiraju','Tvoj majstorski broj','Ritual korak po korak','Provjera imena','Tajni datumi 2027.'],
 som='Karmička sjena',s56='8 · karmička blokada<br>5 · poteškoće s novcem<br>1 · manjak samopouzdanja',c65=('Četvrti broj','Tvoj majstorski<br>broj','Ključ koji prekida krug'),c88=('Izračunato po mjeri za tebe','Tvoj majstorski broj'),
 c133=('Tvoje čitanje','3 broja<br>koja te blokiraju'),c139=('Dar 1','Provjera<br>imena','Tvoje ime, koje pregledam ja'),c140=('Dar 2','Tajni<br>datumi<br>novca 2027.'),c173=('Jamstvo','dana','Vraćam ti cijeli iznos'),c181=('Cijelo savjetovanje','70 – 110 €'),
 som2='Pravi iznos za tebe',n=[('1','Broj novog početka'),('1 · 6','Broj doma i obilja'),('1 · 6 · 1','Početak novoga kruga')],hoy='Danas',ant='70 €',pr='16,10 €',uno='U jednoj uplati',sum='1 + 6 = 7<br>7 + 1 = 8',ab='Obilje na svome mjestu',tit='Drevni indijski<br>numerološki ritual'),
'nl':dict(rec='Wat je krijgt',L=['De 3 getallen die jou blokkeren','Jouw meestergetal','Het ritueel stap voor stap','De naamcheck','De Geheime Data 2027'],
 som='De karmische<br>schaduw',s56='8 · karmische blokkade<br>5 · moeite met geld<br>1 · gebrek aan vertrouwen',c65=('Het vierde getal','Jouw<br>meestergetal','De sleutel die de cyclus breekt'),c88=('Op maat voor jou berekend','Jouw meestergetal'),
 c133=('Jouw lezing','De 3 getallen<br>die jou blokkeren'),c139=('Cadeau 1','De<br>naamcheck','Jouw naam, door mij bekeken'),c140=('Cadeau 2','De Geheime<br>Gelddata<br>2027'),c173=('Garantie','dagen','Ik geef je alles terug'),c181=('Volledig consult','70 – 110 €'),
 som2='Het juiste bedrag voor jou',n=[('1','Het getal van het nieuwe begin'),('1 · 6','Het getal van thuis en overvloed'),('1 · 6 · 1','Het begin van een nieuwe cyclus')],hoy='Vandaag',ant='70 €',pr='16,10 €',uno='In één keer betaald',sum='1 + 6 = 7<br>7 + 1 = 8',ab='De overvloed op zijn juiste plek',tit='Het Oude Indiase<br>Numerologieritueel')}[IDI]
li=lambda *a:f'<div class="g big">{T["rec"]}</div><ul>'+''.join(f'<li><b>✓</b>{x}</li>' for x in a)+'</ul>'
L=T['L'];h=lambda t:f'<div class="h">{t}</div>';q=lambda t,o=0:f'<div class="q"{HID if o else ""}>{t}</div>';HID=' style="visibility:hidden"'
C={
'56a':f'<div class="g big">{T["som"]}</div>'+pyr(0)+f'<div class="s"{HID}>{T["s56"]}</div>',
'56b':f'<div class="g big">{T["som"]}</div>'+pyr(1)+f'<div class="s">{T["s56"]}</div>',
'65':g(T['c65'][0])+h(T['c65'][1])+q(T['c65'][2]),
'88':g(T['c88'][0])+'<div class="h l">8 · 5 · 1</div><div class="n">?</div>'+q(T['c88'][1]),
'133':g(T['c133'][0])+h(T['c133'][1])+'<div class="n l m">8 · 5 · 1</div>',
'139':g(T['c139'][0])+h(T['c139'][1])+q(T['c139'][2]),
'140':g(T['c140'][0])+h(T['c140'][1]),
'173':g(T['c173'][0])+'<div class="n">30</div>'+h(T['c173'][1])+q(T['c173'][2]),
'181':g(T['c181'][0])+f'<div class="h x"><span class="l">{T["c181"][1]}</span></div>',
**{f'182{k}':li(*L[:n]) for k,n in (('t',0),('a',1))},**{f'183{k}':li(*L[:n]) for k,n in zip('abcd',(2,3,4,5))},
**{k:g(T['som2'])+f'<div class="n l{" p" if len(a)>10 else ""}">{a}</div>'+q(b) for k,(a,b) in zip(('189','190','191'),T['n'])},
'192a':g(T['hoy'])+f'<div class="h x"><span class="l">{T["ant"]}</span></div><div class="n l m p"{HID}>{T["pr"]}</div>'+q(T['uno'],1),
'192b':g(T['hoy'])+f'<div class="h x"><span class="l">{T["ant"]}</span></div><div class="n l m p">{T["pr"]}</div>'+q(T['uno']),
'193a':f'<div class="g l">{T["sum"]}</div><div class="n"{HID}>8</div>'+q(T['ab'],1),
'193b':f'<div class="g l">{T["sum"]}</div><div class="n">8</div>'+q(T['ab']),
'titulo':f'<div class="t">{T["tit"]}</div>',
}
css='''<link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&family=Heebo:wght@700;800;900&display=block" rel="stylesheet"><style>
*{margin:0;box-sizing:border-box}html,body{background:transparent}body{width:720px;height:1280px;font-family:Heebo;color:#fff;text-align:center;position:relative}
#c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 46px 130px;gap:26px;text-shadow:0 4px 14px rgba(0,0,0,.55)}
.g{color:#F0C766;font-weight:800;font-size:50px;line-height:1.35}.g.big{font-size:66px;font-weight:900}.h{font-weight:900;font-size:78px;line-height:1.15}.n{font-weight:900;font-size:210px;line-height:1}.m{font-size:136px}.l{direction:ltr;unicode-bidi:isolate}
.n.l:not(.m){font-size:172px;white-space:nowrap}.q{font:500 54px/1.25 "Frank Ruhl Libre";color:#FFF1D6}.s{font-weight:800;font-size:46px;line-height:1.5}
.n.l.p{font-size:118px;white-space:nowrap}.h{font-size:72px!important}.g.big{font-size:60px!important}.x span{position:relative;display:inline-block;font-size:74px}.x span:after{content:"";position:absolute;left:-10px;right:-10px;top:52%;height:7px;border-radius:4px;background:#E5283C}
.r{display:flex;justify-content:center;gap:16px;margin-bottom:14px;direction:ltr}.r i{width:94px;height:94px;border-radius:50%;background:rgba(30,6,8,.75);border:2px solid rgba(240,199,102,.35);color:#E9B9A6;font:900 50px/90px Heebo}.r i.on{background:#FF4A2E;color:#fff;border-color:#FFB49F;box-shadow:0 0 30px rgba(255,74,46,.75)}
ul{list-style:none;padding:0;width:100%;display:grid;gap:22px}li{background:rgba(14,3,5,.86);border-radius:18px;padding:20px 26px;font-weight:800;font-size:35px;text-align:left;display:flex;gap:20px;align-items:center;white-space:nowrap}li b{width:50px;height:50px;flex:none;border-radius:50%;background:#2DBE60;font-size:32px;line-height:50px;text-align:center}
.lista #c{justify-content:flex-start;padding-top:190px}.tit #c{justify-content:flex-start;padding-top:96px}.t{color:#FFE100;font-weight:900;font-size:57px;line-height:1.14;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:none}</style>'''
c=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--remote-debugging-port='+PO+'','--remote-allow-origins=*','--user-data-dir='+tempfile.mkdtemp(),'about:blank'],stderr=subprocess.DEVNULL)
try:
    for _ in range(40):
        try: t=[x for x in json.load(urllib.request.urlopen('http://127.0.0.1:'+PO+'/json')) if x['type']=='page'][0];break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(t['webSocketDebuggerUrl']);k=0
    def X(m,**p):
        global k;k+=1;w.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            r=json.loads(w.recv())
            if r.get('id')==k: return r.get('result')
    open('placas/p.html','w').write('<!doctype html><meta charset=utf-8>'+css+'<body><div id=c></div>')
    X('Emulation.setDeviceMetricsOverride',width=720,height=1280,deviceScaleFactor=1,mobile=False);X('Page.navigate',url='file:///Users/santiagoseara/Desktop/numerologia/numerologia-'+IDI+'/.taller/placas/p.html');time.sleep(2)
    X('Emulation.setDefaultBackgroundColorOverride',color=dict(r=0,g=0,b=0,a=0))
    for n,h in C.items():
        cl='lista' if n[:3] in('182','183') else 'tit' if n=='titulo' else ''
        X('Runtime.evaluate',expression=f"document.body.className='{cl}';document.getElementById('c').innerHTML={json.dumps(h)};document.fonts.ready",awaitPromise=True);time.sleep(.12)
        sw=X('Runtime.evaluate',expression="Math.max(...[...document.querySelectorAll('#c *')].map(e=>{const r=e.getBoundingClientRect();return Math.max(r.right-684,36-r.left)}))",returnByValue=True)['result']['value']
        if sw>0: print('se pasa',n,sw)
        open(f'placas/{n}.png','wb').write(base64.b64decode(X('Page.captureScreenshot')['data']))
finally: c.terminate()
