# -*- coding: utf-8 -*-
"""TSL de los 3 upsells de Retrato del Amor AR (12/12/2026), molde WIKI/tsl-pospago.md.
Sin VSL; precio sólo en la línea legal del final ({price} de Impul). Salida: ~/Desktop/retrato-del-amor/pospagos-tsl/UPn.html
Uso: python3 tsl_retrato_ar.py
"""
import os, json
OUT = os.path.expanduser('~/Desktop/retrato-del-amor/pospagos-tsl'); os.makedirs(OUT, exist_ok=True)

CSS = r"""<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
#tsl{--fondo:#1c060d;--tarjeta:#2e0c17;--texto:#fff3e6;--texto2:#e3c3bd;--suave:#b08f8a;--oro:#e9c77b;--oro2:#f6dfa5;--oro-osc:#d4a64a;--oro-l:rgba(233,199,123,.13);--rosa:#f08aa4;--linea:rgba(233,199,123,.22);--titulo:'Playfair Display',Georgia,serif;
 background:radial-gradient(120% 50% at 50% 0%,#5a1426 0%,var(--fondo) 60%);color:var(--texto);font:400 16.5px/1.65 Poppins,system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased;min-height:100vh;margin:0;overflow-x:hidden;text-align:left}
#tsl *{box-sizing:border-box}
#tsl p{margin:0 0 14px}
#tsl .col{max-width:520px;margin:0 auto;padding:0 22px 10px;position:relative;z-index:1}
#tsl-intro{position:fixed;inset:0;z-index:9999;background:var(--fondo,#1c060d);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;transition:opacity .7s ease}
#tsl-intro.fuera{opacity:0;pointer-events:none}
#tsl-intro .carga{width:64px;height:64px;border-radius:50%;border:5px solid rgba(233,199,123,.15);border-top-color:#e9c77b;animation:tsl-gira 1s linear infinite}
#tsl-intro p{font:600 16px Poppins,sans-serif;color:#e3c3bd;margin:0}
@keyframes tsl-gira{to{transform:rotate(360deg)}}
#tsl .marca{text-align:center;padding-top:22px;font-weight:700;font-size:11.5px;letter-spacing:.1em;color:var(--oro)}
#tsl .relato{padding:46px 0 6px;min-height:52vh}
#tsl .relato p{font:700 24px/1.38 var(--titulo);color:var(--texto);margin:0 0 14px;opacity:0;transform:translateY(8px);transition:opacity 1s ease,transform 1s ease}
#tsl .relato p.on{opacity:1;transform:none}
#tsl .relato em,#tsl .h1 em{font-style:normal;color:var(--oro)}
#tsl .flecha{text-align:center;color:var(--oro);margin:20px 0 6px;font-size:14px}
#tsl .eyebrow{text-align:center;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--rosa);margin:0 0 10px}
#tsl .h1{text-align:center;font:800 32px/1.15 var(--titulo);color:var(--texto);margin:0 0 10px;text-wrap:balance}
#tsl .bajada{text-align:center;font-size:17px;color:var(--texto2);margin:0 0 26px}
#tsl .ficha{background:var(--tarjeta);border:1px solid var(--linea);border-radius:20px;padding:20px 18px 16px;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)}
#tsl .cab{display:flex;gap:14px;align-items:center}
#tsl .icono{width:52px;height:52px;border-radius:14px;flex:none;background:var(--oro-l);display:flex;align-items:center;justify-content:center;font-size:26px}
#tsl .cab small{display:block;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--oro)}
#tsl .cab b{display:block;font:700 19px/1.25 var(--titulo);color:var(--texto)}
#tsl .linea{position:relative;display:grid;grid-template-columns:repeat(3,1fr);margin:20px 4px 6px;text-align:center}
#tsl .linea::before{content:'';position:absolute;left:16%;right:16%;top:7px;border-top:2px dashed var(--linea)}
#tsl .linea div{position:relative;font-size:12.5px;font-weight:600;color:var(--texto)}
#tsl .linea div i{display:block;width:15px;height:15px;border-radius:50%;margin:0 auto 6px;border:2px solid var(--suave);background:var(--tarjeta)}
#tsl .linea div:nth-child(2) i{background:var(--rosa);border-color:var(--rosa)}
#tsl .linea div:nth-child(3) i{background:var(--oro);border-color:var(--oro)}
#tsl .linea small{display:block;font-size:11px;font-weight:400;color:var(--suave);line-height:1.3}
#tsl .campo{border-top:1px solid var(--linea);padding:13px 0 11px}
#tsl .campo:first-of-type{border-top:0}
#tsl .campo small{display:block;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--oro);margin-bottom:4px}
#tsl .campo span{font-size:15.5px;color:var(--texto)}
#tsl .oculto{display:inline-block;filter:blur(5px);user-select:none;-webkit-user-select:none;background:var(--oro-l);border-radius:4px;padding:0 3px}
#tsl .candado{display:flex;align-items:center;justify-content:center;gap:7px;margin:12px 0 0;font-size:13px;color:var(--oro);font-weight:600}
#tsl .escribe{display:flex;align-items:center;gap:10px;margin:16px 4px 0;font-size:15px;color:var(--texto2);min-height:26px}
#tsl .escribe .sp{width:18px;height:18px;border:2px solid var(--oro-l);border-top-color:var(--oro);border-radius:50%;animation:tsl-gira .9s linear infinite;flex:none}
#tsl .escribe .cur{display:inline-block;width:1px;height:18px;background:var(--oro);margin-left:1px;animation:tsl-parpa .8s steps(2) infinite;vertical-align:-3px}
@keyframes tsl-parpa{50%{opacity:0}}
#tsl section{padding:32px 0 0}
#tsl .cita{margin:0;border:1px solid var(--linea);border-radius:16px;padding:16px 18px;text-align:center;font:600 18px/1.45 var(--titulo);color:var(--texto);background:var(--tarjeta)}
#tsl .texto p{color:var(--texto2)}
#tsl .texto b{color:var(--texto)}
#tsl .mark{background:rgba(240,138,164,.22);color:var(--texto);font-weight:600;padding:1px 4px;border-radius:3px}
#tsl .abre{background:var(--tarjeta);border:1px solid var(--linea);border-radius:20px;padding:4px 18px}
#tsl .abre div{padding:15px 0;border-top:1px solid var(--linea)}
#tsl .abre div:first-child{border-top:0}
#tsl .abre h3{margin:0 0 3px;font:600 15px Poppins,sans-serif;color:var(--texto)}
#tsl .abre p{margin:0;font-size:15px;color:var(--texto2);line-height:1.5}
#tsl .abre .todo{text-align:center;color:var(--suave);font-size:13.5px}
#tsl .cierre{text-align:center;padding-top:30px}
#tsl .cierre .frase{font-size:18px;color:var(--texto2);margin:0 0 6px}
#tsl .cta-medio{padding-top:30px}
#tsl .btn{display:block;width:100%;border:0;border-radius:16px;background:linear-gradient(180deg,var(--oro2) 0%,var(--oro-osc) 100%);color:#3a0a17;font:700 17.5px/1.25 Poppins,sans-serif;padding:19px 16px;cursor:pointer;box-shadow:0 12px 28px -10px rgba(212,166,74,.55);margin-top:18px;transition:transform .15s;animation:tsl-late 1.8s ease-in-out infinite}
#tsl .btn:active{transform:scale(.98)}
@keyframes tsl-late{50%{transform:scale(1.025)}}
#tsl .no{display:block;margin:0 auto 40px;background:none;border:0;color:var(--suave);font:500 13.5px Poppins,sans-serif;text-decoration:underline;text-underline-offset:3px;cursor:pointer;padding:6px}
#tsl .pd{margin-top:30px;border-left:3px solid var(--rosa);padding:4px 0 4px 16px;font-size:15px;color:var(--texto2)}
#tsl .pd b{color:var(--texto)}
#tsl .legal{font-size:11px;color:var(--suave);text-align:center;line-height:1.55;margin:30px 0 14px}
#tsl .fade{opacity:0;transform:translateY(14px);transition:opacity .9s ease,transform .9s ease}
#tsl .fade.on{opacity:1;transform:none}
@media(max-width:380px){#tsl .h1{font-size:28px}#tsl .relato p{font-size:21px}}
@media(prefers-reduced-motion:reduce){#tsl .btn{animation:none}}
</style>
"""

