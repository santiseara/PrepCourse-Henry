import sys,time;sys.path.insert(0,'app2')
from cdp import C;import atexit
U,part=sys.argv[1],sys.argv[2]
def ck(n,v,extra=''): print(('OK  ' if v else 'MAL ')+n,extra)
SEED="localStorage.jericho2=JSON.stringify({set:1,d:%d,q:[1,1,1,1,1,1,1],toes:['L1','R2'],done:{},k:{},nt:{}});"
if part.startswith('pag'):
    w,big=(320,1) if part.startswith('pag320') else (390,0);rs_=[int(x) for x in part[7:]] if len(part)>6 else []
    c=C(9450+(w==320)+10*sum(rs_)+(20 if rs_ else 0),w,800);c.go(U);c.js(SEED%17+f"var s=JSON.parse(localStorage.jericho2);s.risk={rs_};s.seen=1;localStorage.jericho2=JSON.stringify(s);"+("var s=JSON.parse(localStorage.jericho2);s.big=1;localStorage.jericho2=JSON.stringify(s)" if big else ''));c.go('about:blank',.3);c.go(U)
    rs=c.js("var L=['#/','#/setup','#/plan','#/care','#/day/1','#/day/36','#/day/49','#/ritual','#/guides','#/exodus','#/shopping','#/land','#/wall','#/report','#/shop','#/help','#/settings','#/reminders','#/backup','#/t/soak','#/t/dry','#/t/file','#/t/seven'];RA_D.libs.forEach(l=>{L.push('#/l/'+l.key);l.items.forEach((x,i)=>L.push('#/i/'+l.key+'/'+i))});Object.keys(RA_D.vid).forEach(k=>L.push('#/v/'+k));L")
    bad=c.js("(async()=>{var L=%s,B=[];for(var h of L){location.hash=h;await new Promise(r=>setTimeout(r,45));var a=document.getElementById('ra-app');if(a.scrollWidth>a.clientWidth+1)B.push('ancho '+h+' '+a.scrollWidth);var W=a.clientWidth;a.querySelectorAll('.rw *').forEach(e=>{if(e.closest('.vl,svg,.cmp,select'))return;var r=e.getBoundingClientRect();if(r.width&&r.right>W+1)B.push('sale '+h+' '+e.tagName+' '+(e.className||'')+' '+Math.round(r.right))});if(/undefined|NaN|\\[object/.test(a.innerText))B.push('texto '+h)}return [...new Set(B)].slice(0,20)})()"%rs)
    ck(f'{len(rs)} pantallas a {w}px',not bad,bad)
    im=c.js("(async()=>{var R=[];for(var u of Object.values(RA_D.img).concat(RA_D.ups.map(x=>x.img))){await new Promise(r=>{var i=new Image();i.onload=()=>r();i.onerror=()=>{R.push(u);r()};i.src=u})}return R})()");ck('fotos',not im,im)
    vd=c.js("(async()=>{var R=[];for(var k in RA_D.vid){await new Promise(r=>{var v=document.createElement('video');v.muted=true;v.preload='metadata';v.onloadedmetadata=()=>{R.push(k+' '+Math.floor(v.duration/60)+':'+('0'+Math.round(v.duration%60)).slice(-2)+' / '+RA_D.vid[k].d);r()};v.onerror=()=>{R.push('ROTO '+k);r()};v.src=RA_D.vid[k].u})}return R})()");ck('videos',not any('ROTO' in x for x in vd),vd)
