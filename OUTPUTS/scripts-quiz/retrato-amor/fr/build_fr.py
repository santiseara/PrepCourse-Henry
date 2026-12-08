# -*- coding: utf-8 -*-
"""Retrato del Amor → Le Portrait de l'Amour (Francia, 8/12/2026).
Toma el quiz argentino (../sitio/index.html) y cambia SOLO idioma, nombre (Martine Rivière), precio (14,90 € / salida 9,90 €),
checkout, voces (Loulou, ElevenLabs) con sus subtítulos y los tiempos que enganchan las manos con la voz.
Motor, CSS, animaciones, imágenes y videos: intactos. Cada par se controla con assert.
Uso: python3 build_fr.py   → escribe sitio_fr/index.html"""
import json, os, re, shutil
H = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(H, '..', 'sitio', 'index.html')
OUT = os.path.join(H, 'sitio_fr')
d = open(SRC, encoding='utf-8').read()
NB = ' '
def fr(s):  # tipografía francesa: espacio fino irrompible antes de ? ! : y adentro de « »
    return s.replace(' ?', NB + '?').replace(' !', NB + '!').replace(' :', NB + ':').replace('« ', '«' + NB).replace(' »', NB + '»')

def R(old, new, n=1):
    global d
    k = d.count(old)
    assert (k == n if n else k >= 1), (k, n, old[:90])
    d = d.replace(old, fr(new))

# ---------- cabecera, config y moneda ----------
R('<html lang="es-AR">', '<html lang="fr">')
R('<title>Retrato del Amor</title>', "<title>Le Portrait de l’Amour</title>")
R('<small>Retrato del Amor</small>', "<small>Le Portrait de l’Amour</small>")
R("""  CHECKOUT:'https://retrato-del-amor.impultienda.ar/checkout',         /* ImpulTienda (3/12) */
  CHECKOUT_SALIDA:'https://retrato-del-amor.impultienda.ar/checkout',  /* la salida usa el mismo checkout hasta que haya uno propio */
  PRECIO:16990,                    /* precio del retrato */
  PRECIO_SALIDA:11490,             /* oferta de salida: el mismo 67 % del original (24,90 / 37) */""",
  """  CHECKOUT:'/checkout',           /* relativo: el quiz vive en la misma tienda de ImpulTienda */
  CHECKOUT_SALIDA:'/checkout',    /* la salida usa el mismo checkout hasta que haya uno propio */
  PRECIO:14.90,                   /* precio del retrato en euros (Santiago, 8/12) */
  PRECIO_SALIDA:9.90,             /* oferta de salida (Santiago, 8/12: "salida igual") */""")
R("versao:'ar1'", "versao:'fr1'")
R("const R$=v=>'$'+Math.round(v).toLocaleString('es-AR');",
  "const EUR=v=>Number(v).toLocaleString('fr-FR',{minimumFractionDigits:2,maximumFractionDigits:2}); const R$=v=>EUR(v)+'\\u00a0€';")
R("currency:'ARS'", "currency:'EUR'")
R("<small>Todo esto por solo</small><b><sup>$</sup>${Math.round(P.front).toLocaleString('es-AR')}</b><span>pago único · con Mercado Pago · entrega en el momento</span>",
  "<small>Tout ça pour seulement</small><b>${EUR(P.front)}<sup>€</sup></b><span>paiement unique · sécurisé · accès immédiat</span>")
R("<b><sup>$</sup>${Math.round(P.down).toLocaleString('es-AR')}</b>", "<b>${EUR(P.down)}<sup>€</sup></b>")

# ---------- textos de la tarotista (orden: lo largo antes que lo corto) ----------
R("Mi amor, si ahora estás justa, no pasa nada. Te hago tu retrato por <b>${R$(P.down)}</b>, y el resto lo pongo yo de mi bolsillo. 🤍",
  "Ma chérie, si c’est un peu juste en ce moment, ce n’est pas grave. Je te fais ton portrait pour <b>${R$(P.down)}</b>, et le reste, je le mets de ma poche. 🤍")
R("`Dar mi sí por ${R$(P.down)}`", "`Dire oui pour ${R$(P.down)}`", 2)
R("`No, quiero seguir con ${R$(P.front)}`", "`Non, je reste à ${R$(P.front)}`")

