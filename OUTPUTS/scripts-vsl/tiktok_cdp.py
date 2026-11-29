#!/usr/bin/env python3
"""Raspa IDs de video de paginas de tag o de busqueda de TikTok con Chrome headless + DevTools.

Uso: python3 tiktok_cdp.py <salida.json> <tag_o_frase> [tag_o_frase ...]
  - si el termino empieza con '#' usa tiktok.com/tag/<tag>, si no usa /search/video?q=
Devuelve {termino: [ {id, autor}, ... ]}
"""
import json, os, subprocess, sys, time, urllib.request, urllib.parse, tempfile
import websocket

OUT = sys.argv[1]; TERMS = sys.argv[2:]
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9344
prof = tempfile.mkdtemp(prefix="tkprof")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
p = subprocess.Popen([CH, "--headless=new", "--disable-gpu", "--no-first-run",
                      f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}",
                      "--window-size=1200,2400", f"--user-agent={UA}", "about:blank"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
res = {}
try:
    for _ in range(60):
        try:
            tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json")); break
        except Exception: time.sleep(0.3)
    page = [t for t in tabs if t["type"] == "page"][0]
    ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=60, suppress_origin=True)
    n = [0]
    def call(method, **params):
        n[0] += 1; i = n[0]
        ws.send(json.dumps({"id": i, "method": method, "params": params}))
        while True:
            m = json.loads(ws.recv())
            if m.get("id") == i: return m.get("result", {})
    call("Page.enable"); call("Runtime.enable")
    EXPR = """(()=>{const s=new Set();document.querySelectorAll('a[href*="/video/"]').forEach(a=>{const m=a.href.match(/@([^/]+)\\/video\\/(\\d+)/);if(m)s.add(m[1]+'|'+m[2]);});return Array.from(s).join(',');})()"""
    for term in TERMS:
        if term.startswith('#'):
            url = "https://www.tiktok.com/tag/" + urllib.parse.quote(term[1:])
        else:
            url = "https://www.tiktok.com/search/video?q=" + urllib.parse.quote(term)
        call("Page.navigate", url=url); time.sleep(9)
        prev = 0
        for v in range(18):
            for _ in range(3):
                call("Input.dispatchMouseEvent", type="mouseWheel", x=600, y=1200, deltaX=0, deltaY=2400)
                time.sleep(0.35)
            call("Runtime.evaluate", expression="window.scrollTo(0,document.body.scrollHeight)")
            time.sleep(1.1)
            r = call("Runtime.evaluate", expression=EXPR, returnByValue=True)
            vals = [x for x in (r.get("result", {}).get("value") or "").split(',') if x]
            if len(vals) == prev and v > 3: break
            prev = len(vals)
        r = call("Runtime.evaluate", expression=EXPR, returnByValue=True)
        vals = [x for x in (r.get("result", {}).get("value") or "").split(',') if x]
        res[term] = [{"autor": x.split('|')[0], "id": x.split('|')[1]} for x in vals]
        print(term, len(res[term]), flush=True)
        json.dump(res, open(OUT, "w"), indent=1)
finally:
    p.terminate()
json.dump(res, open(OUT, "w"), indent=1)
print("TOTAL", sum(len(v) for v in res.values()))