elif part=='flujo':
    c=C(9452);c.go(U)
    # riesgo -> espera
    c.js("location.hash='#/setup'");time.sleep(.2);r=c.js("(async()=>{var q=s=>document.querySelector(s),w=()=>new Promise(r=>setTimeout(r,60));q('[data-rk=\"0\"]').click();q('[data-st]').click();var a=q('#ra-app').innerText.includes('Ask first');q('[data-a=hold]').click();await w();var b=q('#ra-app').innerText.includes('Whenever you have asked');location.hash='#/setup';await w();q('[data-rk=\"0\"]').click();q('[data-st]').click();for(var i=0;i<7;i++)q('[data-q=\"2\"]').click();var g=JSON.parse(localStorage.jericho2).gentle;q('[data-toe=L1]').dispatchEvent(new MouseEvent('click',{bubbles:true}));q('[data-st=\"9\"]').click();var t=q('#ra-app').innerText;q('[data-a=begin]').click();await w();return [a,b,g,t.includes('High wall'),t.toLowerCase().includes('gentle mode is on'),q('#ra-app').innerText.includes('Day 1 of 49')]})()");ck('inicio, seguridad y modo suave',all(r),r)
    for lv,g,exp in((0,0,5),(1,0,10),(2,0,8)):
        c.js(f"localStorage.jericho2=JSON.stringify({{set:1,d:1,q:[{lv},{lv},{lv},{lv},{lv},{lv},{lv}],toes:['L1'],gentle:{g}}})");c.go('about:blank',.2);c.go(U,.7)
        r=c.js("(async()=>{var w=()=>new Promise(r=>setTimeout(r,8)),f=0,T=[],q=s=>document.querySelector(s);for(var n=1;n<=49;n++){var b=[...document.querySelectorAll('.tk')].map(x=>x.innerText);T.push(b.length);if(b.some(x=>x.includes('Trumpet')))f++;if(!q('#ra-app').innerText.includes('Day '+n+' of 49'))return 'falla dia '+n;for(var e of [...document.querySelectorAll('.tk input')].map(x=>x.dataset.k)){q('[data-k=\"'+e+'\"]').click()}q('[data-a=fin]').click();await w()}var s=JSON.parse(localStorage.jericho2);return [f,Object.keys(s.done).length,q('#ra-app').innerText.includes('The wall is down'),document.querySelectorAll('.brk').length,T.join()]})()")
        ck(f'49 dias nivel {lv}',isinstance(r,list) and r[:4]==[exp,49,True,0],r)
elif part=='fotos':
    c=C(9453);c.go(U);c.js(SEED%8);c.go('about:blank',.2);c.go(U)
    r=c.js("""(async()=>{var w=t=>new Promise(r=>setTimeout(r,t)),q=s=>document.querySelector(s);
    async function foto(d,col){location.hash='#/';await w(60);location.hash='#/wall';await w(200);q('#phd').value=d;var k=document.createElement('canvas');k.width=3000;k.height=4000;var x=k.getContext('2d');x.fillStyle=col;x.fillRect(0,0,3000,4000);var b=await new Promise(r=>k.toBlob(r,'image/jpeg'));var t=new DataTransfer();t.items.add(new File([b],'a.jpg',{type:'image/jpeg'}));q('#phf').files=t.files;q('#phf').dispatchEvent(new Event('change',{bubbles:true}));await w(700)}
    await foto(0,'#a00');await foto(7,'#0a0');await foto(50,'#00a');var n=document.querySelectorAll('.pg2 figure').length,cmp=!!q('.cmp');q('#cr').value=20;q('#cr').oninput();var clip=q('#cb').style.clipPath;var k7=JSON.parse(localStorage.jericho2).k['7-photo'];
    location.hash='#/day/8';await w(80);q('[data-nt]').value='<b>hola</b> note';q('[data-nt]').dispatchEvent(new Event('input',{bubbles:true}));q('[data-sk="8-1"]').click();
    // copia: capturar el blob
    var B=null,o=URL.createObjectURL;URL.createObjectURL=function(b){B=b;return o.call(URL,b)};HTMLAnchorElement.prototype.click=function(){};location.hash='#/backup';await w(80);q('[data-a=exp]').click();await w(400);var txt=await B.text();
    location.hash='#/reminders';await w(80);q('[data-a=ics]').click();await w(80);var ic=await B.text(),gc=q('#gc').href;
    location.hash='#/report';await w(300);var rep=q('#rp').innerText;
    localStorage.clear();await new Promise(r=>{var d=indexedDB.open('jericho');d.onsuccess=()=>{var t=d.result.transaction('ph','readwrite');t.objectStore('ph').clear();t.oncomplete=r}});
    location.hash='#/backup';await w(80);var t=new DataTransfer();t.items.add(new File([txt],'b.json',{type:'application/json'}));q('#imp').files=t.files;q('#imp').dispatchEvent(new Event('change',{bubbles:true}));await w(700);location.hash='#/wall';await w(300);var n2=document.querySelectorAll('.pg2 figure').length,s=JSON.parse(localStorage.jericho2);
    q('[data-dp]').click();q('[data-dp]').click();await w(400);var n3=document.querySelectorAll('.pg2 figure').length;
    var t2=new DataTransfer();location.hash='#/backup';await w(80);t2.items.add(new File(['xx'],'b.json'));q('#imp').files=t2.files;q('#imp').dispatchEvent(new Event('change',{bubbles:true}));await w(150);var bad=q('.tst').textContent;
    return {n,cmp,clip,k7,kb:Math.round(txt.length/1024),ics:ic,gc,rep:rep,n2,nota:s.nt[8],n3,bad}})()""")
    ck('3 fotos y comparador',r['n']==3 and r['cmp'] and '20%' in r['clip'] and r['k7']==1);ck('copia y restaurar',r['n2']==3 and r['nota']['t']=='<b>hola</b> note',r['kb']);ck('borrar foto',r['n3']==2);ck('archivo malo avisa','not a Jericho' in r['bad']);ck('nota escapada','<b>hola</b>' in r['rep']);print(r['ics'],r['gc'])