R("""const ECO1={'Estoy sola':['Estás sola, y no es porque no aparezca nadie. Es porque ya te entregaste a quien no supo valorarte.','En realidad, mi amor, no estás sola: estás cansada de esperar. Y de eso me ocupo yo.'],
 'Tengo a alguien':['Tenés a alguien, y aun así sentís que te falta un pedazo. El que mira de afuera cree que está todo bien.','Eso no es culpa tuya. Es tu alma avisándote que todavía no te eligieron por completo.'],
 'Recién terminé':['Terminó hace poco, y todavía hay momentos de tu día que son de esa persona.','Eso no es debilidad. Es tu cuerpo aprendiendo a soltar lo que tu alma ya soltó.']};
const P2Q={'Estoy sola':'Cuando buscás un <em>amor</em>, ¿cómo solés salir a buscarlo?','Tengo a alguien':'Antes de esa persona, ¿cómo solías buscar un <em>amor</em>?','Recién terminé':'Antes de esa relación, ¿cómo solías salir a buscar un <em>amor</em>?'};
const P2F={'Por internet':['Por internet aparece demasiada gente, y nadie elige a nadie de verdad. Te mandan un hola, te dan un like y después desaparecen.','Eso no es mala suerte tuya. Ya estaba escrito en el cielo del día en que naciste.'],
 'Espero que pase':['La que espera no está quieta, mi amor. La que espera le está guardando el lugar a la persona correcta.','Y cada amor tiene su momento justo. Yo puedo ver el tuyo.'],
 'Me presentan a alguien':['Cuando son los otros los que te presentan a alguien, viene una persona que les cierra a ellos, y no a vos.','El amor que es tuyo llega cuando menos lo esperás, y tu mapa lo muestra.']};
const MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
function signo(d,m){ const z=[[1,20,'Capricornio','Tierra','♑'],[2,19,'Acuario','Aire','♒'],[3,20,'Piscis','Agua','♓'],[4,20,'Aries','Fuego','♈'],[5,20,'Tauro','Tierra','♉'],[6,20,'Géminis','Aire','♊'],[7,22,'Cáncer','Agua','♋'],[8,22,'Leo','Fuego','♌'],[9,22,'Virgo','Tierra','♍'],[10,22,'Libra','Aire','♎'],[11,21,'Escorpio','Agua','♏'],[12,21,'Sagitario','Fuego','♐']];""",
"""const ECO1={'Je suis seule':['Tu es seule, et ce n’est pas parce que personne ne se présente. C’est parce que tu t’es déjà donnée à quelqu’un qui n’a pas su t’apprécier.','En vérité, ma chérie, tu n’es pas seule : tu es fatiguée d’attendre. Et ça, je m’en occupe.'],
 'J’ai quelqu’un':['Tu as quelqu’un, et pourtant tu sens qu’il te manque un morceau. Vu de l’extérieur, on croit que tout va bien.','Ce n’est pas ta faute. C’est ton âme qui te prévient qu’on ne t’a pas encore choisie complètement.'],
 'Je sors d’une rupture':['C’est fini depuis peu, et il y a encore des moments de ta journée qui appartiennent à cette personne.','Ce n’est pas de la faiblesse. C’est ton corps qui apprend à lâcher ce que ton âme a déjà lâché.']};
const P2Q={'Je suis seule':'Quand tu cherches l’<em>amour</em>, comment t’y prends-tu d’habitude ?','J’ai quelqu’un':'Avant cette personne, comment cherchais-tu l’<em>amour</em> ?','Je sors d’une rupture':'Avant cette relation, comment t’y prenais-tu pour chercher l’<em>amour</em> ?'};
const P2F={'Sur internet':['Sur internet, il y a trop de monde, et personne ne choisit vraiment personne. On t’envoie un bonjour, on te met un like, et puis on disparaît.','Ce n’est pas de la malchance. C’était déjà écrit dans le ciel du jour de ta naissance.'],
 'J’attends que ça arrive':['Celle qui attend n’est pas immobile, ma chérie. Celle qui attend garde la place pour la bonne personne.','Et chaque amour a son moment juste. Moi, je peux voir le tien.'],
 'On me présente quelqu’un':['Quand ce sont les autres qui te présentent quelqu’un, c’est une personne qui leur convient à eux, pas à toi.','L’amour qui t’est destiné arrive quand tu t’y attends le moins, et ton thème astral le montre.']};
const MES=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];
function signo(d,m){ const z=[[1,20,'Capricorne','Terre','♑'],[2,19,'Verseau','Air','♒'],[3,20,'Poissons','Eau','♓'],[4,20,'Bélier','Feu','♈'],[5,20,'Taureau','Terre','♉'],[6,20,'Gémeaux','Air','♊'],[7,22,'Cancer','Eau','♋'],[8,22,'Lion','Feu','♌'],[9,22,'Vierge','Terre','♍'],[10,22,'Balance','Air','♎'],[11,21,'Scorpion','Eau','♏'],[12,21,'Sagittaire','Feu','♐']];""")
R("const TRACO={Aire:'escucha lo que vos no te animás a decir',Tierra:'insiste de la forma correcta, sin rendirse al primer no',Fuego:'te elige delante de todo el mundo',Agua:'te pregunta si estás bien antes de que abras la boca'};",
  "const TRACO={Air:'écoute ce que tu n’oses pas dire',Terre:'insiste de la bonne manière, sans abandonner au premier non',Feu:'te choisit devant tout le monde',Eau:'te demande si ça va avant même que tu ouvres la bouche'};")
