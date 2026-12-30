import sys,json,time,subprocess,tempfile,shutil,urllib.request,websocket,threading
P=sys.argv[1];pr=tempfile.mkdtemp()
p=subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--mute-audio",f"--remote-debugging-port={P}",f"--user-data-dir={pr}","about:blank"],stdout=-3,stderr=-3)
def go(u):
  try:
    t=json.load(urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{P}/json/new?about:blank",method='PUT')));ws=websocket.create_connection(t['webSocketDebuggerUrl'],timeout=30,suppress_origin=True)
    def c(i,m,**k):
      ws.send(json.dumps({'id':i,'method':m,'params':k}))
      while 1:
        r=json.loads(ws.recv())
        if r.get('id')==i:return r['result']
    c(1,'Page.navigate',url=u);time.sleep(11)
    print('##',u,c(2,'Runtime.evaluate',returnByValue=True,expression="JSON.stringify([location.href,[...new Set([...document.querySelectorAll('a')].map(a=>a.href).concat(document.documentElement.outerHTML.match(/https?:[^\"'\\s<>\\\\]*(pay\\.|checkout|cakto|clickbank|order)[^\"'\\s<>\\\\]*/g)||[]))].slice(0,12),[...new Set((document.documentElement.innerHTML.replace(/<script[\\s\\S]*?<\\/script>/g,'').match(/(US\\$|\\$|€) ?\\d[\\d.,]*|\\d[\\d.,]* ?(€|USD|Ft)/g))||[])].slice(0,12)])")['result'].get('value','')[:1100],flush=True)
  except Exception as e:print(u,repr(e)[:100])
try:
  time.sleep(2);T=[threading.Thread(target=go,args=(u,)) for u in sys.argv[2:]];[t.start() for t in T];[t.join() for t in T]
finally:p.kill();shutil.rmtree(pr,ignore_errors=True)
