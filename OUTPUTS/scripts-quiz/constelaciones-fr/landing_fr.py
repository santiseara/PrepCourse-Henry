import re,json,html,sys,os
sys.path.insert(0,os.path.dirname(__file__)); import datos_fr as D
R=os.path.expanduser('~/Desktop/constelaciones-fr/'); L=R+'landing/'
s=open(R+'.taller/original/original.html',errors='ignore').read()
s=s[s.index('<!doctype html>',10):] ; s=s[:s.index('</html>')+7]
s=re.sub(r'https://cdn\.impultienda\.ar/store-resources/[\w-]+/\d+_','@/',s)
s=re.sub(r'<!--.*?-->\s*','',s,flags=re.S)
T=[
('lang="es-MX"','lang="fr"'),
('Cartas de Constelación Familiar · 250 cartas + Manual del Campo','Cartes de Constellation Familiale · 250 cartes + Manuel du Champ'),
('Mira tu historia familiar sobre la mesa con 250 cartas de constelación familiar. Sin grupo y sin representantes. Cada carta con su página en el Manual del Campo.','Regarde ton histoire familiale sur la table avec 250 cartes de constellation familiale. Sans groupe et sans représentants. Chaque carte a sa page dans le Manuel du Champ.'),
('<b>Precio especial de lanzamiento</b> · Acceso inmediato a tu correo','<b>Prix spécial de lancement</b> · Accès immédiat par e-mail'),
('Tu cupón <b data-cupon-code></b> ya está aplicado: lo verás al pagar','Ton code <b data-cupon-code></b> est déjà appliqué : tu le verras au paiement'),
('📲 Baraja digital · acceso a la app en instantes','📲 Jeu numérique · accès à l’appli en quelques instants'),
('Pon tu historia familiar <em>sobre la mesa</em> con 250 cartas','Pose ton histoire familiale <em>sur la table</em> avec 250 cartes'),
('Para entender por qué se repiten los mismos patrones de pareja, de dinero o de familia, y qué hacer con ellos. Sin grupo ni representantes. Cada carta trae su página en el <b>Manual del Campo</b>.','Pour comprendre pourquoi les mêmes schémas se répètent, en couple, avec l’argent ou en famille, et quoi en faire. Sans groupe ni représentants. Chaque carte a sa page dans le <b>Manuel du Champ</b>.'),
('250 cartas en 5 grupos + Manual del Campo de una página por carta','250 cartes en 5 groupes + le Manuel du Champ, une page par carte'),
('7 tiradas listas, cada una con un ejemplo resuelto','7 tirages prêts à l’emploi, chacun avec un exemple commenté'),
('<b>Digital:</b> recibes tu acceso a la app en instantes. Desde ahí puedes usarlas en el celular o imprimirlas','<b>Numérique :</b> tu reçois ton accès à l’appli en quelques instants. De là, tu les utilises sur ton téléphone ou tu les imprimes'),
('Te ahorras US$ 63 hoy · pago único','Tu économises 63,10 € aujourd’hui · paiement unique'),
('Sí, quiero mis 250 cartas <span class="mas">+ 5 regalos</span><small>Acceso a la app en instantes</small>','Oui, je veux mes 250 cartes <span class="mas">+ 5 cadeaux</span><small>Accès à l’appli en quelques instants</small>'),
('Quiero mis 250 cartas <span class="mas">+ 5 regalos</span>','Je veux mes 250 cartes <span class="mas">+ 5 cadeaux</span>'),
('Las recibes en tu correo en minutos','Tu les reçois par e-mail en quelques minutes'),
('🔒 Pago seguro','🔒 Paiement sécurisé'),('📩 Entrega inmediata','📩 Livraison immédiate'),
('🛡️ Garantía de 14 días','🛡️ Garantie 14 jours'),('🛡️ 14 días de garantía','🛡️ Garantie 14 jours'),
('<span>cartas</span>','<span>cartes</span>'),('<span>grupos</span>','<span>groupes</span>'),('<span>tiradas</span>','<span>tirages</span>'),('<span>bonos</span>','<span>bonus</span>'),
('¿Te suena?','Ça te parle ?'),('Hay cosas que <em>se repiten</em> en tu familia','Il y a des choses qui <em>se répètent</em> dans ta famille'),
('Terminas una y otra vez con el mismo tipo de pareja, aunque te prometiste que no.','Tu finis encore et encore avec le même type de partenaire, alors que tu t’étais promis que non.'),
('El dinero llega… y se va. Como le pasaba a tu padre o a tu madre.','L’argent arrive… et repart. Comme chez ton père ou ta mère.'),
('Te descubres reaccionando igual que alguien de tu familia, justo en lo que no querías repetir.','Tu te surprends à réagir comme quelqu’un de ta famille, justement là où tu ne voulais pas répéter.'),
('Te sientes culpable cuando te va bien, como si estar mejor fuera traicionar a los tuyos.','Tu culpabilises quand tout va bien, comme si aller mieux, c’était trahir les tiens.'),
('En tu familia hay algo de lo que no se habla: alguien que se fue, alguien que falta, un secreto.','Dans ta famille, il y a quelque chose dont on ne parle pas : quelqu’un qui est parti, quelqu’un qui manque, un secret.'),
('Ya lo entendiste en terapia, en un libro o en el tarot… y aun así vuelve a pasar.','Tu l’as déjà compris en thérapie, dans un livre ou au tarot… et pourtant, ça recommence.'),
('No es mala suerte ni falta de voluntad. Muchas veces es amor: una lealtad que no se ve.','Ce n’est ni de la malchance ni un manque de volonté. Bien souvent, c’est de l’amour : une loyauté qui ne se voit pas.'),
('Por qué pasa','Pourquoi ça arrive'),('Se llama <em>lealtad invisible</em>','Ça s’appelle <em>la loyauté invisible</em>'),
('Carta 101, La Lealtad Invisible','Carte 101, La Loyauté Invisible'),
('Según los <b>Órdenes del Amor</b> de Bert Hellinger, una familia funciona como un sistema. Cuando alguien queda excluido, carga un dolor que no se miró o pierde su lugar, otro miembro lo repite <b>por amor</b>, sin darse cuenta.','Selon les <b>Ordres de l’Amour</b> de Bert Hellinger, une famille fonctionne comme un système. Quand quelqu’un est exclu, porte une douleur que personne n’a regardée ou perd sa place, un autre membre la répète <b>par amour</b>, sans s’en rendre compte.'),
('Por eso entenderlo no siempre alcanza: las palabras se olvidan. <b>Una carta sobre la mesa, no.</b> Ahí se ve quién está cerca, quién está lejos y quién falta.','C’est pour ça que comprendre ne suffit pas toujours : les mots s’oublient. <b>Une carte sur la table, non.</b> On y voit qui est proche, qui est loin et qui manque.'),
('«Las cartas no adivinan nada: ponen tu sistema a la vista para que lo puedas mirar.»','« Les cartes ne devinent rien : elles mettent ton système sous tes yeux pour que tu puisses le regarder. »'),
('Pruébala ahora','Essaie maintenant'),('Saca una carta <em>de la baraja</em>','Tire une carte <em>du jeu</em>'),
('Respira, piensa en tu familia y toca la carta. Esta es una muestra real de lo que vas a recibir.','Respire, pense à ta famille et touche la carte. C’est un aperçu réel de ce que tu vas recevoir.'),
('Voltear una carta','Retourner une carte'),('Reverso de la baraja','Dos du jeu de cartes'),('Toca para voltear','Touche pour retourner'),
('<div class="gr">TU CARTA</div>','<div class="gr">TA CARTE</div>'),('¿Cuál te toca hoy?','Laquelle est pour toi aujourd’hui ?'),
('Al voltearla vas a ver su nombre, su frase, qué muestra y la pregunta que propone el Manual del Campo para mirarla.','En la retournant, tu verras son nom, sa phrase, ce qu’elle montre et la question que propose le Manuel du Champ pour la regarder.'),
('Así se usa','Comment l’utiliser'),('Una constelación en <em>4 pasos</em>','Une constellation en <em>4 étapes</em>'),
('<b>Abre</b><span>Tres cartas del Ritual del Umbral para llegar presente y hacer una sola pregunta.','<b>Ouvre</b><span>Trois cartes du Rituel du Seuil pour être présent·e et poser une seule question.'),
('<b>Coloca</b><span>Elige una de las 7 tiradas y pon las cartas sobre el Tapete del Campo, cerca o lejos de la tuya.','<b>Place</b><span>Choisis l’un des 7 tirages et pose les cartes sur le Tapis du Champ, près ou loin de la tienne.'),
('<b>Lee</b><span>Cada carta tiene su página: qué muestra, cómo leerla según dónde cayó y qué preguntarte.','<b>Lis</b><span>Chaque carte a sa page : ce qu’elle montre, comment la lire selon sa place et quoi te demander.'),
('<b>Cierra</b><span>Di en voz alta la frase sistémica que cierra el movimiento y termina en orden.','<b>Clos</b><span>Dis à voix haute la phrase systémique qui clôt le mouvement et termine dans l’ordre.'),
('7 tiradas listas','7 tirages prêts'),('Elige lo que <em>quieres mirar</em>','Choisis ce que <em>tu veux regarder</em>'),
('Sin portadas: el producto real','Pas de simples couvertures : le vrai produit'),('Mírala <em>por dentro</em>','Regarde <em>à l’intérieur</em>'),
('Cartas y páginas reales del Manual del Campo, tal como te llegan.','De vraies cartes et de vraies pages du Manuel du Champ, telles que tu les reçois.'),
('Carta 3, La Madre','Carte 3, La Mère'),('Página del manual: La Lealtad a la Escasez','Page du manuel : La Loyauté au Manque'),('Página del manual: La Lealtad Invisible','Page du manuel : La Loyauté Invisible'),('Página del manual','Page du manuel'),('Carta 9, El Padre','Carte 9, Le Père'),
('← Desliza · toca una carta para verla en grande →','← Fais glisser · touche une carte pour l’agrandir →'),
('<b>VÍNCULO</b><span>1–50</span><p>Los miembros de la familia: de la madre a la abuela que crió.','<b>LIEN</b><span>1–50</span><p>Les membres de la famille : de la mère à la grand-mère qui a élevé.'),
('<b>EXCLUIDOS</b><span>51–100</span><p>Los que quedaron fuera o de los que no se habla.','<b>EXCLUS</b><span>51–100</span><p>Ceux qui sont restés dehors ou dont on ne parle pas.'),
('<b>ÓRDENES</b><span>101–150</span><p>Las leyes del sistema y cómo se rompen.','<b>ORDRES</b><span>101–150</span><p>Les lois du système et comment elles se rompent.'),
('<b>FRASES</b><span>151–200</span><p>Las frases que cierran el movimiento.','<b>PHRASES</b><span>151–200</span><p>Les phrases qui closent le mouvement.'),
('<b>PROSPERIDAD</b><span>201–250</span><p>Trabajo, dinero y lugar en el mundo, vistos desde la familia.','<b>PROSPÉRITÉ</b><span>201–250</span><p>Le travail, l’argent et la place dans le monde, vus depuis la famille.'),
('Para quién es','Pour qui'),('Hecha para <em>cualquier persona</em>','Fait pour <em>tout le monde</em>'),
('Para ti, en casa','Pour toi, à la maison'),('Si quieres entender lo que se repite en tu familia, con calma y a tu ritmo. No necesitas saber nada de constelaciones.','Si tu veux comprendre ce qui se répète dans ta famille, calmement et à ton rythme. Pas besoin de connaître les constellations.'),
('Para hacerla con alguien','Pour le faire à deux'),('Con tu pareja, un hermano, una amiga o tus hijos ya grandes: mirar juntos la historia que comparten.','Avec ton ou ta partenaire, un frère, une amie ou tes enfants déjà grands : regarder ensemble l’histoire que vous partagez.'),
('Para quien acompaña procesos','Pour ceux qui accompagnent'),('Terapeutas, coaches y consteladores: constela sin grupo, en consulta individual o en línea, con protocolo incluido.','Thérapeutes, coachs et constellateurs : constelle sans groupe, en séance individuelle ou en ligne, protocole inclus.'),
('No es para ti si buscas que unas cartas te digan el futuro, o si buscas reemplazar una terapia o un tratamiento médico.','Ce n’est pas pour toi si tu cherches des cartes qui prédisent l’avenir, ou si tu veux remplacer une thérapie ou un traitement médical.'),
('No es otro oráculo','Ce n’est pas un oracle de plus'),('¿Qué la hace <em>distinta</em>?','Qu’est-ce qui le rend <em>différent</em> ?'),
('No son frases bonitas: es posición','Pas de jolies phrases : des positions'),('Lo que habla es dónde cae cada carta: cerca, lejos, junto a quién. No hay mensajes hechos.','Ce qui parle, c’est l’endroit où tombe chaque carte : près, loin, à côté de qui. Pas de messages tout faits.'),
('Una página para cada una de las 250','Une page pour chacune des 250'),('Qué muestra, cómo leerla según la posición, la pregunta para mirarla y la frase de cierre.','Ce qu’elle montre, comment la lire selon sa position, la question pour la regarder et la phrase de clôture.'),
('Escrita en español, con familias como la tuya','En français, avec des familles comme la tienne'),('La abuela que crió, el padre que se fue al norte, la remesa, la casa chica. No es una traducción.','La grand-mère qui a élevé, le père parti travailler loin, l’héritage qui divise, la maison de famille.'),
('Lista para imprimir en 20 minutos','Prêt à imprimer en 20 minutes'),('9 cartas por hoja, marcas de corte y reverso alineado. O directo en el celular o la tablet.','9 cartes par feuille, repères de coupe et dos aligné. Ou directement sur ton téléphone ou ta tablette.'),
('Todo lo que recibes hoy','Tout ce que tu reçois aujourd’hui'),('Tu kit <em>completo</em>','Ton kit <em>complet</em>'),
('5 grupos ilustrados, en tu app: úsalas en el celular o imprímelas (carta y A4).','5 groupes illustrés, dans ton appli : utilise-les sur ton téléphone ou imprime-les (format A4).'),
('250 Cartas de Constelación Familiar','250 Cartes de Constellation Familiale'),
('Una página por carta: qué muestra, cómo leerla, la pregunta y la frase de cierre.','Une page par carte : ce qu’elle montre, comment la lire, la question et la phrase de clôture.'),
('Las 7 Tiradas del Campo','Les 7 Tirages du Champ'),('Pareja, dinero, madre, padre, hijos, linaje y prosperidad, con su mapa y un ejemplo resuelto.','Couple, argent, mère, père, enfants, lignée et prospérité, avec leur plan et un exemple commenté.'),
('Banco de Frases Sistémicas','Recueil de Phrases Systémiques'),('Las frases de cierre ordenadas por tema, listas para decir en voz alta.','Les phrases de clôture classées par thème, prêtes à dire à voix haute.'),
('Ritual de 7 Días','Rituel de 7 Jours'),('Una práctica corta por día para integrar lo que viste en la tirada.','Une courte pratique par jour pour intégrer ce que tu as vu dans le tirage.'),
('Protocolo para Terapeutas','Protocole pour Thérapeutes'),('Si acompañas a otras personas: cómo usar la baraja en sesión, presencial y en línea.','Si tu accompagnes d’autres personnes : comment utiliser le jeu en séance, en cabinet et en ligne.'),
('Valor total: ','Valeur totale : '),('Valor: ','Valeur : '),('<em>Incluido</em>','<em>Inclus</em>'),('<em>Gratis</em>','<em>Offert</em>'),
('La baraja en el celular: índice, carta y lectura','Le jeu sur téléphone : sommaire, carte et lecture'),('También en tu celular','Aussi sur ton téléphone'),
('Una edición pensada para la pantalla: índice que se toca, la carta completa y su lectura. Ábrela sin internet donde estés.','Une édition pensée pour l’écran : un sommaire tactile, la carte entière et sa lecture. Ouvre-la sans Internet, où que tu sois.'),
('✦ Y 5 bonos de regalo ✦','✦ Et 5 bonus offerts ✦'),('>BONO ','>BONUS '),
("Oráculo de Ho'oponopono · 65 cartas",'Oracle Ho’oponopono · 65 cartes'),('Lo siento, Perdóname, Te amo, Gracias: 65 cartas ilustradas con su manual.','Je suis désolé, Pardonne-moi, Je t’aime, Merci : 65 cartes illustrées avec leur manuel.'),
('Meditación de reconciliación con los ancestros','Méditation de réconciliation avec les ancêtres'),('6 minutos de voz guiada con música original, para antes o después de una tirada.','6 minutes de voix guidée avec une musique originale, avant ou après un tirage.'),
('Guía «Honrar sin repetir»','Guide « Honorer sans répéter »'),('18 páginas para reconocer las lealtades invisibles de tu familia y hacerlo distinto.','18 pages pour reconnaître les loyautés invisibles de ta famille et faire autrement.'),
('Brújula del Campo','Boussole du Champ'),('Tarjeta de bolsillo plegable y fondo de pantalla con lo esencial para leer una tirada.','Une carte de poche pliable et un fond d’écran avec l’essentiel pour lire un tirage.'),
('6 cartas para abrir y cerrar cada tirada, el Tapete del Campo imprimible y su guía.','6 cartes pour ouvrir et clore chaque tirage, le Tapis du Champ à imprimer et son guide.'),
('Quienes ya la usan','Ils l’utilisent déjà'),('Lo que <em>nos escriben</em>','Ce qu’ils <em>nous écrivent</em>'),
('Resumen de la oferta','Résumé de l’offre'),('Todo esto, <em>hoy</em>','Tout ceci, <em>aujourd’hui</em>'),
('Todo el kit: cartas, manual, guías, bonos y versión para el celular','Tout le kit : cartes, manuel, guides, bonus et version pour téléphone'),
('Cartas de Constelación Familiar (digital)','Cartes de Constellation Familiale (numérique)'),
('Recibes tu acceso a la app en instantes. Desde ahí puedes usarlas en el celular o imprimirlas.</p>\n','Tu reçois ton accès à l’appli en quelques instants. De là, tu les utilises sur ton téléphone ou tu les imprimes.</p>\n'),
("Oráculo de Ho'oponopono (65)",'Oracle Ho’oponopono (65)'),('Meditación de los ancestros','Méditation des ancêtres'),
('Te ahorras US$ 63','Tu économises 63,10 €'),('Pago único · sin mensualidades · acceso de por vida','Paiement unique · sans abonnement · accès à vie'),
('Formas de pago','Moyens de paiement'),('🔒 Pago 100 % seguro y cifrado','🔒 Paiement 100 % sécurisé et chiffré'),
('DÍAS DE<br>GARANTÍA','JOURS DE<br>GARANTIE'),('Pruébala 14 días','Essaie-le 14 jours'),
('Úsala en la app o imprímela. Si sientes que no te ayudó, escríbenos: primero te ayudamos a hacer tu tirada y, si aun así no es para ti, te devolvemos el 100 % de tu dinero.','Utilise-le dans l’appli ou imprime-le. Si tu sens qu’il ne t’a pas aidé·e, écris-nous : on t’aide d’abord à faire ton tirage et, si ce n’est toujours pas pour toi, on te rembourse 100 % de ton argent.'),
('Preguntas frecuentes','Questions fréquentes'),('Tus <em>dudas</em>','Tes <em>questions</em>'),
('¿La puedo usar sin terapeuta?','Je peux l’utiliser sans thérapeute ?'),('Sí. Está pensada para usarla en casa, paso a paso: las 7 tiradas traen un ejemplo resuelto, el Manual explica cada carta y el Ritual del Umbral te ayuda a abrir y cerrar con calma. Si algo te mueve mucho, la guía te dice cómo pausar y cuándo buscar acompañamiento.','Oui. Il est pensé pour être utilisé chez toi, pas à pas : les 7 tirages ont un exemple commenté, le Manuel explique chaque carte et le Rituel du Seuil t’aide à ouvrir et à clore calmement. Si quelque chose te remue beaucoup, le guide te dit comment faire une pause et quand chercher un accompagnement.'),
('¿Necesito saber de constelaciones?','Dois-je connaître les constellations ?'),('No. Cada carta tiene su página con qué muestra, qué preguntarte y qué frase cierra. Si ya sabes, te ahorra horas de preparación.','Non. Chaque carte a sa page avec ce qu’elle montre, quoi te demander et quelle phrase clôt. Si tu connais déjà, tu gagnes des heures de préparation.'),
('¿Es física o digital?','C’est physique ou numérique ?'),('Es digital. Recibes tu acceso a la app en instantes. Desde ahí puedes usarlas en el celular o imprimirlas (9 cartas por hoja, con marcas de corte). No se envía nada a domicilio.','C’est numérique. Tu reçois ton accès à l’appli en quelques instants. De là, tu utilises les cartes sur ton téléphone ou tu les imprimes (9 cartes par feuille, avec repères de coupe). Rien n’est envoyé à domicile.'),
('¿Cuándo recibo el acceso?','Quand est-ce que je reçois l’accès ?'),('En cuanto se confirma el pago te llega un correo con todo. Si no lo ves en unos minutos, revisa spam o promociones.','Dès que le paiement est confirmé, tu reçois un e-mail avec tout. Si tu ne le vois pas au bout de quelques minutes, regarde dans les spams ou les promotions.'),
('¿Es un tarot? ¿Predice el futuro?','C’est un tarot ? Ça prédit l’avenir ?'),('No. No adivina nada ni da mensajes genéricos. Las cartas representan miembros, órdenes y movimientos de tu sistema familiar, y lo que se lee es dónde cae cada una.','Non. Il ne devine rien et ne donne pas de messages génériques. Les cartes représentent les membres, les ordres et les mouvements de ton système familial, et ce qu’on lit, c’est l’endroit où tombe chacune.'),
('¿Y si me mueve algo fuerte?','Et si ça remue quelque chose de fort ?'),('Es una herramienta de autoconocimiento, no una terapia. Cada tirada se abre y se cierra con el Ritual del Umbral y puedes parar en cualquier momento. Si estás pasando por una crisis, busca primero apoyo profesional.','C’est un outil de connaissance de soi, pas une thérapie. Chaque tirage s’ouvre et se clôt avec le Rituel du Seuil et tu peux t’arrêter à tout moment. Si tu traverses une crise, cherche d’abord un soutien professionnel.'),
('Acompaño procesos de otras personas. ¿Me sirve?','J’accompagne d’autres personnes. C’est pour moi ?'),('Sí. Te permite constelar sin grupo, en consulta individual o en línea, con el Protocolo para Terapeutas y el Tapete del Campo para compartir en pantalla.','Oui. Il te permet de consteller sans groupe, en séance individuelle ou en ligne, avec le Protocole pour Thérapeutes et le Tapis du Champ à partager à l’écran.'),
('¿250 cartas no son demasiadas?','250 cartes, ce n’est pas trop ?'),('Nunca pones las 250 en la mesa: se usan por grupos y por tirada. Tener todo el sistema es lo que hace que cada historia encuentre su carta.','Tu ne poses jamais les 250 sur la table : on les utilise par groupes et par tirage. C’est d’avoir tout le système qui permet à chaque histoire de trouver sa carte.'),
('¿Y si no me gusta?','Et si ça ne me plaît pas ?'),('Tienes 14 días de garantía. Escríbenos y te devolvemos el 100 % de tu dinero.','Tu as 14 jours de garantie. Écris-nous et on te rembourse 100 % de ton argent.'),
('Lo que no se mira, <em>se repite</em>. Lo que se mira, se puede ordenar.','Ce qu’on ne regarde pas <em>se répète</em>. Ce qu’on regarde peut trouver sa place.'),
('250 cartas, el Manual del Campo, 7 tiradas con ejemplo y 5 bonos, en tu correo en minutos.','250 cartes, le Manuel du Champ, 7 tirages avec exemple et 5 bonus, dans ta boîte mail en quelques minutes.'),
('Pago único · garantía de 14 días','Paiement unique · garantie 14 jours'),
('Cartas de Constelación Familiar es un producto digital de autoconocimiento basado en la mirada sistémica de Bert Hellinger. No es una terapia y no sustituye la atención de médicos, psicólogos ni otros profesionales de la salud. No se garantizan resultados específicos.','Cartes de Constellation Familiale est un produit numérique de connaissance de soi inspiré du regard systémique de Bert Hellinger. Ce n’est pas une thérapie et il ne remplace pas la prise en charge par un médecin, un psychologue ou un autre professionnel de santé. Aucun résultat particulier n’est garanti.'),
('>Privacidad<','>Confidentialité<'),('>Términos<','>Conditions<'),('>Reembolsos<','>Remboursements<'),('>Contacto<','>Contact<'),
('Carta ampliada','Carte agrandie'),('aria-label="Cerrar"','aria-label="Fermer"'),('Quiero acceder ahora','Je veux y accéder'),
('Ritual del Umbral','Rituel du Seuil'),('Manual del Campo','Manuel du Champ'),
('US$ 16','15,90 €'),('US$ 79','79 €'),
# JS
("'<div class=\"gr\">CARTA '","'<div class=\"gr\">CARTE '"),('QUÉ MUESTRA','CE QU’ELLE MONTRE'),('PARA PREGUNTARTE','À TE DEMANDER'),
('Sacar otra carta','Tirer une autre carte'),('Esta es 1 de las 250 cartas. En el Manual del Campo cada una tiene su página completa.','C’est 1 des 250 cartes. Dans le Manuel du Champ, chacune a sa page complète.'),
("'</div><h3>'+esc(c.nom)+'</h3><div class=\"fr\">«'+esc(c.fr.replace(/^«|»$/g,''))+'»</div>'","'</div><h3>'+esc(c.nom)+'</h3><div class=\"fr\">«\u00a0'+esc(c.fr)+'\u00a0»</div>'"),
("<h3>Tirada de '+esc(t.nom.toLowerCase())+'</h3>","<h3>Tirage '+esc(t.nom)+'</h3>"),("<p class=\"pq\">«'+esc(t.preg)+'»</p>","<p class=\"pq\">«\u00a0'+esc(t.preg)+'\u00a0»</p>"),
('✦ Incluye un ejemplo resuelto paso a paso con cartas reales.','✦ Comprend un exemple commenté pas à pas avec de vraies cartes.'),
]
falta=[]
s=s.replace('\u00a0',' ').replace('&nbsp;',' ')
T.sort(key=lambda t:-len(t[0]))
for a,b in T:
    if a not in s: falta.append(a[:70])
    s=s.replace(a,b)