R("""const QUER={'Construir juntos':'Ya construiste sola lo que era para hacer de a dos. Él llega para cargar el peso con vos, y no para ser un peso más.','Que me elijan':'Ya fuiste la segunda opción de alguien. Él te elige delante de todo el mundo.','Que me entiendan':'Compañía ya tuviste. Él entiende hasta tus silencios, y por eso tardó tanto en llegar: la gente así es rara.'};
const ABRE={'Lealtad':'La que pide lealtad antes que nada es porque ya la traicionaron, de una forma o de otra.','Que sea destino':'Ya lo intentaste a tu manera, con todas tus fuerzas, y no se dio. Tu mapa tiene la marca de un encuentro.','Que no se enfríe':'Ya tuviste a alguien al lado que dejó de mirarte como te miraba al principio. En tu mapa hay un hombre que te va a mirar igual dentro de diez años.'};
const PAD={'Doy y recibo poco':'Solo querías que alguien hiciera por vos la mitad de lo que vos hacés por todo el mundo. Él va a ser el primero en llegar para cuidarte.',
 'Desaparecen cuando me abro':'El único error que cometés es confiar. Él es justamente el hombre que se queda después de que te abrís.',
 'No dejo que se acerquen':'Nadie le puede demostrar nada a una puerta cerrada. Él no te fuerza la puerta: espera, y vos abrís sin apuro.'};
const DEPO={'Doy y recibo poco':['Una mujer igualita a vos dio todo la vida entera y nunca la eligieron de vuelta.','Hoy está con el hombre del dibujo, y me dijo llorando:','“Me elige todos los días, Marta. Sin que yo se lo tenga que pedir.”'],
 'Desaparecen cuando me abro':['Una mujer me decía que todos los hombres desaparecían en el momento en que ella se abría. Cuando vio el dibujo, no reconoció esa cara.','Tres meses después, me mandó una foto, llorando de alegría. Era él:','“Por primera vez fue alguien que se quedó, Marta.”'],
 'No dejo que se acerquen':['Una mujer me dijo que había bajado los brazos con el amor, que se le había secado el corazón. Igual le hice el dibujo.','Un mes después, se cruzó con esa cara en la vida real:','“No estaba muerta por dentro, Marta. Solo lo estaba esperando a él.”']};
const CARTA_OLHO='La carta del Ojo: el día que él te mire, vas a sentir en el pecho que es él. Y ya no te va a sacar los ojos de encima.';""",
"""const QUER={'Construire à deux':'Tu as déjà construit seule ce qui était fait pour se construire à deux. Lui arrive pour porter le poids avec toi, pas pour en être un de plus.','Être choisie':'Tu as déjà été le deuxième choix de quelqu’un. Lui, il te choisit devant tout le monde.','Être comprise':'De la compagnie, tu en as déjà eu. Lui comprend jusqu’à tes silences, et c’est pour ça qu’il a mis tant de temps à arriver : les gens comme ça sont rares.'};
const ABRE={'La fidélité':'Celle qui demande la fidélité avant tout, c’est qu’on l’a déjà trahie, d’une façon ou d’une autre.','Que ce soit le destin':'Tu as déjà essayé à ta manière, de toutes tes forces, et ça n’a pas marché. Ton thème astral porte la marque d’une rencontre.','Que ça ne s’éteigne pas':'Tu as déjà eu à tes côtés quelqu’un qui a cessé de te regarder comme au début. Dans ton thème, il y a un homme qui te regardera de la même façon dans dix ans.'};
const PAD={'Je donne et reçois peu':'Tu voulais juste que quelqu’un fasse pour toi la moitié de ce que tu fais pour tout le monde. Lui sera le premier à arriver pour prendre soin de toi.',
 'Ils disparaissent quand je m’ouvre':'La seule erreur que tu commets, c’est de faire confiance. Lui, c’est justement l’homme qui reste après que tu t’es ouverte.',
 'Je ne laisse personne approcher':'Personne ne peut rien prouver à une porte fermée. Lui ne force pas ta porte : il attend, et tu ouvres sans te presser.'};
const DEPO={'Je donne et reçois peu':['Une femme exactement comme toi a tout donné toute sa vie, et on ne l’a jamais choisie en retour.','Aujourd’hui, elle est avec l’homme du dessin, et elle m’a dit en pleurant :','« Il me choisit tous les jours, Martine. Sans que j’aie besoin de le lui demander. »'],
 'Ils disparaissent quand je m’ouvre':['Une femme me disait que tous les hommes disparaissaient au moment où elle s’ouvrait. Quand elle a vu le dessin, elle n’a pas reconnu ce visage.','Trois mois plus tard, elle m’a envoyé une photo, en pleurant de joie. C’était lui :','« Pour la première fois, c’est quelqu’un qui est resté, Martine. »'],
 'Je ne laisse personne approcher':['Une femme m’a dit qu’elle avait baissé les bras avec l’amour, que son cœur s’était asséché. Je lui ai quand même fait le dessin.','Un mois plus tard, elle a croisé ce visage dans la vraie vie :','« Je n’étais pas morte à l’intérieur, Martine. C’est lui que j’attendais, c’est tout. »']};
const CARTA_OLHO='La carte de l’Œil : le jour où il te regardera, tu sentiras dans ta poitrine que c’est lui. Et il ne pourra plus te quitter des yeux.';""")

