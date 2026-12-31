import json,subprocess,time,urllib.request,base64,websocket,tempfile,sys,re
from PIL import Image
RUTA=sys.argv[1];d=dict(cuello='pescoco',madrugada='3am',energia='exames',mareos='exames',panza='exames')[RUTA];PT=9380+list(('cuello','madrugada','energia','mareos','panza')).index(RUTA);SX='m' if RUTA=='panza' else 'f'
U='file:///Users/santiagoseara/Desktop/reset-vagal-fr/landing/index.html?utm_source=t&fbclid=abc&x=1&d='+d;D='/Users/santiagoseara/Desktop/reset-vagal-fr/.taller/chk/q/'+RUTA+'-'
c=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new',f'--remote-debugging-port={PT}','--remote-allow-origins=*','--mute-audio','--user-data-dir='+tempfile.mkdtemp(),'about:blank'],stderr=subprocess.DEVNULL)
try:
    for _ in range(80):
        try: t=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{PT}/json')) if x['type']=='page'][0];break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(t['webSocketDebuggerUrl']);k=0;E=[];n=0;TX=[]
    def X(m,**p):
        global k;k+=1;w.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            r=json.loads(w.recv())
            if r.get('method')=='Runtime.exceptionThrown': E.append(r['params']['exceptionDetails'].get('exception',{}).get('description','')[:300])
            if r.get('id')==k: return r.get('result')
    J=lambda s:X('Runtime.evaluate',expression=s,returnByValue=True)['result'].get('value')
    def S(t=1.1,full=False,name=None):
        global n;time.sleep(t);r=X('Page.captureScreenshot',captureBeyondViewport=full,**({'clip':dict(x=0,y=0,width=390,height=J('document.documentElement.scrollHeight'),scale=1)} if full else {}))
        open(D+(name or f'{n:02d}')+'.png','wb').write(base64.b64decode(r['data']));n+=0 if name else 1;TX.append(J('document.body.innerText'))
        a=J('document.documentElement.scrollWidth');b=J("[...document.images].filter(i=>i.complete&&!i.naturalWidth).length");e=J("[...document.querySelectorAll('.app *')].filter(x=>{const r=x.getBoundingClientRect();return r.width&&r.right>392&&!x.closest('svg,.si-layer,.ph')}).length")
        if a>390 or b or e: print(RUTA,'OJO',n-1,a,'rotas',b,'afuera',e)
    X('Page.enable');X('Runtime.enable');X('Emulation.setDeviceMetricsOverride',width=390,height=844,deviceScaleFactor=1,mobile=True)
    X('Page.navigate',url=U);S(2)
    if E: print(RUTA,E);sys.exit()
    C=lambda q:J(f"(document.querySelector({json.dumps(q)})||{{click(){{throw Error('falta')}}}}).click()")
    C('.age[data-id="45"]')
    for _ in range(25):
        time.sleep(.9)
        if J("document.body.className")=='is-loading': break
        S(.1)
        if J("!!document.querySelector('.rutas')"): C(f'[data-id="{RUTA}"]')
        elif J("!!document.querySelector('[data-id=f]')"): C(f'[data-id="{SX}"]')
        elif J("!!document.querySelector('[data-act=pick]')"): C('[data-act=pick]')
        else:
            if J("!!document.querySelector('[data-act=toggle]')"): J("[...document.querySelectorAll('[data-act=toggle]:not(.chip--wide)')].slice(0,3).forEach(b=>b.click())")
            C('.dock .cta')
    S(1);t0=time.time()
    while not J("!!document.querySelector('.result')") and time.time()-t0<20: time.sleep(.3)
    S(2.2);C('.dock .cta');S(1.2)
    print(RUTA,'dor',J("window.RESET_ROTA['%s']"%RUTA),'oferta oculta',J("getComputedStyle(document.querySelector('#gate')).display"),'pantallas',n)
    C('[data-pl=play]');time.sleep(1);J("0")
    J("document.querySelector('#gate').classList.add('is-open');document.body.classList.add('has-buybar')");S(1.2,True,'plan')
    print(RUTA,'boton',J("[...document.querySelectorAll('[data-act=checkout]')].map(a=>a.getAttribute('href')).join(' | ')"))
    X('Page.reload');time.sleep(1.5);print(RUTA,'recarga->portada',J("!!document.querySelector('.capa')"),'errores',E)
    txt='\n'.join(TX);print(RUTA,'llaves',re.findall(r'\{\w+[^}]*\}|undefined|\*\*|NaN',txt),'es:',sorted(set(re.findall(r'(?i)\b(?:los|las|tu cuerpo|con|para|días|semana|que te|el|una|muy|você|não|seu|minutos|como)\b',txt))))
finally: c.terminate()
