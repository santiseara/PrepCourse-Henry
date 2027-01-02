# prueba_ck.py L : los 4 checkouts de pospago y el principal, en vivo, a 390 px. Solo mira, no completa nada.
import sys,json,os,time,random
from cdp import C
L=sys.argv[1];t=json.load(open('tiendas.json'))[L];D=json.load(open(f'txt/{L}.json'));O=os.environ.get('CAP','/tmp');b=f'https://{t["tienda"]}.impultienda.ar/checkout'
c=C(9900+random.randint(0,90)+{'fr':0,'da':100,'he':200,'hr':300,'nl':400,'it':500,'pl':600}[L])
for n,(u,x) in enumerate([(b,None)]+[(b+'?p='+i[0],D['ups'][k]) for k,i in enumerate(t['ups'])]):
    c.go(u,5);r=c.js("(()=>{const e=document.getElementById('ra-up'),v=e&&getComputedStyle(e).display!='none';return {v:!!v,t:v?e.querySelector('h2').innerText:'',p:v?e.querySelector('.p b').innerText:'',img:v?e.querySelector('img').naturalWidth:0,ban:[...document.querySelectorAll('img.block-image')].filter(i=>getComputedStyle(i).display!='none').length,inp:document.querySelectorAll('input').length,h:v?e.offsetHeight:0,w:document.documentElement.scrollWidth}})()")
    ok=(not r['v'] and r['ban']) if x is None else (r['v'] and r['t']==x['t'] and r['img']>0 and not r['ban'])
    print(L,'principal' if x is None else 'UP%d'%n,'OK' if ok else 'MAL',r);c.shot(f'{O}/ck-{L}-{n}.jpg')
print('errores',c.err);c.end()
