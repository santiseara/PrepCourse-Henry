"""Textos y reglas de los pospagos de preguntas (1, 2 y 3). La marca d.ok[n] la deja el botón «Sí» del pospago o de su rebaja."""
E1='''var x=(Array.isArray(d.x)?d.x:[]).filter(function(k){return Q[k]});if(!x.length)x=['siente','seguir'];
if(d.n)document.getElementById('tp1').textContent='Listo, '+d.n+', ya tengo tus dos preguntas. 💜';'''
# saca las que ya usó; si aceptó la anterior, la nombra por número
E2='''var ok=d.ok||{},us=[].concat(ok[1]?d.t:[],ok[2]&&N>2?d.t4:[]),ya=[d.q,d.r].concat(d.x||[]),sola=ya.indexOf('nuevo')>=0,dx=Array.isArray(d.x)?d.x:[],x=(N>2?(sola?['lista','conozco','repito']:['vida','oculta','piensa','repito']).concat(dx):dx.concat(sola?['conozco','lista','repito']:['piensa','oculta','vida','repito'])).filter(function(k){return Q[k]&&us.indexOf(k)<0&&k!=d.q&&k!=d.r}).slice(0,3);
var todas=ok[1]&&(N<3||ok[2]),$=function(i){return document.getElementById(i)};
if(todas){$('tpk').textContent='Tu '+ORD+' pregunta';$('tpb').textContent='Sí, abrí mi '+ORD+' pregunta'}
if(d.n)$('tp1').textContent=d.n+', '+$('tp1').textContent.charAt(0).toLowerCase()+$('tp1').textContent.slice(1);'''
C='<div class="ca n">?</div>'; F='<div class="ca a">✓<br>Abierta</div>'
P={1:dict(OK='✓ Tus 2 preguntas ya están confirmadas',L1='Listo, ya tengo tus dos preguntas. 💜',L2='Pero antes de levantar la mesa… <b>quedó una pregunta sin abrir.</b>',ROT='Tu tercera pregunta',
 FILA='<div class="ca a">✓<br>Pregunta 1</div><div class="ca a">✓<br>Pregunta 2</div>'+C,L3='Las cartas todavía están mezcladas con tu energía. Si querés, elegí cuál abrimos:',LLEGA='Te llega junto con las otras dos',SI='Sí, abrí mi tercera pregunta',NO='No, gracias. Me quedo con mis 2 preguntas',clave='t',elegir=E1),
2:dict(OK='✓ Tu lectura ya está confirmada',L1='No levanté la mesa todavía. 🌙',L2='Una respuesta casi siempre trae otra duda. <b>Y hay una que todavía no me preguntaste.</b>',ROT='Una pregunta más',
 FILA=F+C+F,L3='¿Cuál es la que más te da vueltas de noche? Tocala y armo la tirada:',LLEGA='Te llega a tu mail, con su propio link',SI='Sí, abrí esta pregunta',NO='No, gracias. Sigo con lo que ya tengo',clave='t4',elegir="var N=2,ORD='cuarta';\n"+E2),
3:dict(OK='✓ Tu lectura sigue abierta',L1='Es la última pregunta que te ofrezco en esta mesa. 🔮',L2='Después junto las cartas. <b>Mirá cuál te vas a quedar con ganas de saber.</b>',ROT='Tu última pregunta',
 FILA=F+F+C,L3='Elegí la que no te querés guardar:',LLEGA='Te llega a tu mail, con su propio link',SI='Sí, abrí mi última pregunta',NO='No, gracias. Prefiero quedarme con la duda',clave='t5',elegir="var N=3,ORD='quinta';\n"+E2)}
# UP4
P4=dict(OK='✓ Tus respuestas ya están confirmadas',L1='Junté las cartas para guardarlas… y di vuelta el mazo. 🃏',L2='Abajo de todo hay una carta que nadie eligió. <b>Es la que habla de lo que no preguntaste.</b>',L3='En el tarot se la llama <b>la carta del fondo</b>: lo que está debajo de toda la lectura y todavía no se ve.')
