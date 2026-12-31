"""App: que lo vendido no cambie y que cuarta, quinta y fondo abran bien. Páginas: opciones según el recorrido.
Uso: python3 prueba_pospagos.py <tmp> [app vieja]"""
import subprocess,sys,json,re,html,os,threading
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1]; D=os.path.expanduser('~/Desktop/preguntale-a-las-cartas/landing/para-la-tienda/'); N=os.path.expanduser('~/PrepCourse-Henry/.subida/plc/nuevas/')
CH=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files']
def corre(n,src,q,ls,js,h,foto):
    s=open(src,encoding='utf-8').read()
    pre='<script>onerror=function(m){(window.ER=window.ER||[]).push(m)};localStorage.clear();var L=%s;for(var k in L)localStorage.setItem(k,JSON.stringify(L[k]))</script>'%json.dumps(ls)
    if '<body' in s: s=re.sub(r'(<body[^>]*>)',lambda m:m[1]+pre,s,count=1)
    else: s='<!DOCTYPE html><html><meta charset=utf-8><meta name=viewport content="width=device-width"><body style="margin:0">'+pre+s+'</body></html>'
    i=s.rindex('</body>')
    fin='<script>(async function(){var w=ms=>new Promise(r=>setTimeout(r,ms)),$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],o={};await w(400);try{'+js+'}catch(e){o.fallo=String(e)}await w(3500);o.er=window.ER||[];o.over=document.documentElement.scrollWidth-innerWidth;o.h=document.documentElement.scrollHeight;parent.postMessage(JSON.stringify(o),"*")})()</script>'
    open(f'{W}/t{n}.html','w',encoding='utf-8').write(s[:i]+fin+s[i:])
    open(f'{W}/m{n}.html','w',encoding='utf-8').write(f'<meta charset=utf-8><body style="margin:0"><iframe src="t{n}.html?{q}" style="border:0;width:390px;height:{h}px;display:block"></iframe><pre id=o></pre><script>onmessage=e=>o.textContent=e.data</script>')
    u=f'file://{W}/m{n}.html'
    def c(): return CH+[f'--user-data-dir={W}/perfil{threading.current_thread().name[-1]}',f'--window-size=500,{h}','--virtual-time-budget=20000']
    if foto: subprocess.run(c()+[f'--screenshot={W}/f_{n}.png',u],capture_output=True,timeout=90)
    r=subprocess.run(c()+['--dump-dom',u],capture_output=True,text=True,timeout=90).stdout
    m=re.search(r'<pre id="o">(.*?)</pre>',r,re.S)
    return n,(json.loads(html.unescape(m[1])) if m and m[1] else {'fallo':'sin respuesta'})
A=D+'app-de-entrega-AR.html'
def LL(o,qs): return "$('.go').click();o.falta=$('.er').textContent;o.ops=$$('.qs [data-k]').map(b=>b.dataset.k);$('#n').value='laura';$('#s').value='4';$('#o').value='"+o+"';'"+qs+"'.split(',').filter(Boolean).forEach(k=>$('.qs [data-k='+k+']').click());$('.go').click();await w(600);o.cartas=$$('.c h3').map(i=>i.textContent);o.rotas=[...document.images].filter(i=>!i.naturalWidth).length;o.txt=$('main').innerText+$('h1').textContent;"
P="o.t=$('#tp1').textContent;o.k=$('#tpk')?$('#tpk').textContent:'';o.ops=$$('#tpe button').map(b=>b.dataset.k);o.b=$('[data-pp-accept]').textContent;$('[data-pp-accept]').click();o.ls=localStorage.getItem('plc');"
def V(**k): return {'plc':dict(dict(n='Laura',q='ex',r='siente',x=['otra','seguir']),**k)}
J=[('main',A,'',{},LL('9','ex,otra'),1000,0),('tercera',A,'p=tercera',{},LL('','siente'),1000,0)]
if len(sys.argv)>2: J+=[('main_vieja',sys.argv[2],'',{},LL('9','ex,otra'),1000,0),('tercera_vieja',sys.argv[2],'p=tercera',{},LL('','siente'),1000,0)]
J+=[('cuarta',A,'p=cuarta',{'plc_lectura':dict(n='Laura',s='4',o='9',q=['ex','siente']),'plc_lectura_3':dict(n='Laura',s='4',o='9',q=['otra'])},LL('9','oculta'),3800,1),
('quinta',A,'p=quinta',{},LL('','repito'),1000,0),('fondo',A,'p=fondo',{},LL('9',''),5200,1)]
J+=[('app_'+k,A,'p=quinta',{},LL('3',k),1000,0) for k in ['piensa','vida','conozco','lista']]
J+=[('UP1',N+'UP1.html','',V(),P,1250,1),('UP2si',N+'UP2.html','',V(t='otra',ok={'1':1}),P,1250,1),('UP2no',N+'UP2.html','',V(t='otra'),P,1250,1),
('UP3sisi',N+'UP3.html','',V(t='otra',t4='piensa',ok={'1':1,'2':1}),P,1250,1),('UP3no',N+'UP3.html','',V(t='otra',t4='otra'),P,1250,0),
('UP3sola',N+'UP3.html','',V(q='nuevo',r='ex',x=['siente','seguir'],t='siente',t4='seguir',ok={'1':1,'2':1}),P,1250,0),('UP3vacio',N+'UP3.html','',{},P,1250,0),('UP4',N+'UP4.html','',V(),P,1500,1)]
J+=[(f'DS{n}',N+f'DS{n}.html','',V(),"o.txt=$('.caja').innerText;$('[data-pp-accept]').click();o.ls=localStorage.getItem('plc');",1100,n>1) for n in (1,2,3,4)]
with ThreadPoolExecutor(4) as ex: R=dict(ex.map(lambda a:corre(*a),J))
for n,d in R.items(): print(n,{k:v for k,v in d.items() if k not in('txt','cartas')},len(d.get('cartas',[])),len(set(d.get('cartas',[]))))
if 'main_vieja' in R: print('IGUAL PRINCIPAL',R['main'].get('txt')==R['main_vieja'].get('txt'),'IGUAL TERCERA',R['tercera'].get('txt')==R['tercera_vieja'].get('txt'))
open(W+'/textos.txt','w',encoding='utf-8').write('\n'.join(f'### {n}\n{d.get("txt","")}' for n,d in R.items()))