# portada (capa) y portada A
R("im.alt='Marta';", "im.alt='Martine';", 2)
R("'La cara del <em>hombre de tu vida</em>, dibujada por tu mapa'", "'Le visage de <em>l’homme de ta vie</em>, dessiné par ton thème astral'")
R("'Respondeme unas preguntas rápidas. Abro tu mapa y te dibujo la cara de él.'", "'Réponds à quelques questions rapides. J’ouvre ton thème astral et je te dessine son visage.'")
R("btn(b,'Empezar',", "btn(b,'Commencer',")
R("'Lleva más o menos 1 minuto'", "'Ça prend environ 1 minute'")
R("<small>Tarotista hace 24 años</small>", "<small>Tarologue depuis 24 ans</small>", 2)
R("'Te voy a dibujar la <em>cara del hombre</em> de tu vida'", "'Je vais te dessiner <em>le visage de l’homme</em> de ta vie'")
R("'Con tu mapa. Son 3 preguntitas y arranco.'", "'Avec ton thème astral. Trois petites questions et je commence.'")
R("'¿Cómo está tu <em>corazón</em> hoy?'", "'Comment va ton <em>cœur</em> aujourd’hui ?'", 2)
R("[['🤍','Estoy sola'],['💔','Tengo a alguien'],['🥀','Recién terminé']]", "[['🤍','Je suis seule'],['💔','J’ai quelqu’un'],['🥀','Je sors d’une rupture']]", 2)
R("'Tocá una respuesta para empezar · lleva 1 minuto'", "'Touche une réponse pour commencer · ça prend 1 minute'")
# abanico de 10 cartas
R("""  ['XVII','La Estrella','✧','Esperanza y Renovación'],
  ['VI','Los Enamorados','♡','Amor y Elección'],
  ['XIV','La Templanza','⚖','Paciencia y Equilibrio'],
  ['XIX','El Sol','☼','Alegría y Éxito'],
  ['III','La Emperatriz','♛','Amor propio'],
  ['XVIII','La Luna','☾','Intuición y Misterio'],
  ['II','Dos de Copas','♧','Unión e Intercambio'],
  ['IX','El Ermitaño','✦','Reflexión Interior'],
  ['X','La Rueda de la Fortuna','✷','Destino y Cambio'],
  ['VIII','La Fuerza','♌','Coraje y Pasión']""",
"""  ['XVII','L’Étoile','✧','Espoir et Renouveau'],
  ['VI','L’Amoureux','♡','Amour et Choix'],
  ['XIV','La Tempérance','⚖','Patience et Équilibre'],
  ['XIX','Le Soleil','☼','Joie et Réussite'],
  ['III','L’Impératrice','♛','Amour de soi'],
  ['XVIII','La Lune','☾','Intuition et Mystère'],
  ['II','Deux de Coupe','♧','Union et Échange'],
  ['IX','L’Hermite','✦','Réflexion intérieure'],
  ['X','La Roue de Fortune','✷','Destin et Changement'],
  ['VIII','La Force','♌','Courage et Passion']""")
