# textos de tienda FR y DA: productos, 4 upsells TSL y 4 downsells. Genera todo_fr.json y todo_da.json
import json,re,datetime,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def red(n):
    while n>9: n=sum(map(int,str(n)))
    return n
DD={k:{} for k in range(1,10)};d=datetime.date(2027,1,1)
while d.year==2027: DD[red(red(d.day)+red(d.month)+red(2027))].setdefault(d.month,[]).append(d.day);d+=datetime.timedelta(1)
O=lambda x:f'<span class="oculto">{x}</span>'
def tsl(intro,relato,baj,ic,cs,cb,lin,campos,tipeo,cuerpo,si,abre,todo,cita,frase,pd,no): return locals()
ABC='A=1 B=2 C=3 D=4 E=5 F=6 G=7 H=8 I=9 J=1 K=2 L=3 M=4 N=5 O=6 P=7 Q=8 R=9 S=1 T=2 U=3 V=4 W=5 X=6 Y=7 Z=8'
X={}
# ------------------------------------------------------------------ FR
M='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
TAB='\n'.join(f'Nombre du destin {k} : '+' ; '.join(f'{M[m-1]} {", ".join(map(str,v))}' for m,v in DD[k].items()) for k in DD)
LET=f"Valeur des lettres : {ABC}. Les accents ne comptent pas (É = E, Ç = C) et œ se compte comme O + E."
GOR="Nombre du destin : on réduit à un seul chiffre le jour, le mois et l'année séparément, on additionne les trois, puis on réduit encore à un seul chiffre. Exemple : 14/03/1968 = 5 + 3 + 6 = 14, donc 5."
TONO="Tutoiement, au féminin quand un accord est nécessaire, avec la voix chaleureuse et simple d'Anaya Sharma, guide en numérologie indienne. Français de France naturel, phrases courtes, aucun mot espagnol ni anglais. Pas de témoignages inventés, aucune promesse d'argent, de santé ou de résultat garanti, rien d'effrayant. Au début du livre, une seule phrase : contenu de développement personnel et de divertissement, qui ne remplace pas un avis médical, juridique ou financier."
N="L'Ancien Rituel de Numérologie Indienne"
PROD=[dict(n='P',t=N,p='16.90',d=f'''La lecture complète de tes nombres et le rituel des 3 nuits, pas à pas.

Contenu du livre, dans cet ordre :
1. Comment utiliser ce livre et quoi préparer : une feuille blanche, un stylo, un endroit calme pendant 10 minutes.
2. Le nombre du destin. {GOR} Après l'exemple, une feuille de calcul vide à remplir et la signification de chaque nombre de 1 à 9, une page par nombre.
3. Le nombre du nom. {LET} On additionne toutes les lettres du nom complet. Un tableau clair, deux exemples calculés et une feuille de calcul vide.
4. Les trois nombres qui bloquent : 8 (blocage karmique), 5 (difficultés avec l'argent), 1 (manque de confiance). Pour chacun : comment il se montre au quotidien, où il pèse, des questions pour s'observer et un court exercice écrit.
5. Le nombre maître. Calcul exact : somme de toutes les lettres du nom complet multipliée par 2, plus le jour de naissance multiplié par 3, plus l'année de naissance. On regarde seulement le dernier chiffre du résultat : 0 ou 5 = 11 ; 1 ou 6 = 22 ; 2 ou 7 = 33 ; 3 ou 8 = 44 ; 4 ou 9 = 88. Exemple : un nom dont la somme est 38, née le 14, en 1968 : 76 + 42 + 1968 = 2086, dernier chiffre 6, donc le nombre maître est 22. Une feuille de calcul vide. Ensuite, deux pages sur chaque nombre maître : 11, 22, 33, 44, 88.
6. L'ancien rituel des 3 nuits : on écrit le nombre maître au centre d'une feuille blanche, on dit à voix basse le mantra en sanskrit « Om Gam Ganapataye Namaha » avec la prononciation et le sens, on plie la feuille 3 fois et on la glisse sous le matelas pendant 3 nuits de suite. Une page par nuit : quoi faire, quoi écrire, quoi observer. Et quoi faire de la feuille le quatrième matin.
7. Les 7 jours d'après : une page par jour avec une phrase, une petite action et un espace pour écrire.
8. Questions fréquentes : je me suis trompée en écrivant, j'ai raté une nuit, j'ai changé de nom de famille, puis-je refaire le rituel.'''),
dict(n='B1',t='Cadeau 1 · La révision de ton prénom',p='0',d=f'''Guide pratique pour réviser ton prénom, ton surnom et ta signature, lettre par lettre.

Contenu : {LET} Comment additionner chaque nom séparément : prénom, nom de famille, nom de jeune fille, surnom et le nom avec lequel tu signes. Comment réduire à un seul chiffre. La signification de chaque résultat de 1 à 9 dans un nom. Ce qui se passe quand le nom de la carte d'identité et le nom que tout le monde utilise ne donnent pas le même nombre. La révision de la signature : 10 signes simples à vérifier et une petite correction pour chacun. 12 exemples calculés avec des prénoms courants en France, chaque calcul exact selon le tableau. Feuilles de travail vides pour réviser 5 noms. Un plan de 7 jours pour pratiquer la nouvelle signature. Préciser qu'il n'est pas nécessaire de changer de nom officiellement.'''),
dict(n='B2',t="Cadeau 2 · Les Dates Secrètes de l'Argent 2027",p='0',d=f'''Le calendrier de tes jours forts de 2027 selon ton nombre du destin, mois par mois.

Contenu : {GOR} Ensuite, un chapitre par nombre du destin de 1 à 9 avec tous ses jours forts de 2027. Utiliser exactement les dates de ce tableau, sans en ajouter, en retirer ni en changer aucune :
{TAB}'''),
dict(n='U1',t='Le cahier de mon père : 21 rituels des nombres',p='59.90',d='''21 petits rituels avec des nombres, un par jour, avec ce qu'il y a déjà à la maison : une feuille, un stylo, une bougie, un verre d'eau, une pièce, du riz, du sel.

Contenu : comment utiliser ce cahier après le rituel des 3 nuits. 21 rituels numérotés du jour 1 au jour 21, chacun sur deux pages : le nombre du jour, ce qu'il faut, à quelle heure, où dans la maison, les étapes une par une, une phrase à dire à voix haute, le signe à observer et un espace pour écrire. Les 7 premiers pour le nombre 8 (alléger un vieux poids), les 7 suivants pour le nombre 5 (ordre et calme autour de l'argent), les 7 derniers pour le nombre 1 (confiance). Le rituel hebdomadaire à garder après le jour 21. Un tableau de suivi de 21 jours. Règles de sécurité avec les bougies. Présenter le cahier comme des rituels inspirés de la tradition, sans affirmer de faits historiques.'''),
dict(n='U2',t='Les nombres de tes proches',p='39.90',d=f'''Un carnet de travail pour calculer les nombres de ton conjoint, de tes enfants, de tes parents et de tes frères et sœurs, et comprendre ce qui se répète entre vous.

Contenu : {GOR} {LET} Feuilles de calcul vides pour 8 personnes. Le profil de chaque nombre de 1 à 9 comme conjoint, comme enfant et comme parent : ce dont il a besoin, ce qui l'agace, comment lui parler. Les 45 combinaisons entre deux nombres (de 1 avec 1 à 9 avec 9), un paragraphe par combinaison : ce qui marche, où ça coince, une phrase qui aide. Le rituel de famille : une feuille pour deux prénoms. 10 phrases pour ouvrir une conversation après une période de distance. Quand il vaut mieux laisser et ne pas insister. Respecter la vie privée : ne pas utiliser les nombres pour juger ou décider à la place de quelqu'un.'''),
dict(n='U3',t='Couper le lien familial',p='20.90',d=f'''Un guide court pour repérer ce qui passe d'une génération à l'autre dans les nombres, et marquer le point final.

Contenu : l'arbre des nombres sur 3 générations avec une page à remplir : grands-parents, parents, toi, enfants et petits-enfants. {GOR} Comment trouver le nombre qui revient dans la famille. 9 schémas, un pour chaque nombre qui revient : à quoi il ressemble, d'où il peut venir, ce qu'on peut faire autrement. La lettre de clôture : un texte prêt à remplir. Le rituel du lien : un fil, trois nœuds et des ciseaux, en étapes claires. Une phrase de bénédiction pour les enfants et les petits-enfants. Un plan de 7 jours pour une seule nouvelle habitude. Quand il vaut mieux consulter un professionnel.'''),
dict(n='U4',t='Tes 90 jours : le journal des signes',p='59.90',d='''Un journal guidé pour les 90 jours qui suivent le rituel, avec un dictionnaire des nombres qui se répètent.

Contenu : comment utiliser le journal en 3 minutes par jour. Le dictionnaire des nombres qui se répètent : 11:11, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1010, 1212, 1234 et les heures doubles, avec pour chacun un sens, une question et une petite action. Le test des 5 questions : signe ou coïncidence. 90 jours numérotés du jour 1 au jour 90, sans en sauter un seul, chaque jour avec un nombre, une question courte et une action. Des pauses de bilan aux jours 7, 30, 60 et 90 avec des questions. La page « Ce qui a changé », avant et après. Rappeler que les signes sont un outil d'observation et non une prédiction.''')]
for p in PROD: p['d']+='\n\n'+TONO;p['c']=''
UP={
'UP1':tsl("Ta commande est en cours d'enregistrement…",["Ton rituel est déjà en route vers toi.","Dans trois nuits, tu retireras la feuille de dessous ton matelas.","Et là, tu me demanderas : <em>et demain matin, je fais quoi ?</em>"],"C'est ce qui prolonge le rituel pendant les 21 jours qui suivent.",'📖','De la maison de mon père','21 rituels des nombres',
 [('3 nuits','ton rituel'),('Jours 1 à 21','un rituel par jour'),('Ensuite','une fois par semaine')],
 [('Le premier rituel',f"avec {O('un verre d’eau')} et {O('une feuille pliée')}, près de {O('la porte d’entrée')}"),('La pièce',f"une pièce avec {O('ton nombre')}, dans {O('le tiroir de la cuisine')}"),('Celui de la dernière page',f"le rituel que {O('l’on refait chaque semaine')}")],
 ['Les 21 rituels sont déjà dans l’ordre…','Chacun a son heure et sa place…','Il ne te reste qu’à les ajouter.'],
 ["Le rituel des trois nuits ouvre. Mais une habitude de plusieurs années ne change pas en trois nuits, et elle t'attend le quatrième jour, quand tout redevient comme d'habitude.","Mon père m'a appris une chose simple : <b>ce qu'on fait chaque jour est plus fort que ce qu'on fait une seule fois</b>. Alors j'ai mis ses petits rituels dans l'ordre : une semaine pour le nombre 8, une semaine pour le nombre 5 et une semaine pour le nombre 1."],
 'Oui, je veux les 21 rituels',
 [('21 rituels, un par jour',"Avec une feuille, une bougie, de l'eau, du sel et tout ce que tu as déjà chez toi."),("L'heure et la place",'Chaque rituel te dit quand le faire et où.'),('Le signe à observer',"Et un espace pour écrire ce qui s'est passé ce jour-là."),('Le rituel de la semaine',"Ce que l'on continue de faire après le jour 21.")],
 'Tu les reçois en PDF par e-mail, avec ton rituel.','Trois nuits ouvrent la porte.<br>21 jours t’apprennent à la garder ouverte.','<span class="mark">continuer après la troisième nuit</span>',"Il s'ajoute à ta commande, à la même adresse e-mail, sans ressaisir ta carte, avec la même garantie de 30 jours.",'Non merci, le rituel des 3 nuits me suffit'),
'UP2':tsl("Ta commande est en cours d'enregistrement…",["Il y a quelqu'un dans ta famille","avec qui ça finit toujours par la même dispute.","Ce n'est peut-être pas son caractère. <em>Ce sont peut-être deux nombres qui ne parlent pas la même langue</em>."],"C'est ce qui te montre ce qui se passe entre ton nombre et le sien.",'💞','Pour les gens que tu aimes','Les nombres de tes proches',
 [('Son nom','et sa date'),('10 minutes','de calcul'),('La combinaison','entre vous')],
 [('Ce qu’il te faut',f"{O('son nom complet')} et {O('sa date de naissance')}"),('Ton nombre avec le sien',f"où ça {O('fonctionne')} et où ça {O('coince')}"),('La phrase qui ouvre',f"quoi dire à {O('un nombre 8')} après une période de distance")],
 ['Les 45 combinaisons sont déjà dedans…','Conjoint, enfants, parents, frères et sœurs…','Il ne te reste qu’à écrire son nom.'],
 ["Tu calcules tes nombres, et d'un coup beaucoup de choses s'expliquent. Et tout de suite, la question arrive : et ma fille ? et mon mari ?","Tu sais déjà à qui tu penses en ce moment. <b>Avec ce carnet, tu calcules son nombre toi-même</b>, et tu vois noir sur blanc ce dont cette personne a besoin, ce qui l'agace et comment lui parler."],
 'Oui, je veux les nombres de mes proches',
 [('Des feuilles de calcul pour 8 personnes','Tu écris le nom et la date, et le tableau fait le reste.'),('9 profils','Chaque nombre comme conjoint, comme enfant et comme parent.'),('45 combinaisons','Ce qui marche entre vous, et où ça coince.'),('10 phrases pour rouvrir le dialogue','Pour le moment où tu veux te rapprocher.')],
 'Tu le reçois en PDF par e-mail.','Tu comprends déjà ton nombre.<br>Maintenant, comprends celui de la personne en face de toi.','<span class="mark">comprendre les tiens</span>',"Il s'ajoute à ta commande sans ressaisir ta carte, avec une garantie de 30 jours.",'Non merci, mes nombres me suffisent'),
'UP3':tsl("Ta commande est en cours d'enregistrement…",["Pense un instant à ta mère.","Et à ta fille, ou à ton petit-fils.","<em>Combien de fois as-tu vu la même histoire se répéter ?</em>"],"C'est ce qui t'aide à dire : ça s'arrête ici.",'✂️','Ce qui passe de génération en génération','Couper le lien familial',
 [('Avant','grands-parents et parents'),('Aujourd’hui','toi'),('Après','enfants et petits-enfants')],
 [('Le nombre qui revient',f"chez {O('ta grand-mère')}, chez {O('ta mère')} et chez {O('tes enfants')}"),('Ce qu’il faut faire',f"{O('un fil')}, {O('trois nœuds')} et {O('des ciseaux')}"),('Les mots',f"{O('la lettre de clôture')}, prête à remplir")],
 ['L’arbre des nombres sur 3 générations est prêt…','La lettre de clôture est déjà écrite…','Il ne te reste qu’à remplir les prénoms.'],
 ["Il y a des choses que tu n'as pas choisies. Tu les as reçues à la maison : comment on parle d'argent, de quoi on a peur, sur quoi on se tait.","Dans ce guide, tu dessines l'arbre des nombres de ta famille, tu trouves celui qui revient, <b>et tu fais un rituel court et clair pour y mettre fin</b>. Sans te mêler de la vie de personne."],
 "Oui, je veux que ça s'arrête avec moi",
 [('L’arbre des nombres sur 3 générations','Une page à remplir, des grands-parents aux petits-enfants.'),('Les 9 schémas','À quoi ressemble chaque nombre qui revient, et ce qu’on peut faire autrement.'),('Le rituel du lien','Un fil, trois nœuds et des ciseaux, pas à pas.'),('La lettre de clôture et la bénédiction','Pour tes enfants et tes petits-enfants.')],
 'Tu le reçois en PDF par e-mail.','Tu n’as pas choisi ce que tu as reçu.<br>Mais tu choisis ce que tu transmets.','<span class="mark">que ça s’arrête avec toi</span>',"Cette fois, c'est aussi pour eux. Il s'ajoute à ta commande sans ressaisir ta carte, avec une garantie de 30 jours.",'Non merci, je laisse les choses comme ça'),
'UP4':tsl("Ta commande est en cours d'enregistrement…",["11:11 sur l'horloge.","Le même nombre sur une plaque, sur un ticket, sur une porte.","Et tu te dis : <em>c'est un signe, ou juste une coïncidence ?</em>"],"C'est ce qui t'aide à lire les nombres pendant les 90 prochains jours.",'🔔','Tes 90 prochains jours','Le journal des signes',
 [('Jour 7','première pause'),('Jour 30','ce qui change'),('Jour 90','avant et après')],
 [('Tu as vu 11:11',f"ça veut dire {O('commencer quelque chose')}"),('Tu as vu 888',f"ça veut dire {O('ranger et recevoir')}"),('Le test',f"{O('5 questions')} : signe ou coïncidence")],
 ['Les 90 jours sont déjà numérotés…','Une question et une action par jour…','3 minutes par jour, pas plus.'],
 ["Après le rituel, tu commences à faire attention. Un nombre qui revient, un appel inattendu, quelqu'un qui réapparaît. Et au bout d'une semaine, on ne se souvient plus de ce qui s'est passé, ni quand.","<b>Ce qu'on n'écrit pas s'oublie</b>. Ce journal t'accompagne jour après jour, avec un dictionnaire des nombres qui se répètent et des pauses aux jours 7, 30, 60 et 90, pour que tu voies de tes yeux ce qui a changé."],
 'Oui, je veux le journal',
 [('Le dictionnaire des nombres qui se répètent','11:11, 222, 777, 888 et d’autres, avec un sens et une petite action.'),('90 jours guidés','Une question et une action chaque jour.'),('Le test des 5 questions','Pour distinguer un signe d’une coïncidence.'),('4 pauses de bilan','Aux jours 7, 30, 60 et 90.')],
 'Tu le reçois en PDF par e-mail.','Tu peux te dire : coïncidence.<br>Et tu peux aussi l’écrire, et vérifier.','<span class="mark">ne pas oublier ce que tu as vu</span>',"C'est le dernier écran, promis. Il s'ajoute à ta commande sans ressaisir ta carte, avec une garantie de 30 jours.",'Non merci, je m’en souviendrai sans aide')}
