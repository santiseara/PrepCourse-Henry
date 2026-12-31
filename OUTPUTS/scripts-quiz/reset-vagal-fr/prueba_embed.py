# embed simulado: la oferta abre por el aviso del video (154 s) y, sin aviso, por el reloj de respaldo
import re,json,subprocess,time,urllib.request,websocket,tempfile
h=open('../../landing/index.html').read();e='<iframe id="panda-x" src="about:blank" style="border:none;width:100%;aspect-ratio:9/16"></iframe>'
h=re.sub(r'(<template id="vsl-pescoco">).*?(</template>)',lambda m:m[1]+e+m[2],h).replace("!/pandavideo/.test(e.origin)","false")
open('_e.html','w').write(h)
c=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--remote-debugging-port=9399','--remote-allow-origins=*','--mute-audio','--user-data-dir='+tempfile.mkdtemp(),'about:blank'],stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try: t=[x for x in json.load(urllib.request.urlopen('http://127.0.0.1:9399/json')) if x['type']=='page'][0];break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(t['webSocketDebuggerUrl']);k=0
    def X(m,**p):
        global k;k+=1;w.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            r=json.loads(w.recv())
            if r.get('id')==k: return r.get('result')
    J=lambda s:X('Runtime.evaluate',expression=s,returnByValue=True)['result'].get('value')
    X('Page.enable');X('Emulation.setDeviceMetricsOverride',width=390,height=844,deviceScaleFactor=1,mobile=True)
    est="[document.querySelector('.unlock-pct').textContent,getComputedStyle(document.querySelector('#gate')).display,!!document.querySelector('#vsl iframe')].join(' ')"
    R="{ruta:'cuello',rutaNome:'Nuque et mâchoire',nivel:'ÉLEVÉ',genero:'f',min:'7'}"
    U='file:///Users/santiagoseara/Desktop/reset-vagal-fr/.taller/quiz/_e.html'
    X('Page.navigate',url=U);time.sleep(1.5);J(f"mostrarPlan({R})")
    J("window.postMessage({message:'panda_ready'},'*')");time.sleep(3);print('cargado sin play ->',J(est))
    for s in(10,100,153,154.2): J(f"window.postMessage({{message:'panda_timeupdate',currentTime:{s}}},'*')");time.sleep(.3);print('video en',s,'->',J(est))
    X('Page.navigate',url=U);time.sleep(1.5);J("window.RESET_SEG.pescoco=3;window._n=performance.now.bind(performance)");J(f"mostrarPlan({R})");time.sleep(4);print('sin aviso, 4 s (libera a 3+45)',J(est));J("performance.now=()=>_n()+50000");time.sleep(1);print('sin aviso, pasado el margen',J(est))
finally: c.terminate()
