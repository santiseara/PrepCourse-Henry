# uso: barrer.py frases.tsv puerto scrolls   (tsv: id \t pais \t media \t modo(e/u) \t frase)
import json,os,re,subprocess,sys,time,urllib.request,urllib.parse,tempfile,shutil,websocket
F,PORT,MAXV=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
src=open(os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/biblioteca_cdp.py')).read()
HOOK=re.search(r'HOOK = r"""(.*?)"""',src,re.S)[1]
WALK=src[src.index('def walk(o):'):src.index('dec = json.JSONDecoder()')]
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
def parse(texts):
    g={'ads':{}}; exec(WALK,g); dec=json.JSONDecoder()
    for t in texts:
        i=0
        while t:
            j=t.find('{"',i)
            if j<0: break
            try:
                o,e=dec.raw_decode(t,j)
                if 'ad_archive_id' in t[j:e]: g['walk'](o)
                i=e
            except ValueError: i=j+2
    return list(g['ads'].values())
prof=tempfile.mkdtemp(prefix=f"caza{PORT}")
p=subprocess.Popen([CH,"--headless=new","--disable-gpu","--mute-audio","--no-first-run",f"--remote-debugging-port={PORT}",f"--user-data-dir={prof}","--window-size=1200,2400","--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try: tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"));break
        except Exception: time.sleep(.3)
    ws=websocket.create_connection([t for t in tabs if t["type"]=="page"][0]["webSocketDebuggerUrl"],timeout=60,suppress_origin=True)
    n=[0]
    def call(m,**k):
        n[0]+=1;i=n[0];ws.send(json.dumps({"id":i,"method":m,"params":k}))
        while True:
            r=json.loads(ws.recv())
            if r.get("id")==i:return r.get("result",{})
    ev=lambda x:call("Runtime.evaluate",expression=x,returnByValue=True).get("result",{}).get("value")
    call("Page.enable");call("Network.enable");call("Network.setBlockedURLs",urls=["*.mp4*","*.jpg*","*.png*","*.webp*","*.woff2*"]);call("Runtime.enable");call("Page.addScriptToEvaluateOnNewDocument",source=HOOK)
    for line in open(F):
        line=line.rstrip('\n')
        if not line: continue
        c=line.split('\t');id,pais,media,modo,q=c[:5];win=c[5] if len(c)>5 else ''; out=f'raw/{id}.json'
        if os.path.exists(out): continue
        try:
            if modo=='p': u=f"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country={pais}&is_targeted_country=false&media_type={media}&search_type=page&view_all_page_id={q}"
            else:
                qq=urllib.parse.quote(f'"{q}"' if modo=='e' else q)
                u=f"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country={pais}&is_targeted_country=false&media_type={media}&search_type={'keyword_exact_phrase' if modo=='e' else 'keyword_unordered'}&q={qq}"
            if win: a_,b_=win.split('..');u+=f"&start_date[min]={a_}&start_date[max]={b_}"
            call("Page.navigate",url=u); tot='?'
            for _ in range(45):
                time.sleep(.3); t=ev("document.body?document.body.innerText:''") or ''
                m=re.search(r"~?\s*([\d.,]+)\s+(resultados?|results?)\b",t)
                if m: tot=m[1];break
                if re.search(r"(No hay anuncios|No ads match|ningún anuncio|No se encontraron|No results)",t): tot='0';break
            last,still=-1,0
            nt=int(re.sub(r'\D','',tot) or 999)
            for v in range(0 if nt<=28 else MAXV):
                for _ in range(3):
                    call("Input.dispatchMouseEvent",type="mouseWheel",x=600,y=1200,deltaX=0,deltaY=2600);time.sleep(.12)
                ev("window.scrollTo(0,document.body.scrollHeight)");time.sleep(.7)
                c=ev("window.__gql.join('').split('ad_archive_id').length")
                still=still+1 if c==last else 0; last=c
                if still>=(2 if nt<=60 else 3):break
            tx=[ev("Array.from(document.scripts).map(s=>s.textContent).join('\\n')")]+json.loads(ev("JSON.stringify(window.__gql)") or '[]')
            ads=parse(tx)
            for a in ads: a['q']=q;a['pais']=pais
            json.dump(ads,open(out,'w'),ensure_ascii=False)
            print(f"{id}|{pais}|{q}|total {tot}|raspados {len(ads)}",flush=True)
        except Exception as e: print(id,q,'ERR',repr(e)[:150],flush=True)
finally:
    p.kill();time.sleep(1);shutil.rmtree(prof,ignore_errors=True)
print('FIN')