HTML = r"""
<div id="tsl-intro" aria-hidden="true"><div class="carga"></div><p>%(carga)s</p></div>
<div id="tsl"><main class="col">
  <div class="marca">&#10022; RETRATO DEL AMOR &middot; MARTA R&Iacute;OS</div>
  <div class="relato" id="tsl-relato">%(relato)s</div>

  <div class="flecha fade">&darr;</div>
  <p class="eyebrow fade">Esperá &middot; todavía no cierres</p>
  <h1 class="h1 fade">%(h1)s</h1>
  <p class="bajada fade">%(bajada)s</p>

  <div class="ficha fade">
    <div class="cab"><span class="icono" aria-hidden="true">%(icono)s</span><div><small>%(ficha_small)s</small><b>%(producto)s</b></div></div>
    <div class="linea">%(linea)s</div>
    %(campos)s
    <p class="candado">&#128274; Se desbloquea al sumarlo a tu retrato.</p>
  </div>
  <p class="escribe fade"><span class="sp"></span><span id="tsl-tipeo"></span><span class="cur"></span></p>

  <section class="texto fade">%(argumento)s</section>

  <div class="cta-medio"><button type="button" class="btn" data-pp-accept>%(si)s</button></div>

  <section class="fade"><div class="abre">%(incluye)s<div class="todo">%(remate)s</div></div></section>

  <section class="texto fade"><p class="cita">%(cita)s</p></section>

  <div class="cierre">
    <p class="frase">Si te quedás con una sola cosa extra, que sea <span class="mark">%(mark)s</span>.</p>
    <button type="button" class="btn" data-pp-accept>%(si)s</button>
  </div>

  <div class="pd fade"><b>P. D.</b> — %(pd)s</div>

  <p class="legal">Precio: {price} (valor normal %(tachado)s). Pago único, se cobra en la misma tarjeta de tu retrato.<br>Al tocar el botón aceptás los Términos y Condiciones, incluido el cobro del monto indicado en esta pantalla por esta oferta adicional.</p>
  <button type="button" class="no" data-pp-decline>%(no)s</button>
</main></div>
<script>
(function(){
  var intro=document.getElementById('tsl-intro'), lineas=document.querySelectorAll('#tsl-relato p');
  setTimeout(function(){ intro.classList.add('fuera'); setTimeout(function(){ intro.style.display='none'; },800);
    lineas.forEach(function(p,i){ setTimeout(function(){ p.classList.add('on'); },350+i*650); }); },1700);
  var fades=document.querySelectorAll('#tsl .fade');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('on'); io.unobserve(e.target); } }); },{rootMargin:'0px 0px -30px 0px',threshold:.05});
    fades.forEach(function(el){ io.observe(el); });
  } else fades.forEach(function(el){ el.classList.add('on'); });
  var frases=%(frases)s, el=document.getElementById('tsl-tipeo'), fi=0, ci=0, borra=false;
  (function tipea(){ var f=frases[fi];
    if(!borra){ ci++; el.textContent=f.slice(0,ci); if(ci===f.length){ borra=true; return setTimeout(tipea,1800); } }
    else { ci--; el.textContent=f.slice(0,ci); if(ci===0){ borra=false; fi=(fi+1)%%frases.length; } }
    setTimeout(tipea, borra?22:55); })();
})();
</script>
"""

