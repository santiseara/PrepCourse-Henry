# App web de Retrato del Amor (una sola página, para la landing del área). Fotos: @@clave@@ se reemplaza en el navegador.
import json,re
M=json.load(open('contenido.json'))
CSS0=re.search(r'<style>(.*?)</style>',M[0]['items'][0]['h'],re.S).group(1)
def body(h): return re.sub(r'<img src="{{IMG:retrato}}"[^>]*>','',re.sub(r'<style>.*?</style>','',h,flags=re.S))
D={'mods':[]}
for i,m in enumerate(M):
    its=[]
    for k,x in enumerate(m['items']):
        if x['tipo']!='Texto': continue
        its.append(dict(t=x['t'],s=x.get('sub',''),h=body(x['h']),img=f'@@it{i}_{k}@@' if x.get('img') else ''))
    D['mods'].append(dict(t=m['t'],s=m['sub'],img=f'@@mod{i}@@',items=its))
U=[('El Asistente Personal de Marta','Para cuando no sepas qué contestarle','aaaba17a-f1ec-40f9-9703-007d4854947d','193.999','440.000'),
('El Ritual de Año Nuevo para el Amor','La noche del 31 es una puerta','add2b757-82a3-416a-94cd-3f99d9561f42','74.999','240.000'),
('Las 7 Señales de tu Llama Gemela','Para saber si es él','cebc1ac7-1f90-47b1-b0d9-33f851a663c9','74.999','160.000'),
('El Corte de Linaje','Para que la historia termine en vos','120e1905-e658-46a6-8db4-d8de5a61709b','74.999','180.000')]
D['ups']=[]
for n,(t,s,i,p,c) in enumerate(U):
    x=M[6]['items'][n]; h=body(x['h'])
    intro=re.search(r'<p class="lead">(.*?)</p>',h).group(1); ben=re.findall(r'<li>(.*?)</li>',h)
    D['ups'].append(dict(t=t,s=s,url='https://retrato-del-amor.impultienda.ar/checkout?p='+i,p=p,c=c,intro=intro,ben=ben,img=f'@@it6_{n}@@',q=re.search(r'<p class="lead" style="text-align:center">(.*?)</p>',h).group(1)))
