import json,subprocess,sys,time,urllib.request,urllib.parse,tempfile,shutil,re,websocket
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";PORT=9450
prof=tempfile.mkdtemp()
p=subprocess.Popen([CH,"--headless=new","--disable-gpu","--no-first-run",f"--remote-debugging-port={PORT}",f"--user-data-dir={prof}","--window-size=1200,2400","--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
  for _ in range(50):
    try: tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"));break
    except Exception: time.sleep(.3)
  ws=websocket.create_connection([t for t in tabs if t["type"]=="page"][0]["webSocketDebuggerUrl"],timeout=60,suppress_origin=True)
  n=[0]
  def call(m,**pa):
    n[0]+=1;i=n[0];ws.send(json.dumps({"id":i,"method":m,"params":pa}))
    while True:
      r=json.loads(ws.recv())
      if r.get("id")==i: return r.get("result",{})
  call("Page.enable")
  for d in sys.argv[1:]:
    q=urllib.parse.quote('"'+d+'"')
    call("Page.navigate",url=f"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&is_targeted_country=false&media_type=all&search_type=keyword_exact_phrase&q={q}")
    v=None
    for _ in range(20):
      time.sleep(1)
      t=call("Runtime.evaluate",expression="document.body?document.body.innerText:''",returnByValue=True)["result"].get("value","")
      m=re.search(r"~?\s*([\d.,]+)\s+(resultados|results|resultado)",t)
      if m: v=m.group(1);break
    if v is None:
      h=call("Runtime.evaluate",expression="document.documentElement.outerHTML",returnByValue=True)["result"]["value"]
      m=re.search(r'"count":(\d+)',h); v=(m.group(1)+'(html)') if m else '?'
    print(f"{v:>10}  {d}",flush=True)
finally:
  p.kill();shutil.rmtree(prof,ignore_errors=True)
