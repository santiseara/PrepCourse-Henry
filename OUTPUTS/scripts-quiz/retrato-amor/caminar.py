# Camina el quiz en Chrome headless (mudo) con clicks de verdad y saca captura de cada pantalla.
# Uso: python3 caminar.py <url> <dir_capturas> <plan>   plan = "variante,i1,i2,i3,i4,i5,carta1,carta2" (indices 0..)
import json, os, subprocess, sys, time, urllib.request, tempfile, base64
import websocket
URL, OUTD, PLAN = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
os.makedirs(OUTD, exist_ok=True)
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; PORT = 9351
prof = tempfile.mkdtemp(prefix="rtprof")
p = subprocess.Popen([CH, "--headless=new", "--no-first-run", "--mute-audio", "--autoplay-policy=no-user-gesture-required",
                      f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}", "--window-size=390,844", "about:blank"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(60):
    try: tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json")); break
    except Exception: time.sleep(.3)
page = [t for t in tabs if t["type"] == "page"][0]
ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=120, suppress_origin=True)
n = [0]; errores = []
def call(m, **pa):
    n[0] += 1; i = n[0]; ws.send(json.dumps({"id": i, "method": m, "params": pa}))
    while True:
        r = json.loads(ws.recv())
        if r.get("method") == "Runtime.exceptionThrown": errores.append(r["params"]["exceptionDetails"].get("exception", {}).get("description", "")[:200])
        if r.get("method") == "Runtime.consoleAPICalled" and r["params"]["type"] == "error": errores.append(str(r["params"]["args"])[:200])
        if r.get("id") == i: return r.get("result", {})
def ev(js):
    r = call("Runtime.evaluate", expression=js, awaitPromise=True, returnByValue=True)
    return r.get("result", {}).get("value")
call("Runtime.enable"); call("Page.enable")
call("Emulation.setDeviceMetricsOverride", width=390, height=844, deviceScaleFactor=1, mobile=True)
call("Page.navigate", url=URL); time.sleep(2)
var = PLAN[0]
ev(f"(function(){{ const o=JSON.parse(localStorage.getItem('sq-origem')||'{{}}'); o.variante_cartas='{var}'; localStorage.setItem('sq-origem',JSON.stringify(o)); localStorage.removeItem('retrato-progresso'); window.__PRUEBA=1; }})()")
call("Page.reload"); time.sleep(2.5); ev("window.__PRUEBA=1")
elec = [int(x) for x in PLAN[1:]]; k = 0; ult2 = None; shot = 0; ult = None; log = []
def snap(tag):
    global shot
    shot += 1; d = call("Page.captureScreenshot", format="jpeg", quality=60, captureBeyondViewport=True)
    open(f"{OUTD}/{shot:02d}_{tag}.jpg", "wb").write(base64.b64decode(d["data"]))
ESTADO = r"""(function(){ const m=document.getElementById('main'); const h=[...m.querySelectorAll('h1,h2')].map(x=>x.innerText.replace(/\s+/g,' ')).join(' | ');
 const o=[...m.querySelectorAll('button.o:not([disabled]), .carta-tarot:not(.sel)')].length; const b=m.querySelector('button.btn:not([disabled])');
 const anchos=document.documentElement.scrollWidth>392;
 const rotas=[...m.querySelectorAll('img')].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src);
 return {h, o, b:b?b.innerText:null, txt:m.innerText.slice(0,1500), anchos, rotas, dest:window.__DESTINO||null}; })()"""
t0 = time.time()
while time.time() - t0 < 420:
    s = ev(ESTADO)
    if s["dest"]: log.append(("DESTINO", s["dest"], 0, 0, "")); break
    firma = (s["h"], s["o"], s["b"])
    ev("(function(){ const ss=[...document.querySelectorAll('#main select')]; if(ss.length&&!ss[0].value){ ss[0].value='14'; ss[1].value='9'; ss.forEach(x=>x.dispatchEvent(new Event('change'))); } })()")
    s = ev(ESTADO)
    if s["o"] or s["b"]:
        time.sleep(1.2); s = ev(ESTADO)
        tag = (s["h"] or "x")[:30].replace('/', '').replace(' ', '_')
        snap(tag); log.append((s["h"], s["b"], s["anchos"], s["rotas"], s["txt"]))
        if s["o"]:
            if firma == ult2: time.sleep(1); continue
            ult2 = firma
            i = elec[k] if k < len(elec) else 0; k += 1
            ev(f"(function(){{ const m=document.getElementById('main'); const c=[...m.querySelectorAll('.carta-tarot')]; if(c.length){{c[{i}%c.length].click();return;}} const z=m.querySelectorAll('.leque .z3 button'); if(z.length){{z[{i}%z.length].click();return;}} const o=[...m.querySelectorAll('button.o:not([disabled])')]; o[{i}%o.length].click(); }})()")
        else:
            if 'escuchar' in (s["txt"] or '') and False: pass
            ev("document.querySelector('#main button.btn:not([disabled])').click()")
        time.sleep(1.0)
    else:
        # pantallas con audio largo: adelantar al final
        h=s["h"]
        if h!=ult and h:
            ult=h; time.sleep(9); snap('medio_'+h[:20].replace(' ','_'))
        ev("(function(){ if(typeof curA!=='undefined'&&curA&&curA.duration&&curA.currentTime<curA.duration-3){ curA.currentTime=curA.duration-2.5; } })()")
        time.sleep(1.0)
print(json.dumps(log, ensure_ascii=False, indent=0)[:20000])
print("ERRORES:", errores)
ws.close(); p.terminate()
