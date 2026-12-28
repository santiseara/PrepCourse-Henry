import re
s=open('/Users/santiagoseara/Desktop/jericho-protocol-en/.taller/checkout/abajo.html').read()
css=re.search(r'(?s)<style>.*?</style>',s).group(0)
for a,b in [('#3E4A2B','#1E3B2A'),('#B8892B','#D9A43A'),('#4a5733','#2d5740'),('#232a17','#14281c'),('#16a34a','#4E9A1E')]: css=css.replace(a,b)
TIC='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#4E9A1E" stroke-width="2.4"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>'
li=lambda t:f'<li>{TIC}<span>{t}</span></li>'
paso=lambda n,a,b:f'<div class="paso"><div class="num">{n}</div><div><b>{a}</b><p>{b}</p></div></div>'
FAQ=[('¿Tengo que pagar algo más después?','No. Es un solo pago. No hay suscripción ni renovación automática: el acceso es tuyo.'),
('¿Me llega un frasco a mi casa?','No. Es una guía digital con la receta y el ritual para prepararlo en tu cocina. Te llega por correo apenas se confirma el pago.'),
('¿Qué necesito comprar?','Hierbas secas y aceites sencillos: romero, ortiga, té verde, ginseng, aceite de semilla de calabaza y un aceite base. La lista completa está adentro, con reemplazos.'),
('¿Cuánto tiempo me lleva?','El aceite se prepara en menos de 10 minutos y alcanza para seis noches. El ritual lleva 10 minutos, dos noches por semana.'),
('¿Es para mí si hago un tratamiento médico?','No dejes tu tratamiento. Pregúntale a tu médico si puedes sumar el aceite. Si la caída es repentina, en parches, o hay dolor o heridas, consulta primero.'),
('¿Cómo funciona la garantía de 42 días?','Haces las 12 noches y marcas tu planner. Si no notas ninguna diferencia, respondes el correo de tu compra dentro de los 42 días con el planner completo y te devolvemos el 100 %.'),
('¿Es seguro pagar aquí?','Sí. El pago se procesa con conexión cifrada. Nosotros nunca vemos los datos de tu tarjeta.')]
h=f'''{css}
<div class="uix" id="uix">
<ul class="tic">{li('<b>Un solo pago.</b> Sin suscripción y sin cobros automáticos después.')}{li('<b>Garantía de 42 días:</b> la garantía de las 12 noches.')}{li('<b>Guía digital:</b> te llega por correo. No se envía nada a domicilio.')}</ul>
<h3>Qué pasa después de pagar</h3>
<div class="pasos">{paso(1,'Te llega un correo con tu acceso','Abres la aplicación del ritual en tu teléfono. No hay nada que instalar.')}{paso(2,'Hoy haces el test y la lista de compras','Siete preguntas y una lista corta. Mucho de eso quizás ya lo tienes en casa.')}{paso(3,'Empiezas tu primer ichi, ni, san','La aplicación te lleva zona por zona, y marcas cada una de las 12 noches.')}</div>
<h3>Preguntas antes de pagar</h3>
<div class="faq">{''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in FAQ)}</div>
<div class="gar"><div><div class="k">— ACEITE JAPONÉS CASERO</div><h4>La garantía de <em>las 12 noches</em></h4><p>Haces el ritual y marcas tu planner. Si no notas ninguna diferencia, te devolvemos todo.</p><span class="rc">42 DÍAS</span></div><div class="sello"><small>GARANTÍA</small><strong>100%</strong><span>42 DÍAS</span></div></div>
</div>
'''
j=re.search(r'(?s)<div id="jx".*?</div></div></div>',s).group(0)
for a,b in [('Close','Cerrar'),('FOR YOUR ORDER TODAY','PARA TU COMPRA DE HOY'),('10% OFF</strong>','10 % OFF</strong>'),('Still thinking it over?','¿Lo estás pensando?'),('Take 10% off The Jericho Protocol. Same program, same 3 gifts, same 30-day guarantee.','Llévate el Aceite Japonés Casero con 10 % de descuento. La misma guía, los mismos regalos y la misma garantía de 42 días.'),('US$ 19.90','US$ 17,99'),('US$ 17.91','US$ 16,19'),('APPLY MY 10% OFF','APLICAR MI 10 %'),("No thanks, I'll pay the full price",'No, gracias. Sigo con el precio completo')]:
    assert a in j,a; j=j.replace(a,b)
js=re.search(r'(?s)<script>.*</script>',s).group(0)
js=re.sub(r"\.cot-product-thumb\{content:.*?background:none!important\}",'',js,flags=re.S)
js=js.replace('JERICHO10','EMIKO10').replace('Full Program + 3 Gifts','Guía + planner + 4 regalos').replace('/get instant access/i','/acceder|acceso|pagar|comprar/i')
assert 'svg' not in js
open('checkout/abajo.html','w').write(h+j+js); print(len(h+j+js))
