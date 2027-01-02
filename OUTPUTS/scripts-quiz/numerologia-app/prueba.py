# prueba.py L [url] : cuentas contra el quiz publicado, todas las pantallas, desbordes, errores y capturas
import sys,os,json,re,random,time,datetime
from cdp import C
from PIL import Image
L=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));U=sys.argv[2] if len(sys.argv)>2 else 'file://'+H+f'/out/{L}-local.html'
OUT=os.environ.get('CAP','/tmp')+'/'+L;os.makedirs(OUT,exist_ok=True)
c=C(9470+random.randint(0,400));c.go(U,2.5)
J=lambda x:c.js(x);NOM={'es':'María Laura Fernández','fr':'Hélène Lefèvre','da':'Søren Kjær Åberg','he':'רחל כהן לוי','hr':'Željka Đurđević Šarić','nl':'Anneke van den Berg','it':'Niccolò D’Angelo Di Stefano','pl':'Łucja Żółć-Świątek'}[L]
if L!='es':
    q=open(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/landing/index.html')).read();a=q.index('var RIN = ');rin=q[a:q.index('})();',a)+5];J(rin.replace('var RIN','window.RIN'))
    ns=json.dumps([NOM,'Anne-Sophie d’Œuvre','Mette Østergård Bæk','דנה שם טוב','Jean Paul Martin','מיכל אברהם','Åse Nygaard','Ljiljana Đokić','Njegoš Džep','Zoë de Vries','Michał Łękawski','Nicolò Lo Bianco','IJsbrand van ’t Hoff'])
    print('cuentas',J('(()=>{let m=0,n=0;const f={};for(const x of '+ns+')for(let i=0;i<400;i++){const d=1+i%28,s=1+i%12,a=1931+i%75,r=__ni.calc(x,d,s,a);n++;if(r.mae!=RIN.maestro(x,d,s,a)||r.des!=RIN.destino(d,s,a).destino||r.s!=RIN.sumaNombre(x)){m++;f[x]=1}}return n+" casos, distintos "+m+" "+Object.keys(f)})()'))
# formulario vacio, fecha falsa y alta
c.shot(OUT+'/00.jpg');J("document.querySelector('[data-a=alta]').click()");e1=J("er.textContent")
J(f"fn.value={json.dumps(NOM)};fd.value=31;fm.value=2;fa.value=1968;document.querySelector('[data-a=alta]').click()");e2=J("er.textContent");print('avisos:',e1,'|',e2)
J("fd.value=14;fm.value=3;document.querySelector('[data-a=alta]').click()");time.sleep(1.5);c.shot(OUT+'/01.jpg');time.sleep(3)
rut=['']+['leer']+['leer/'+k for k in 'des dia nom rel blo fal mae ano'.split()]+['ritual']+['noche/%d'%i for i in range(4)]+['dia/%d'%i for i in range(7)]+['fechas','nombre','mas','hojas','notas','ayuda','datos'];mal=[]
for i,r in enumerate(rut):
    J(f"location.hash='#/{r}'");time.sleep(.25)
    x=J("(()=>{const X=document.getElementById('ni'),w=X.clientWidth,t=X.innerText;return {t:t,o:[...X.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>w+1||e.getBoundingClientRect().left<-1).filter(e=>!e.closest('svg')).slice(0,3).map(e=>e.outerHTML.slice(0,90)),h:X.scrollHeight}})()")
    b=re.findall(r'undefined|NaN|null|\{\w+\}|\[object',x['t'])
    if b or x['o'] or len(x['t'])<150: mal.append((r,b,x['o']))
    n=min(4,1+x['h']//760)
    ims=[]
    for k in range(n):
        J(f"document.getElementById('ni').scrollTop={k*690}");time.sleep(.12);f=f'{OUT}/t.jpg';c.shot(f);ims.append(Image.open(f).convert('RGB').resize((390,844)))
    W=Image.new('RGB',(400*n,844),'white');[W.paste(m,(400*k,0)) for k,m in enumerate(ims)];W.save(f'{OUT}/{i+2:02d}-{r.replace("/","_") or "inicio"}.jpg',quality=80)
print('pantallas',len(rut),'con problemas:',mal)
# recorrido: marcar lectura, notas, noches, complemento, calendario, pdf
J("for(const k of 'des dia nom rel blo fal mae ano'.split(' '))__ni.S.ok[k]=1;location.hash='#/noche/0'");time.sleep(.3)
J("(()=>{const t=document.querySelector('textarea');t.value='<b>prueba</b> nota';t.dispatchEvent(new Event('input',{bubbles:true}));document.querySelector('[data-a=hecho]').click();location.hash='#/'})()");time.sleep(.3)
print('siguiente tras noche 1:',J("document.querySelector('.nx').innerText"))
J("__ni.S.noc={0:'2026-01-01T22:00',1:'2026-01-02T22:00',2:'2026-01-03T22:00',c:'2026-01-04T08:00'};location.hash='#/ritual'");time.sleep(.3)
J("location.hash='#/'");time.sleep(.3);print('siguiente tras ritual:',J("document.querySelector('.nx').innerText"))
print('nota escapada:',J("location.hash='#/notas';new Promise(r=>setTimeout(()=>r(document.querySelector('.cd').innerHTML.includes('&lt;b&gt;')),300))"))
J("location.hash='#/fechas'");time.sleep(.3);J("document.querySelector('[data-a=icsf]').click()");t=J('window.__ics');ev=re.findall(r'DTSTART;VALUE=DATE:(\d+)',t);print('calendario',len(ev),'fechas',ev[0],ev[-1])
# dias fuertes contra el ebook (misma regla)
R=lambda n:n if n<10 else R(sum(map(int,str(n))));des=R(R(14)+R(3)+R(1968));d=datetime.date(2027,1,1);ok=[]
while d.year==2027:
    if R(R(d.day)+R(d.month)+R(2027))==des: ok.append((d.month,d.day))
    d+=datetime.timedelta(1)
print('dias fuertes iguales al libro:',[[m,x] for m,x in ok]==J("[1,2,3,4,5,6,7,8,9,10,11,12].flatMap(m=>__ni.mesD(m).f.map(d=>[m,d]))"),len(ok))
J("location.hash='#/'");time.sleep(.3);J("document.querySelector('.up').click()");time.sleep(1.5);c.shot(OUT+'/90-ficha.jpg');print('compra:',J("document.querySelector('.mo a.bt').href"),[J(f"NI_D.ups[{i}].url") for i in range(4)][3])
J("document.querySelector('[data-a=own]').click()");print('ofrecidos tras «ya lo tengo»:',J("document.querySelectorAll('.up').length"))
J("window.__noprint=1;location.hash='#/leer'");time.sleep(.3)
import base64
for a,f,h in(('pdf','lectura','leer'),('hojas','hojas','hojas')):
    J(f"location.hash='#/{h}'");time.sleep(.3);J(f"document.querySelector('[data-a={a}]').click()");time.sleep(.3)
    open(f'{OUT}/{f}.pdf','wb').write(base64.b64decode(c.c('Page.printToPDF',printBackground=True,preferCSSPageSize=True)['data']))
    import fitz;p=fitz.open(f'{OUT}/{f}.pdf');print(f,len(p),'páginas')
c.go(U,2);print('recuerda:',J("document.querySelector('.hd b').innerText"),'errores',c.err);c.end()
