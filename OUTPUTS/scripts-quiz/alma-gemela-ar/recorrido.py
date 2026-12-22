import subprocess,sys,json,re,html
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1];src=open('quiz-lectura-alma-gemela-AR.html').read()
walk='''<script>(async function(){var p=new URLSearchParams(location.search),T=+p.get('t'),S=+p.get('s'),G=+p.get('g'),I=+p.get('i'),w=ms=>new Promise(r=>setTimeout(r,ms)),errs=[],txt=[];onerror=m=>errs.push(m);
var q=s=>document.querySelector('#lag '+s),n=()=>+q('.n').textContent.split('/')[0];var out=()=>parent.postMessage(JSON.stringify({t:n(),over:document.documentElement.scrollWidth-innerWidth,h:document.documentElement.scrollHeight,links:[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')),A:window.__lag.A,errs,txt:txt.join('\\n')}),'*');
await w(900);for(var k=0;k<400&&n()<T;k++){var c=n();txt.push('['+c+'] '+q('main').innerText);
if(c==1)q('.c:nth-child(4)').click();else if(c==16){while(n()==16){var b=q('.pop button:last-child');if(b)b.click();await w(150)}}
else if(c==4)q('.z button:nth-child(8)').click();else if(c==7){document.querySelectorAll('#lag .op')[1].click();q('.cta').click()}
else if(q('.op')){var o=document.querySelectorAll('#lag .op');o[c==2?G:c==3?I:c==5?S:c==11?S:1].click()}else q('.cta').click();
for(var j=0;j<80&&n()==c;j++)await w(100)}
if(p.get('flip')){await w(200);q('.c:nth-child(4)').click();await w(1000)}
if(T==16&&!p.get('nopop'))for(var j=0;j<60&&!q('.pop');j++)await w(100);
await w(500);txt.push('['+n()+'] '+q('main').innerText);out()})()</script>'''
open(W+'/t.html','w').write(src.replace('</body>',walk+'</body>'))
def go(a):
    n,q,h=a
    open(f'{W}/h{n}.html','w').write(f'<body style="margin:0;background:#888"><iframe src="t.html?{q}" style="border:0;width:390px;height:{h}px;display:block"></iframe><pre id=o></pre><script>onmessage=e=>o.textContent=e.data</script>')
    c=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio',f'--user-data-dir={W}/prof{n}',f'--window-size=500,{h}','--virtual-time-budget=60000']
    subprocess.run(c+[f'--screenshot={W}/s{n}.png',f'file://{W}/h{n}.html'],capture_output=True,timeout=100)
    r=subprocess.run(c+['--dump-dom',f'file://{W}/h{n}.html'],capture_output=True,text=True,timeout=100).stdout
    m=re.search(r'<pre id="o">(.*?)</pre>',r,re.S); return n,m and m.group(1)
J=[(0,'t=1&s=0&g=0&i=0',844),(1,'t=1&s=0&g=0&i=0&flip=1',844),(4,'t=4&s=0&g=0&i=0',844),(5,'t=5&s=0&g=0&i=0',844),(6,'t=6&s=0&g=0&i=0',844),(7,'t=7&s=0&g=0&i=0',844),(16,'t=16&s=0&g=0&i=0',844)]+[(20+s,f't=17&s={s}&g={s%3}&i={(s+1)%3}',4600) for s in range(5)]
txt=''
with ThreadPoolExecutor(4) as ex:
    for n,r in ex.map(go,J):
        if not r: print(n,'SIN DATOS');continue
        d=json.loads(html.unescape(r)); txt+=f'\n######## {n}\n'+d['txt']; print(n,'paso',d['t'],'over',d['over'],'h',d['h'],d['links'][:2],d['errs'])
open(W+'/txt.txt','w').write(txt)
