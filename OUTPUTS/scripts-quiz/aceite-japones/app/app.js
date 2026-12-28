(function(){
var D=window.AJ,R=document.getElementById('aj'),K='aj_app',S={};try{S=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
S.n=S.n||{};S.r=S.r||{};S.t=S.t||{};S.v=S.v||{};
function save(){try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}
var tab='inicio',lib=null,tm=null,paso=0,resta=0,corre=false,lock=null;
var RG=[['p','Se me cae en parches, en mechones o de golpe en pocas semanas'],['d','Tengo dolor, heridas, costras o la piel muy irritada'],['l','Tengo zonas lisas y brillantes, sin poros'],['e','Estoy embarazada o amamantando'],['m','Tengo una enfermedad o hago un tratamiento médico'],['a','Soy alérgica a alguna planta, semilla o aceite'],['c','Tengo asma, glaucoma o problemas del corazón'],['x','Nada de esto']];
var rojo=function(){return S.r.p||S.r.d||S.r.l},suave=function(){return S.r.e||S.r.m||S.r.a||S.r.c},hecho=function(){return Object.keys(S.r).some(function(k){return S.r[k]})};
var frena=function(){return rojo()&&!S.visto};
function hechas(){var c=0;D.noches.forEach(function(_,i){if(S.n[i]&&S.n[i].ok)c++});return c}
function prox(){for(var i=0;i<12;i++)if(!(S.n[i]&&S.n[i].ok))return i;return 12}
function aviso(){
 if(!hecho())return '<div class="c al"><b>Primero, un minuto de seguridad</b><p>Marca tu situación para que el ritual se adapte a ti.</p><button class="b s" data-t="seg">Hacer el control</button></div>';
 if(frena())return '<div class="c al"><b>Todavía no empieces</b><p>Lo que marcaste lo tiene que mirar un dermatólogo antes. Mientras tanto, prepara tu visita con «La consulta preparada».</p><button class="b s" data-lib="r4">Abrir La consulta preparada</button><button class="b s" data-visto>Ya me vieron y puedo hacer el ritual</button></div>';
 if(suave())return '<div class="c al"><b>Tu versión: solo el aceite base</b><p>Por lo que marcaste, usa únicamente el aceite base (oliva suave, camelia o jojoba), sin hierbas, sin calabaza y sin jaborandi. Si eres alérgica a uno, elige otro. Haz la prueba del codo y pregúntale a tu médico antes de empezar.</p></div>';
 return '';}
function inicio(){var h=hechas(),p=prox();return '<img class="hero" src="'+D.hero+'" alt=""><h1>'+(h?'Llevas '+h+' de 12 noches':'Bienvenida a tu ritual')+'</h1><div class="bar"><i style="width:'+(h/12*100)+'%"></i></div>'+aviso()+
 (p<12?'<div class="c"><b>Tu próxima: noche '+(p+1)+' · '+D.noches[p][0]+'</b><p>'+D.noches[p][1]+'</p><button class="b" data-t="ritual">Empezar el ritual guiado</button></div>':'<div class="c ve"><b>Terminaste las 12 noches</b><p>Compara tu primera foto con la de hoy, y sigue con dos noches por semana hasta completar seis meses.</p></div>')+
 '<h2 class="t">Antes de tu primera noche</h2>'+[['seg','1. Control de seguridad'],['test','2. El test de tu raíz'],['g:La lista de compras','3. La lista de compras'],['g:La receta del aceite','4. La receta y la prueba del codo']].map(function(x){return '<button class="c li" data-go="'+x[0]+'"><b>'+x[1]+'</b></button>'}).join('')+
 (D.ups.length?'<h2 class="t">Para acompañarte</h2>'+D.ups.map(function(u){return '<a class="c li" href="'+u.u+'"><img src="'+u.img+'" alt=""><span><b>'+u.t+'</b><small>'+u.s+'</small><em>US$ '+u.p+'</em></span></a>'}).join(''):'')+
 '<p class="pie">Guarda esta página en la pantalla de inicio de tu teléfono: tu avance queda guardado en este aparato.<br>Guía de cuidado cosmético y hábitos. No diagnostica ni trata enfermedades y no reemplaza a tu médico.</p>'}
function seg(){return '<h1>Control de seguridad</h1><p>Marca todo lo que te pase hoy.</p><div class="c">'+RG.map(function(r){return '<label class="rg"><input type="checkbox" class="ck" data-r="'+r[0]+'"'+(S.r[r[0]]?' checked':'')+'><span>'+r[1]+'</span></label>'}).join('')+'</div>'+(hecho()?(aviso()||'<div class="c ve"><b>Puedes hacer el ritual completo</b><p>Igual haz la prueba del codo 24 horas antes. Si arde o pica, frena y lava.</p></div>'):'')+'<button class="b" data-t="test">Seguir con el test</button>'}
function test(){var n=0,s=0;var h='<h1>El test de tu raíz</h1>'+D.test.map(function(q,i){if(S.t[i]!=null){n++;s+=S.t[i]}return '<div class="c"><b>'+(i+1)+'. '+q[0]+'</b>'+q[1].map(function(a,j){return '<button class="op'+(S.t[i]===j?' on':'')+'" data-q="'+i+'" data-a="'+j+'">'+a+'</button>'}).join('')+'</div>'}).join('');
 if(n==7){var v=D.niv[s<5?0:s<10?1:2];h+='<div class="c ve" id="res"><b>'+s+' puntos</b><p><b>'+v[0].split(' · ')[1]+'</b></p><p>'+v[1]+'</p><p>El test orienta. No es un diagnóstico.</p></div>'}
 return h+'<button class="b s" data-t="inicio">Volver al inicio</button>'}
function mmss(s){return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function ritual(){if(!hecho()||frena())return '<h1>El ritual guiado</h1>'+aviso();var p=D.pasos[paso];
 return '<h1>'+(paso+1)+'. '+p.t+'</h1>'+(paso==0?aviso():'')+'<div class="bar"><i style="width:'+(paso/7*100)+'%"></i></div><div class="c rit">'+p.svg+'<p>'+p.x+'</p>'+(p.m?'<div class="pul" id="pul">ICHI</div>':'')+'<div class="crono" id="cr">'+mmss(resta||p.s)+'</div><button class="b" data-play>'+(corre?'Pausar':'Empezar')+'</button><button class="b s" data-sig>'+(paso<6?'Siguiente':'Terminar y marcar la noche '+Math.min(prox()+1,12))+'</button>'+(paso?'<button class="b s" data-ant>Volver un paso</button>':'')+'</div><p class="pie">No se frota: apoya, presiona, sostiene y suelta. Si arde o pica, lava con shampoo suave.</p>'}
function para(){clearInterval(tm);tm=null;corre=false;if(lock){try{lock.release()}catch(e){}lock=null}}
function play(){if(corre){para();pinta(1);return}corre=true;if(!resta)resta=D.pasos[paso].s;try{navigator.wakeLock&&navigator.wakeLock.request('screen').then(function(l){lock=l},function(){})}catch(e){}
 pinta(1);var f=0,N=[['ICHI','#D9A43A',1],['NI','#A2582A',.86],['SAN','#5E7F2A',1.12]];
 tm=setInterval(function(){resta--;f++;var c=document.getElementById('cr'),u=document.getElementById('pul');if(c)c.textContent=mmss(Math.max(resta,0));if(u&&f%2==0){var x=N[f/2%3];u.textContent=x[0];u.style.background=x[1];u.style.transform='scale('+x[2]+')'}
 if(resta<=0){try{navigator.vibrate&&navigator.vibrate(300)}catch(e){}if(paso<6){paso++;resta=D.pasos[paso].s;pinta()}else{para();resta=0;pinta(1)}}},1000)}
function sig(){if(paso<6){var c=corre;para();paso++;resta=0;pinta();if(c)play();return}para();var i=prox();if(i<12){S.n[i]=S.n[i]||{};S.n[i].ok=1;S.n[i].f=S.n[i].f||new Date().toLocaleDateString('es');save()}paso=0;resta=0;tab='noches';pinta()}
function noches(){return '<h1>Tus 12 noches</h1><p>Dos por semana, con tres días de por medio. '+hechas()+' de 12.</p><div class="bar"><i style="width:'+(hechas()/12*100)+'%"></i></div>'+D.noches.map(function(x,i){var n=S.n[i]||{};return (i%2?'':'<h2 class="t">Semana '+(i/2+1)+'</h2>')+'<div class="c"><div class="no2"><input type="checkbox" class="ck" data-n="'+i+'"'+(n.ok?' checked':'')+' aria-label="Noche '+(i+1)+'"><div><b>Noche '+(i+1)+' · '+x[0]+'</b><p>'+x[1]+'</p></div></div><div class="cam">'+[['f','Fecha'],['l','Vueltas de la liga'],['d','Cabellos en el desagüe'],['z','¿Foto sacada?']].map(function(c){return '<label>'+c[1]+'<input data-c="'+i+'.'+c[0]+'" value="'+esc(n[c[0]]||'')+'"></label>'}).join('')+'</div></div>'}).join('')+'<p class="pie">Para pedir la garantía necesitas este planner completo: haz capturas de pantalla o usa el planner en PDF de tu correo.</p><button class="b s" data-lib="g">Abrir la guía completa</button>'}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;')}
function libro(id,cap){var l=D.libs.filter(function(x){return x.id==id})[0];return '<button class="b s" data-t="'+(id=='g'?'inicio':'regalos')+'">‹ Volver</button><h1>'+l.t+'</h1>'+((id=='g'&&(suave()||frena()))?aviso():'')+l.c.map(function(c,i){return '<details'+((cap?c[0]==cap:l.c.length==1)?' open':'')+'><summary>'+c[0]+'</summary><div class="lb">'+c[1]+'</div></details>'}).join('')}
function regalos(){return '<h1>Tus regalos</h1>'+D.libs.slice(1).map(function(l){return '<button class="c li" data-lib="'+l.id+'"><img src="'+l.tapa+'" alt=""><span><b>'+l.t+'</b><small>'+l.s+'</small></span></button>'}).join('')+'<button class="c li" data-t="noches"><b>Planner de las 12 noches</b></button>'}
var V={inicio:inicio,seg:seg,test:test,ritual:ritual,noches:noches,regalos:regalos};
function pinta(q,cap){R.innerHTML='<header>Aceite Japonés Casero</header><div class="w">'+(lib?libro(lib,cap):V[tab]())+'</div><nav>'+[['inicio','🏠','Inicio'],['ritual','🌿','Ritual'],['noches','🌙','Noches'],['guia','📖','Guía'],['regalos','🎁','Regalos']].map(function(n){return '<button data-t="'+n[0]+'" class="'+((lib=='g'?'guia':lib?'regalos':tab)==n[0]?'on':'')+'"><i>'+n[1]+'</i>'+n[2]+'</button>'}).join('')+'</nav>';
 R.querySelectorAll('[data-s]').forEach(function(e){var v=S.v[e.dataset.s];if(v!=null){if(e.type=='checkbox')e.checked=!!v;else e.value=v}});
 if(!q)scrollTo(0,0);if(cap){var o=R.querySelector('details[open]');if(o)scrollTo(0,o.offsetTop-10)}}
R.addEventListener('click',function(ev){var e=ev.target.closest('button,[data-r]');if(!e)return;var d=e.dataset;
 if(d.t){if(d.t!='ritual')para();if(d.t=='guia'){lib='g'}else{lib=null;tab=d.t}pinta()}
 else if(d.lib){para();lib=d.lib;pinta()}
 else if(d.go){if(d.go.slice(0,2)=='g:'){lib='g';pinta(1,d.go.slice(2))}else{lib=null;tab=d.go;pinta()}}
 else if('play' in d)play();else if('sig' in d)sig();else if('ant' in d){para();paso--;resta=0;pinta()}
 else if('visto' in d){S.visto=1;save();pinta(1)}
 else if(d.q){S.t[d.q]=+d.a;save();pinta(1);var r=document.getElementById('res');if(r)r.scrollIntoView({behavior:'smooth',block:'center'})}});
R.addEventListener('change',function(ev){var e=ev.target,d=e.dataset;
 if(d.r){if(d.r=='x'&&e.checked)S.r={x:1};else{S.r[d.r]=e.checked?1:0;if(e.checked)S.r.x=0}S.visto=0;save();pinta(1)}
 else if(d.n){var i=d.n;S.n[i]=S.n[i]||{};S.n[i].ok=e.checked?1:0;if(e.checked&&!S.n[i].f)S.n[i].f=new Date().toLocaleDateString('es');save();pinta(1)}
 else if(d.s&&e.type=='checkbox'){S.v[d.s]=e.checked?1:0;save()}});
R.addEventListener('input',function(ev){var e=ev.target,d=e.dataset;if(d.c){var a=d.c.split('.');S.n[a[0]]=S.n[a[0]]||{};S.n[a[0]][a[1]]=e.value;save()}else if(d.s&&e.type!='checkbox'){S.v[d.s]=e.value;save();if(e.tagName=='TEXTAREA'){e.style.height='auto';e.style.height=e.scrollHeight+'px'}}});
var hs=location.hash.slice(1);if(hs=='guia')lib='g';else if(V[hs])tab=hs;
pinta();
})();
