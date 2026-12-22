import subprocess,sys,json,re
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1];src=open(sys.argv[2]).read()
walk='''<script>(async function(){var T=+(location.search.match(/t=(\\d+)/)||[0,0])[1],Z=/pop/.test(location.search),w=ms=>new Promise(r=>setTimeout(r,ms)),errs=[];onerror=m=>errs.push(m);
var q=s=>document.querySelector('#bc-quiz '+s);await w(100);if(T>0){q('[data-a=start]').click();}
for(var i=1;i<T;i++){await w(50);if(i<=5){q('[data-o="1"]').click();await w(250);}else if(i==6){q('[data-o="0"]').click();q('[data-o="3"]').click();q('[data-a=sig]').click();}else if(i<9)q('[data-a=sig]').click();else await w(4400);}
if(Z){history.back();await w(300);q('#bc-girar').click();await w(4200);}
await w(T==10?4300:300);
document.documentElement.setAttribute('data-r',JSON.stringify({t:T,over:document.documentElement.scrollWidth-innerWidth,rotas:[...document.images].filter(i=>i.complete&&!i.naturalWidth).length,h:document.documentElement.scrollHeight,links:[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')),txt:document.querySelector('#bc-quiz').innerText.slice(0,Z?9000:9000),errs}));parent.postMessage(document.documentElement.getAttribute('data-r'),'*')})()</script>'''
open(W+'/t.html','w').write(src.replace('</body>',walk+'</body>'))
def go(a):
    n,q,h=a
    open(f'{W}/h{n}.html','w').write(f'<body style="margin:0;background:#888"><iframe src="t.html?{q}" style="border:0;width:390px;height:{h}px;display:block"></iframe><pre id=o></pre><script>onmessage=e=>o.textContent=e.data</script>')
    c=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio',f'--user-data-dir={W}/prof{n}',f'--window-size=500,{h}','--virtual-time-budget=60000']
    subprocess.run(c+[f'--screenshot={W}/s{n}.png',f'file://{W}/h{n}.html'],capture_output=True,timeout=110)
    r=subprocess.run(c+['--dump-dom',f'file://{W}/h{n}.html'],capture_output=True,text=True,timeout=110).stdout
    m=re.search(r'<pre id="o">(.*?)</pre>',r,re.S); return n,m and m.group(1)
J=[(0,'t=0',2100)]+[(i,f't={i}',1000) for i in range(1,10)]+[(10,'t=10',6000),(11,'t=10&pop=1',844)]
import html
txt=''
with ThreadPoolExecutor(4) as ex:
    for n,r in ex.map(go,J):
        if not r: print(n,'SIN DATOS');continue
        d=json.loads(html.unescape(r)); txt+=d['txt']+'\n'; print(n,d['over'],d['rotas'],d['h'],d['links'],d['errs'])
open(W+'/txt.txt','w').write(txt)
