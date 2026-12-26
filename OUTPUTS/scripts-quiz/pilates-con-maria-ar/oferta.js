  function offerPage() {
    var wrap = el("div");
    wrap.appendChild(el("div", "header offer-brand", '<img class="brand-img" src="'+img("logo")+'" alt="Pilates con María">'));
    var page = el("div", "offer");
    page.innerHTML = '<h1>¡Tu plan de Pilates<br>con María está listo!</h1><p class="muted text-center" style="font-size:15px;margin-top:.6rem">Mirá este video de la Maestra Caro para entender cómo funciona 👇</p>';
    page.appendChild(vslPlayer());
    var rest = el("div"); rest.style.display = "none"; page.appendChild(rest);

    var topo = el("section", "section"); topo.style.marginTop = "1.25rem";
    topo.appendChild(priceCard()); topo.appendChild(ctaButton()); topo.appendChild(seguro()); rest.appendChild(topo);

    var cel = el("section", "section faixa");
    cel.appendChild(titulo("Lo que te llega al celular", "El acceso te llega al mail. Lo abrís, y el Día 1 ya te está esperando.", "La aplicación"));
    var telas = el("div", "telas");
    [["app1","Tus 33 días"],["app2","Ejercicios + Rosario guiado"],["app3","Cada día completado"],["app4","Plan de alimentación"]].forEach(function(t){
      telas.appendChild(el("figure", null, '<div class="tel"><img src="'+img(t[0])+'" alt="'+t[1]+'"></div><figcaption>'+t[1]+'</figcaption>'));
    });
    cel.appendChild(telas);
    var card = el("div", "card"); card.style.marginTop = "1.25rem";
    var ul = el("ul", "benefits");
    OFERTA.beneficios.forEach(function(b){ ul.appendChild(el("li", null, '<span class="tic">✓</span><p><b>'+b[0]+'.</b> '+b[1]+'</p>')); });
    card.appendChild(ul); cel.appendChild(card); rest.appendChild(cel);

    var bon = el("section", "section");
    bon.appendChild(titulo("Y además, 3 regalos", "Para los días en que no te alcanza el tiempo.", "Incluidos"));
    OFERTA.bonus.forEach(function(b,i){ bon.appendChild(el("div", "presente", '<div class="fondo"><img src="'+b[2]+'" alt="'+b[0]+'"></div><div class="corpo"><span class="tag">🎁 REGALO '+(i+1)+'</span><h3>'+b[0]+'</h3><p class="muted small" style="margin-top:.3rem">'+b[1]+'</p></div>')); });
    bon.appendChild(ctaButton()); rest.appendChild(bon);

    var dias = el("section", "section faixa");
    dias.appendChild(titulo("Qué buscamos en 33 días", "Cada cuerpo tiene su tiempo. Éste es el camino que te propone el plan.", "Semana por semana"));
    var linha = el("div", "card"); linha.style.marginTop = "1rem";
    [["Semana 1","Que la espalda deje de quejarse y que descanses mejor."],["Semana 2","Que la panza se deshinche y que ese pantalón olvidado en el placard vuelva a cerrar."],["Día 33","Pasar por el espejo, frenar, y volver a reconocerte."]].forEach(function(s,i){
      linha.appendChild(el("div", "paso", '<span>'+s[0]+'</span><p>'+s[1]+'</p>'));
    });
    dias.appendChild(linha);
    dias.appendChild(el("p", "text-center", "📅 Si empezás hoy, tu Día 33 es el <b>" + metaExtenso() + "</b>.")); rest.appendChild(dias);

    var conta = el("section", "section");
    conta.appendChild(titulo("Hablemos de plata, sin vueltas", null, "Qué recibís"));
    var tab = el("div", "card"); tab.style.marginTop = "1rem";
    tab.innerHTML = [["33 clases de pilates guiadas","$235.000"],["Rosario guiado + 33 oraciones","$93.000"],["Plan de alimentación","$69.000"],["Ayuda por el chat","$46.000"],["3 regalos","$28.000"]].map(function(r){ return '<div class="fila"><span>'+r[0]+'</span><b>'+r[1]+'</b></div>'; }).join("") +
      '<div class="fila total"><b>Total</b><b><s>'+CONFIG.precioTotal+'</s></b></div>' +
      '<div class="hoy"><p>Hoy, para vos que llegaste hasta acá:</p><p class="price-now">'+CONFIG.precioFinal+'</p><p>Un solo pago. Tuyo para siempre.</p></div>';
    conta.appendChild(tab); conta.appendChild(ctaButton()); conta.appendChild(seguro()); rest.appendChild(conta);

    var gar = el("section", "section faixa text-center");
    gar.innerHTML = '<img src="'+img("garantia")+'" alt="Sello de 30 días de garantía" style="width:9rem;margin:0 auto"><div class="sec-tit" style="margin-top:1rem"><span class="kick">Garantía de 30 días</span><h2>¿Y si no te funciona?</h2><div class="linha"></div></div><p class="muted" style="margin-top:.5rem">Entonces no pagás. Hacé los entrenamientos y rezá con la Maestra Caro durante 30 días. Si no estás conforme, mandás un mensaje dentro de ese plazo y te devolvemos hasta el último peso. Sin preguntas. Sin mala cara.</p><p style="font-weight:700;margin-top:.6rem">El riesgo es todo nuestro.</p>';
    rest.appendChild(gar);

    var conv = el("section", "section text-center");
    conv.innerHTML = '<div class="sec-tit"><h2>Los próximos 33 días van a pasar igual</h2><div class="linha"></div></div><p class="muted" style="margin-top:.5rem">La única pregunta es si van a pasar con vos cuidando tu cuerpo… o esperando el próximo lunes.</p>';
    conv.appendChild(ctaButton(null, "Quiero mi Día 1")); conv.appendChild(seguro()); rest.appendChild(conv);

    var faqSec = el("section", "section"); faqSec.appendChild(titulo("Preguntas frecuentes"));
    OFERTA.faq.forEach(function(f){ faqSec.appendChild(el("details", "card", "<summary>"+f[0]+'</summary><p class="muted" style="margin-top:.6rem">'+f[1]+"</p>")); });
    faqSec.appendChild(ctaButton()); faqSec.appendChild(seguro()); rest.appendChild(faqSec);
    wrap.appendChild(page); wrap.appendChild(footer());

    var abierto = false;
    function abrir(){ if(abierto) return; abierto = true; rest.style.display = "block"; }
    var lim = CONFIG.segundosParaLiberarOferta || 0;
    if(!lim) abrir(); else {
      /* se abre cuando el video llega al precio; si el reproductor no avisa, por reloj */
      var avisa = false;
      window.addEventListener("message", function(e){ var d = e.data; if(d && typeof d === "object" && d.message === "panda_timeupdate"){ avisa = true; if(Number(d.currentTime) >= lim) abrir(); } });
      window.setTimeout(function(){ if(!avisa) abrir(); }, (lim + 8) * 1000);
    }
    return wrap;
  }
