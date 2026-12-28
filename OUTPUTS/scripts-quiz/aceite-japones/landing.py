import base64,io,re
from PIL import Image
B='/Users/santiagoseara/Desktop/aceite-japones'
o=open(f'{B}/.taller/ref/frag.html').read()
css=re.findall(r'(?s)<style>(.*?)</style>',o)[0].replace('/* Calco de la landing de Óleo Asiático Caseiro (Brasil), traducida. */','')
def im(n,w,q=78,crop=None):
    m=Image.open(f'{B}/imagenes/{n}.jpg').convert('RGB')
    if crop:
        W,H=m.size;m=m.crop((int(W*.135),int(H*.105),int(W*.855),int(H*.89)))
    m.thumbnail((w,3000));b=io.BytesIO();m.save(b,'WEBP',quality=q);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),m.size
EMB='<iframe id="panda-bb2f7ba1-761b-4b04-a441-428a6cffd68b" src="https://player-vz-c3e8527f-c25.tv.pandavideo.com/embed/?v=bb2f7ba1-761b-4b04-a441-428a6cffd68b" style="border:none;position:absolute;top:0;left:0;" allow="accelerometer;gyroscope;autoplay;encrypted-media;picture-in-picture" allowfullscreen=true width="100%" height="100%" fetchpriority="high"></iframe>'
S=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
CAN=S('<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>');ESC=S('<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>');MAIL=S('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>');OK=S('<path d="M5 12.500l4.500 4.500L19 7.500"/>').replace('stroke-width="2"','stroke-width="3"')
AV='<p class="aviso">📱 Guía digital: te llega por correo electrónico. No se envía nada a domicilio.</p>'
def boton(t,s,a,b): return f'<div class="cta-bloco"><a class="cta" href="/checkout">{t}<small>{s}</small></a>{AV}<div class="cta-selos"><span>{a}</span><span>{b}</span></div></div>'
IT=[('c1','','El test de tu raíz','Siete preguntas para ver si lo tuyo se parece a una caída común o a la caída invisible, y cuándo conviene consultar.'),
('c2','','La receta del aceite + lista de compras','Medida por medida, con ingredientes económicos del mercado y de la tienda naturista.'),
('c3','','El ritmo «ichi, ni, san» + calendario de las noches','El masaje explicado con dibujos, zona por zona. Dos noches por semana, 10 minutos, en tu baño.'),
('c4','','Los hábitos que mantienen la puerta cerrada','Diez costumbres simples para acompañar el ritual y seguir después de las 12 noches.'),
('b1','Regalo 1','La lámina «Ichi, Ni, San»','El ritmo de la abuela Hana en una sola hoja, para tener en el baño.'),
('b2','Regalo 2','El shampoo casero de la abuela','La receta suave para retirar el aceite por la mañana, sin que el cabello quede pesado.'),
('b3','Regalo 3','Peinados de transición','Siete peinados con volumen arriba, en cinco minutos, para los días de espera.'),
('b4','Regalo 4','La consulta preparada','Qué análisis conversar y qué preguntar, para salir del consultorio con respuestas.'),
('c5','Incluido','Las dudas más comunes + soporte por correo','«¿Y si tengo el cabello graso?», «¿y si está teñido?»: respondidas una por una.'),
('b5','Incluido','Planner de las 12 noches','Para pegar en el espejo y anotar cada noche, las vueltas de la liga y la foto de la coronilla.')]
items=''
for k,t,a,b in IT:
    s,(w,h)=im(k,220,76,1);items+=f'<div class="item"><img class="capa" src="{s}" alt="{a}" width="{w}" height="{h}" loading="lazy"><div>'+(f'<span class="tag-bonus">{t}</span>' if t else '')+f'<h3>{a}</h3><p>{b}</p></div></div>\n'