CSS=CSS0+r'''
#ra-app{position:fixed;inset:0;overflow:auto;-webkit-overflow-scrolling:touch;background:#faf4ee;color:#2a1a1d;font-family:system-ui,-apple-system,Roboto,sans-serif;z-index:5}
#ra-app *{box-sizing:border-box}#ra-app a{color:inherit}#ra-app a.hero{color:#fff3e6}#ra-app .bts a{color:#9b2c4a}#ra-app .bts a.f{color:#fff}#ra-app .ra a.bt{color:#fff}
.rw{max-width:560px;margin:0 auto;padding:0 18px 110px}
.hd{position:sticky;top:0;z-index:20;background:rgba(250,244,238,.94);backdrop-filter:blur(10px);border-bottom:1px solid #efe2db}
.hd .rw{display:flex;align-items:center;gap:12px;padding:12px 18px}
.av{width:44px;height:44px;border-radius:50%;background:#ddd center/cover;flex:none;border:2px solid #fff;box-shadow:0 2px 8px rgba(90,18,41,.2)}
.hd b{display:block;font:700 17px/1.2 "Playfair Display",Georgia,serif}.hd small{color:#8a7478;font-size:13px}
.hd .bk{border:0;background:none;font-size:24px;color:#9b2c4a;padding:0 6px 0 0;cursor:pointer}
.aa{margin-left:auto;border:1px solid #e3cfd5;background:#fff;color:#9b2c4a;border-radius:99px;padding:7px 12px;font:700 14px Georgia,serif;cursor:pointer}
.h2{font:700 22px/1.2 "Playfair Display",Georgia,serif;color:#2a1a1d;margin:28px 0 12px}
.kick{font:800 11px/1 system-ui;letter-spacing:.14em;text-transform:uppercase;color:#9b2c4a;margin:26px 0 6px}
.tc{background:#fff;border:1px solid #ecdcd5;border-radius:20px;padding:18px;margin:16px 0}
.tc .k{color:#a56a0a}.tc p{margin:6px 0 12px;font-size:15.5px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.chips span{background:#f3e1e5;color:#5a1229;border-radius:99px;padding:6px 10px;font-size:12.5px;font-weight:700}
.bts{display:flex;gap:8px}.bts a{flex:1;text-align:center;border-radius:99px;padding:11px 8px;font-weight:700;font-size:14px;text-decoration:none;border:1.5px solid #9b2c4a;color:#9b2c4a}.bts a.f{background:#9b2c4a;color:#fff}
.hero{position:relative;display:block;border-radius:22px;overflow:hidden;background:linear-gradient(135deg,#7a1f39,#4a0d20);color:#fff3e6;text-decoration:none;min-height:190px;padding:22px;margin:14px 0}
.hero img{position:absolute;right:16px;top:16px;bottom:16px;height:calc(100% - 32px);width:auto;max-width:42%;object-fit:cover;border:7px solid #fff;border-radius:4px;transform:rotate(3deg);margin:0}
.hero b{display:block;font:700 26px/1.12 "Playfair Display",Georgia,serif;max-width:56%}.hero small{display:block;color:#f0c987;font-weight:800;font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:8px}
.hero span{display:inline-block;margin-top:16px;background:#f0c987;color:#4a0d20;border-radius:99px;padding:9px 16px;font-weight:800;font-size:14px}
.plan{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid #ecdcd5;border-radius:20px;padding:16px;text-decoration:none;margin:12px 0}
.plan .n{flex:none;width:58px;height:58px;border-radius:16px;background:#f3e1e5;color:#9b2c4a;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 24px/1 "Playfair Display",Georgia,serif}.plan .n small{font:800 9px system-ui;letter-spacing:.1em}
.plan b{display:block;font-size:16px}.plan i{display:block;font-style:normal;color:#7b6569;font-size:13.5px;margin-top:2px}
.bar{height:6px;background:#efe2db;border-radius:9px;margin-top:8px;overflow:hidden}.bar u{display:block;height:100%;background:#9b2c4a;text-decoration:none}
.go{margin-left:auto;color:#9b2c4a;font-size:22px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tl{background:#fff;border:1px solid #ecdcd5;border-radius:18px;overflow:hidden;text-decoration:none;display:block;position:relative}
.tl .ph0{aspect-ratio:16/10;background:linear-gradient(150deg,#7a1f39,#4a0d20);color:#f0c987;display:flex;align-items:center;justify-content:center;font:700 34px Georgia,serif;padding:0}.tl img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;margin:0;border-radius:0}.tl div{padding:10px 12px 12px}.tl b{display:block;font-size:14.5px;line-height:1.25}.tl i{display:block;font-style:normal;color:#8a7478;font-size:12.5px;margin-top:3px}
.tl .ok{position:absolute;top:8px;right:8px;width:24px;height:24px;border-radius:50%;background:#2c8a57;color:#fff;font-size:14px;display:flex;align-items:center;justify-content:center}
.libs{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px;scroll-snap-type:x mandatory}.libs a{flex:0 0 42%;scroll-snap-align:start;text-decoration:none}.libs img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:14px;margin:0 0 6px;box-shadow:0 6px 18px rgba(90,18,41,.15)}.libs b{font-size:14px;line-height:1.25;display:block}
.pr{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid #ecdcd5;border-radius:18px;padding:10px;margin:0 0 10px;cursor:pointer;text-align:left;width:100%;font:inherit;color:inherit}
.pr img{width:96px;height:72px;object-fit:cover;border-radius:12px;margin:0;flex:none}.pr b{display:block;font-size:15px;line-height:1.25}.pr i{display:block;font-style:normal;color:#7b6569;font-size:13px;margin:2px 0 4px}.pr em{font-style:normal;font-weight:800;color:#5a1229}.pr em s{color:#a89195;font-weight:400;margin-right:6px;font-size:13px}
.li{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid #ecdcd5;border-radius:16px;padding:12px;margin:0 0 9px;text-decoration:none}
.li .c{flex:none;width:32px;height:32px;border-radius:50%;border:2px solid #e3cfd5;display:flex;align-items:center;justify-content:center;font-weight:800;color:#9b2c4a;font-size:14px}.li.dn .c{background:#2c8a57;border-color:#2c8a57;color:#fff}
.li b{display:block;font-size:15px;line-height:1.3}.li i{display:block;font-style:normal;color:#8a7478;font-size:12.5px}
.ph{font:800 12px system-ui;letter-spacing:.12em;text-transform:uppercase;color:#a56a0a;margin:22px 0 8px}
.cov{width:100%;border-radius:20px;margin:16px 0;display:block}.tt{font:700 28px/1.15 "Playfair Display",Georgia,serif;margin:18px 0 4px}.st{color:#8a7478;margin:0 0 14px}
.done{display:block;width:100%;border:2px solid #9b2c4a;background:#fff;color:#9b2c4a;border-radius:99px;padding:14px;font:800 16px system-ui;margin:24px 0 10px;cursor:pointer}.done.on{background:#2c8a57;border-color:#2c8a57;color:#fff}
.nx{display:block;text-align:center;color:#9b2c4a;font-weight:700;text-decoration:none;padding:10px}
.pdf{display:block;text-align:center;border:1.5px dashed #c9a8b1;border-radius:14px;padding:12px;color:#5a1229;text-decoration:none;font-weight:700;margin:8px 0 18px;background:none;width:100%;font-size:14.5px;cursor:pointer}
.nav{position:fixed;left:0;right:0;bottom:0;z-index:30;background:rgba(255,255,255,.97);border-top:1px solid #efe2db;padding:6px 6px calc(6px + env(safe-area-inset-bottom))}
.nav .rw{display:flex;padding:0;justify-content:space-around}.nav a{flex:1;text-align:center;text-decoration:none;color:#8a7478;font-size:11.5px;font-weight:700;padding:4px 0}.nav a span{display:block;font-size:21px;line-height:1.3}.nav a.on{color:#9b2c4a}
.sh{position:fixed;inset:0;z-index:50;background:rgba(30,8,15,.55);display:flex;align-items:flex-end;justify-content:center}
.sh>div{background:#faf4ee;width:100%;max-width:560px;max-height:92vh;overflow:auto;border-radius:24px 24px 0 0;padding:0 0 24px}
.sh .im{width:100%;aspect-ratio:16/10;object-fit:cover;margin:0;border-radius:24px 24px 0 0}.sh .in{padding:6px 20px}.sh .x{position:absolute;margin:12px;width:36px;height:36px;border-radius:50%;border:0;background:rgba(255,255,255,.9);font-size:20px;cursor:pointer}
.sh .no{display:block;margin:4px auto 0;background:none;border:0;color:#8a7478;text-decoration:underline;font-size:14px;cursor:pointer;padding:8px}
#ra-app.big .ra,#ra-app.big .tc p,#ra-app.big .li b{font-size:19.5px}
@media print{body *{visibility:hidden}#ra-pr,#ra-pr *{visibility:visible}#ra-pr{position:absolute;left:0;top:0;width:100%;display:block!important}#ra-app{display:none}}
#ra-pr{display:none;font-family:Georgia,serif;color:#222}#ra-pr h1{font-size:30px}#ra-pr h2{font-size:22px;margin-top:34px;page-break-before:always}
'''
JS=r'''
(function(){
var D=window.RA_D,A=document.getElementById('ra-app'),S={};try{S=JSON.parse(localStorage.getItem('ra_app')||'{}')}catch(e){}
function sv(){try{localStorage.setItem('ra_app',JSON.stringify(S))}catch(e){}}
function dn(k){return !!(S.d||{})[k]}function mk(k,v){S.d=S.d||{};if(v)S.d[k]=1;else delete S.d[k];sv()}
var MARTA=D.mods[0].items[0].img,RET=D.mods[1].items[0].img,PLAN=D.mods[2],RT=D.mods[1],LIB=[3,4,5],AY=D.mods[7];
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function cnt(mi){var m=D.mods[mi],n=0;m.items.forEach(function(x,k){if(dn(mi+'.'+k))n++});return n}
function nextDay(){for(var k=1;k<PLAN.items.length;k++)if(!dn('2.'+k))return k;return PLAN.items.length-1}
function hd(back,t,s){return '<div class="hd"><div class="rw">'+(back?'<button class="bk" onclick="history.back()">&#8592;</button>':'<div class="av" style="background-image:url('+MARTA+')"></div>')+'<div><b>'+t+'</b><small>'+(s||'')+'</small></div><button class="aa" onclick="RA.aa()">Aa</button></div></div>'}
function nav(on){var L=[['#/','&#8962;','Inicio'],['#/plan','&#9788;','Mi plan'],['#/regalos','&#10047;','Regalos'],['#/tienda','&#9825;','Tienda'],['#/ayuda','?','Ayuda']];return '<div class="nav"><div class="rw">'+L.map(function(l){return '<a href="'+l[0]+'" class="'+(on==l[2]?'on':'')+'"><span>'+l[1]+'</span>'+l[2]+'</a>'}).join('')+'</div></div>'}
function prod(n){var u=D.ups[n];return '<button class="pr" onclick="RA.sh('+n+')"><img src="'+u.img+'" alt=""><div><b>'+u.t+'</b><i>'+u.s+'</i><em><s>$'+u.c+'</s>$'+u.p+'</em></div><span class="go">&#8250;</span></button>'}
function tile(mi,k){var x=D.mods[mi].items[k];return '<a class="tl" href="#/i/'+mi+'/'+k+'">'+(dn(mi+'.'+k)?'<span class="ok">&#10003;</span>':'')+(x.img?'<img src="'+x.img+'" alt="">':'<div class="ph0">'+(k+1)+'</div>')+'<div><b>'+x.t+'</b><i>'+x.s+'</i></div></a>'}
function home(){var d=nextDay(),pd=cnt(2);
 return hd(0,'Hola, soy Marta','Retratos del Amor')+'<div class="rw">'
 +'<div class="tc"><p class="k">Tu compra</p><p>Esto que estás viendo <b>es tu producto</b>. Tu retrato, tu plan y tus regalos están acá adentro. No te va a llegar nada por correo ni a tu casa.</p><div class="chips"><span>100 % digital</span><span>Se lee en el celular</span><span>Para siempre</span></div><div class="bts"><a class="f" href="#/i/1/0">Ver mi retrato</a><a href="#/i/0/2">Guardar en mi celular</a></div></div>'
 +'<a class="hero" href="#/i/1/0"><img src="'+RET+'" alt=""><small>Dibujado por Marta</small><b>Tu retrato está listo</b><span>Ver su rostro &#8594;</span></a>'
 +'<p class="kick">Mi plan · 21 días</p><a class="plan" href="#/i/2/'+d+'"><div class="n"><small>DÍA</small>'+d+'</div><div style="flex:1"><b>'+(pd?'Seguí con tu día '+d:'Empezá tu Día 1')+'</b><i>'+PLAN.items[d].t.replace(/^Día \d+ · /,'')+'</i><div class="bar"><u style="width:'+Math.round(pd/PLAN.items.length*100)+'%"></u></div></div><span class="go">&#8250;</span></a>'
 +'<h2 class="h2">Todo sobre tu retrato</h2><div class="grid">'+RT.items.map(function(x,k){return tile(1,k)}).join('')+'</div>'
 +'<h2 class="h2">Tus regalos</h2><div class="libs">'+LIB.map(function(mi){var m=D.mods[mi];return '<a href="#/l/'+mi+'"><img src="'+m.img+'" alt=""><b>'+m.t+'</b></a>'}).join('')+'</div>'
 +'<p class="kick">Complementos</p><h2 class="h2" style="margin-top:0">Para sumar a tu retrato</h2><p class="st">Si querés ir un paso más.</p>'+D.ups.map(function(u,n){return prod(n)}).join('')
 +'</div>'+nav('Inicio')}
function plan(){var h=hd(0,'Mi plan de 21 días','10 minutos por día')+'<div class="rw"><div class="plan" style="margin-top:16px"><div class="n">'+cnt(2)+'</div><div style="flex:1"><b>de 22 hechos</b><div class="bar"><u style="width:'+Math.round(cnt(2)/22*100)+'%"></u></div></div></div>';
 PLAN.items.forEach(function(x,k){if(k==0||k==1||k==8||k==15)h+='<p class="ph">'+(k==0?'Antes de empezar':['','Semana 1 · Soltar','','','','','','','Semana 2 · Abrir','','','','','','','Semana 3 · Reconocer'][k])+'</p>';h+='<a class="li '+(dn('2.'+k)?'dn':'')+'" href="#/i/2/'+k+'"><span class="c">'+(dn('2.'+k)?'&#10003;':(k||'i'))+'</span><div><b>'+x.t.replace(/^Día \d+ · /,'')+'</b><i>'+(k?'Día '+k:'Leé esto primero')+'</i></div></a>'});
 return h+'</div>'+nav('Mi plan')}
function regalos(){return hd(0,'Tus regalos','Para leer cuando los necesites')+'<div class="rw"><div class="grid" style="margin-top:16px">'+LIB.map(function(mi){var m=D.mods[mi];return '<a class="tl" href="#/l/'+mi+'"><img src="'+m.img+'" style="aspect-ratio:3/4" alt=""><div><b>'+m.t+'</b><i>'+cnt(mi)+' de '+m.items.length+' leídos</i></div></a>'}).join('')+'</div></div>'+nav('Regalos')}
function libro(mi){var m=D.mods[mi];return hd(1,m.t,m.s)+'<div class="rw"><img class="cov" src="'+m.img+'" alt="" style="max-width:240px;margin:18px auto">'+m.items.map(function(x,k){return '<a class="li '+(dn(mi+'.'+k)?'dn':'')+'" href="#/i/'+mi+'/'+k+'"><span class="c">'+(dn(mi+'.'+k)?'&#10003;':k+1)+'</span><div><b>'+x.t.replace(/^\d+\. /,'')+'</b><i>Capítulo '+(k+1)+'</i></div></a>'}).join('')+'<button class="pdf" onclick="RA.pr('+mi+')">&#11015; Guardar el libro en PDF</button></div>'+nav('Regalos')}
function tienda(){return hd(0,'Tienda de Marta','Para sumar a tu retrato')+'<div class="rw"><p class="st" style="margin-top:16px">Cada uno se paga una sola vez y te llega al mail.</p>'+D.ups.map(function(u,n){return prod(n)}).join('')+'</div>'+nav('Tienda')}
function ayuda(){return hd(0,'Ayuda','Preguntas frecuentes')+'<div class="rw"><div class="ra" style="margin-top:16px">'+AY.items.map(function(x){return '<h3>'+x.t+'</h3>'+x.h}).join('')+'</div></div>'+nav('Ayuda')}
function item(mi,k){var m=D.mods[mi],x=m.items[k],key=mi+'.'+k,on=dn(key),nx=k+1<m.items.length?'#/i/'+mi+'/'+(k+1):'';var tab=mi==2?'Mi plan':(LIB.indexOf(mi)>=0?'Regalos':(mi==7?'Ayuda':'Inicio'));
 return hd(1,m.t,'')+'<div class="rw">'+(x.img?'<img class="cov" src="'+x.img+'" alt="">':'')+'<h1 class="tt">'+x.t+'</h1><p class="st">'+x.s+'</p><div class="ra">'+x.h+'</div><button class="done '+(on?'on':'')+'" onclick="RA.mk(\''+key+'\')">'+(on?'&#10003; Hecho':'Marcar como hecho')+'</button>'+(nx?'<a class="nx" href="'+nx+'">Siguiente: '+m.items[k+1].t+' &#8250;</a>':'')+'</div>'+nav(tab)}
function sheet(n){var u=D.ups[n],e=document.createElement('div');e.className='sh';e.onclick=function(ev){if(ev.target==e)e.remove()};
 e.innerHTML='<div><button class="x" onclick="this.closest(\'.sh\').remove()">&#215;</button><img class="im" src="'+u.img+'" alt=""><div class="in ra"><h1 class="tt" style="font-size:25px">'+u.t+'</h1><p class="lead">'+u.intro+'</p><ul class="ck">'+u.ben.map(function(b){return '<li>'+b+'</li>'}).join('')+'</ul><div class="card"><p class="lead" style="text-align:center">'+u.q+'</p><p class="px"><s>$'+u.c+'</s><strong>$'+u.p+'</strong></p><p class="ch">Un solo pago. Lo recibís en tu mail.</p><a class="bt" href="'+u.url+'" target="_blank" rel="noopener">Comprar ahora &#8594;</a><p class="ch" style="margin:0">Pago seguro · 30 días de garantía</p></div><p class="ch">¿Ya lo compraste? Buscalo en el mail que usaste para pagar.</p><button class="no" onclick="this.closest(\'.sh\').remove()">No gracias, ya lo tengo</button></div></div>';document.body.appendChild(e)}
function R(){var h=(location.hash||'#/').slice(1).split('/').filter(Boolean),o;
 if(!h.length)o=home();else if(h[0]=='plan')o=plan();else if(h[0]=='regalos')o=regalos();else if(h[0]=='tienda')o=tienda();else if(h[0]=='ayuda')o=ayuda();
 else if(h[0]=='l')o=libro(+h[1]);else if(h[0]=='i'&&D.mods[+h[1]]&&D.mods[+h[1]].items[+h[2]])o=item(+h[1],+h[2]);else o=home();
 A.innerHTML=o;A.scrollTop=0;document.querySelectorAll('.sh').forEach(function(s){s.remove()})}
window.RA={sh:sheet,mk:function(k){mk(k,!dn(k));R()},aa:function(){S.big=!S.big;sv();A.classList.toggle('big',!!S.big)},
 pr:function(mi){var m=D.mods[mi],p=document.getElementById('ra-pr');p.innerHTML='<h1>'+m.t+'</h1><p>Retrato del Amor · Marta Ríos</p>'+m.items.map(function(x){return '<h2>'+x.t+'</h2><div class="ra">'+x.h+'</div>'}).join('');setTimeout(function(){window.print()},300)}};
if(S.big)A.classList.add('big');window.addEventListener('hashchange',R);R();
document.documentElement.style.background='#faf4ee';document.body.style.margin='0';
})();
'''
DJ=json.dumps(D,ensure_ascii=False).replace('</','<\\/')
html=('<!-- App Retrato del Amor AR · versión web (generada por web.py) -->\n'
 '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">'
 '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">'
 f'<style>{CSS}</style><div id="ra-app"></div><div id="ra-pr"></div>'
 f'<script>window.RA_D={DJ};</script><script>{JS}</script>')
assert '{{' not in html
open('app-web.html','w').write(html); print(len(html), sorted(set(re.findall(r'@@(\w+)@@',html))))
