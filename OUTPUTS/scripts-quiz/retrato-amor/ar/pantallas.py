# -*- coding: utf-8 -*-
# Captura rápida: abre el quiz y salta directo a cada pantalla (sin esperar los audios). Uso: python3 ar/pantallas.py <index.html> <dir>
import json,os,subprocess,sys,time,urllib.request,tempfile,base64,websocket
src,out=os.path.abspath(sys.argv[1]),sys.argv[2]; os.makedirs(out,exist_ok=True); G=sys.argv[3] if len(sys.argv)>3 else ''; P=9367+len(G)+(ord(G[0]) if G else 0)
p=subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--no-first-run","--mute-audio","--allow-file-access-from-files","--autoplay-policy=no-user-gesture-required",f"--remote-debugging-port={P}",f"--user-data-dir={tempfile.mkdtemp()}","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try: t=[x for x in json.load(urllib.request.urlopen(f"http://127.0.0.1:{P}/json")) if x["type"]=="page"][0]; break
        except Exception: time.sleep(.3)
    ws=websocket.create_connection(t["webSocketDebuggerUrl"],timeout=20,suppress_origin=True); n=0; err=[]
    def call(m,**a):
        global n; n+=1; i=n; ws.send(json.dumps({"id":i,"method":m,"params":a}))
        while True:
            r=json.loads(ws.recv())
            if r.get("method")=="Runtime.exceptionThrown": err.append(r["params"]["exceptionDetails"].get("exception",{}).get("description","")[:200])
            if r.get("id")==i: return r.get("result",{})
    ev=lambda js:call("Runtime.evaluate",expression=js,awaitPromise=True,returnByValue=True).get("result",{}).get("value")
    call("Runtime.enable");call("Page.enable");call("Emulation.setDeviceMetricsOverride",width=390,height=844,deviceScaleFactor=1,mobile=True)
    call("Page.navigate",url="file://"+src);time.sleep(2.2)
    ev("window.__PRUEBA=1;window.sleep=()=>0;S={p1:Object.keys(ECO1)[0],p2:Object.keys(P2F)[0],d:14,m:9,sg:signo(14,9),q:Object.keys(QUER)[0],prev:Object.keys(ABRE)[0],pad:Object.keys(PAD)[0],ac:'x'}")
    K="Object.assign(S,{p1:Object.keys(ECO1)[0],p2:Object.keys(P2F)[0],d:14,m:9,sg:signo(14,9),q:Object.keys(QUER)[0],prev:Object.keys(ABRE)[0],pad:Object.keys(PAD)[0]});"
    L=list(enumerate([("",0),("cartas();setTimeout(()=>document.querySelectorAll('.carta-tarot')[1].click(),1200)",2.2),("capaA()",.6),("apres()",7),("nasc()",3.5),("mapa()",13),("abre()",3),("padrao()",3),("olhar()",3),("depo()",8),("desenho()",20),("borrado()",3),("papel()",7),("vsl();setTimeout(()=>S.fimVsl(),1500)",3),("saida()",3.5),("guardado()",3.5)]))
    R=dict(a=L[:5],b=L[5:8],c=L[8:10],d=L[10:12],e=L[12:14],f=L[14:]).get(G,L)
    for k,(f,w) in R:
        if f: ev(K+f+";0")
        time.sleep(w); d=call("Page.captureScreenshot",format="jpeg",quality=70,captureBeyondViewport=(f[:3] not in('des','vsl')))
        open(f"{out}/{k:02d}.jpg","wb").write(base64.b64decode(d["data"]))
        print(k,f[:18],'desborde' if ev("document.documentElement.scrollWidth>392") else 'ok',ev("[...document.images].filter(i=>i.complete&&!i.naturalWidth).length"),flush=True)
    print('errores',err)
finally: p.terminate()