R("foto.alt='Marta Ríos';", "foto.alt='Martine Rivière';")
R("'Elegí una <em>carta</em> para empezar'", "'Choisis une <em>carte</em> pour commencer'")
R("'Pensá en alguien especial y tocá la carta que más te llame.'", "'Pense à quelqu’un de spécial et touche la carte qui t’attire le plus.'")
R("'Tocá una carta para revelar el mensaje.'", "'Touche une carte pour révéler le message.'")
R("'Cartas de tarot'", "'Cartes de tarot'")
R("'Tu carta revela: '", "'Ta carte révèle : '")
R("`Elegir la carta ${i+1}`", "`Choisir la carte ${i+1}`")
R("'Tu lectura sigue en el mismo mapa astral de Marta.'", "'Ta lecture continue dans le même thème astral de Martine.'")
# presentación
R("['Me llamo Marta. Hace 24 años que tiro las cartas.','¿Viste cuando la policía tiene que encontrar a alguien que no tiene foto? Una persona va contando cómo es el pelo, los ojos, la boca, y el dibujante arma la cara en el papel sin haber visto nunca a nadie.','Conmigo es igual. No necesitás saber cómo es él: vos respondés sobre vos y sobre tu amor, y cada respuesta me da un pedazo de su cara.','Al final tengo la cara entera, y el día en que se van a encontrar.']",
  "['Je m’appelle Martine. Ça fait 24 ans que je tire les cartes.','Tu sais, quand la police doit retrouver quelqu’un dont elle n’a pas de photo ? Une personne décrit les cheveux, les yeux, la bouche, et le dessinateur reconstitue le visage sur le papier sans jamais avoir vu personne.','Avec moi, c’est pareil. Tu n’as pas besoin de savoir à quoi il ressemble : tu réponds sur toi et sur ta vie amoureuse, et chaque réponse me donne un morceau de son visage.','À la fin, j’ai le visage entier, et le jour où vous allez vous rencontrer.']")
R("btn(b,'Empecemos',q2)", "btn(b,'On commence',q2)")
R("[['📱','Por internet'],['⏳','Espero que pase'],['🤝','Me presentan a alguien']]", "[['📱','Sur internet'],['⏳','J’attends que ça arrive'],['🤝','On me présente quelqu’un']]")
# nacimiento y mapa
R("'¿Qué día <em>naciste</em>?'", "'Quel jour es-tu <em>née</em> ?'")
R('<option value="">Día</option>', '<option value="">Jour</option>')
R('<option value="">Mes</option>', '<option value="">Mois</option>')
R("'Abrir mi mapa'", "'Ouvrir mon thème astral'")
R("const SIGNOS=['Aries','Tauro','Géminis','Cáncer','Leo','Virgo','Libra','Escorpio','Sagitario','Capricornio','Acuario','Piscis'];",
  "const SIGNOS=['Bélier','Taureau','Gémeaux','Cancer','Lion','Vierge','Balance','Scorpion','Sagittaire','Capricorne','Verseau','Poissons'];")
R("const REGENTE={'Aries':'Marte','Tauro':'Venus','Géminis':'Mercurio','Cáncer':'Luna','Leo':'Sol','Virgo':'Mercurio','Libra':'Venus','Escorpio':'Plutón','Sagitario':'Júpiter','Capricornio':'Saturno','Acuario':'Urano','Piscis':'Neptuno'};",
  "const REGENTE={'Bélier':'Mars','Taureau':'Vénus','Gémeaux':'Mercure','Cancer':'Lune','Lion':'Soleil','Vierge':'Mercure','Balance':'Vénus','Scorpion':'Pluton','Sagittaire':'Jupiter','Capricorne':'Saturne','Verseau':'Uranus','Poissons':'Neptune'};")
R("'Abriendo tu <em>mapa astral</em>'", "'J’ouvre ton <em>thème astral</em>'")
R("[`☉ Posición del Sol el ${S.d} de ${MES[S.m-1]}…`,`☽ Luna en ${lua}`,`♀ Venus en ${ven} · tu forma de amar`,'Abriendo la Casa 7 · amor y uniones','Encontré tu signo ✨']",
  "[`☉ Position du Soleil le ${S.d} ${MES[S.m-1]}…`,`☽ Lune en ${lua}`,`♀ Vénus en ${ven} · ta façon d’aimer`,'J’ouvre la Maison 7 · amour et unions','J’ai trouvé ton signe ✨']")
