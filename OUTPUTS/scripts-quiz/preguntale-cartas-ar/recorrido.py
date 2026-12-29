"""Recorre el chat con clics. Uso: python3 recorrido.py <carpeta temporal>"""
import subprocess,sys,json,re,html,os
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1]; O=os.path.expanduser('~/Desktop/preguntale-a-las-cartas/landing/')
walk='''<script>(async function(){var p=new URLSearchParams(location.search),Qi=+p.get('q'),S=+p.get('s'),P=+p.get('o'),G=+p.get('g'),hasta=p.get('hasta'),w=ms=>new Promise(r=>setTimeout(r,ms)),errs=[],over=0;onerror=m=>errs.push(m);onunhandledrejection=e=>errs.push(''+e.reason);
var c=document.getElementById('chat'),sel=(f,v)=>{var s=f.querySelectorAll('select');s[0].value=v[0];s[1].value=v[1];s[2].value=v[2]};
for(var k=0,n=0;k<3000&&!document.querySelector('.ej');k++){await w(60);over=Math.max(over,document.documentElement.scrollWidth-innerWidth);
if(hasta=='mesa'&&document.querySelector('.ca.ab')&&document.querySelectorAll('.pie span')[1].textContent){await w(2500);break}
var o=c.querySelector('.ops'),f=c.querySelector('form'),g=c.querySelector('.gs');
if(hasta=='ops'&&o){await w(500);break} if(hasta=='fecha'&&f&&f.querySelector('select')){await w(500);break}
if(hasta=='gs'&&g){await w(900);break}
if(o){var b=o.children;b[b.length==6?Qi:b.length==5?S:P?0:1].click();await w(80)}
else if(f){f.querySelector('.go').click();if(!f.querySelector('.er').textContent)errs.push('sin error de vacio');var i=f.querySelector('input');if(i)i.value=f.querySelector('select')?'martín':'laura';if(f.querySelector('select'))sel(f,n++?['31','12','1990']:['5','5','1996']);f.querySelector('.go').click();await w(80)}
else if(g&&!document.querySelector('.of'))g.children[G].click()}
await w(1500);var a=document.querySelector('.cta');parent.postMessage(JSON.stringify({over,errs,href:a&&a.getAttribute('href'),ls:localStorage.getItem('plc'),imgs:[...document.images].filter(i=>!i.naturalWidth).length,txt:c.innerText}),'*')})()</script>'''
s=open(O+'para-la-tienda/chat-preguntale-a-las-cartas-AR.html').read(); i=s.rindex('</body>'); open(W+'/t.html','w').write(s[:i]+walk+s[i:])
CH=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio','--allow-file-access-from-files']
def go(a):
    n,q,h=a; src='t.html?'+q if q else 'file://'+O+'2-VER-pospago.html#'+'%7B%22n%22%3A%22Laura%22%2C%22x%22%3A%5B%22otra%22%2C%22seguir%22%5D%7D'
    open(f'{W}/h{n}.html','w').write(f'<body style="margin:0;background:#888"><iframe src="{src}" style="border:0;width:390px;height:{h}px;display:block"></iframe><pre id=o></pre><script>onmessage=e=>o.textContent=e.data</script>')
    r=subprocess.run(CH+[f'--user-data-dir={W}/prof{n}',f'--window-size=500,{h}','--virtual-time-budget=70000',f'--screenshot={W}/s{n}.png',f'file://{W}/h{n}.html'],capture_output=True,timeout=110) if n in FOTO else 0
    if not q: return n,None
    r=subprocess.run(CH+[f'--user-data-dir={W}/prof{n}',f'--window-size=500,{h}','--virtual-time-budget=70000','--dump-dom',f'file://{W}/h{n}.html'],capture_output=True,text=True,timeout=110).stdout
    m=re.search(r'<pre id="o">(.*?)</pre>',r,re.S); return n,m and m.group(1)
FOTO={1,2,3,4,5,9}
J=[(1,'q=0&s=2&o=1&g=0&hasta=ops',844),(2,'q=0&s=2&o=1&g=0&hasta=fecha',844),(3,'q=0&s=2&o=1&g=0&hasta=mesa',844),(4,'q=0&s=2&o=1&g=0&hasta=gs',844),(5,'q=0&s=2&o=1&g=0',4300),(9,'',1250)]
J+=[(10+k,f'q={k}&s={k%5}&o={k%2}&g={k%3}&utm_source=fb&x=1',844) for k in range(6)]
tx=''
with ThreadPoolExecutor(5) as ex:
    for n,r in ex.map(go,J):
        if n==9: continue
        if not r: print(n,'SIN DATOS'); continue
        d=json.loads(html.unescape(r)); tx+=f'\n#### {n}\n'+d['txt']; print(n,'over',d['over'],'rotas',d['imgs'],d['href'],d['ls'],d['errs'])
open(W+'/txt.txt','w').write(tx)