elif part=='reloj':
    c=C(9454);c.c('Page.addScriptToEvaluateOnNewDocument',source="var _n=Date.now,_b=_n();Date.now=function(){return _b+(_n()-_b)*60};var _s=window.setInterval;window.setInterval=function(f,t){return _s(f,t/60)}");c.go(U);c.js(SEED%16);c.go('about:blank',.2);c.go(U)
    r=c.js("""(async()=>{var w=t=>new Promise(r=>setTimeout(r,t)),q=s=>document.querySelector(s),O={};
    location.hash='#/t/soak';await w(80);q('#xb').click();await w(1500);var a=q('#xn').textContent;q('#xb').click();await w(300);var p=q('#xn').textContent;await w(400);var p2=q('#xn').textContent;q('#xb').click();for(var i=0;i<140&&q('#xb').style.display!='none';i++)await w(100);O.soak=[a,p==p2,q('#xm').textContent];
    location.hash='#/t/dry';await w(80);for(i=0;i<8;i++)q('#xb').click();q('#xb').click();await w(2600);O.dry=q('#xm').textContent;
    location.hash='#/t/file';await w(80);q('#xb').click();await w(1200);O.file=[q('#xn').textContent,q('#xm').textContent];
    location.hash='#/t/seven';await w(80);O.t1=q('#xm').textContent;q('#xb').click();await w(1600);O.t2=q('#xm').textContent;q('#xb').click();await w(1600);O.t3=q('#xm').textContent;
    var k=Object.keys(JSON.parse(localStorage.jericho2).k);location.hash='#/ritual';await w(80);var n=0;while(q('#rn')&&n<9){q('#rn').click();await w(60);n++}O.pasos=n;O.fin=q('.tt').textContent;q('[data-a=rend]').click();await w(80);O.k=k;location.hash='#/help';await w(80);q('#hq').value='smell';q('#hq').dispatchEvent(new Event('input',{bubbles:true}));O.busca=q('#hg').innerText.replace(/\\n+/g,'|');return O})()""")
    ck('reloj',r['soak'][1] and 'Done' in r['soak'][2] and 'half of today' in r['dry'] and r['file'][0]=='20' and 'All done' in r['t3'],r)
