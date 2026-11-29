#!/usr/bin/env python3
"""Raspa TODOS los ads de una busqueda de la Biblioteca de Anuncios con Chrome headless + DevTools.

Uso: python3 biblioteca_cdp.py "<url de la biblioteca>" <salida.json> [vueltas_de_scroll]

- Instala un interceptor de fetch/XHR ANTES de cargar la pagina (no se pierde la 1a pagina).
- Scrollea con eventos de rueda reales (Input.dispatchMouseEvent) hasta que no aparezcan ids nuevos.
- Junta del HTML inicial + todas las respuestas de /api/graphql/ cada objeto con ad_archive_id + snapshot.
"""
import json, os, re, subprocess, sys, time, urllib.request, tempfile, shutil
import websocket

URL, OUT = sys.argv[1], sys.argv[2]
MAXV = int(sys.argv[3]) if len(sys.argv) > 3 else 80
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9333
prof = tempfile.mkdtemp(prefix="cdpprof")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
p = subprocess.Popen([CH, "--headless=new", "--disable-gpu", "--no-first-run",
                      f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}",
                      "--window-size=1200,2400", f"--user-agent={UA}", "about:blank"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
            break
        except Exception:
            time.sleep(0.3)
    page = [t for t in tabs if t["type"] == "page"][0]
    ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=60, suppress_origin=True)
    n = [0]

    def call(method, **params):
        n[0] += 1
        i = n[0]
        ws.send(json.dumps({"id": i, "method": method, "params": params}))
        while True:
            m = json.loads(ws.recv())
            if m.get("id") == i:
                return m.get("result", {})

    HOOK = r"""
    window.__gql = [];
    (function(){
      const of = window.fetch;
      window.fetch = async function(...a){ const r = await of.apply(this,a);
        try{ const u = (a[0] && a[0].url) || String(a[0]);
             if(u.includes('graphql')){ r.clone().text().then(t=>window.__gql.push(t)); } }catch(e){}
        return r; };
      const os = XMLHttpRequest.prototype.send;
      XMLHttpRequest.prototype.send = function(...a){
        this.addEventListener('load', ()=>{ try{ if((this.responseURL||'').includes('graphql')) window.__gql.push(this.responseText);}catch(e){} });
        return os.apply(this,a); };
    })();
    """
    call("Page.enable")
    call("Runtime.enable")
    call("Page.addScriptToEvaluateOnNewDocument", source=HOOK)
    call("Page.navigate", url=URL)
    time.sleep(12)

    def count():
        r = call("Runtime.evaluate", expression="(document.documentElement.outerHTML.match(/ad_archive_id/g)||[]).length + window.__gql.join('').split('ad_archive_id').length", returnByValue=True)
        return r.get("result", {}).get("value", 0)

    last, still = -1, 0
    for v in range(MAXV):
        for _ in range(4):
            call("Input.dispatchMouseEvent", type="mouseWheel", x=600, y=1200, deltaX=0, deltaY=2200)
            time.sleep(0.35)
        call("Runtime.evaluate", expression="window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(1.2)
        c = count()
        print("vuelta", v, "marcas", c, flush=True)
        if c == last:
            still += 1
            if still >= 6:
                break
        else:
            still = 0
        last = c
    html = call("Runtime.evaluate", expression="document.documentElement.outerHTML", returnByValue=True)["result"]["value"]
    scripts = call("Runtime.evaluate", expression="Array.from(document.scripts).map(s=>s.textContent).join('\\n')", returnByValue=True)["result"]["value"]
    gql = call("Runtime.evaluate", expression="JSON.stringify(window.__gql)", returnByValue=True)["result"]["value"]
    ws.close()
finally:
    p.kill()
    shutil.rmtree(prof, ignore_errors=True)

texts = [scripts, html] + json.loads(gql)
ads = {}


def walk(o):
    if isinstance(o, dict):
        if "ad_archive_id" in o and isinstance(o.get("snapshot"), dict):
            s = o["snapshot"]
            vids = []
            for src in [s] + list(s.get("cards") or []):
                for vv in (src.get("videos") or []) if "videos" in src else [src]:
                    if isinstance(vv, dict) and (vv.get("video_hd_url") or vv.get("video_sd_url")):
                        vids.append({"hd": vv.get("video_hd_url"), "sd": vv.get("video_sd_url"),
                                     "img": vv.get("video_preview_image_url")})
            imgs = [im.get("original_image_url") for im in (s.get("images") or []) if isinstance(im, dict)]
            for c in s.get("cards") or []:
                if c.get("original_image_url"):
                    imgs.append(c["original_image_url"])
            body = (s.get("body") or {}).get("text") if isinstance(s.get("body"), dict) else s.get("body")
            cards = s.get("cards") or []
            if not body and cards:
                body = cards[0].get("body")
            a = ads.setdefault(o["ad_archive_id"], {"id": o["ad_archive_id"]})
            a.update({k: v for k, v in {
                "start": o.get("start_date"), "end": o.get("end_date"), "active": o.get("is_active"),
                "collation_count": o.get("collation_count"), "collation_id": o.get("collation_id"),
                "page": s.get("page_name"), "page_id": s.get("page_id"),
                "body": body, "title": s.get("title") or (cards[0].get("title") if cards else None),
                "link": s.get("link_url") or (cards[0].get("link_url") if cards else None),
                "cta": s.get("cta_text"), "display": s.get("display_format"),
                "videos": vids or a.get("videos"), "images": imgs or a.get("images"),
                "platforms": o.get("publisher_platform")}.items() if v})
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)


dec = json.JSONDecoder()
for t in texts:
    if not t:
        continue
    for chunk in re.split(r"\n(?=[\[{])", t):
        pass
    # recorrer todos los objetos JSON embebidos
    i = 0
    while True:
        j = t.find('{"', i)
        if j < 0:
            break
        try:
            obj, end = dec.raw_decode(t, j)
            if "ad_archive_id" in t[j:end]:
                walk(obj)
            i = end
        except ValueError:
            i = j + 2

order = list(ads.values())
json.dump(order, open(OUT, "w"), indent=1, ensure_ascii=False)
print("ADS", len(order), "con video", sum(1 for a in order if a.get("videos")))
