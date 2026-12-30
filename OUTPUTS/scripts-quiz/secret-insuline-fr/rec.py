import subprocess,websocket,json,time,urllib.request,base64,sys,os,shutil
from PIL import Image
import io
url=sys.argv[1];port=9377;ud='/private/tmp/claude-501/s/332548398368/scratchpad/hq'
p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--mute-audio','--disable-gpu',f'--remote-debugging-port={port}','--remote-allow-origins=*',f'--user-data-dir={ud}','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(40):
        try: T=json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json'));break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(next(t for t in T if t['type']=='page')['webSocketDebuggerUrl'],timeout=30);n=0;ev=[]
    def c(m,**k):
        global n;n+=1;w.send(json.dumps({'id':n,'method':m,'params':k}))
        while 1:
            r=json.loads(w.recv())
            if r.get('id')==n: return r.get('result',r)
            if r.get('method') in('Runtime.exceptionThrown','Log.entryAdded'): ev.append(json.dumps(r['params'])[:300])
    J=lambda s:c('Runtime.evaluate',expression=s,returnByValue=True,awaitPromise=True)['result'].get('value')
    c('Runtime.enable');c('Log.enable');c('Page.enable');c('Emulation.setDeviceMetricsOverride',width=390,height=720,deviceScaleFactor=1,mobile=True)
    c('Page.navigate',url=url);time.sleep(4);shots=[];txt=[]
    def shot(full=True):
        H=J("(()=>{const s=document.querySelector('#root .overflow-y-auto');return s?Math.min(3600,Math.max(720,s.scrollHeight+(innerHeight-s.clientHeight))):720})()") or 720
        if H>740: c('Emulation.setDeviceMetricsOverride',width=390,height=H,deviceScaleFactor=1,mobile=True);time.sleep(.35)
        shots.append(Image.open(io.BytesIO(base64.b64decode(c('Page.captureScreenshot',format='png')['data']))).convert('RGB'))
        if H>740: c('Emulation.setDeviceMetricsOverride',width=390,height=720,deviceScaleFactor=1,mobile=True)
        txt.append(J("document.querySelector('#root').innerText"))
    bad=0
    for paso in range(28):
        time.sleep(.75 if paso!=20 else 2);shot()
        bad+=J("[...document.images].filter(i=>i.complete&&!i.naturalWidth).length") or 0
        if J("document.documentElement.scrollWidth>391||[...document.querySelectorAll('#root *')].some(e=>e.getBoundingClientRect().right>392)"): print('desborde en',paso+1)
        if paso==27: break
        antes=txt[-1]
        if paso in(23,26):
            for _ in range(60):
                time.sleep(.2)
                if J("document.querySelector('#root').innerText").split('\n')[0:3]!=antes.split('\n')[0:3]: break
            time.sleep(.4);continue
        J("""(async()=>{const i=document.querySelector('#root input');if(i){Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'Sylvie');i.dispatchEvent(new Event('input',{bubbles:true}));await new Promise(r=>setTimeout(r,150))}
const o=[...document.querySelectorAll('.quiz-option')];const b=()=>[...document.querySelectorAll('[class*=btn-quiz]')].find(x=>x.tagName=='BUTTON');if(o.length){o[Math.min(2,o.length-1)].click();await new Promise(r=>setTimeout(r,150))}if(b())b().click()})()""");time.sleep(.45)
    print('pantallas',len(shots),'imagenes rotas',bad,'eventos',ev[:6]);print('CTA',J("[...document.querySelectorAll('#root a')].map(a=>a.href+' '+a.innerText).join(' | ')"))
    open('cap/txt.txt','w').write('\n=====\n'.join(txt))
    for k in range(0,28,10):
        S=shots[k:k+10];H=min(3600,max(s.height for s in S));M=Image.new('RGB',(400*len(S),H),'#888')
        for i,s in enumerate(S): M.paste(s,(i*400,0))
        M.save(f'cap/r{k//10}.jpg',quality=82)
finally: p.terminate()
