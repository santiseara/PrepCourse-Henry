# abre el plan de cada ruta con el Panda real (Chrome aparte, sin sonido) y captura
import json,subprocess,time,urllib.request,websocket,tempfile,base64,sys
r=sys.argv[1];PT=9410+['cuello','madrugada','energia','mareos','panza'].index(r)
c=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new',f'--remote-debugging-port={PT}','--remote-allow-origins=*','--mute-audio','--user-data-dir='+tempfile.mkdtemp(),'about:blank'],stderr=subprocess.DEVNULL)
try:
    for _ in range(80):
        try: t=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{PT}/json')) if x['type']=='page'][0];break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(t['webSocketDebuggerUrl']);k=0
    def X(m,**p):
        global k;k+=1;w.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            q=json.loads(w.recv())
            if q.get('id')==k: return q.get('result')
    J=lambda s:X('Runtime.evaluate',expression=s,returnByValue=True)['result'].get('value')
    X('Page.enable');X('Emulation.setDeviceMetricsOverride',width=390,height=844,deviceScaleFactor=1,mobile=True)
    X('Page.navigate',url='file:///Users/santiagoseara/Desktop/reset-vagal-fr/landing/index.html');time.sleep(1.5)
    J("window.MS={};addEventListener('message',e=>{let d=e.data;try{if(typeof d=='string')d=JSON.parse(d)}catch(x){};if(d&&d.message)MS[d.message]=[e.origin,d.currentTime]})")
    J("mostrarPlan({ruta:'%s',rutaNome:'X',nivel:'ÉLEVÉ',genero:'f',min:'7'})"%r);time.sleep(14)
    print(r,J("JSON.stringify([document.querySelector('#vsl iframe').id,(r=>[r.width,r.height])(document.querySelector('#vsl iframe').getBoundingClientRect()),document.querySelector('.unlock-pct').textContent,getComputedStyle(document.querySelector('#gate')).display,document.documentElement.scrollWidth,MS])"))
    open(f'../chk/q/panda-{r}.png','wb').write(base64.b64decode(X('Page.captureScreenshot')['data']))
finally: c.terminate()
