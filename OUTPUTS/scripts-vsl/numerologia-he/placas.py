import json,subprocess,time,urllib.request,base64,websocket,tempfile
R='‎'
def g(t): return f'<div class="g">{t}</div>'
def pyr(on):
    o=''
    for r in (['3','9','4','6','*8'],['2','*5','7','1'],['9','3','*1'],['4','8'],['5']): o+='<div class="r">'+''.join(f'<i class="{"on" if x[0]=="*" and on else ""}">{x[-1]}</i>' for x in r)+'</div>'
    return f'<div class="py">{o}</div>'
li=lambda *a:'<div class="g big">מה את מקבלת</div><ul>'+''.join(f'<li><b>✓</b>{x}</li>' for x in a)+'</ul>'
L=['3 המספרים שחוסמים אותך','מספר המאסטר שלך','הטקס צעד אחר צעד','בדיקת השם','התאריכים הסודיים 2027']
C={
'56a':'<div class="g big">הצל הקארמי</div>'+pyr(0)+'<div class="s" style="visibility:hidden">8<br>5<br>1</div>',
'56b':'<div class="g big">הצל הקארמי</div>'+pyr(1)+'<div class="s">8 · חסימה קארמית<br>5 · קושי עם כסף<br>1 · חוסר ביטחון</div>',
'65':g('המספר הרביעי')+'<div class="h">מספר המאסטר<br>שלך</div><div class="q">המפתח ששובר את המעגל</div>',
'88':g('מחושב במיוחד בשבילך')+'<div class="h l">8 · 5 · 1</div><div class="n">?</div><div class="q">מספר המאסטר שלך</div>',
'133':g('הקריאה שלך')+'<div class="h">3 המספרים<br>שחוסמים אותך</div><div class="n l m">8 · 5 · 1</div>',
'139':g('מתנה 1')+'<div class="h">בדיקת השם</div><div class="q">השם שלך, נבדק על ידי</div>',
'140':g('מתנה 2')+'<div class="h">התאריכים הסודיים<br>של הכסף 2027</div>',
'173':g('אחריות')+'<div class="n">30</div><div class="h">ימים</div><div class="q">אני מחזירה לך הכול</div>',
'181':g('ייעוץ מלא')+'<div class="h x"><span class="l">250 – 400 ₪</span></div>',
**{f'182{k}':li(*L[:n]) for k,n in (('t',0),('a',1))},**{f'183{k}':li(*L[:n]) for k,n in zip('abcd',(2,3,4,5))},
'189':g('הסכום הנכון בשבילך')+'<div class="n l">5</div><div class="q">המספר של השינוי</div>',
'190':g('הסכום הנכון בשבילך')+'<div class="n l">5 · 6</div><div class="q">המספר של הבית והשפע</div>',
'191':g('הסכום הנכון בשבילך')+'<div class="n l">5 · 6 · 6</div><div class="q">השפע שמכפיל את עצמו</div>',
'192a':g('היום')+'<div class="h x"><span class="l">250 ₪</span></div><div class="n m" style="visibility:hidden">0</div><div class="q" style="visibility:hidden">0</div>',
'192b':g('היום')+'<div class="h x"><span class="l">250 ₪</span></div><div class="n l m">56.60 ₪</div><div class="q">תשלום אחד</div>',
'193a':'<div class="g l">5 + 6 + 6 = 17<br>1 + 7 = 8</div><div class="n" style="visibility:hidden">8</div><div class="q" style="visibility:hidden">0</div>',
'193b':'<div class="g l">5 + 6 + 6 = 17<br>1 + 7 = 8</div><div class="n">8</div><div class="q">השפע במקום הנכון</div>',
'titulo':'<div class="t">הטקס העתיק<br>של הנומרולוגיה ההודית</div>',
}
css='''<link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700&family=Heebo:wght@700;800;900&display=block" rel="stylesheet"><style>
*{margin:0;box-sizing:border-box}html,body{background:transparent}body{width:720px;height:1280px;direction:rtl;font-family:Heebo;color:#fff;text-align:center;position:relative}
#c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 46px 130px;gap:26px;text-shadow:0 4px 14px rgba(0,0,0,.55)}
.g{color:#F0C766;font-weight:800;font-size:50px;line-height:1.35}.g.big{font-size:66px;font-weight:900}.h{font-weight:900;font-size:78px;line-height:1.15}.n{font-weight:900;font-size:210px;line-height:1}.m{font-size:136px}.l{direction:ltr;unicode-bidi:isolate}
.n.l:not(.m){font-size:172px;white-space:nowrap}.q{font:500 54px/1.25 "Frank Ruhl Libre";color:#FFF1D6}.s{font-weight:800;font-size:46px;line-height:1.5}
.x span{position:relative;display:inline-block;font-size:74px}.x span:after{content:"";position:absolute;left:-10px;right:-10px;top:52%;height:7px;border-radius:4px;background:#E5283C}
.r{display:flex;justify-content:center;gap:16px;margin-bottom:14px;direction:ltr}.r i{width:94px;height:94px;border-radius:50%;background:rgba(30,6,8,.75);border:2px solid rgba(240,199,102,.35);color:#E9B9A6;font:900 50px/90px Heebo}.r i.on{background:#FF4A2E;color:#fff;border-color:#FFB49F;box-shadow:0 0 30px rgba(255,74,46,.75)}
ul{list-style:none;padding:0;width:100%;display:grid;gap:22px}li{background:rgba(14,3,5,.86);border-radius:18px;padding:20px 26px;font-weight:800;font-size:40px;text-align:right;display:flex;gap:20px;align-items:center;white-space:nowrap}li b{width:50px;height:50px;flex:none;border-radius:50%;background:#2DBE60;font-size:32px;line-height:50px;text-align:center}
.lista #c{justify-content:flex-start;padding-top:190px}.tit #c{justify-content:flex-start;padding-top:96px}.t{color:#FFE100;font-weight:900;font-size:57px;line-height:1.14;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:none}</style>'''
c=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--remote-debugging-port=9378','--remote-allow-origins=*','--user-data-dir='+tempfile.mkdtemp(),'about:blank'],stderr=subprocess.DEVNULL)
try:
    for _ in range(40):
        try: t=[x for x in json.load(urllib.request.urlopen('http://127.0.0.1:9378/json')) if x['type']=='page'][0];break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(t['webSocketDebuggerUrl']);k=0
    def X(m,**p):
        global k;k+=1;w.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            r=json.loads(w.recv())
            if r.get('id')==k: return r.get('result')
    open('placas/p.html','w').write('<!doctype html><meta charset=utf-8>'+css+'<body><div id=c></div>')
    X('Emulation.setDeviceMetricsOverride',width=720,height=1280,deviceScaleFactor=1,mobile=False);X('Page.navigate',url='file:///Users/santiagoseara/Desktop/numerologia/numerologia-he/.taller/placas/p.html');time.sleep(2)
    X('Emulation.setDefaultBackgroundColorOverride',color=dict(r=0,g=0,b=0,a=0))
    for n,h in C.items():
        cl='lista' if n[:3] in('182','183') else 'tit' if n=='titulo' else ''
        X('Runtime.evaluate',expression=f"document.body.className='{cl}';document.getElementById('c').innerHTML={json.dumps(h)};document.fonts.ready",awaitPromise=True);time.sleep(.12)
        sw=X('Runtime.evaluate',expression="Math.max(...[...document.querySelectorAll('#c *')].map(e=>{const r=e.getBoundingClientRect();return Math.max(r.right-684,36-r.left)}))",returnByValue=True)['result']['value']
        if sw>0: print('se pasa',n,sw)
        open(f'placas/{n}.png','wb').write(base64.b64decode(X('Page.captureScreenshot')['data']))
finally: c.terminate()
