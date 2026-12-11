# Vidas Pasadas FR: traduce el quiz argentino al francés SIN tocar diseño ni lógica.
# Pares exactos (cada uno tiene que aparecer al menos una vez) -> assert.
# Uso: python3 build_fr.py [embed_iframe.txt]
import sys, os, re
SRC = os.path.expanduser('~/Desktop/Vidas Pasadas/landing/quiz-vidas-pasadas.html')
OUT = os.path.expanduser('~/Desktop/Vidas Pasadas/frances/landing/quiz-vies-anterieures.html')
s = open(SRC, encoding='utf-8').read()

P = [
 ('<html lang="es-AR">', '<html lang="fr-FR">'),
 ('<title>Test de Vida Pasada — Test Gratis</title>', '<title>Test de Vie Antérieure — Test Gratuit</title>'),
 ('>Contacto</a>', '>Contact</a>'),
 ('>Política de Privacidad</a>', '>Politique de confidentialité</a>'),
 ('>Términos de Uso</a>', '>Conditions d’utilisation</a>'),
 ('>QUIERO MI LECTURA</a>', '>JE VEUX MA LECTURE</a>'),
 # VSL: el embed francés lo pasa Santiago; mientras tanto, vacío (la oferta se destapa sola)
 (re.search(r'<template id="vsl-template">.*?</template>', s, re.S).group(0), '<template id="vsl-template"></template>'),
 ("MARCA          : 'Vidas Pasadas'", "MARCA          : 'Vies Antérieures'"),
 ("EMPRESA        : 'Vidas Pasadas'", "EMPRESA        : 'Vies Antérieures'"),
 ('PRECIO         : 16999,', 'PRECIO         : 14.90,'),
 ('PRECIO_TACHADO : 374700,        /* el stack del VSL: 270.000 + 29.900 + 44.900 + 29.900 = 374.700 · ahorro 357.701 = 95% OFF */',
  'PRECIO_TACHADO : 338,           /* el stack del VSL FR: 247 + 27 + 37 + 27 = 338 € · ahorro 323,10 € = 96% */'),
("SEGUNDOS_OFERTA: 450,           /* Santiago (9/12): toda la oferta de abajo (cuenta encontrada, ritual, botón) aparece en el 7:30 del VSL. Sin embed, se destapa al toque */",
 "SEGUNDOS_OFERTA: 435,           /* = el 7:30 del VSL argentino, misma frase («laisse-moi te dire ce qui y sera écrit»), en el 7:15 del VSL francés */"),
 ("function pesos(n){ return '$' + n.toLocaleString('es-AR'); }",
  "function pesos(n){ return n.toLocaleString('fr-FR', { minimumFractionDigits: (n % 1 ? 2 : 0), maximumFractionDigits: 2 }) + ' €'; }"),
 ("var cuota  = Math.round(CONFIG.PRECIO / CONFIG.CUOTAS);", "var cuota  = Math.ceil(CONFIG.PRECIO / CONFIG.CUOTAS * 100) / 100;"),
 ("var ahorro = CONFIG.PRECIO_TACHADO - CONFIG.PRECIO;", "var ahorro = Math.round((CONFIG.PRECIO_TACHADO - CONFIG.PRECIO) * 100) / 100;"),
 ("['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']",
  "['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre','Novembre','Décembre']"),
 ('data-back>← Volver</button>', 'data-back>← Retour</button>'),
 ("'Paso ' + paso + ' de ' + TOTAL_PREG", "'Étape ' + paso + ' sur ' + TOTAL_PREG"),
 ('<span class="badge">TEST GRATIS</span>', '<span class="badge">TEST GRATUIT</span>'),
 ('Descubrí <b>quién fuiste</b> en una <em>vida pasada</em>', 'Découvre <b>qui tu as été</b> dans une <em>vie antérieure</em>'),
 ('Respondé 7 preguntas rápidas. Tus <strong>números</strong> muestran quién fuiste — y por qué eso explica tanto de lo que te pasa hoy.',
  'Réponds à 7 questions rapides. Tes <strong>nombres</strong> montrent qui tu as été — et pourquoi ça explique tant de choses dans ta vie d’aujourd’hui.'),
 ('<p class="sosTxt">Sos:</p>', '<p class="sosTxt">Tu es :</p>'),
 ('<div class="lb">MUJER</div>', '<div class="lb">FEMME</div>'),
 ('<div class="lb">VARÓN</div>', '<div class="lb">HOMME</div>'),
 ('⏱ Lleva menos de 2 minutos · 🔒 100% anónimo', '⏱ Moins de 2 minutes · 🔒 100 % anonyme'),
 # estaciones del hemisferio norte
 ("var est = { 0:'Verano', 3:'Otoño', 6:'Invierno', 9:'Primavera' };", "var est = { 0:'Hiver', 3:'Printemps', 6:'Été', 9:'Automne' };"),
 ("var lbl = { 0:'Diciembre – Febrero', 3:'Marzo – Mayo', 6:'Junio – Agosto', 9:'Septiembre – Noviembre' };",
  "var lbl = { 0:'Décembre – Février', 3:'Mars – Mai', 6:'Juin – Août', 9:'Septembre – Novembre' };"),
 ("titulo('¿En qué <em>mes</em> naciste?')", "titulo('Tu es né' + g('e','') + ' quel <em>mois</em> ?')"),
 ("titulo('¿Y qué <em>día</em>?')", "titulo('Et quel <em>jour</em> ?')"),
 ("titulo('¿En qué <em>década</em> naciste?')", "titulo('Dans quelle <em>décennie</em> es-tu né' + g('e','') + ' ?')"),
 ("titulo('¿Y en qué <em>año</em>?')", "titulo('Et en quelle <em>année</em> ?')"),
 ("g('Casada o en pareja','Casado o en pareja')", "g('Mariée ou en couple','Marié ou en couple')"),
 ("g('Separada','Separado')", "g('Séparée','Séparé')"),
 ("g('Viuda','Viudo')", "g('Veuve','Veuf')"),
 ("g('Soltera','Soltero')", "g('Célibataire','Célibataire')"),
 ("titulo('Hoy <em>estás</em>:')", "titulo('Aujourd’hui, <em>tu es</em> :')"),
 ("[['💰','Dinero'], ['❤️','Amor'], ['🌿','Salud'], ['🧘','Paz y felicidad']]", "[['💰','Argent'], ['❤️','Amour'], ['🌿','Santé'], ['🧘','Paix et bonheur']]"),
 ("titulo('¿Qué área de tu vida parece <em>trabarse</em> siempre en el mismo punto?')",
  "titulo('Quel domaine de ta vie semble toujours <em>bloquer</em> au même endroit ?')"),
 ("['🌀','Se cae a último momento']", "['🌀','Tout tombe à l’eau au dernier moment']"),
 ("['⚡','Aparece un imprevisto']", "['⚡','Un imprévu arrive']"),
 ("['🤝','Termina en manos de otro']", "['🤝','Ça finit entre les mains de quelqu’un d’autre']"),
 ("g('Yo misma me trabo','Yo mismo me trabo')", "g('Je me bloque moi-même','Je me bloque moi-même')"),
 ("titulo('Cuando algo bueno está por <em>salir bien</em>, ¿qué suele pasar?')",
  "titulo('Quand quelque chose de bien est sur le point de <em>réussir</em>, que se passe-t-il en général ?')"),
 ("titulo('¿Cuál es tu <em>nombre</em>?')", "titulo('Quel est ton <em>prénom</em> ?')"),
 ('Tu lectura se arma con tu nombre y tu fecha. Nada más.', 'Ta lecture se construit avec ton prénom et ta date. Rien de plus.'),
 ('placeholder="Escribí tu nombre"', 'placeholder="Écris ton prénom"'),
 ('>TOCÁ PARA CONTINUAR</button>', '>TOUCHE POUR CONTINUER</button>'),
 ("Analizando tus respuestas, ", "Analyse de tes réponses, "),
 ('Reduciendo tu fecha de nacimiento', 'Réduction de ta date de naissance'),
 ('Cruzando tu número con tu nombre', 'Croisement de ton nombre avec ton prénom'),
 ('Buscando el patrón que se repite', 'Recherche du schéma qui se répète'),
 ('Abriendo tu registro de vida pasada', 'Ouverture de ton registre de vie antérieure'),
 ("<div class=\"resKick\">Vida pasada de</div>", "<div class=\"resKick\">Vie antérieure de</div>"),
 ('<i>Tu camino</i>', '<i>Ton chemin</i>'),
 ('<i>Tu día</i>', '<i>Ton jour</i>'),
 ('<i>Tu número kármico</i>', '<i>Ton nombre karmique</i>'),
 ('Dos de tus tres números ya están a la vista. El tercero —el que arrastrás de antes— se abre en la lectura.',
  'Deux de tes trois nombres sont déjà visibles. Le troisième — celui que tu traînes d’avant — s’ouvre dans la lecture.'),
 ('Tu cuenta ya está encontrada', 'Ta dette a été trouvée'),
 ('El <em>Ritual de Saldo Kármico</em> de ', 'Le <em>Rituel de Solde Karmique</em> de '),
 ("<b>Ritual de Saldo Kármico</b>: Elías encuentra todas las vidas que te siguen cobrando y cierra cada cuenta, una por una, a mano, en 24 horas.' + val(270000)",
  "<b>Rituel de Solde Karmique</b> : Elías retrouve toutes les vies qui continuent de te faire payer et ferme chaque dette, une par une, à la main, en 24 heures.' + val(247)"),
 ("<b>Tu Mapa de las Vidas Pasadas</b>: tu número kármico, el nombre que llevaste en otra vida, por qué la cuenta vuelve siempre en ' + esc(areaTxt()) + ' y la prueba de cada cuenta cerrada.'",
  "<b>Ta Carte des Vies Antérieures</b> : ton nombre karmique, le nom que tu as porté dans une autre vie, pourquoi la dette revient toujours dans ' + esc(areaTxt()) + ' et la preuve de chaque dette fermée.'"),
 ("<b>Regalo 1 · El Alivio de la Primera Noche</b>: un audio de 7 minutos para escuchar hoy mismo antes de dormir.' + val(29900)",
  "<b>Cadeau 1 · Le Soulagement de la Première Nuit</b> : un audio de 7 minutes à écouter dès ce soir avant de dormir.' + val(27)"),
 ("<b>Regalo 2 · El Mapa de los Vínculos Kármicos</b>: quién de tu familia carga una cuenta vieja con vos.' + val(44900)",
  "<b>Cadeau 2 · La Carte des Liens Karmiques</b> : qui, dans ta famille, porte une vieille dette avec toi.' + val(37)"),
 ("<b>Regalo 3 · El Calendario de tus Días de Mayor Fuerza</b>: el año entero, calculado desde tu fecha.' + val(29900)",
  "<b>Cadeau 3 · Le Calendrier de tes Jours de Plus Grande Force</b> : l’année entière, calculée à partir de ta date.' + val(27)"),
 ('<div class="kk">Adentro de tu Mapa</div>', '<div class="kk">Dans ta Carte</div>'),
 ('<h4>Tu retrato de vida pasada</h4>', '<h4>Ton portrait de vie antérieure</h4>'),
 ('Se revela con tu Mapa, junto a tu nombre de otra vida', 'Il se révèle avec ta Carte, avec ton nom d’une autre vie'),
 ("'<div class=\"vtot\">Todo sumado: <s>'", "'<div class=\"vtot\">Valeur totale : <s>'"),
 ("'<span class=\"ahorro\">Ahorrás ' + pesos(ahorro) + ' · ' + off + '% OFF</span>'",
  "'<span class=\"ahorro\">Tu économises ' + pesos(ahorro) + ' · −' + off + ' %</span>'"),
 ("'<div class=\"cuotas\">o <b>' + CONFIG.CUOTAS + ' cuotas de ' + pesos(cuota) + '</b> con Mercado Pago</div>'",
  "'<div class=\"cuotas\">ou <b>' + CONFIG.CUOTAS + ' × ' + pesos(cuota) + '</b> sans frais</div>'"),
 ('>QUIERO MI RITUAL DE SALDO</a>', '>JE VEUX MON RITUEL DE SOLDE</a>'),
 ('<span>⚡ El audio, al instante</span><span>🔒 Pago seguro</span><span>↩️ Garantía de 30 días</span>',
  '<span>⚡ L’audio, immédiatement</span><span>🔒 Paiement sécurisé</span><span>↩️ Garantie 30 jours</span>'),
 ('font-size="10.5" letter-spacing="1.2" fill="url(#sg)">DIAS</text>', 'font-size="10.5" letter-spacing="1.2" fill="url(#sg)">JOURS</text>'),
 ('fill="#A99CC4">GARANTIA</text>', 'fill="#A99CC4">GARANTIE</text>'),
 ('<p><b>Garantía de apretón de manos.</b> Si en cualquier momento de los <b>30 días</b> sentís que no es para vos, escribinos y te devolvemos cada peso. Sin preguntas. Y los tres regalos te quedan igual.</p>',
  '<p><b>Garantie poignée de main.</b> Si à n’importe quel moment pendant les <b>30 jours</b> tu sens que ce n’est pas pour toi, écris-nous et on te rembourse jusqu’au dernier centime. Sans questions. Et les trois cadeaux restent à toi.</p>'),
 ("'Pago único · Sin suscripción · El audio te llega al instante y tu Mapa, al mail en hasta 24 horas</p>'",
  "'Paiement unique · Sans abonnement · L’audio arrive immédiatement et ta Carte, par e-mail sous 24 heures</p>'"),
 ("(n ? 'Valor ' + pesos(n) : 'Incluido')", "(n ? 'Valeur ' + pesos(n) : 'Inclus')"),
 ("['el dinero','el amor','la salud','tu paz']", "['l’argent','l’amour','la santé','ta paix']"),
 ("'<div class=\"tag\">Tu lectura en video</div>'", "'<div class=\"tag\">Ta lecture en vidéo</div>'"),
 ("'<p>Acá va el VSL vertical. Pegá el <code>&lt;iframe&gt;</code> dentro de <code>&lt;template id=\"vsl-template\"&gt;</code>.</p>'",
  "'<p>La vidéo arrive dans un instant.</p>'"),
 ("av.innerHTML = '⚠️ <b>Falta el VSL.</b> Hasta que lo pegues, la oferta se destapa sola. '\n                 + 'Cuando esté el video, poné los segundos en <code>SEGUNDOS_OFERTA</code>.';\n    ratio.parentNode.parentNode.insertBefore(av, ratio.parentNode.nextSibling);",
  "av.innerHTML = '';"),
 ("'. Todos los derechos reservados.<br>'", "'. Tous droits réservés.<br>'"),
 ("'Este test es de entretenimiento y acompañamiento personal. No reemplaza asesoramiento médico, psicológico ni financiero.'",
  "'Ce test est proposé à titre de divertissement et d’accompagnement personnel. Il ne remplace pas un avis médical, psychologique ou financier.'"),
 ("E.nombre = E.nombre || 'Ana';", "E.nombre = E.nombre || 'Sophie';"),
]
falta = [a[:90] for a, b in P if a not in s]
assert not falta, 'NO ESTÁN: ' + repr(falta)
for a, b in P:
    s = s.replace(a, b)

if len(sys.argv) > 1:  # embed de Panda en francés
    ifr = open(sys.argv[1], encoding='utf-8').read().strip()
    assert ifr.startswith('<iframe') and ifr.endswith('</iframe>')
    s = s.replace('<template id="vsl-template"></template>', '<template id="vsl-template">' + ifr + '</template>')

# control: que no quede castellano visible
vis = re.sub(r'data:[^"\')]+', '', s)
for w in ['Volver', 'Paso ', 'naciste', 'Ritual de Saldo', 'cuotas de', 'Regalo ', 'Mapa de', 'Tocá', 'Escribí', 'Mercado Pago', 'GRATIS', ' vos']:
    assert w not in vis, 'QUEDÓ: ' + w
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
open(os.path.join(os.path.dirname(OUT), 'PEGAR-EN-IMPULTIENDA.txt'), 'w', encoding='utf-8').write(s)
print('OK', len(s), OUT)