def P(*xs): return ''.join('<p>%s</p>' % x for x in xs)
def linea(*xs): return ''.join('<div><i></i>%s<small>%s</small></div>' % x for x in xs)
def campos(*xs): return '\n    '.join('<div class="campo"><small>%s</small><span>%s</span></div>' % x for x in xs)
def incluye(*xs): return ''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in xs)
O = lambda t: '<span class="oculto">%s</span>' % t

UP = {
 1: dict(
  carga='Guardando tu retrato…',
  relato=P('Tu retrato ya está dibujado.', 'Pero las cartas me mostraron algo más.', 'Algo del año que se va <em>sigue pegado a vos</em>.'),
  h1='Si te llevás algo más,<br>que sea <em>esto</em>.',
  bajada='Es lo que le abre el camino para que llegue.',
  icono='🥂', ficha_small='Tu noche del 31', producto='El Ritual de Año Nuevo para el Amor',
  linea=linea(('Hoy', 'Ya tenés su cara'), ('El 31', 'Hacés el ritual'), ('2027', 'Las 12 lunas lo sostienen')),
  campos=campos(('La vela que lo guía', 'una vela %s prendida a las %s, al lado de tu retrato' % (O('rosa'), O('23:47'))),
                ('Lo que soltás el 30', 'un baño de %s y %s, con las palabras que te dicto' % (O('rosas'), O('sal gruesa'))),
                ('Tu primera luna nueva', 'el %s, con un ritual de %s' % (O('18 de enero'), O('5 minutos')))),
  frases=['Tu ritual ya está escrito…', 'Paso a paso, con su hora…', 'Solo falta agregarlo.'],
  argumento=P('Tu encuentro está cerca, pero el camino todavía no está abierto del todo. Un vínculo que no cerraste, una desilusión que todavía duele: mientras eso siga ahí, él está en camino pero da vueltas.',
              'Y hay una sola noche del año en que eso se destraba: <b>la medianoche del 31, que es una puerta</b>. Lo que hacés en esos minutos marca los doce meses que vienen.'),
  si='Sí, quiero mi ritual del 31',
  incluye=incluye(('La limpieza del 30', 'El baño de rosas y sal para soltar lo que el año viejo te dejó pegado.'),
                  ('El ritual de la medianoche', 'Qué ponerte, los 12 deseos con las 12 uvas, el papel que quemás y la vela para que él te encuentre.'),
                  ('La carta al universo', 'Cómo escribir el amor que querés vivir y dónde guardarla todo el año.'),
                  ('Las 12 lunas nuevas de 2027', 'Las fechas y un ritual de 5 minutos para cada una, para que el camino no se vuelva a cerrar.')),
  remate='Todo con cosas que ya tenés en tu casa. Te llega en PDF, junto con tu retrato.',
  cita='Mi abuela lo hacía todos los 31.<br>Mientras todos brindaban, ella abría la puerta.',
  mark='abrirle el camino',
  pd='Falta muy poco para el 31. Si esta vez lo dejás pasar, la próxima puerta así se abre recién dentro de un año. Se suma a tu retrato en el mismo mail, sin volver a poner la tarjeta.',
  tachado='$79.990', no='No, gracias, prefiero pasar el 31 como siempre'),
 2: dict(
  carga='Guardando tu ritual…',
  relato=P('Tu retrato y tu ritual ya están listos.', 'Pero va a llegar un día en que dudes.', 'Y a las dos de la mañana <em>no vas a tener a quién preguntarle</em>.'),
  h1='Si te llevás algo más,<br>que sea <em>esto</em>.',
  bajada='Es tenerme a mano cada vez que el corazón te late fuerte.',
  icono='🔮', ficha_small='Tu consulta de las 2 a. m.', producto='El Asistente Personal de Marta',
  linea=linea(('Lo conocés', 'Algo se te mueve'), ('Me escribís', 'Con tus palabras'), ('En segundos', 'Tres cartas y qué hacer')),
  campos=campos(('Lo que le contás', '«Es de %s, me mira mucho pero %s»' % (O('Virgo'), O('no me habla'))),
                ('Lo que te contesta', '%s, %s y lo que te conviene hacer esta semana' % (O('El Ermitaño'), O('Dos de Copas')))),
  frases=['Tu asistente ya está configurado…', 'Con mi forma de leer las cartas…', 'Solo falta agregarlo.'],
  argumento=P('Va a pasar: conocés a alguien y no sabés si es él. Te escribe y no sabés si contestarle ya. Se aleja dos días y te carcomés la cabeza pensando qué hiciste mal. La amiga te dice lo que querés escuchar.',
              'Por eso armé esto: <b>mi forma de leer las cartas, en tu celular, las 24 horas</b>. Con cariño, y sin decirte lo que querés escuchar.'),
  si='Sí, quiero tenerte en mi celular',
  incluye=incluye(('El asistente, para siempre', 'Pegás mi texto una sola vez en ChatGPT o Gemini gratis. Sin cuotas.'),
                  ('Las 40 preguntas de Marta', 'Las que mejor funcionan para consultarle a las cartas sobre el amor.'),
                  ('Mi tirada del encuentro', 'La que uso en mi mesa para ver cuándo se cruzan dos personas.')),
  remate='Una sola consulta de media hora ya sale más que esto.',
  cita='Preguntar bien una vez te ahorra semanas.<br>Adivinar sola te gasta el corazón.',
  mark='saber qué hacer cuando dudes',
  pd='Se suma a tu retrato en el mismo acceso, sin volver a poner la tarjeta. Lo tenés todo el año en el bolsillo.',
  tachado='$59.990', no='No, gracias, me arreglo sola con mis dudas'),
 3: dict(
  carga='Guardando tu pedido…',
  relato=P('Ya tenés su cara.', 'Pero la llama gemela casi nunca llega como te la imaginás.', 'Muchas mujeres <em>lo dejan pasar sin darse cuenta</em>.'),
  h1='Si te llevás algo más,<br>que sea <em>esto</em>.',
  bajada='Es lo que hace que lo reconozcas cuando aparezca.',
  icono='💞', ficha_small='Cuando aparezca', producto='Las 7 Señales de tu Llama Gemela',
  linea=linea(('Hoy', 'Tenés su cara'), ('El cruce', 'Aparecen las señales'), ('1.ª semana', 'Sabés que es él')),
  campos=campos(('La señal de los ojos', 'lo que pasa %s la primera vez que %s' % (O('en su mirada'), O('te habla'))),
                ('El número que se repite', 'vas a empezar a ver el %s en %s' % (O('11:11'), O('todos lados'))),
                ('La más fuerte', 'la que sentís %s' % O('en el pecho, antes de que diga tu nombre'))),
  frases=['Las 7 señales ya están anotadas…', 'Con el test para saber si es él…', 'Solo falta agregarlo.'],
  argumento=P('A veces llega callado, medio frío, y parece uno más. Si no sabés qué mirar, lo tratás como a cualquiera y se va.',
              'Pero hay siete señales que aparecen siempre. <b>Saberlas es la diferencia entre reconocerlo y dejarlo pasar</b>.'),
  si='Sí, quiero reconocerlo cuando aparezca',
  incluye=incluye(('Las 7 señales', 'Una en los ojos, un número, un sueño antes del encuentro y la del pecho, entre otras.'),
                  ('Las primeras semanas', 'Qué hacer y qué no, para no asustarlo.'),
                  ('El test', 'Para saber si es él o es otro más.')),
  remate='Te llega en PDF al mail, junto con tu retrato.',
  cita='Tener su cara te dice quién es.<br>Las señales te dicen cuándo es.',
  mark='reconocerlo a tiempo',
  pd='Es la última pantalla, te lo prometo. Se suma a tu retrato en el mismo mail, sin volver a poner la tarjeta.',
  tachado='$39.990', no='No, gracias, ir a mi retrato'),
}

for n, u in UP.items():
    d = dict(u); d['frases'] = json.dumps(u['frases'], ensure_ascii=False)
    h = CSS + (HTML % d)
    assert h.count('data-pp-accept') == 2 and h.count('data-pp-decline') == 1 and h.count('{price}') == 1
    open(os.path.join(OUT, f'UP{n}.html'), 'w').write(h)
    print(f'UP{n}.html', len(h))
