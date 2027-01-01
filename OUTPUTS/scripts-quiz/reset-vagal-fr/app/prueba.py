import sys,os,re,time,random,json
from cdp import C
from PIL import Image
U=sys.argv[1] if len(sys.argv)>1 else 'file://'+os.path.abspath('local.html');os.makedirs('cap',exist_ok=True)
c=C(9470+random.randint(0,400));J=c.js;c.go(U,2.5);T=lambda s:time.sleep(s)
c.shot('cap/00.jpg');J("document.querySelector('[data-ok]').click()");print('aviso:',J("document.querySelector('.tst').textContent"))
J("document.querySelector('[data-r=nuit]').click();document.querySelector('[data-m=\"7\"]').click();document.querySelector('[data-ok]').click()");T(.4)
print('inicio:',J("document.querySelector('h1').textContent"))
R=['','plan']+['j/1','j/8','j/15','j/28','ex','sos','nuit','s/soupir?j=1','s/sos1','s/nuit1','s/dormir','s/dur?d=1','test/0','suivi','journal','plus','dort','hab','routine','aide','u/0','u/3','reglages'];mal=[];ims=[]
for r in R:
    J(f"location.hash='#/{r}'");T(.35)
    x=J("(()=>{const w=innerWidth,A=document.getElementById('rv');return{t:A.innerText,o:[...A.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>w+1||r.left<-1)}).slice(0,2).map(e=>e.outerHTML.slice(0,90)),h:A.scrollHeight,p:[...A.querySelectorAll('button,.b,nav a,.r')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height<43}).slice(0,2).map(e=>e.outerHTML.slice(0,70))}})()")
    b=re.findall(r'undefined|NaN|null|\[object',x['t'])
    if b or x['o'] or x['p'] or len(x['t'])<80: mal.append((r,b,x['o'],x['p']))
    c.shot('cap/t.jpg');ims.append(Image.open('cap/t.jpg').convert('RGB').resize((300,649)))
print('pantallas',len(R),'mal',mal)
for k in range(0,len(ims),9):
    W=Image.new('RGB',(305*9,649),'white');[W.paste(m,(305*i,0)) for i,m in enumerate(ims[k:k+9])];W.save(f'cap/h{k//9}.jpg',quality=80)
# minutos por dia, para cada duracion y cada condicion
print(J("""(()=>{const D=RV_D,o={};for(const m of[5,7,10,15])for(const h of[[],['coeur','nuque','ventre']]){const t=D.d.map(d=>{let l=[];d[1].forEach(e=>{if(h.includes('coeur')&&e=='eau')e='main';if(h.includes('nuque')&&(e=='nuque'||e=='contre'))e='epaules';if(!l.includes(e))l.push(e)});let s=0;l.forEach((e,i)=>{if(s&&s+D.ex[e].s>m*60+45)return;s+=D.ex[e].s});return s/60});o[m+(h.length?'h':'')]=[Math.min(...t).toFixed(1),Math.max(...t).toFixed(1)]}return JSON.stringify(o)})()"""))
# completar una sesion: el final de cada video valida y pasa al siguiente
J("location.hash='#/j/1'");T(.3);seq=J("[...document.querySelectorAll('a.r')].map(a=>a.hash).filter(h=>/j=1$/.test(h))");print('dia1',seq)
J(f"location.hash='{seq[0]}'");T(.4)
for i in range(len(seq)):
    print(' ',J("location.hash"),J("document.querySelector('video').duration"),J("(()=>{const v=document.querySelector('video');v.muted=true;v.currentTime=20;return 1})()"));T(.6);print('   subt:',J("document.querySelector('.cap').textContent")[:60]);J("document.querySelector('video').onended()");T(2)
print('fin',J("location.hash"),J("localStorage.resetvagal28fr"))
# test 0 / 14, diario, texto con html, copia y restauracion, reinicio
for k,v in((0,3),(14,1)):
    J(f"location.hash='#/test/{k}'");T(.3);J(f"for(let q=0;q<10;q++)document.querySelector('[data-q=\"'+q+'\"][data-v=\"{v}\"]').click();document.querySelector('[data-fin]').click()");T(.4)
print(J("[...document.querySelectorAll('a.r b, a.r i')].map(e=>e.textContent).slice(0,4)"))
J("location.hash='#/journal'");T(.3);J("document.querySelector('[data-jf=a][data-v=\"7\"]').click();jq.value='<img src=x onerror=alert(1)>';document.querySelector('[data-js]').click()");T(.4);print('escapa',J("!document.querySelector('.card img')"),J("document.querySelectorAll('.card')[1].innerText")[:90])
J("location.hash='#/aide'");T(.3);J("document.querySelector('[data-cp]').click()");T(.2);cod=J("cd.value");J("document.querySelector('[data-zero]').click();document.querySelector('[data-zero]').click()");T(.4);a=J("JSON.parse(localStorage.resetvagal28fr).dn");J("location.hash='#/aide'");T(.3);J(f"cd.value={json.dumps(cod)};document.querySelector('[data-rs]').click()");T(.4);print('reinicio',a,'restaura',J("JSON.parse(localStorage.resetvagal28fr).dn"))
J("(()=>{const s=JSON.parse(localStorage.resetvagal28fr);for(let i=1;i<=28;i++)s.dn[i]='2027-01-01';localStorage.resetvagal28fr=JSON.stringify(s)})()");c.go(U,2);J("location.hash='#/'");T(.3);print('28 dias:',J("document.querySelector('h1').textContent"),'|',J("[...document.querySelectorAll('.up')].length"),'pospagos');J("location.hash='#/u/1'");T(.3);print(J("document.querySelector('a.b').href"))
print('errores',c.err);c.end()
