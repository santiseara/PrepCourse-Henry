/* Textos propios. [N]=signo, {o|a|e}=género de quien lee, [el]/[El]/[su]/[Su]/[lo] = la otra persona */
const CARTAS={
"Los Enamorados":["VI","Elegir con el corazón",`**Te salió Los Enamorados.**

Todos creen que es la carta del romance. Es la carta de la **decisión**.

Aparece cuando hay dos caminos sobre la mesa: uno conocido, que no te hace temblar, y otro que te mueve el piso.

==Lo tibio ya no te alcanza. Y eso no es ser exigente.==

La otra cara: a veces decís "soy prudente" y en realidad es miedo con buenos modales. Fijate cuál de los dos habla cuando te frenás.`],
"La Estrella":["XVII","Volver a creer",`**Te salió La Estrella.**

En el mazo viene justo después de La Torre, la carta de lo que se cae. No es casualidad: **La Estrella sale cuando lo difícil ya pasó.**

Hiciste un trabajo enorme y casi no se lo contaste a nadie.

==Lo tuyo no llega tarde. Llega cuando hay lugar.==

La otra cara: te acostumbraste tanto a arreglártelas sin ayuda que, cuando alguien se ofrece, decís "no hace falta". Probá decir que sí una vez.`],
"El Sol":["XIX","Alegría sin vueltas",`**Te salió El Sol.**

Es la carta más clara del mazo. No tiene letra chica: habla de un amor **liviano**, de esos en los que no hay que descifrar mensajes.

Alguien que se ríe con vos en la cocina. Así de simple.

==Quien viene no quiere tu versión prolija. Quiere la de entrecasa.==

La otra cara: El Sol no puede alumbrar a quien se esconde. ¿Cuántas veces bajaste la voz para no molestar?`],
"La Luna":["XVIII","Tu intuición",`**Te salió La Luna.**

La carta de las dos de la mañana. De lo que pensás cuando ya no hay ruido.

Hay algo que **ya sabés** y al que le venís buscando una explicación más cómoda.

==Tu percepción anda bien. Lo que cansa es discutirle.==

La otra cara: no todo lo que da miedo es una señal. En tu lectura separamos una cosa de la otra.`],
"La Emperatriz":["III","Dar y recibir",`**Te salió La Emperatriz.**

La carta de quienes hacen crecer lo que tocan: una planta, una casa, una amistad.

Te acordás de los cumpleaños. Preguntás cómo salió el estudio. Siempre alcanza un plato más.

==¿Y a vos, quién te pregunta?==

La otra cara: dar te sale solo; recibir te incomoda. El amor que muestra esta carta te va a pedir justamente eso: que te dejes cuidar.`],
"La Fuerza":["VIII","Calma que sostiene",`**Te salió La Fuerza.**

En el dibujo no hay una pelea. Hay una mano apoyada, tranquila, sobre un león.

**Esa sos vos cuando todo se complica**: quien mantiene la calma por los demás.

==Aguantar no es lo mismo que estar bien.==

La otra cara: como podés con todo, nadie te pregunta si querés. Tu persona se va a dar cuenta antes de que lo digas.`],
"La Rueda":["X","Cambio de etapa",`**Te salió La Rueda de la Fortuna.**

Algo que estaba trabado empieza a moverse. No porque hayas empujado más fuerte: porque **cambió el momento**.

Vas a notarlo en cosas chicas. Un plan que se cae y otro que aparece.

==Lo que parecía un desvío era el camino.==

La otra cara: la rueda gira igual, pero hay que estar a bordo. Este no es mes para decir "otro día vemos".`],
"El Mago":["I","Dar el primer paso",`**Te salió El Mago.**

Tiene todo lo que necesita arriba de la mesa. Lo único que falta es que **empiece**.

Esta carta sale cuando alguien espera una señal y la señal es que ya puede moverse.

==No te falta nada. Te falta permiso, y ese te lo das vos.==

La otra cara: tenés facilidad para armar historias en la cabeza. Algunas todavía no pasaron.`],
"La Sacerdotisa":["II","Lo que no decís",`**Te salió La Sacerdotisa.**

Guarda un libro a medio cerrar. **Vos también**: hay algo que no le contaste a nadie, y no es grave, es tuyo.

Leés a la gente en un minuto. Pero cuando te leen a vos, cambiás de tema.

==Quien viene no te va a apurar. Va a esperar que abras vos.==

La otra cara: si no lo decís nunca, el otro no lo adivina. Ni siquiera tu alma gemela.`],
"El Ermitaño":["IX","Tiempo a solas",`**Te salió El Ermitaño.**

No es la carta de la soledad. Es la de quien se apartó un rato **para no volver a equivocarse igual**.

Lleva un farol, no un candado. Hay diferencia.

==Ya aprendiste lo que ese tiempo te vino a enseñar.==

La otra cara: la casa tranquila también puede volverse una excusa. En tu carta, alguien golpea despacito.`],
"El Carro":["VII","Avanzar",`**Te salió El Carro.**

Dos caballos que tiran para lados distintos y una sola persona que los hace ir derecho.

**Una parte tuya quiere enamorarse. La otra quiere que no la molesten.** Las dos tienen razón.

==No hace falta que se pongan de acuerdo. Hace falta que arranques.==

La otra cara: cuando manejás vos, llegás. Pero también está bueno que alguna vez manejen por vos.`],
"El Mundo":["XXI","Cerrar para empezar",`**Te salió El Mundo.**

Es la última carta. **Marca el final de una vuelta entera**, y por eso también es un comienzo.

Hay una historia que ya terminó hace rato. Lo único que falta es dejar de repasarla.

==Cuando algo se cierra bien, no deja un hueco. Deja lugar.==

La otra cara: te cuesta festejar lo que lograste. Hacelo antes de pasar a lo que sigue.`]};
const PROM="**En tu Lectura Completa vas a ver:**";
const CUERPO={
SB:`**Sobre tu ex te voy a hablar claro.**

No soy de decir "volvé". La mayoría de las veces, lo que se extraña no es la persona: es quién eras vos en ese momento.

Pero en tu tirada **esa historia quedó sin punto final**. No digo que siga. Digo que nadie la cerró en voz alta.

Por eso vuelve en una canción, en una esquina, en una fecha.

${PROM}

- ==**Las dos iniciales de tu alma gemela**== (¿son las de [el], o son otras?)
- **Qué vino a enseñarte [el]**, y si eso ya terminó
- **Qué estás guardando** que todavía le hace lugar
- **En qué época del año** se abre la próxima puerta`,
IS:`**Lo que más se nota en tu tirada es el cansancio.**

No de querer. De **adivinar**.

Un día está cerca y parece que sí. Al otro contesta con una palabra, y vos volvés a leer el chat de atrás para adelante.

Para alguien de [N], eso gasta el doble.

La respuesta no está en cuánto tarda en contestarte. Está en lo que hace cuando no hace falta que haga nada.

${PROM}

- ==**Las dos iniciales de tu alma gemela**== (¿son las de [el], o las de alguien que todavía no miraste?)
- **Qué lugar te da [el]** cuando nadie lo ve
- **La pregunta que conviene hacerle**, y cuándo
- **Hasta qué momento** tiene sentido esperar`,
SD:`**Hace rato que esperás, y lo hiciste sin hacer ruido.**

Fuiste a los casamientos. Te alegraste de verdad. Y volviste a tu casa pensando si te habías perdido alguna fila.

No te perdiste nada. En tu tirada hay una persona, y **no aparece lejos**: aparece en un lugar al que ya vas.

Lo que sí hay es algo que hoy te hace mirar para otro lado justo cuando pasa. Viene de antes. Y se puede mover.

${PROM}

- ==**Las dos iniciales de tu alma gemela**==
- **Cómo es**: el carácter, las manos, el gesto raro que [lo] delata
- **En qué clase de lugar** se cruzan, y en qué época
- **Eso que te hace mirar para otro lado**, y cómo aflojarlo`,
IR:`**Hay amor en lo que tienen. Eso está sobre la mesa.**

Y aun así, algunas noches tranquilas aparece una pregunta finita: *¿y si no es?*

No es que algo ande mal. Es que querés **elegir**, no quedarte por costumbre.

La carta no habla de una crisis. Habla de una conversación que vienen dejando para otro día.

${PROM}

- ==**Las dos iniciales de tu alma gemela**== (¿coinciden con las de [el]?)
- **Qué los une de verdad**, debajo de la rutina
- **La conversación pendiente**, y cómo empezarla sin pelea
- **Hacia dónde va lo de ustedes** en los próximos meses`,
OT:`**Lo tuyo no entra en un casillero. Está bien.**

Las historias más importantes casi nunca entran.

En tu tirada no veo confusión: veo **dos cosas ciertas al mismo tiempo**. Y te agotás tratando de que una le gane a la otra.

No hace falta que hoy decidas nada. Hace falta que sepas dónde estás {parado|parada|en este momento}.

${PROM}

- ==**Las dos iniciales de tu alma gemela**==
- **Qué papel juega cada persona** en esta historia
- **Lo que querés de verdad**, sacando lo que esperan los demás
- **El primer paso chico** para salir del mismo lugar`};
const RASGO={Aries:"decís las cosas de frente y después te preguntás si fue demasiado",Tauro:"tardás en abrir la puerta, pero cuando la abrís es en serio",Géminis:"podés hablar de todo menos de lo que más te importa",Cáncer:"te acordás de lo que otros ya olvidaron que dijeron",Leo:"cuidás a todos y te cuesta pedir que te cuiden",Virgo:"ves el detalle que falla y te cargás con arreglarlo",Libra:"decís «me da lo mismo» cuando no te da lo mismo",Escorpio:"lo sentís todo y no se lo decís a nadie",Sagitario:"te reís primero para que no se note cuánto te importa",Capricornio:"hacés como que no necesitás a nadie, y funciona demasiado bien",Acuario:"necesitás aire, y te cuesta explicar que eso no es frialdad",Piscis:"sentís lo ajeno como propio y terminás {cansado|cansada|sin energía} de más"};
const CORTE={
SB:["¿Terminó, o quedó en pausa?","Algunas historias terminan en la agenda y siguen en la cabeza. Voy a mirar **qué quedó sin decir** entre ustedes."],
IS:["Basta de adivinar.","Vivir pendiente de un «en línea» cansa a cualquiera. Tu lectura se va a enfocar en **lo que esa persona hace**, no en lo que promete."],
SD:["¿Por qué tarda tanto?","No es mala suerte. En tu carta aparece **algo puntual que te hace mirar para otro lado**. Vamos a buscarlo."],
IR:["Lo que ya tienen, y lo que sigue.","Un amor se cuida mirándolo de frente. Vamos a ver **qué parte pide atención** y cuál está más fuerte de lo que creés."],
OT:["Te sigo.","Tu historia no tiene que ser simple para tener respuesta. Voy a mirar una sola cosa: **dónde estás hoy**."]};
