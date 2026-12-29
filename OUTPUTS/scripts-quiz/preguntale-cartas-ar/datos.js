/* Preguntas, cartas y textos. Compartido por el chat y el pospago. */
var Q={
ex:{t:'¿Va a volver mi ex?',e:'🔄',c:'La Rueda de la Fortuna',i:'rueda',
 h:'Salió **La Rueda de la Fortuna**. Es la carta de las idas y vueltas: lo de ustedes todavía se está moviendo, no quedó quieto. Para qué lado gira lo dicen las dos cartas que siguen tapadas.',
 f:['Si hay movimiento de su lado, o silencio','Qué te conviene hacer mientras tanto']},
siente:{t:'¿Qué siente de verdad por mí?',e:'💗',c:'Los Enamorados',i:'enamorados',
 h:'Salieron **Los Enamorados**. Hay un lazo a la vista y también una elección sin hacer. Qué siente, y por qué no lo dice, está en las dos cartas que siguen tapadas.',
 f:['Lo que muestra y lo que se guarda','Por qué no te lo dice de frente']},
durar:{t:'¿Lo nuestro va a durar?',e:'💍',c:'El Sol',i:'sol',
 h:'Salió **El Sol**. Es una carta cálida: habla de algo que tiene con qué crecer si se dicen las cosas con claridad. Qué lo sostiene, y qué lo frena, está en las dos cartas que siguen tapadas.',
 f:['Qué los une y qué los desgasta','Lo que necesita la pareja para crecer']},
otra:{t:'¿Hay otra persona en su vida?',e:'👀',c:'La Luna',i:'luna',
 h:'Salió **La Luna**. No dice que sí ni que no: es la carta de lo que todavía no se ve claro. Qué hay detrás de esa duda lo muestran las dos cartas que siguen tapadas.',
 f:['Qué dicen las cartas sobre esa duda','Qué charla te puede dar claridad']},
nuevo:{t:'¿Cuándo voy a conocer a alguien?',e:'✨',c:'La Estrella',i:'estrella',
 h:'Salió **La Estrella**. Es la carta de la esperanza que vuelve: hay lugar para alguien nuevo. Cómo llega, y cómo te vas a dar cuenta, está en las dos cartas que siguen tapadas.',
 f:['Qué energía se está acercando','Qué tenés que soltar para darle lugar']},
seguir:{t:'¿Lo sigo esperando o suelto?',e:'⏳',c:'El Colgado',i:'colgado',
 h:'Salió **El Colgado**. Es la carta de la pausa: venís sosteniendo una espera, y se nota. Si esa espera tiene sentido o ya cumplió su tiempo, lo dicen las dos cartas que siguen tapadas.',
 f:['Qué ganás y qué perdés si esperás','La señal para saber cuándo soltar']}
};
function rico(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\*\*(.+?)\*\*/g,'<b>$1</b>')}
