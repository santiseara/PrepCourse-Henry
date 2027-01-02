import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
PO={'fr':'9378','da':'9379'}[IDI]
import json,subprocess,time,urllib.request,base64,websocket,tempfile
R='‎'
def g(t): return f'<div class="g">{t}</div>'
def pyr(on):
    o=''
    for r in (['3','9','4','6','*8'],['2','*5','7','1'],['9','3','*1'],['4','8'],['5']): o+='<div class="r">'+''.join(f'<i class="{"on" if x[0]=="*" and on else ""}">{x[-1]}</i>' for x in r)+'</div>'
    return f'<div class="py">{o}</div>'
T={
'fr':dict(rec='Ce que tu reçois',L=['Les 3 nombres qui te bloquent','Ton nombre maître','Le rituel pas à pas','La révision du prénom','Les Dates Secrètes 2027'],
 som="L'ombre karmique",s56='8 · blocage karmique<br>5 · difficultés d\'argent<br>1 · manque de confiance',c65=('Le quatrième nombre','Ton nombre<br>maître','La clé qui brise le cycle'),c88=('Calculé sur mesure pour toi','Ton nombre maître'),
 c133=('Ta lecture','Les 3 nombres<br>qui te bloquent'),c139=('Cadeau 1','La révision<br>du prénom','Ton prénom, vérifié par moi'),c140=('Cadeau 2','Les Dates<br>Secrètes de<br>l\'Argent 2027'),c173=('Garantie','jours','Je te rends tout'),c181=('Consultation complète','70 – 110 €'),
 som2='La somme juste pour toi',n=[('1','Le nombre du nouveau départ'),('1 · 6','Le nombre du foyer et de l\'abondance'),('1 · 6 · 1','Le début d\'un nouveau cycle')],hoy="Aujourd'hui",ant='70 €',pr='16,10 €',uno='En un seul paiement',sum='1 + 6 = 7<br>7 + 1 = 8',ab="L'abondance à sa bonne place",tit="L'Ancien Rituel<br>de Numérologie<br>Indienne"),
'da':dict(rec='Det får du',L=['De 3 tal, der blokerer dig','Dit mestertal','Ritualet trin for trin','Navnetjekket','De Hemmelige Datoer 2027'],
 som='Den karmiske<br>skygge',s56='8 · karmisk blokering<br>5 · problemer med penge<br>1 · manglende selvtillid',c65=('Det fjerde tal','Dit<br>mestertal','Nøglen, der bryder kredsløbet'),c88=('Beregnet specielt til dig','Dit mestertal'),
 c133=('Din læsning','De 3 tal,<br>der blokerer dig'),c139=('Gave 1','Navnetjek','Dit navn, gennemgået af mig'),c140=('Gave 2','Pengenes<br>Hemmelige<br>Datoer 2027'),c173=('Garanti','dage','Du får det hele tilbage'),c181=('Fuld konsultation','500 – 800 kr.'),
 som2='Det rette beløb til dig',n=[('1 · 1','Tallet for en ny begyndelse'),('1 · 1 · 9','Tallet for fuldendelse'),('1 · 1 · 9 · 6','Tallet for hjemmet og overfloden')],hoy='I dag',ant='500 kr.',pr='119,60 kr.',uno='Én samlet betaling',sum='1 + 1 + 9 + 6 = 17<br>1 + 7 = 8',ab='Overfloden på sin rette plads',tit='Det Gamle Indiske<br>Numerologiritual')}[IDI]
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