DS={'DS1':('Attends. Ne laisse pas le prix décider à ta place.','Les 21 rituels des nombres : un par jour, avec ce que tu as déjà chez toi, chacun avec son heure, sa place et le signe à observer. Tourne la roue, une seule fois.','Non merci, je continue sans les rituels'),
'DS2':('Dernière chance, seulement sur cet écran.','Les nombres de tes proches : des feuilles de calcul pour 8 personnes, 9 profils et 45 combinaisons, pour comprendre ce qui se passe entre vous. Tourne une seule fois.','Non merci, mes nombres me suffisent'),
'DS3':('Avant de continuer : encore un tour.','Couper le lien familial : l’arbre des nombres sur 3 générations, le rituel du fil et la lettre de clôture déjà prête. Tourne une seule fois.','Non merci, je laisse les choses comme ça'),
'DS4':('Le dernier tour, promis.','Le journal des signes : 90 jours guidés, 3 minutes par jour, avec le dictionnaire des nombres qui se répètent. Tourne une seule fois.','Non merci, je m’en souviendrai sans aide')}
X['fr']=dict(PROD=PROD,UP=UP,DS=DS,marca='✦ Numérologie indienne · Anaya',eye='Un instant · ne ferme pas encore',h1='Si tu ne dois prendre qu’une seule chose de plus,<br>que ce soit <em>celle-ci</em>.',cand="🔒 Se débloque dès que tu l'ajoutes à ta commande.",fin=('Si tu ne prends qu’une seule chose de plus, que ce soit pour ','.'),pd='P.-S.',
 legal="Prix : {price}. Paiement unique, débité sur la même carte que ta commande.<br>En cliquant sur le bouton, tu acceptes les conditions générales, y compris le débit du montant affiché sur cet écran pour cette offre supplémentaire.",
 brand='Numérologie <b>Indienne</b>',steps='<span class="ok">✓ Achat</span><span class="now">🎁 {n} sur 4</span>',etapa='Étape',spin='Tourner la roue',ln='Paiement unique · seulement sur cet écran',yes='Oui, je le veux',safe='🔒 Débité sur la même carte, sans rien ressaisir',res=(" % de réduction",", la valeur la plus haute de la roue."," Valable seulement sur cet écran."))
