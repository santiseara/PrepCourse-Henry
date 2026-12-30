# recorre un quiz: toca opciones/continuar y corta cuando aparece un precio. uso: andar.py puerto url...
import json,sys,time,subprocess,tempfile,shutil,urllib.request,websocket,re,threading
PORT=sys.argv[1];U=sys.argv[2:];pr=tempfile.mkdtemp()
p=subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--mute-audio",f"--remote-debugging-port={PORT}",f"--user-data-dir={pr}","--window-size=420,900","about:blank"],stdout=-3,stderr=-3)
JS=r"""(()=>{const vis=e=>{const r=e.getBoundingClientRect();return r.width>20&&r.height>15&&getComputedStyle(e).visibility!='hidden'&&!e.disabled};
const set=(i,v)=>{Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,v);i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))};
document.querySelectorAll('input').forEach(i=>{if(vis(i)&&!i.value){if(i.type=='date')set(i,'1980-05-12');else if(i.type=='checkbox'){}else set(i,/dia|día|day/i.test(i.placeholder+i.name)?'12':/mes|mm/i.test(i.placeholder+i.name)?'05':/a[nñ]o|aa|yy/i.test(i.placeholder+i.name)?'1980':/mail/i.test(i.type+i.name)?'':'Ana')}});
document.querySelectorAll('select').forEach(s=>{if(vis(s)&&s.selectedIndex<=0&&s.options.length>1){s.selectedIndex=Math.min(5,s.options.length-1);s.dispatchEvent(new Event('change',{bubbles:true}))}});
const T=document.body.innerText;const m=T.match(/((US\$|\$|€) ?\d[\d.,]*|\d[\d.,]* ?(€|USD|Ft))/g);if(m)return 'PRECIO '+[...new Set(m)].slice(0,8)+' @@ '+T.replace(/\s+/g,' ').slice(0,500);
let b=[...document.querySelectorAll('button,a,[role=button],[onclick],label,.option,[class*=option],[class*=opcion]')].filter(vis).filter(e=>!/pol[ií]tic|t[eé]rmin|privac|contact|cookie|volver|ayuda|reseñas|condiciones/i.test(e.innerText)&&(e.innerText||'').trim());
if(!b.length)return 'espera';window.__n=(window.__n||0)+1;const c=b.find(e=>/continu|next|start|commencer|get my|see my|siguiente|empez|comenz|começ|ver mi|seguir|quiero|descubr/i.test(e.innerText));
const o=(window.__n%2||!c)?b[Math.min(b.length-1,window.__n%3)]:c;o.click();return o.innerText.slice(0,30)})()"""
def go(u):
    try:
        t=json.load(urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{PORT}/json/new?about:blank",method='PUT')))
        ws=websocket.create_connection(t['webSocketDebuggerUrl'],timeout=30,suppress_origin=True);n=[0]
        def c(m,**k):
            n[0]+=1;ws.send(json.dumps({'id':n[0],'method':m,'params':k}))
            while True:
                r=json.loads(ws.recv())
                if r.get('id')==n[0]:return r.get('result',{})
        c('Page.navigate',url=u);time.sleep(5);t0=time.time();v='';pasos=0
        while time.time()-t0<50:
            v=c('Runtime.evaluate',expression=JS,returnByValue=True).get('result',{}).get('value','');pasos+=1
            if str(v).startswith('PRECIO'):break
            time.sleep(.9)
        if not str(v).startswith('PRECIO'): v='SIN PRECIO: '+str(c('Runtime.evaluate',expression="location.href+' '+document.body.innerText.replace(/\\s+/g,' ').slice(0,300)",returnByValue=True)['result'].get('value'))
        print('##',u,pasos,v,flush=True)
    except Exception as e:print('##',u,repr(e)[:150])
try:
    for _ in range(40):
        try:urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json");break
        except Exception:time.sleep(.3)
    T=[threading.Thread(target=go,args=(u,)) for u in U];[t.start() for t in T];[t.join() for t in T]
finally:p.kill();shutil.rmtree(pr,ignore_errors=True)
