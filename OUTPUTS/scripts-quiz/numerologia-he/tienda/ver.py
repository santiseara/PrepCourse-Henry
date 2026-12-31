import json,subprocess,time,urllib.request,base64,websocket,tempfile,os
R=json.load(open('todo.json'))['pp'];P=json.load(open('todo.json'))['prod']
c=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--remote-debugging-port=9379','--remote-allow-origins=*','--mute-audio','--user-data-dir='+tempfile.mkdtemp(),'about:blank'],stderr=subprocess.DEVNULL)
from PIL import Image
try:
    for _ in range(40):
        try: t=[x for x in json.load(urllib.request.urlopen('http://127.0.0.1:9379/json')) if x['type']=='page'][0];break
        except Exception: time.sleep(.25)
    w=websocket.create_connection(t['webSocketDebuggerUrl']);k=0
    def X(m,**p):
        global k;k+=1;w.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            r=json.loads(w.recv())
            if r.get('id')==k: return r.get('result')
    J=lambda s:X('Runtime.evaluate',expression=s,returnByValue=True)['result'].get('value')
    X('Emulation.setDeviceMetricsOverride',width=390,height=844,deviceScaleFactor=1,mobile=True);F=[]
    for n,h in R.items():
        open('v.html','w').write('<!doctype html><html dir=rtl lang=he><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0">'+h.replace('{price}','US$ 59,90').replace('{compare}','US$ 119,80').replace('{product-title}','מוצר').replace('{product-image}',''))
        X('Page.navigate',url='file://'+os.path.abspath('v.html'));time.sleep(2.2)
        J("document.querySelectorAll('.fade,#tsl-relato p').forEach(e=>e.classList.add('on'));document.querySelector('[id^=emp-spin]')?.click()");time.sleep(5.8 if n[0]=='D' else 2.6)
        H=J('document.documentElement.scrollHeight');print(n,H,J('document.documentElement.scrollWidth'))
        r=X('Page.captureScreenshot',captureBeyondViewport=True,clip=dict(x=0,y=0,width=390,height=H,scale=1));open('v.png','wb').write(base64.b64decode(r['data']));F.append(Image.open('v.png').convert('RGB').copy())
finally: c.terminate()
A=F[:4];o=Image.new('RGB',(4*400,max(f.height for f in A)),'gray')
for i,f in enumerate(A): o.paste(f,(i*400,0))
o.save('v_up.jpg')
A=F[4:];o=Image.new('RGB',(4*400,max(f.height for f in A)),'gray')
for i,f in enumerate(A): o.paste(f,(i*400,0))
o.save('v_ds.jpg')