elif part.startswith('riesgo'):
    # riesgo0..riesgo3: las 256 combinaciones de respuestas de salud repartidas en 4
    z=int(part[6:]);c=C(9460+z);atexit.register(c.p.kill);c.go(U)
    r=c.js("""(async()=>{var w=t=>new Promise(r=>setTimeout(r,t||12)),q=s=>document.querySelector(s),B=[],X={},N=0,app=()=>q('#ra-app').innerText;
    async function go(h){if((location.hash||'#/')==h)return;await new Promise(r=>{addEventListener('hashchange',()=>setTimeout(r,0),{once:true});location.hash=h})}
    var DS=[1,2,3,5,7,8,14,20,21,22,30,36,42,48,49];
    for(var m=%d;m<256;m+=4){N++;await go('#/');await go('#/setup');for(var i=0;i<8;i++){var on=JSON.parse(localStorage.jericho2||'{"risk":[]}').risk||[];if((on.indexOf(i)>=0)!=!!(m>>i&1))q('[data-rk="'+i+'"]').click()}
     var has=function(){for(var i=0;i<arguments.length;i++)if(m>>arguments[i]&1)return true;return false},bas=has(0,1),nf=bas||has(2,3,4),nt=bas||has(5,6,7),ca=m>0,E=function(t){B.push(m+' '+t)};
     q('[data-st]').click();
     if(has(3,4)){await go('#/day/1');if(q('[data-a=fin]')||!app().includes('First, the safety questions'))E('no frena dia');for(var k of ['soak','dry','file','seven']){await go('#/t/'+k);if(q('#xb'))E('no frena '+k)}await go('#/');await go('#/setup');q('[data-st]').click()}
     if(ca){if(!q('[data-seen]'))E('sin pantalla previa');else q('[data-seen]').click()}
     for(i=0;i<7;i++){var b=q('[data-q="'+(m>>2)%%3+'"]');if(!b){E('quiz '+i);break}b.click()}
     var te=q('[data-toe=L1]');if(te&&!JSON.parse(localStorage.jericho2).toes.length)te.dispatchEvent(new MouseEvent('click',{bubbles:true}));var n9=q('[data-st="9"]');if(!n9){E('sin dedos');continue}n9.click();
     var bg=q('[data-a=begin]');if(!bg){E('sin begin');continue}bg.click();await w(40);
     if(ca!=app().includes('Your plan: '))E('cartel de plan');
     for(var n of DS){await go('#/day/'+n);var t=[...document.querySelectorAll('.tk')].map(x=>x.innerText.replace(/\\n+/g,' / ')).join(' || ');if(!t)E('vacio '+n);
      if(ca&&/vinegar|baking|essential|oregano|lemongrass|herb|chamomile|oat|green tea|blend/i.test(t))E('d'+n+' irritante: '+t);
      if(nf&&/\\bfil(e|ing)\\b|clipper|trim/i.test(t))E('d'+n+' lima: '+t);
      if(nt&&/\\btea\\b|dressing/i.test(t))E('d'+n+' te: '+t);
      if(bas&&/10 minutes|\\boil\\b|\\bdrop|trumpet|soak(?!ing)/i.test(t))E('d'+n+' basico: '+t);
      if(!ca&&!/drop|trumpet|seven times around/i.test(t))E('d'+n+' plan completo incompleto');
      if([0,1,4,32,128,16].indexOf(m)>=0&&(n==1||n==8||n==22))X[m+' d'+n]=t}
     for(k of ['soak','dry','file','seven']){await go('#/t/'+k);var ok=!!q('#xb'),ex=k=='dry'||(k=='file'?!nf:!bas);if(ok!=ex)E('reloj '+k+' '+ok)}
     await go('#/ritual');if(bas&&q('#rn'))E('ritual en basico');if([4,16,128].indexOf(m)>=0){var y=[],g=0;while(q('#rn')&&g++<9){y.push(app().slice(0,400).replace(/\\n+/g,' / '));q('#rn').click();await w()}X[m+' ritual']=y}
    }return {N,B:B.slice(0,14),nb:B.length,X}})()"""%z)
    ck(f"{r['N']} combinaciones",r['nb']==0,r['B'])
    for k,v in r['X'].items(): print('   ',k,v)
print(part,'errores JS:',c.err);c.end()