s=re.sub(r'alt="Carta (\d+)"',r'alt="Carte \1"',s)
# testimonios: la sección queda armada y oculta hasta tener capturas reales
i=s.index('<div class="testis">'); j=s.index('</section>',i)
s=s[:i]+'<div class="testis">\n'+''.join(f'      <div class="testi captura"><img src="IMG_TESTIMONIO_{n}" alt="Message d’une cliente" loading="lazy"></div>\n' for n in range(1,7))+'    </div>\n  </div>\n'+s[j:]
# OXXO es de México: va Carte Bancaire
s,n=re.subn(r'<i title="OXXO">.*?</i>','<i title="Carte Bancaire"><svg viewBox="0 0 64 40"><text x="32" y="28" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="21" fill="#1a4b8c">CB</text></svg></i>',s,flags=re.S); assert n==1
# datos
def nb(t): return re.sub(r' ([?!:;»])','\u00a0\\1',t).replace('« ','«\u00a0')
mazo=[dict(n=n,g=g,nom=nb(a),fr=nb(b),mu=nb(c),q=nb(q)) for n,g,a,b,c,q in D.MAZO]
s=re.sub(r'var MAZO=.*?\];\n',lambda m:'var MAZO='+json.dumps(mazo,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
old=json.loads(re.search(r'var TIRADAS=(\[.*?\]);\n',s,re.S).group(1))
for o,(nom,cu,pr,ps) in zip(old,D.TIRADAS):
    o.update(nom=nom,cuando=nb(cu),preg=nb(pr))
    for p,t in zip(o['pos'],ps): p[1]=t
s=re.sub(r'var TIRADAS=.*?\];\n',lambda m:'var TIRADAS='+json.dumps(old,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
# moneda fija en euros
a=s.index("  // Valores de lista en la moneda"); b=s.index("  // Aparición al hacer scroll")
s=s[:a]+"  document.querySelectorAll('[data-usd]').forEach(function(el){el.textContent=el.getAttribute('data-usd')+'\u00a0€';});\n\n"+s[b:]
s=re.sub(r"  if\(local\)\{document\.body\.innerHTML.*?\n",'',s)
s=re.sub(r' data-mxn="\d+"','',s); s=s.replace('<span id="cur" style="display:none">USD</span>\n','')
s=s.replace('SacoCarta','TirageCarte')
s=re.sub(r'(?<=[\w%€é]) €','\u00a0€',s)
s=s.replace('margin:-4px 0 12px','margin:10px 0 14px')
# espacios finos franceses sólo en texto visible
h,k=s.index('<body>'),s.rindex('<script>')
s=s[:h]+re.sub(r'>([^<]+)<',lambda m:'>'+nb(m.group(1))+'<',s[h:k])+s[k:]
s=re.sub(r'\n\s*//[^\n]*','',s)
# imágenes
s=re.sub(r'"c250":"[^"]*",','',s)
mp=json.load(open(R+'.taller/urls.json')) if os.path.exists(R+'.taller/urls.json') else {}
s=re.sub(r'@/([\w-]+)\.webp',lambda m: mp.get(m.group(1),'../imagenes/'+m.group(1)+'.webp'),s)
open(L+'PEGAR-EN-IMPULTIENDA.html','w').write(s)
print('no encontrados:',falta); print(len(s)//1024,'KB')
txt=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<style.*?</style>','',s)))
print('restos ES:',[txt[max(0,m.start()-30):m.end()+30].replace(chr(10),' ') for m in re.finditer(r'\b(?:carta|cartas|tirada|tiradas|baraja|que|para|los|las|una|con|del|el|familia|página|hoy|cada|muestra)\b|US\$',txt)][:25])