R("'Tu <em>mapa</em>'", "'Ton <em>thème</em>'")
R("· regente ${REGENTE[S.sg.s]} · ${S.d} de ${MES[S.m-1]}", "· maître ${REGENTE[S.sg.s]} · ${S.d} ${MES[S.m-1]}")
R("['Por fuera sos fuerte: resolvés todo, aguantás en silencio, sos el hombro de todo el mundo.','Pero hace rato que nadie te pregunta cómo estás. No sos vos, mi amor. Solo diste lo mejor de vos a quien nunca supo devolverte ni la mitad.',`Y tu alma gemela ${TRACO[S.sg.e]}. Por ahí lo vas a reconocer.`]",
  "['De l’extérieur, tu es forte : tu règles tout, tu encaisses en silence, tu es l’épaule de tout le monde.','Mais ça fait longtemps que personne ne te demande comment tu vas. Ce n’est pas toi, ma chérie. Tu as juste donné le meilleur de toi à quelqu’un qui n’a jamais su t’en rendre la moitié.',`Et ton âme sœur ${TRACO[S.sg.e]}. C’est comme ça que tu le reconnaîtras.`]")
R("'¿Le <em>acerté</em> con vos?'", "'Est-ce que j’ai <em>vu juste</em> ?'")
R("'Le acertaste, Marta'", "'Tu as vu juste, Martine'", 2)
R("'En parte'", "'En partie'")
R("'Lo sabía. El mapa nunca me miente.':'La parte que no coincidió con vos es la que todavía te falta vivir.'",
  "'Je le savais. Le thème astral ne me ment jamais.':'La partie qui ne te correspond pas, c’est celle qu’il te reste encore à vivre.'")
R("'De un gran amor, ¿qué es lo que <em>más querés</em>?'", "'D’un grand amour, qu’est-ce que tu <em>désires le plus</em> ?'")
R("[['🏡','Construir juntos'],['👑','Que me elijan'],['🫶','Que me entiendan']]", "[['🏡','Construire à deux'],['👑','Être choisie'],['🫶','Être comprise']]")
R("'Esa respuesta me dio su sonrisa.'", "'Cette réponse m’a donné son sourire.'")
R("'¿Y a qué <em>no renunciás</em>?'", "'Et à quoi tu <em>ne renonces pas</em> ?'")
R("[['🔒','Lealtad'],['⭐','Que sea destino'],['🔥','Que no se enfríe']]", "[['🔒','La fidélité'],['⭐','Que ce soit le destin'],['🔥','Que ça ne s’éteigne pas']]")
R("'Esa respuesta me dio su pelo y su frente.'", "'Cette réponse m’a donné ses cheveux et son front.'")
R("'¿Cuál es tu forma de <em>lastimarte</em> en el amor?'", "'Comment est-ce que tu te <em>fais du mal</em> en amour ?'")
R("'La persona cambia, pero la historia siempre termina igual.'", "'La personne change, mais l’histoire finit toujours de la même façon.'")
R("[['🎁','Doy y recibo poco'],['🚪','Desaparecen cuando me abro'],['🛡️','No dejo que se acerquen']]", "[['🎁','Je donne et reçois peu'],['🚪','Ils disparaissent quand je m’ouvre'],['🛡️','Je ne laisse personne approcher']]")
R("'Esa respuesta me dio la expresión de su cara.'", "'Cette réponse m’a donné l’expression de son visage.'")
R("'Elegí la carta que te <em>llame</em>'", "'Choisis la carte qui t’<em>appelle</em>'")
R("'Tocá la carta o uno de los botones'", "'Touche la carte ou l’un des boutons'", 2)
R("['La de la izquierda','La del medio','La de la derecha']", "['Celle de gauche','Celle du milieu','Celle de droite']")
R("btn(b,'Continuar',depo)", "btn(b,'Continuer',depo)")
R("'Esto pasó <em>de verdad</em>'", "'C’est <em>vraiment</em> arrivé'")
R("['No te lo cuento para darte ánimo. Te lo cuento porque tu mapa hoy está igualito al de ella ese día.']",
  "['Je ne te raconte pas ça pour te remonter le moral. Je te le raconte parce que ton thème, aujourd’hui, est exactement comme le sien ce jour-là.']")