# ------------------------------------------------------------------ DA
M='januar februar marts april maj juni juli august september oktober november december'.split()
TAB='\n'.join(f'Skæbnetal {k}: '+'; '.join(f'{M[m-1]} {", ".join(map(str,v))}' for m,v in DD[k].items()) for k in DD)
LET=f"Bogstavernes værdi: {ABC}. Æ tælles som A + E, Ø tælles som O, og Å tælles som A."
GOR="Skæbnetallet: Man reducerer dagen, måneden og året hver for sig til ét ciffer, lægger de tre sammen og reducerer igen til ét ciffer. Eksempel: 14.3.1968 = 5 + 3 + 6 = 14, altså 5."
TONO="Skriv i du-form med den varme og enkle stemme, som Anaya Sharma har, vejleder i indisk numerologi. Naturligt, moderne dansk, korte sætninger, ingen norske, svenske, engelske eller spanske ord. Ingen opdigtede udtalelser fra kunder, intet løfte om penge, helbred eller garanteret resultat, intet skræmmende. I begyndelsen af bogen én sætning: Indholdet er til personlig udvikling og underholdning og erstatter ikke lægelig, juridisk eller økonomisk rådgivning."
N='Det Gamle Indiske Numerologiritual'
PROD=[dict(n='P',t=N,p='16.90',d=f'''Den fulde læsning af dine tal og ritualet over 3 nætter, trin for trin.

Bogens indhold, i denne rækkefølge:
1. Sådan bruger du bogen, og det skal du have klar: et hvidt stykke papir, en kuglepen og et roligt sted i 10 minutter.
2. Skæbnetallet. {GOR} Efter eksemplet et tomt beregningsark til at udfylde og betydningen af hvert tal fra 1 til 9, én side til hvert tal.
3. Navnetallet. {LET} Man lægger alle bogstaverne i det fulde navn sammen. En tydelig tabel, to udregnede eksempler og et tomt beregningsark.
4. De tre tal, der blokerer: 8 (karmisk blokering), 5 (problemer med penge), 1 (manglende selvtillid). Til hvert tal: hvordan det viser sig i hverdagen, hvor det tynger, spørgsmål til selvransagelse og en kort skriveøvelse.
5. Mestertallet. Den præcise beregning: summen af alle bogstaver i det fulde navn ganget med 2, plus fødselsdagen ganget med 3, plus fødselsåret. Man ser kun på det sidste ciffer i resultatet: 0 eller 5 = 11; 1 eller 6 = 22; 2 eller 7 = 33; 3 eller 8 = 44; 4 eller 9 = 88. Eksempel: et navn med summen 38, født den 14. i 1968: 76 + 42 + 1968 = 2086, sidste ciffer er 6, altså er mestertallet 22. Et tomt beregningsark. Derefter to sider om hvert mestertal: 11, 22, 33, 44, 88.
6. Det gamle ritual over 3 nætter: Man skriver mestertallet midt på et hvidt stykke papir, siger stille mantraet på sanskrit "Om Gam Ganapataye Namaha" med udtale og betydning, folder papiret 3 gange og lægger det under madrassen 3 nætter i træk. En side til hver nat: hvad du gør, hvad du skriver, hvad du lægger mærke til. Og hvad du gør med papiret den fjerde morgen.
7. De 7 dage bagefter: én side pr. dag med en sætning, en lille handling og plads til at skrive.
8. Ofte stillede spørgsmål: Jeg skrev forkert, jeg sprang en nat over, jeg har skiftet efternavn, kan jeg gentage ritualet.'''),
dict(n='B1',t='Gave 1 · Tjek af dit navn',p='0',d=f'''Praktisk guide til at tjekke dit navn, dit kælenavn og din underskrift, bogstav for bogstav.

Indhold: {LET} Sådan lægger du hvert navn sammen for sig: fornavn, efternavn, pigenavn, kælenavn og det navn, du skriver under med. Sådan reducerer du til ét ciffer. Betydningen af hvert resultat fra 1 til 9 i et navn. Hvad der sker, når navnet i passet og det navn, alle bruger, ikke giver samme tal. Tjek af underskriften: 10 enkle tegn at se efter og en lille rettelse til hvert. 12 udregnede eksempler med almindelige danske navne, hvor hver beregning er korrekt efter tabellen. Tomme arbejdsark til at tjekke 5 navne. En plan på 7 dage til at øve den nye underskrift. Gør det klart, at man ikke behøver at skifte navn officielt.'''),
dict(n='B2',t='Gave 2 · Pengenes Hemmelige Datoer 2027',p='0',d=f'''Kalenderen over dine stærke dage i 2027 efter dit skæbnetal, måned for måned.

Indhold: {GOR} Derefter et kapitel for hvert skæbnetal fra 1 til 9 med alle dets stærke dage i 2027. Brug præcis datoerne i denne tabel uden at tilføje, fjerne eller ændre nogen:
{TAB}'''),
dict(n='U1',t='Min fars notesbog: 21 talritualer',p='59.90',d='''21 små ritualer med tal, ét om dagen, med det, der allerede er i hjemmet: papir, kuglepen, stearinlys, et glas vand, en mønt, ris, salt.

Indhold: Sådan bruger du notesbogen efter ritualet over 3 nætter. 21 nummererede ritualer fra dag 1 til dag 21, hvert på to sider: dagens tal, hvad du skal bruge, hvad tid på dagen, hvor i hjemmet, trinene ét for ét, en sætning at sige højt, tegnet at lægge mærke til og plads til at skrive. De første 7 til tallet 8 (slippe en gammel byrde), de næste 7 til tallet 5 (orden og ro omkring penge), de sidste 7 til tallet 1 (selvtillid). Det faste ugentlige ritual efter dag 21. Et skema til at følge de 21 dage. Sikkerhedsregler med stearinlys. Præsenter notesbogen som ritualer inspireret af traditionen uden at påstå historiske kendsgerninger.'''),
dict(n='U2',t='Dine nærmestes tal',p='39.90',d=f'''En arbejdsbog til at beregne tallene for din partner, dine børn, dine forældre og dine søskende og forstå det, der gentager sig mellem jer.

Indhold: {GOR} {LET} Tomme beregningsark til 8 personer. Profilen for hvert tal fra 1 til 9 som partner, som barn og som forælder: hvad det har brug for, hvad der irriterer det, hvordan man taler med det. De 45 kombinationer af to tal (fra 1 med 1 til 9 med 9), et afsnit til hver kombination: hvad der fungerer, hvor det går i stå, én sætning, der hjælper. Familieritualet: ét ark til to navne. 10 sætninger til at åbne en samtale efter en tid med afstand. Hvornår det er bedst at lade det ligge og ikke presse på. Respekter privatlivet: Brug ikke tallene til at dømme eller bestemme på andres vegne.'''),
dict(n='U3',t='Klip familiebåndet over',p='20.90',d=f'''En kort guide til at finde det, der går i arv fra generation til generation i tallene, og sætte et punktum.

Indhold: Taltræet over 3 generationer med en side til at udfylde: bedsteforældre, forældre, dig, børn og børnebørn. {GOR} Sådan finder du det tal, der går igen i familien. 9 mønstre, ét for hvert tal, der går igen: hvordan det ser ud, hvor det kan komme fra, hvad man kan gøre anderledes. Afslutningsbrevet: en færdig tekst til at udfylde. Snoreritualet: en snor, tre knuder og en saks, i tydelige trin. En velsignelse til børn og børnebørn. En plan på 7 dage til én ny vane. Hvornår det er bedst at tale med en fagperson.'''),
dict(n='U4',t='Dine 90 dage: tegnenes dagbog',p='59.90',d='''En guidet dagbog til de 90 dage efter ritualet med en ordbog over tal, der gentager sig.

Indhold: Sådan bruger du dagbogen på 3 minutter om dagen. Ordbogen over tal, der gentager sig: 11:11, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1010, 1212, 1234 og dobbelte klokkeslæt, hver med en betydning, et spørgsmål og en lille handling. Testen med 5 spørgsmål: tegn eller tilfælde. 90 nummererede dage fra dag 1 til dag 90 uden at springe nogen over, hver dag med et tal, et kort spørgsmål og én handling. Pauser til at gøre status på dag 7, 30, 60 og 90 med spørgsmål. Siden "Hvad har ændret sig", før og efter. Husk at nævne, at tegn er et redskab til at iagttage og ikke en forudsigelse.''')]
for p in PROD: p['d']+='\n\n'+TONO;p['c']=''
UP={
'UP1':tsl('Din bestilling bliver registreret…',['Dit ritual er allerede på vej til dig.','Om tre nætter tager du papiret frem fra under madrassen.','Og så spørger du mig: <em>Hvad gør jeg i morgen tidlig?</em>'],'Det er det, der fører ritualet videre i de næste 21 dage.','📖','Fra min fars hjem','21 talritualer',
 [('3 nætter','dit ritual'),('Dag 1 til 21','ét ritual om dagen'),('Derefter','én gang om ugen')],
 [('Det første ritual',f"med {O('et glas vand')} og {O('et foldet papir')} ved {O('hoveddøren')}"),('Mønten',f"en mønt med {O('dit tal')} i {O('køkkenskuffen')}"),('Det på sidste side',f"ritualet, som {O('man gentager hver uge')}")],
 ['De 21 ritualer ligger allerede i rækkefølge…','Hvert har sit tidspunkt og sit sted…','Du mangler kun at tilføje dem.'],
 ['Ritualet over tre nætter åbner. Men en vane gennem mange år ændrer sig ikke på tre nætter, og den venter på dig på den fjerde dag, når alt er tilbage ved det gamle.','Min far lærte mig noget enkelt: <b>Det, man gør hver dag, er stærkere end det, man gør én gang</b>. Derfor har jeg sat hans små ritualer i rækkefølge: en uge til tallet 8, en uge til tallet 5 og en uge til tallet 1.'],
 'Ja, jeg vil have de 21 ritualer',
 [('21 ritualer, ét om dagen','Med papir, stearinlys, vand, salt og alt det, du allerede har derhjemme.'),('Tidspunktet og stedet','Hvert ritual fortæller dig hvornår og hvor.'),('Tegnet at lægge mærke til','Og plads til at skrive, hvad der skete den dag.'),('Det ugentlige ritual','Det, man bliver ved med efter dag 21.')],
 'Du får dem som PDF på mail sammen med dit ritual.','Tre nætter åbner døren.<br>21 dage lærer dig at holde den åben.','<span class="mark">at fortsætte efter den tredje nat</span>','Det bliver føjet til din bestilling, til samme mail, uden at du skal indtaste dit kort igen, og med samme 30 dages garanti.','Nej tak, ritualet over 3 nætter er nok for mig'),
'UP2':tsl('Din bestilling bliver registreret…',['Der er én i din familie,','hvor det altid ender i det samme skænderi.','Måske er det ikke personens væremåde. <em>Måske er det to tal, der ikke taler samme sprog</em>.'],'Det er det, der viser dig, hvad der sker mellem dit tal og den andens.','💞','Til dem, du holder af','Dine nærmestes tal',
 [('Navnet','og datoen'),('10 minutters','beregning'),('Kombinationen','mellem jer')],
 [('Det skal du bruge',f"{O('det fulde navn')} og {O('fødselsdatoen')}"),('Dit tal sammen med den andens',f"hvor det {O('fungerer')}, og hvor det {O('går i stå')}"),('Sætningen, der åbner',f"hvad du siger til {O('et 8-tal')} efter en tid med afstand")],
 ['De 45 kombinationer er allerede med…','Partner, børn, forældre, søskende…','Du mangler kun at skrive navnet.'],
 ['Du beregner dine egne tal, og pludselig giver mange ting mening. Og med det samme kommer spørgsmålet: Hvad med min datter? Hvad med min mand?','Du ved allerede, hvem du tænker på lige nu. <b>Med denne bog beregner du selv den andens tal</b> og ser sort på hvidt, hvad vedkommende har brug for, hvad der irriterer, og hvordan I kan tale sammen.'],
 'Ja, jeg vil have mine nærmestes tal',
 [('Beregningsark til 8 personer','Du skriver navn og dato, og tabellen klarer resten.'),('9 profiler','Hvert tal som partner, som barn og som forælder.'),('45 kombinationer','Hvad der fungerer mellem jer, og hvor det går i stå.'),('10 sætninger, der åbner en samtale','Til det øjeblik, hvor du gerne vil tættere på igen.')],
 'Du får den som PDF på mail.','Du forstår allerede dit eget tal.<br>Forstå nu tallet hos den, der sidder over for dig.','<span class="mark">at forstå dine nærmeste</span>','Den bliver føjet til din bestilling, uden at du skal indtaste dit kort igen, og med 30 dages garanti.','Nej tak, mine egne tal er nok for mig'),
'UP3':tsl('Din bestilling bliver registreret…',['Tænk et øjeblik på din mor.','Og på din datter eller dit barnebarn.','<em>Hvor mange gange har du set den samme historie gentage sig?</em>'],'Det er det, der hjælper dig med at sige: Hertil og ikke længere.','✂️','Det, der går i arv','Klip familiebåndet over',
 [('Før','bedsteforældre og forældre'),('I dag','dig'),('Efter','børn og børnebørn')],
 [('Tallet, der går igen',f"hos {O('din mormor')}, hos {O('din mor')} og hos {O('dine børn')}"),('Det gør du',f"{O('en snor')}, {O('tre knuder')} og {O('en saks')}"),('Ordene',f"{O('afslutningsbrevet')}, klar til at udfylde")],
 ['Taltræet over 3 generationer er klar…','Afslutningsbrevet er allerede skrevet…','Du mangler kun at udfylde navnene.'],
 ['Der er ting, du ikke selv har valgt. Du fik dem med hjemmefra: hvordan man taler om penge, hvad man er bange for, hvad man tier om.','I denne guide tegner du din families taltræ, finder det tal, der går igen, <b>og laver et kort og tydeligt ritual, der sætter et punktum</b>. Uden at blande dig i nogens liv.'],
 'Ja, det skal stoppe med mig',
 [('Taltræet over 3 generationer','Én side at udfylde, fra bedsteforældre til børnebørn.'),('De 9 mønstre','Hvordan hvert tal, der går igen, ser ud, og hvad man kan gøre anderledes.'),('Snoreritualet','En snor, tre knuder og en saks, trin for trin.'),('Afslutningsbrevet og velsignelsen','Til dine børn og børnebørn.')],
 'Du får den som PDF på mail.','Du valgte ikke, hvad du fik med.<br>Men du vælger, hvad du giver videre.','<span class="mark">at det stopper med dig</span>','Denne gang er det også for deres skyld. Den bliver føjet til din bestilling, uden at du skal indtaste dit kort igen, og med 30 dages garanti.','Nej tak, jeg lader det være, som det er'),
'UP4':tsl('Din bestilling bliver registreret…',['11:11 på uret.','Det samme tal på en nummerplade, på en bon, på en dør.','Og du tænker: <em>Er det et tegn eller bare et tilfælde?</em>'],'Det er det, der hjælper dig med at læse tallene i de næste 90 dage.','🔔','Dine næste 90 dage','Tegnenes dagbog',
 [('Dag 7','første pause'),('Dag 30','det, der ændrer sig'),('Dag 90','før og efter')],
 [('Du så 11:11',f"det betyder {O('at begynde på noget')}"),('Du så 888',f"det betyder {O('at rydde op og tage imod')}"),('Testen',f"{O('5 spørgsmål')}: tegn eller tilfælde")],
 ['De 90 dage er allerede nummereret…','Ét spørgsmål og én handling om dagen…','3 minutter om dagen, ikke mere.'],
 ['Efter ritualet begynder du at lægge mærke til ting. Et tal, der gentager sig, et uventet opkald, en person, der dukker op. Og efter en uge kan man ikke længere huske, hvad der skete hvornår.','<b>Det, man ikke skriver ned, bliver glemt</b>. Denne dagbog følger dig dag for dag med en ordbog over tal, der gentager sig, og pauser på dag 7, 30, 60 og 90, så du med egne øjne kan se, hvad der har ændret sig.'],
 'Ja, jeg vil have dagbogen',
 [('Ordbogen over tal, der gentager sig','11:11, 222, 777, 888 og flere, med en betydning og en lille handling.'),('90 guidede dage','Ét spørgsmål og én handling hver dag.'),('Testen med 5 spørgsmål','Så du kan skelne et tegn fra et tilfælde.'),('4 pauser til at gøre status','På dag 7, 30, 60 og 90.')],
 'Du får den som PDF på mail.','Du kan sige: tilfælde.<br>Og du kan skrive det ned og se efter.','<span class="mark">ikke at glemme det, du så</span>','Det er den sidste skærm, det lover jeg. Den bliver føjet til din bestilling, uden at du skal indtaste dit kort igen, og med 30 dages garanti.','Nej tak, jeg husker det selv')}