BE=[('Cierra, calma y despierta:','trabaja en tres tiempos en la raíz, donde pasa la caída invisible.'),('Listo en menos de 10 minutos,','con ingredientes económicos que consigues cerca de tu casa.'),('Solo dos noches por semana:','el aceite se queda contigo mientras descansas.'),('Para cabello lacio, rizado, teñido o natural,','tengas 25 o 70 años.'),('Pago único:','no tienes que volver a comprarlo el mes que viene. El acceso es tuyo.'),('Total discreción:','nadie ve una bolsa con romero y semillas y se imagina para qué es.')]
be=''.join(f'<div class="beneficio"><span class="check">{OK}</span><div><strong>{a}</strong> {b}</div></div>' for a,b in BE)
MI=[('1','La primera semana','El desagüe. Que se caigan entre 50 y 100 cabellos por día es normal. Aprendes a contarlos sin asustarte.'),('2','Las 12 noches','El hábito. A esta altura lo más probable es que todavía no veas cabello nuevo, y es normal: crece alrededor de un centímetro por mes.'),('3','Los meses que siguen','La línea de la frente, las vueltas de la liga y la foto de tu coronilla, siempre con la misma luz.')]
mi=''.join(f'<div class="mira"><b>{n}</b><div><h3>{a}</h3><p>{b}</p></div></div>' for n,a,b in MI)
hero,(hw,hh)=im('hero',760,82)
H=f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Aceite Japonés Casero · El ritual de la raíz despierta</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>{css}
h1,h2,h3{{font-weight:700}} .item h3{{font-weight:600}}
.capa{{height:auto}} .capa-hero{{height:auto;max-width:420px}}
.aviso{{max-width:520px;margin:12px auto 0;font-size:13.5px;line-height:1.45;color:var(--cafe-suave)}}
#cta-arriba{{display:none;background:var(--creme)}} #cta-arriba .cta-bloco{{padding:18px 0 14px}}
.mira{{display:flex;gap:14px;background:#fff;border:1px solid var(--bege);border-radius:var(--raio);padding:16px 18px}} .mira b{{flex:0 0 34px;height:34px;border-radius:50%;background:var(--madeira);color:#fff;text-align:center;line-height:34px}} .mira h3{{font-size:16px}} .mira p{{font-size:14.5px;color:var(--cafe-suave)}}
.preco-card .aviso{{color:var(--bege)}} .garantia{{margin-top:26px}} .garantia a,footer a{{color:var(--madeira)}}
</style>
</head>
<body>
<header class="f1">
<h1><span class="dor">¿Se te cae el cabello?</span> Haz esto <span class="grifo">por la noche</span></h1>
<p>–&nbsp;1 ritual casero de <strong>10&nbsp;minutos</strong>, dos noches por semana, en tu&nbsp;baño&nbsp;–</p>
</header>
<!-- PRIMER BOTÓN: aparece cuando el video dice el precio -->
<div id="cta-arriba"><div class="container">{boton('Quiero mi acceso ahora','US$ 17,99 · Pago único',CAN+'Pago seguro',ESC+'Garantía de 42 días')}</div></div>
<div class="vsl-wrap"><div class="vsl" id="vsl">{EMB}</div></div>
<main id="landing">
<div class="container"><div class="topo" style="padding-top:34px">
<span class="etiqueta">Condición de lanzamiento</span>
<h1>Aceite Japonés Casero</h1>
<p>El paso a paso del ritual de la raíz despierta, directo del cuaderno de la abuela Hana.</p>
<img class="capa-hero" src="{hero}" alt="Aceite Japonés Casero, planner y cuatro regalos" width="{hw}" height="{hh}">
</div></div>
<section><div class="container">
<span class="etiqueta">Lo que incluye</span>
<h2>Todo lo que recibes hoy</h2>
<p class="sub">Una guía paso a paso para abrir en el teléfono y empezar esta misma noche.</p>
<div class="lista">
{items}</div></div></section>
<section class="fundo-bege"><div class="container">
<span class="etiqueta">Por qué es diferente</span>
<h2>No es un shampoo, ni un medicamento, ni otro aceite para las puntas</h2>
<p class="sub">El ritual cuida la raíz, la fábrica donde se hace cada cabello.</p>
<div class="beneficios">{be}</div>
<div class="garantia"><div class="selo"><b>42</b><span>días de<br>garantía</span></div><div>
<h3>La garantía de las 12 noches: 42 días o te devolvemos tu dinero</h3>
<p>Haces el ritual y marcas tu planner. Si no notas ninguna diferencia, nos escribes dentro de los 42 días, nos muestras el planner completo y te devolvemos todo tu dinero. La consulta preparada te la quedas igual.</p>
</div></div></div></section>
<section><div class="container">
<div class="preco-card">
<p class="ref">Un acompañamiento en persona cuesta cientos de dólares.<br>Un implante capilar, miles.</p>
<p class="preco-por">Hoy, todo por solo</p>
<p class="preco-valor"><sup>US$</sup>17,99</p>
<p class="aviso">📲 Guía digital con la receta para prepararlo en casa: la recibes por correo apenas se confirma el pago.</p>
<p class="preco-nota">Repartido en las 12 noches, es un dólar y medio por noche. Menos que un café.</p>
</div>
{boton('Aprovechar por US$ 17,99','Pago único · Acceso para siempre',CAN+'Pago seguro con tarjeta',MAIL+'Acceso por correo')}
</div></section>
<section class="fundo-bege"><div class="container">
<span class="etiqueta">Para que sepas qué esperar</span>
<h2>Qué vas a ir mirando</h2>
<p class="sub">Cada cabeza tiene su ritmo, y la constancia es la que manda.</p>
<div class="lista">{mi}</div>
<!-- TESTIMONIOS: acá van las capturas reales de clientas cuando existan -->
</div></section>
<section><div class="container">
<h2>Donde queda raíz, queda camino</h2>
<p class="sub">Ya tienes la llave: el cuaderno, el aceite, el ritmo y las 12 noches. Solo falta que alguien la gire.</p>
{boton('Sí, quiero empezar hoy','US$ 17,99 · Garantía de 42 días',CAN+'Pago seguro',ESC+'42 días de garantía')}
</div></section>
<footer>
Aceite Japonés Casero<br>
Este producto es una guía digital de cuidado cosmético y de hábitos. No reemplaza el diagnóstico ni el tratamiento de un profesional de la salud. Los resultados varían de una persona a otra. Emiko y las historias del video son personajes; las imágenes y las voces fueron creadas con inteligencia artificial.<br>
<a href="/policies/terms">Términos y condiciones</a> · <a href="/policies/privacy">Privacidad</a>
</footer>
</main>
<script>
// Debajo del video no se ve nada hasta que el VSL dice el precio
var SEG_OFERTA = 1055;   // 17:35 «…cuesta hoy diecisiete dólares con noventa y nueve»
(function(){{
  var lp=document.getElementById('landing'),ab=false,api=false,K='ajn_of',K0='ajn_0';
  function get(k){{try{{return localStorage.getItem(k)}}catch(e){{return null}}}}
  function set(k,v){{try{{localStorage.setItem(k,v)}}catch(e){{}}}}
  function abrir(){{ if(ab) return; ab=true; document.getElementById('cta-arriba').style.display='block'; lp.style.display='block'; requestAnimationFrame(function(){{lp.classList.add('visible')}}); }}
  // los UTM de la página viajan al checkout
  document.querySelectorAll('a[href="/checkout"]').forEach(function(a){{ if(location.search) a.href='/checkout'+location.search.replace(/([?&])preview(=[^&]*)?&?/,'$1').replace(/[?&]$/,''); }});
  if(/[?&]preview\\b/.test(location.search)||get(K)==='1'){{ abrir(); return; }}   // ?preview = ver sin esperar
  window.addEventListener('message',function(ev){{
    if(!/pandavideo\\./.test(ev.origin||'')) return;
    var e=ev.data; if(!e||typeof e!=='object') return;
    if(e.message==='panda_timeupdate'&&!e.isMutedIndicator){{ api=true; if(e.currentTime>=SEG_OFERTA){{ set(K,'1'); abrir(); }} }}
  }});
  // respaldo: si el reproductor no informa el tiempo, cuenta desde que entró
  var t0=+get(K0)||0; if(!t0){{ t0=Date.now(); set(K0,t0); }}
  setInterval(function(){{ if(!api&&!ab&&(Date.now()-t0)/1000>=SEG_OFERTA+60) abrir(); }},2000);
}})();
</script>
</body>
</html>'''
open(f'{B}/landing/index.html','w').write(H);print(len(H)//1000,'KB')