R("'Ya podés empezar mi dibujo'", "'Tu peux commencer mon dessin'")
# dibujo (video 1)
R("'Estoy <em>dibujando</em> su cara'", "'Je suis en train de <em>dessiner</em> son visage'")
R("<i></i>mi mesa</span>", "<i></i>ma table</span>")
R("['Mirada','Cara','Sonrisa','Pelo','Contorno']", "['Regard','Visage','Sourire','Cheveux','Contour']")
R("const VOZ_PRONTO=6.2, LAPIS_INI=10.4, LAPIS_FIM=50.6, VOLTA=51.2;",
  "const VOZ_PRONTO=5.3, LAPIS_INI=8.8, LAPIS_FIM=45.4, VOLTA=46.0; /* voz FR (Loulou, 8/12): «Voilà, maintenant» 5,26 · «Je commence» 8,84 · fin de «le soin qu’il faut» 45,42 · «Voilà… j’ai terminé» 46,04 */")
R("'Subí el <em>volumen</em>'", "'Monte le <em>son</em>'")
R("'Te voy a ir hablando mientras dibujo su cara.'", "'Je vais te parler pendant que je dessine son visage.'")
R("'Ya lo subí, podés empezar'", "'C’est fait, tu peux commencer'")
R("'La cara <em>de él</em>'", "'Son <em>visage</em>'")
R("['Todavía está borrosa porque falta una cosa más.','De tu mapa ya saqué las iniciales, el signo, la altura y el mes del encuentro. Solo falta el día.']",
  "['Il est encore flou parce qu’il manque une dernière chose.','De ton thème astral, j’ai déjà tiré les initiales, le signe, la taille et le mois de la rencontre. Il ne manque que le jour.']")
R("h(b,'Elegí una <em>carta</em>');", "h(b,'Choisis une <em>carte</em>');")
R("['Salió la carta de la Fecha. Era justo lo que faltaba.','Me mostró el día en que se van a encontrar. Dejame anotar todo en el papel, junto con lo que ya me dio tu mapa.']",
  "['C’est la carte de la Date qui est sortie. C’était justement ce qui manquait.','Elle m’a montré le jour où vous allez vous rencontrer. Laisse-moi tout noter sur la feuille, avec ce que ton thème m’a déjà donné.']")
R("'Ver lo que anoté'", "'Voir ce que j’ai noté'")
R("'Te lo estoy <em>anotando</em>'", "'Je suis en train de <em>noter</em>'")
R("'Lo que tu mapa <em>ya me dio</em>'", "'Ce que ton thème <em>m’a déjà donné</em>'")
R("['El encuentro es el día 27 del mes que viene. Está mucho más cerca de lo que te imaginás.','Antes de mostrarte su cara, tengo que darte un mensaje urgente que apareció en tu mapa.']",
  "['La rencontre, c’est le 27 du mois prochain. C’est beaucoup plus proche que tu ne l’imagines.','Avant de te montrer son visage, je dois te transmettre un message urgent qui est apparu dans ton thème.']")
R("'▶ Ver mi mensaje para vos'", "'▶ Voir mon message pour toi'")
# recado (video 2)
R("'Mi <em>mensaje</em> para vos'", "'Mon <em>message</em> pour toi'")
R("'<b>▶</b>Tocá para escuchar'", "'<b>▶</b>Touche pour écouter'")
R("const PRECO_T=71.4;", "const PRECO_T=77.3; /* voz FR: «quatorze euros quatre-vingt-dix» empieza a los 77,40 s */")
R("'<b>Tu dibujo está listo</b><ul class=\"ec\"><li>Su cara <em>sin borrones</em></li><li>El <em>lugar</em> donde te va a ver</li><li>El <em>nombre</em> de quien te envidia</li></ul><span>Te abro todo apenas llegue tu sí.</span><i>👇</i>'",
  "'<b>Ton dessin est prêt</b><ul class=\"ec\"><li>Son visage <em>sans flou</em></li><li>L’<em>endroit</em> où il va te voir</li><li>Le <em>nom</em> de celle qui t’envie</li></ul><span>Je t’ouvre tout dès que tu me dis oui.</span><i>👇</i>'")