DS={'DS1':('Vent. Lad ikke prisen være grunden.','De 21 talritualer: ét om dagen med det, du allerede har derhjemme, hvert med sit tidspunkt, sit sted og tegnet at lægge mærke til. Drej hjulet, kun én gang.','Nej tak, jeg fortsætter uden ritualerne'),
'DS2':('Sidste chance, kun på denne skærm.','Dine nærmestes tal: beregningsark til 8 personer, 9 profiler og 45 kombinationer, så du kan forstå, hvad der sker mellem jer. Drej kun én gang.','Nej tak, mine egne tal er nok for mig'),
'DS3':('Før du går videre: én tur til.','Klip familiebåndet over: taltræet over 3 generationer, snoreritualet og det færdige afslutningsbrev. Drej kun én gang.','Nej tak, jeg lader det være, som det er'),
'DS4':('Den sidste tur, det lover jeg.','Tegnenes dagbog: 90 guidede dage, 3 minutter om dagen, med ordbogen over tal, der gentager sig. Drej kun én gang.','Nej tak, jeg husker det selv')}
X['da']=dict(PROD=PROD,UP=UP,DS=DS,marca='✦ Indisk numerologi · Anaya',eye='Et øjeblik · luk ikke endnu',h1='Hvis du kun tager én ting mere med,<br>så lad det være <em>denne</em>.',cand='🔒 Åbnes, så snart du føjer det til din bestilling.',fin=('Hvis du kun tager én ting mere med, så lad det være for ','.'),pd='PS.',
 legal='Pris: {price}. Engangsbetaling, der trækkes på samme kort som din bestilling.<br>Når du klikker på knappen, accepterer du handelsbetingelserne, herunder at beløbet på denne skærm trækkes for dette ekstra tilbud.',
 brand='Indisk <b>Numerologi</b>',steps='<span class="ok">✓ Køb</span><span class="now">🎁 {n} af 4</span>',etapa='Trin',spin='Drej hjulet',ln='Engangsbetaling · kun på denne skærm',yes='Ja tak, den vil jeg have',safe='🔒 Trækkes på samme kort, du skal ikke indtaste noget igen',res=(' % rabat',', den højeste værdi på hjulet.',' Gælder kun på denne skærm.'))
