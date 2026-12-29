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
/* año del que habla la lectura: desde julio, el que viene */
var ANIO=(function(){var h=new Date();return h.getFullYear()+(h.getMonth()>5?1:0)})();
/* ejemplo de respuesta del chat: [frase a la vista, tapado del año, título 2, tapado 2, tapado de la semana] */
var EJ={
ex:['Esa historia todavía no se cerró. Algo quedó sin decir.','un acercamiento, si antes hablan de lo que pasó','Lo que no te está diciendo','que todavía piensa en la última charla','no escribirle de noche y esperar tres días'],
siente:['Le pasan cosas con vos. Lo que le falta es animarse.','una charla donde por fin lo dice de frente','Lo que no te está diciendo','que tiene miedo de que le digas que no','hacerle una sola pregunta, cara a cara'],
durar:['Hay cariño de los dos lados. Y hay algo que se repite.','una decisión importante que toman juntos','Lo que no te está diciendo','que hay algo que le molesta y se lo guarda','una noche sin teléfonos y una charla corta'],
otra:['Tu intuición no apareció de la nada. Hay algo sin hablar.','una verdad que aparece sin que la busques','Lo que no te está diciendo','que hace semanas esquiva una conversación','decirle lo que sentís antes de revisar nada'],
nuevo:['Se está moviendo algo nuevo. Pero primero hay que hacerle lugar.','un encuentro con alguien que ya te cruzaste','Lo que todavía te ata','una comparación que hacés sin darte cuenta','decir que sí a esa salida que venís pateando'],
seguir:['Esta espera ya te está mostrando algo.','dejar de esperar, y no como te imaginás','Lo que no te está diciendo','que sabe que lo estás esperando','ponerte una fecha y no contársela a nadie']};
