"""Prueba la app de entrega en las dos versiones. Uso: python3 prueba_app.py <tmp>"""
import subprocess,sys,json,re,html,os
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1]; s=open(os.path.expanduser('~/Desktop/preguntale-a-las-cartas/landing/para-la-tienda/app-de-entrega-AR.html')).read()
walk='''<script>(async function(){try{var p=new URLSearchParams(location.search),er=[],w=ms=>new Promise(r=>setTimeout(r,ms));onerror=m=>er.push(m);var $=s=>document.querySelector(s),q=p.get('q').split(',');localStorage.clear();await w(300);
$('.go').click();var e1=$('.er').textContent;$('#n').value='laura';$('#s').value=p.get('s');$('#o').value=p.get('o');q.forEach(k=>$('.qs [data-k='+k+']').click());if(!p.get('form'))$('.go').click();await w(900);
var im=[...document.querySelectorAll('.gr img')].map(i=>i.alt);parent.postMessage(JSON.stringify({e1,er,over:document.documentElement.scrollWidth-innerWidth,rotas:[...document.images].filter(i=>!i.naturalWidth).length,cartas:im.length,unicas:new Set(im).size,h:document.documentElement.scrollHeight,txt:$('main').innerText}),'*')}catch(e){parent.postMessage(JSON.stringify({fallo:String(e),txt:''}),'*')}})()</script>'''
i=s.rindex('</body>'); open(W+'/ap.html','w').write(s[:i]+walk+s[i:])
CH=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files']
def go(a):
    n,q,h=a; open(f'{W}/k{n}.html','w').write(f'<body style="margin:0"><iframe src="ap.html?{q}" style="border:0;width:390px;height:{h}px;display:block"></iframe><pre id=o></pre><script>onmessage=e=>o.textContent=e.data</script>')
    c=CH+[f'--user-data-dir={W}/pa{n}',f'--window-size=500,{h}','--virtual-time-budget=20000']
    if n<3: subprocess.run(c+[f'--screenshot={W}/ap{n}.png',f'file://{W}/k{n}.html'],capture_output=True,timeout=60)
    subprocess.run(['rm','-rf',f'{W}/pa{n}'])
    r=subprocess.run(c+['--dump-dom',f'file://{W}/k{n}.html'],capture_output=True,text=True,timeout=60).stdout
    return n,json.loads(html.unescape(re.search(r'<pre id="o">(.*?)</pre>',r,re.S).group(1)))
J=[(0,'q=ex,otra&s=1&o=9&form=1',1150),(1,'q=ex,otra&s=1&o=9',6300),(2,'p=tercera&q=siente&s=4&o=',4000),(3,'q=nuevo,seguir&s=3&o=',844),(4,'q=durar,siente&s=7&o=2',844),(5,'q=otra,durar&s=11&o=11',844)]
t=''
with ThreadPoolExecutor(4) as ex:
    for n,d in ex.map(go,J): t+=f'\n### {n}\n'+d.pop('txt'); print(n,d)
open(W+'/app.txt','w').write(t)