R("'¿Aceptás recibir <em>lo que ya es tuyo</em>?'", "'Acceptes-tu de recevoir <em>ce qui est déjà à toi</em> ?'")
R("'Acepto, universo'", "'J’accepte, univers'")
# salida y guardado
R('alt="Marta"><span><b>Marta</b>te está esperando</span>', 'alt="Martine"><span><b>Martine</b>t’attend</span>')
R("'Esperá, <em>mi amor</em>'", "'Attends, <em>ma chérie</em>'")
R("['Estar corta de plata no es falta de fe. Eso lo sé bien, y el universo también lo sabe.','Así que voy a hacer algo que no hago nunca, y que queda solo entre nosotras.']",
  "['Être un peu juste côté argent, ce n’est pas un manque de foi. Je le sais bien, et l’univers le sait aussi.','Alors je vais faire quelque chose que je ne fais jamais, et qui reste entre nous.']")
R("Tu sí, a tu medida", "Ton oui, à ta mesure")
R("${metade?'Vos ponés la mitad.':`Vos ponés <b>${R$(P.down)}</b>.`} <b>El resto lo pongo yo de mi bolsillo.</b>",
  "${metade?'Tu mets la moitié.':`Tu mets <b>${R$(P.down)}</b>.`} <b>Le reste, je le mets de ma poche.</b>")
R("<li>El mismo retrato entero, sin borrones</li><li>El lugar donde te va a ver</li><li>El nombre de quien te envidia</li><li>No cambia ni una línea</li>",
  "<li>Le même portrait entier, sans flou</li><li>L’endroit où il va te voir</li><li>Le nom de celle qui t’envie</li><li>Pas une ligne ne change</li>")
R("'No quiero mi retrato'", "'Je ne veux pas mon portrait'")
R("'Queda <em>guardado</em>'", "'Je le <em>garde</em> pour toi'")
R("['Tu dibujo se queda acá conmigo, mi amor. No se lo muestro a nadie más.','No puede quedar quieto mucho tiempo. Cuando lo sientas en el corazón, volvé y dame tu sí.']",
  "['Ton dessin reste ici avec moi, ma chérie. Je ne le montre à personne d’autre.','Il ne peut pas rester en attente très longtemps. Quand tu le sentiras dans ton cœur, reviens et dis-moi oui.']")
R("<span>Su cara <b>lista</b>, solo falta sacarle lo borroso</span>", "<span>Son visage <b>prêt</b>, il ne reste qu’à enlever le flou</span>")
R("<span>Lugar del encuentro <b>anotado</b></span>", "<span>Lieu de la rencontre <b>noté</b></span>")
R("<span>Nombre de quien te envidia <b>guardado</b></span>", "<span>Nom de celle qui t’envie <b>gardé</b></span>")
R("`Volver y dar mi sí · ${R$(S.preco||P.front)}`", "`Revenir et dire oui · ${R$(S.preco||P.front)}`")
R("'Preparando tu <em>lectura</em>'", "'Je prépare ta <em>lecture</em>'")
R("'Un segundito, mi amor.'", "'Une petite seconde, ma chérie.'")
# lo que queda de "Marta" (alt de la salida, comentarios) y "Ríos"
R('alt="Marta"', 'alt="Martine"', 0)
d = d.replace('Marta Ríos', 'Martine Rivière').replace('Marta', 'Martine')

# ---------- subtítulos palabra por palabra de las dos voces nuevas ----------
L = json.load(open(os.path.join(H, 'voz', 'leg.json')))
for k in ('desenho', 'recado'):
    m = re.search(r'^LEG\.' + k + r'=\[.*?\];$', d, re.M); assert m, k
    d = d[:m.start()] + 'LEG.' + k + '=' + json.dumps(L[k], ensure_ascii=False, separators=(',', ':')) + ';' + d[m.end():]

# ---------- control: no puede quedar castellano visible ----------
ES = [' vos ', 'mi amor', 'Tocá', 'Elegí', 'tu mapa', 'Dejame', 'querés', 'podés', '¿', '¡', 'Mercado Pago', "'es-AR'", 'retrato', 'dibujo',
      'envidia', 'pesos', 'Marta ', 'Ríos', 'Recién', 'Tarotista', 'Empez', 'carta para', 'Acepto']
txt = re.sub(r'/\*.*?\*/', '', d, flags=re.S)
txt = re.sub(r'^LEG\..*$', '', txt, flags=re.M)
resto = {w: txt.count(w) for w in ES if txt.count(w)}
print('castellano que queda (fuera de comentarios):', resto)

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(d)
print('OK', os.path.join(OUT, 'index.html'), len(d.encode()) // 1024, 'KB')
