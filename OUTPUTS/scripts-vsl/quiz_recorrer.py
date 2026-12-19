# ver.py puerto url salida [clicks]: abre mobile, vuelca texto y captura, avanza clickeando opciones
import json,subprocess,sys,time,urllib.request,tempfile,shutil,websocket,base64
PORT,U,OUT,N=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
prof=tempfile.mkdtemp()
p=subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--mute-audio","--no-first-run",f"--remote-debugging-port={PORT}",f"--user-data-dir={prof}","--window-size=420,900","--user-agent=Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try: tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"));break
        except Exception: time.sleep(.3)
    ws=websocket.create_connection([t for t in tabs if t["type"]=="page"][0]["webSocketDebuggerUrl"],timeout=30,suppress_origin=True);n=[0]
    def call(m,**k):
        n[0]+=1;ws.send(json.dumps({"id":n[0],"method":m,"params":k}))
        while True:
            r=json.loads(ws.recv())
            if r.get("id")==n[0]:return r.get("result",{})
    ev=lambda x:call("Runtime.evaluate",expression=x,returnByValue=True).get("result",{}).get("value")
    call("Page.enable");call("Page.navigate",url=U);time.sleep(5)
    print('#####',U,'->',ev("location.href")); last=''
    for i in range(N):
        t=(ev("document.body.innerText") or '').strip()
        if t!=last: print(f'[{i}]',' / '.join(t.split('\n'))[:260 if i<N-1 else 1500])
        last=t
        ev("""(()=>{const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>40&&r.height>18&&s.visibility!='hidden'&&s.display!='none'&&r.bottom>0};
        document.querySelectorAll('input').forEach(e=>{if(vis(e)&&!e.value&&!/checkbox|radio/.test(e.type)){const v=e.type=='date'?'1985-05-12':/tel|number/.test(e.type)?'12':'Maria';Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(e,v);e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}});
        document.querySelectorAll('select').forEach(e=>{if(e.options.length>3&&e.selectedIndex<1){e.selectedIndex=3;e.dispatchEvent(new Event('change',{bubbles:true}))}});
        let c=[...document.querySelectorAll('button,a,label,[role=button],[onclick],.option,[class*=option],[class*=card]')].filter(e=>vis(e)&&!e.disabled&&!/pol[ií]t|t[eé]rmin|priva|volver|voltar|contact|cookie|‹/i.test(e.innerText||''));
        const go=c.filter(e=>/continu|siguiente|próxim|comenz|empez|começ|hacer el test|ver |quero|quiero|avan/i.test(e.innerText||''));const k=window.__k=(window.__k||0)+1;
        const e=(k%2==0&&go.length)?go[go.length-1]:(c[(k*3)%Math.max(1,Math.min(c.length,4))]||c[0]);e&&e.click();return e&&e.innerText})()""")
        time.sleep(1)
    open(OUT,'wb').write(base64.b64decode(call("Page.captureScreenshot",format="jpeg",quality=50)["data"]))
finally: p.kill();time.sleep(.5);shutil.rmtree(prof,ignore_errors=True)