# ------------------------------------------------------------------ montaje
o=json.load(open('pp_orig.json'))
def uno(p,r,s,n=1):
    x,k=re.subn(p,lambda m:r(m) if callable(r) else r,s,count=n,flags=re.S);assert k>=1,p[:60];return x
for L,c in X.items():
    R={}
    for k,u in c['UP'].items():
        s=o[k];a=s.index('<div id="tsl-intro"');sc=s[s.index('<script>'):];sc=uno(r'var frases=\[.*?\]',lambda m:'var frases='+json.dumps(u['tipeo'],ensure_ascii=False),sc)
        b=f'''<div id="tsl-intro" aria-hidden="true"><div class="carga"></div><p>{u['intro']}</p></div>
<div id="tsl" lang="{L}"><main class="col">
  <div class="marca">{c['marca']}</div>
  <div class="relato" id="tsl-relato">{''.join(f'<p>{x}</p>' for x in u['relato'])}</div>
  <div class="flecha fade">↓</div>
  <p class="eyebrow fade">{c['eye']}</p>
  <h1 class="h1 fade">{c['h1']}</h1>
  <p class="bajada fade">{u['baj']}</p>
  <div class="ficha fade">
    <div class="cab"><span class="icono" aria-hidden="true">{u['ic']}</span><div><small>{u['cs']}</small><b>{u['cb']}</b></div></div>
    <div class="linea">{''.join(f'<div><i></i>{x}<small>{y}</small></div>' for x,y in u['lin'])}</div>
    {''.join(f'<div class="campo"><small>{x}</small><span>{y}</span></div>' for x,y in u['campos'])}
    <p class="candado">{c['cand']}</p>
  </div>
  <p class="escribe fade"><span class="sp"></span><span id="tsl-tipeo"></span><span class="cur"></span></p>
  <section class="texto fade">{''.join(f'<p>{x}</p>' for x in u['cuerpo'])}</section>
  <div class="cta-medio"><button type="button" class="btn" data-pp-accept="">{u['si']}</button></div>
  <section class="fade"><div class="abre">{''.join(f'<div><h3>{x}</h3><p>{y}</p></div>' for x,y in u['abre'])}<div class="todo">{u['todo']}</div></div></section>
  <section class="texto fade"><p class="cita">{u['cita']}</p></section>
  <div class="cierre">
    <p class="frase">{c['fin'][0]}{u['frase']}{c['fin'][1]}</p>
    <button type="button" class="btn" data-pp-accept="">{u['si']}</button>
  </div>
  <div class="pd fade"><b>{c['pd']}</b> {u['pd']}</div>
  <p class="legal">{c['legal']}</p>
  <button type="button" class="no" data-pp-decline="">{u['no']}</button>
</main></div>
'''
        R[k]=s[:a].replace('direction:rtl;','').replace('text-align:right','text-align:left')+b+sc
    for k,(h,l,no) in c['DS'].items():
        n=int(k[2]);s=o[k];st=c['steps'].format(n=n)
        s=uno(r'<div class="brand">.*?</div>',f'<div class="brand">{c["brand"]}</div>',s);s=uno(r'<h1>.*?</h1>',f'<h1>{h}</h1>',s);s=uno(r'<p class="lead">.*?</p>',f'<p class="lead">{l}</p>',s)
        q=re.search(r'<div class="steps">(.*?)</div>',s,re.S)[1];sp=re.findall(r'<span class="([^"]*)">|<span>',q);nums=re.findall(r'<span(?: class="([^"]*)")?>(.*?)</span>',q)
        t=''
        for cl,tx in nums:
            m=re.search(r'\d',tx);d_=re.findall(r'\d',tx)
            if cl=='now': tx=f"🎁 {n} {'sur' if L=='fr' else 'af'} 4"
            elif '✓' in tx and not d_: tx=re.search('✓[^<]*',c['steps'])[0]
            elif d_: tx=('✓ ' if '✓' in tx else '')+c['etapa']+' '+d_[0]
            t+=f'<span{" class="+chr(34)+cl+chr(34) if cl else ""}>{tx}</span>'
        s=s.replace(q,t)
        s=uno(r'(<button class="spin"[^>]*>).*?(</button>)',lambda m:m[1]+c['spin']+m[2],s);s=uno(r'<p class="ln">.*?</p>',f'<p class="ln">{c["ln"]}</p>',s)
        s=uno(r'(<button class="yes"[^>]*>).*?(</button>)',lambda m:m[1]+c['yes']+m[2],s);s=uno(r'(<button class="no"[^>]*>).*?(</button>)',lambda m:m[1]+no+m[2],s);s=uno(r'<p class="safe">.*?</p>',f'<p class="safe">{c["safe"]}</p>',s)
        s=uno(r"r\.textContent = GANA \+ .*?;",lambda m:f"r.textContent = GANA + {json.dumps(c['res'][0],ensure_ascii=False)} + (GANA === MAX ? {json.dumps(c['res'][1],ensure_ascii=False)} : '.') + {json.dumps(c['res'][2],ensure_ascii=False)};",s)
        R[k]=s.replace('direction:rtl','direction:ltr')
    for k,v in R.items():
        m=re.search('[\u0590-\u05ff].{0,60}',v);assert not m,(L,k,m and m.group())
    json.dump(dict(prod=c['PROD'],pp=R),open(f'todo_{L}.json','w'),ensure_ascii=False)
    print(L,[(p['n'],len(p['d'])) for p in c['PROD']],{k:len(v) for k,v in R.items()},re.search(r'<div class="steps">.*?</div>',R['DS3'],re.S)[0])
