import json,subprocess,time,urllib.request,base64,websocket,tempfile
U='file:///Users/santiagoseara/Desktop/numerologia/numerologia-fr/landing/index.html?utm_source=t';D='/Users/santiagoseara/Desktop/numerologia/numerologia-fr/.taller/chk/q'
c=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--remote-debugging-port=9377','--remote-allow-origins=*','--mute-audio','--user-data-dir='+tempfile.mkdtemp(),'about:blank'],stderr=subprocess.DEVNULL)
try:
    for _ in range(40):
        try: t=[x for x in json.load(urllib.request.urlopen('http://127.0.0.1:9377/json')) if x['type']=='page'][0];break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(t['webSocketDebuggerUrl']);k=0;E=[]
    def X(m,**p):
        global k;k+=1;w.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            r=json.loads(w.recv())
            if r.get('method')=='Runtime.exceptionThrown': E.append(r['params']['exceptionDetails'].get('exception',{}).get('description','')[:200])
            if r.get('id')==k: return r.get('result')
    J=lambda s:X('Runtime.evaluate',expression=s,returnByValue=True)['result'].get('value')
    n=0
    def S(t=.6,full=False,name=None):
        global n;time.sleep(t);r=X('Page.captureScreenshot',captureBeyondViewport=full,**({'clip':dict(x=0,y=0,width=390,height=J('document.documentElement.scrollHeight'),scale=1)} if full else {}))
        open(D+(name or f'{n:02d}')+'.png','wb').write(base64.b64decode(r['data']));
        if not name: n+=1
        a=J('document.documentElement.scrollWidth'); 
        if a>390: print('ANCHO',n-1,a)
    C=lambda q:J(f"document.querySelector('{q}').click()")
    def W(q,t=15):
        for _ in range(t*5):
            if J(f"!!document.querySelector('{q}')"): return
            time.sleep(.2)
        print('NO APARECE',q)
    X('Page.enable');X('Runtime.enable');X('Emulation.setDeviceMetricsOverride',width=390,height=844,deviceScaleFactor=1,mobile=True)
    X('Page.navigate',url=U+'&vt=99999');S(2);C('#go');S();C('#go');S();C('.opt[data-v="2"]');S();print('dias feb',J("document.querySelectorAll('.opt').length"));C('.opt[data-v="14"]');S(.8);time.sleep(1.8);S();C('.opt[data-v="1970"]');S();C('.opt[data-v="1978"]')
    time.sleep(6.6);S(0);W('#go');S(1);C('#go');S();C('#go');S(.3);J("document.querySelector('#nm').value='Hélène Lefèvre'");C('#go');W('.letter.in');S(3.4);W('.karma');S();C('#go');S(1);S(0,True,'full');C('#go');S(2);W('.vbox');S(1.2);S(0,True,'vsl')
    print('boton con vt',J("getComputedStyle(document.querySelector('#btnw')).display"));J("HTMLElement.prototype.x=1");C('#comprar');time.sleep(.1);print('url',J('window.__ultimoCheckout'))
    X('Page.navigate',url=U);time.sleep(1);print('recarga en portada',J("!!document.querySelector('.intro')"));J("__rin.ir('vsl')");time.sleep(1);print('boton oculto',J("getComputedStyle(document.querySelector('#btnw')).display"),'errores',E)
finally: c.terminate()
from PIL import Image;import glob
F=sorted(glob.glob(D+'[0-9][0-9].png'));o=Image.new('RGB',(7*312,2*676))
for i,f in enumerate(F[:14]): o.paste(Image.open(f).convert('RGB').resize((312,675)),(i%7*312,i//7*676))
o.save(D+'uiz.jpg');print(len(F))
