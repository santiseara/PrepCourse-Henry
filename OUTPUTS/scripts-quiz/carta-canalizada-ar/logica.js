(function(){
/* CONFIG: lo único que se toca */
var CFG={PRECIO:17990,TACHADO:45990,GARANTIA:'30 días',CHECKOUT:'/checkout'};
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
function pesos(n){return '$'+n.toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')}
$$('[data-precio]').forEach(function(e){e.textContent=pesos(CFG.PRECIO)});
$$('[data-tachado]').forEach(function(e){e.textContent=pesos(CFG.TACHADO)});
$$('[data-dias]').forEach(function(e){e.textContent=CFG.GARANTIA});
function fb(a,b,c){try{if(window.fbq)fbq(a,b,c)}catch(e){}}

/* video */
var poster=$('#poster'),tpl=$('#vsl-template');
function play(){if(!tpl.innerHTML.trim())return;var v=$('#vsl');v.innerHTML='';v.appendChild(tpl.content.cloneNode(true));fb('trackCustom','PlayVSL')}
poster.addEventListener('click',play);poster.addEventListener('keydown',function(e){if(e.key=='Enter'||e.key==' '){e.preventDefault();play()}});

/* preguntas frecuentes y botón fijo */
$$('.qa button').forEach(function(b){b.setAttribute('aria-expanded','false');b.addEventListener('click',function(){var q=b.parentElement,o=q.classList.contains('open');$$('.qa.open').forEach(function(x){x.classList.remove('open');$('button',x).setAttribute('aria-expanded','false')});if(!o){q.classList.add('open');b.setAttribute('aria-expanded','true')}})});
var st=$('#sticky');addEventListener('scroll',function(){st.classList.toggle('show',scrollY>620)},{passive:true});

/* pedido */
var D={},P=$('#pedido'),VTA=$('#venta'),S=$$('#pedido .step'),i=0,N=S.length-1,yv=0;
function ver(n){i=n;S.forEach(function(s,k){s.classList.toggle('active',k==n)});$('#bar').style.width=Math.round((n+1)/(N+1)*100)+'%';$('#stepLabel').textContent=n<N?'Paso '+(n+1)+' de '+N:'Tu lectura';scrollTo(0,0);var f=$('input,textarea',S[n]);if(f&&n<3)setTimeout(function(){f.focus({preventScroll:true})},80)}
function abrir(){yv=scrollY;VTA.hidden=true;P.hidden=false;ver(0)}
function cerrar(){P.hidden=true;VTA.hidden=false;document.documentElement.style.scrollBehavior='auto';scrollTo(0,yv);document.documentElement.style.scrollBehavior=''}
$$('[data-cta]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();abrir()})});
function mal(el,t){var c=el.closest('.field'),m=$('.err',c);if(!m){m=document.createElement('p');m.className='err';m.setAttribute('role','alert');c.appendChild(m)}m.textContent=t;el.focus()}
function bien(s){$$('.err',s).forEach(function(e){e.remove()})}
function nom(s){s=s.trim().replace(/\s+/g,' ');return s.charAt(0).toUpperCase()+s.slice(1)}
function sigue(){var s=S[i];bien(s);var u=$('#userName',s),t=$('#targetName',s),q=$('#question',s);
 if(u){if(!u.value.trim())return mal(u,'Escribí tu nombre para seguir.');D.u=nom(u.value)}
 if(t){if(!t.value.trim())return mal(t,'Escribí su nombre para seguir.');D.t=nom(t.value)}
 if(q){if(q.value.trim().length<4)return mal(q,'Tocá una sugerencia o escribí tu pregunta.');D.q=q.value.trim();final();return}
 ver(i+1)}
$$('[data-next]').forEach(function(b){b.addEventListener('click',sigue)});
$$('[data-prev]').forEach(function(b){b.addEventListener('click',function(){i?ver(i-1):cerrar()})});
$$('#pedido input').forEach(function(x){x.addEventListener('keydown',function(e){if(e.key=='Enter'&&!e.isComposing)sigue()})});
$$('.opt').forEach(function(b){b.addEventListener('click',function(){$$('.opt').forEach(function(x){x.classList.remove('sel')});b.classList.add('sel');D.s=b.dataset.val;setTimeout(function(){if(i==2)ver(3)},220)})});
$$('.chip').forEach(function(b){b.addEventListener('click',function(){$$('.chip').forEach(function(x){x.classList.remove('sel')});b.classList.add('sel');$('#question').value=b.dataset.q;bien(S[3])})});
function fila(k,v){var r=document.createElement('div');r.className='row';r.innerHTML='<span class="k"></span><span class="v"></span>';r.children[0].textContent=k;r.children[1].textContent=v;$('#summary').appendChild(r)}
function final(){$('#resultTitle').textContent=D.u+', ¿es esta la pregunta que llevamos a las cartas? 💌';
 $('#resultSub').textContent='Revisala acá abajo. Apenas confirmes, se abren las cartas sobre '+D.t+' y tu carta te llega al mail, al instante.';
 var s=$('#summary');s.innerHTML='<div class="sq"><span class="sq-label">Tu pregunta</span><span class="sq-text"></span></div>';$('.sq-text',s).textContent='“'+D.q+'”';
 fila('La lectura es sobre',D.t);fila('Cómo están hoy',D.s);fila('Te llega','A tu mail, al instante');
 $('#li1').textContent='Tu carta, escrita como si '+D.t+' te estuviera hablando';
 fb('track','Lead',{content_name:'Carta Canalizada'});ver(N)}
/* al checkout con los UTM */
var utm=location.search.replace(/^\?/,'').split('&').filter(function(p){return /^(utm_|fbclid|gclid|ttclid)/i.test(p)}).join('&');
$('#checkoutBtn').href=CFG.CHECKOUT+(utm?'?'+utm:'');
})();
