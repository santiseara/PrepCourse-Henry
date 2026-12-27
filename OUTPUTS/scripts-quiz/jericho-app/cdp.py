import json,subprocess,time,urllib.request,tempfile,base64,websocket,shutil
class C:
    def __init__(s,port,w=390,h=844):
        s.d=tempfile.mkdtemp();s.p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--mute-audio','--disable-ipc-flooding-protection','--no-first-run','--hide-scrollbars','--allow-file-access-from-files',f'--remote-debugging-port={port}','--remote-allow-origins=*',f'--user-data-dir={s.d}','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for _ in range(60):
            try: t=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page'];break
            except Exception: time.sleep(.2)
        s.w=websocket.create_connection(t[0]['webSocketDebuggerUrl'],timeout=60);s.i=0;s.err=[]
        for m in('Page.enable','Runtime.enable','Network.enable'): s.c(m)
        s.c('Emulation.setDeviceMetricsOverride',width=w,height=h,deviceScaleFactor=1.5,mobile=True)
    def c(s,m,**k):
        s.i+=1;s.w.send(json.dumps(dict(id=s.i,method=m,params=k)))
        while 1:
            r=json.loads(s.w.recv())
            if r.get('method')=='Runtime.exceptionThrown': s.err.append(r['params']['exceptionDetails'].get('exception',{}).get('description','?')[:300])
            if r.get('method')=='Network.loadingFailed' and not r['params'].get('canceled'): s.err.append('red: '+r['params'].get('errorText','')+' '+r['params'].get('type',''))
            if r.get('id')==s.i: return r.get('result',r)
    def js(s,x):
        r=s.c('Runtime.evaluate',expression=x,awaitPromise=True,returnByValue=True)
        if 'exceptionDetails' in r: raise Exception(r['exceptionDetails'].get('exception',{}).get('description'))
        return r['result'].get('value')
    def go(s,u,t=1.2): s.c('Page.navigate',url=u);time.sleep(t)
    def shot(s,f): open(f,'wb').write(base64.b64decode(s.c('Page.captureScreenshot',format='jpeg',quality=80)['data']))
    def end(s): s.p.terminate();s.p.wait();shutil.rmtree(s.d,ignore_errors=True)
