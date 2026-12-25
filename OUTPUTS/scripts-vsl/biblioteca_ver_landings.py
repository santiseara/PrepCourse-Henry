# uso: ver.py puerto url... : abre cada landing con JS (en paralelo, pestañas) y da texto + precio + video
import json,sys,time,subprocess,tempfile,shutil,urllib.request,urllib.parse,websocket,re,threading,base64,os
PORT=sys.argv[1];U=sys.argv[2:];pr=tempfile.mkdtemp()
p=subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--mute-audio","--no-first-run",f"--remote-debugging-port={PORT}",f"--user-data-dir={pr}","--window-size=420,900","--user-agent=Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1","about:blank"],stdout=-3,stderr=-3)
os.makedirs('caps',exist_ok=True)
def go(u):
    try:
        t=json.load(urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{PORT}/json/new?about:blank",method='PUT')))
        ws=websocket.create_connection(t['webSocketDebuggerUrl'],timeout=40,suppress_origin=True)
        n=[0]
        def c(m,**k):
            n[0]+=1;ws.send(json.dumps({'id':n[0],'method':m,'params':k}))
            while True:
                r=json.loads(ws.recv())
                if r.get('id')==n[0]: return r.get('result',{})
        c('Page.navigate',url=u);time.sleep(12)
        v=c('Runtime.evaluate',returnByValue=True,expression="JSON.stringify([location.href,document.title,document.body.innerText.slice(0,1500),document.querySelectorAll('video,iframe,vturb-smartplayer').length,[...new Set(document.documentElement.outerHTML.match(/(pandavideo|vturb|converteai|youtube.com.embed|vimeo|hotmart|kiwify|cakto|kirvano|ticto|perfectpay|impultienda|inlead|xquiz|heyflow)/g)||[])],[...new Set(document.documentElement.outerHTML.match(/(R\\$|US\\$|USD|ARS|AR\\$) ?[0-9.,]+/g)||[])].slice(0,8)])")
        o=json.loads(v['result']['value']); h=re.sub(r'\W+','_',u.split('//')[1])[:45]
        open(f'caps/{h}.png','wb').write(base64.b64decode(c('Page.captureScreenshot')['data']))
        print('####',u,'\n->',o[0],'|',o[1],'| videos/iframes',o[3],o[4],'| PRECIOS',o[5],'\n',re.sub(r'\s+',' ',o[2])[:750],flush=True)
    except Exception as e: print('####',u,'ERR',repr(e)[:120])
try:
    for _ in range(40):
        try: urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json");break
        except Exception: time.sleep(.3)
    T=[threading.Thread(target=go,args=(u,)) for u in U]; [t.start() for t in T]; [t.join() for t in T]
finally: p.kill();shutil.rmtree(pr,ignore_errors=True)
