# -*- coding: utf-8 -*-
"""8 páginas de pospago de Musicothérapie FR (vous): UP en TSL; DS con la ruleta de Vies Antérieures."""
import os,re,sys
V=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0,V)
import tsl_pospagos_todas as T
from tsl_textos import P,linea,campos,incluye,O
SAL=os.path.expanduser('~/Desktop/musicotherapie-fr/pospagos'); os.makedirs(SAL,exist_ok=True)
T.TEMAS['violet']=['#ffffff','#F6F3FF','#ffffff','#EDE7FF','#6b717d','#6D28D9','#3d3a4d','#6D28D9','#16A34A','#8B5CF6','#1E1B2E','rgba(30,27,46,.12)','rgba(109,40,217,.40)','rgba(109,40,217,.09)','rgba(109,40,217,.15)','#E4DDF7','rgba(22,163,74,.16)']
T.UI['fr'].update(eyebrow='Attendez &middot; ne fermez pas encore',cierre='Si vous ne prenez qu’une seule chose en plus, que ce soit',h1='Si vous prenez une chose de plus,<br>que ce soit <em>celle-ci</em>.',legal='Prix : {price} (valeur normale %%TACHADO%%). Paiement unique, prélevé sur la même carte que votre achat.<br>En touchant le bouton, vous acceptez les Conditions générales, y compris le prélèvement du montant indiqué sur cet écran pour cette offre supplémentaire.')
PD='Il s’ajoute à votre commande et arrive dans le même e-mail, sans ressaisir votre carte. La garantie de 30 jours s’applique aussi.'
U={
1:dict(carga='Préparation de vos activités…',relato=P('Vos 150 activités sont à vous.','Elles vous disent quoi proposer en séance.','Il reste une chose : <em>tout ce qu’il faut écrire autour</em>.'),bajada='Des demandes prêtes à copier dans votre assistant IA.',icono='🤖',ficha_small='À copier-coller',producto='L’Assistant de Séance',
 linea=linea(('Avant','Préparer'),('Pendant','Adapter'),('Après','Rédiger')),
 campos=campos(('Séance pour un enfant de 4 ans',O('Prépare une séance de 30 minutes avec')),('Message aux parents',O('Résume en cinq phrases simples ce que'))),
 frases=['Copiez la demande…','Complétez les crochets…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Une séance ne s’arrête pas quand l’enfant repart. Il y a la préparation suivante, le compte rendu, le message aux parents.','<b>Ce guide vous donne les phrases exactes à copier</b> dans ChatGPT, Claude ou Gemini. Vous complétez, vous relisez, vous gardez ce qui vous convient.'),
 si='Oui, j’ajoute L’Assistant de Séance',incluye=incluye(('Des demandes prêtes à copier','Pour préparer, adapter et varier vos séances.'),('Vos écrits','Compte rendu, bilan et message aux parents.'),('La confidentialité','Ce qu’il ne faut jamais écrire à une IA.')),
 remate='Guide PDF. Il s’utilise avec un assistant IA de votre choix, non inclus.',cita='Vous gardez le regard clinique.<br>L’assistant vous aide à écrire.',mark='du temps repris sur la paperasse',pd=PD,no='Non merci, les activités me suffisent'),
2:dict(carga='Enregistrement…',relato=P('Vous savez quoi faire en séance.','Encore faut-il que les familles vous trouvent.','Il vous faut <em>un plan, jour par jour</em>.'),bajada='Trente jours pour vous faire connaître près de chez vous.',icono='📅',ficha_small='Plan sur 30 jours',producto='Vos Premiers Patients',
 linea=linea(('Semaine 1','Votre offre'),('Semaine 2','Vos contacts'),('Semaine 4','Le suivi')),
 campos=campos(('E-mail à une orthophoniste',O('Bonjour, je suis musicothérapeute à')),('Le premier appel',O('Je vous appelle au sujet de'))),
 frases=['Une offre claire…','Des partenaires près de chez vous…','Il ne reste qu’à l’ajouter.'],
 argumento=P('On peut être très à l’aise avec les enfants et ne pas savoir quoi écrire à une école ou à une orthophoniste.','<b>Ce plan vous dit qui contacter, quoi dire et quand relancer</b>, avec des messages à adapter.'),
 si='Oui, j’ajoute Vos Premiers Patients',incluye=incluye(('Le calendrier de 30 jours','Une petite action à la fois.'),('Les messages à copier','E-mails, appels et relances.'),('Le premier entretien','Comment accueillir les parents et présenter vos séances.')),
 remate='Guide PDF. Les résultats dépendent de votre situation et de votre secteur.',cita='Le bouche-à-oreille est précieux.<br>Un premier message le met en route.',mark='un plan clair pour vous faire connaître',pd=PD,no='Non merci, mon agenda me convient'),
3:dict(carga='Enregistrement…',relato=P('Votre travail mérite d’être compris.','Mais l’expliquer prend des heures.','Et si <em>les textes étaient déjà écrits</em> ?'),bajada='Publications, affiche et réponses aux parents, à personnaliser.',icono='✍️',ficha_small='Textes à copier',producto='Kit de Communication',
 linea=linea(('1','Choisir'),('2','Personnaliser'),('3','Publier')),
 campos=campos(('Publication 1',O('La musicothérapie, ce n’est pas un cours')),('« Ça sert à quoi ? »',O('Pendant la séance, votre enfant'))),
 frases=['Une présentation claire…','Des publications déjà rédigées…','Il ne reste qu’à l’ajouter.'],
 argumento=P('« C’est un cours de musique ? » Vous avez sûrement déjà entendu cette question.','<b>Ce kit vous donne des mots simples et honnêtes</b> pour présenter votre métier, sans promesse exagérée.'),
 si='Oui, j’ajoute le Kit de Communication',incluye=incluye(('Des publications rédigées','Pour Instagram et Facebook.'),('Affiche et dépliant','Des textes courts à compléter.'),('Réponses aux parents','Les questions qui reviennent le plus souvent.')),
 remate='Guide PDF à copier et à adapter.',cita='Ce qui est clair rassure.<br>Ce qui rassure donne envie d’appeler.',mark='les bons mots, déjà prêts',pd=PD,no='Non merci, j’écris mes textes'),
4:dict(carga='Dernière étape…',relato=P('Vous avez de quoi travailler en individuel.','Mais les écoles et les crèches demandent autre chose.','Elles demandent <em>des ateliers en groupe</em>.'),bajada='Des ateliers musicaux clés en main, saison après saison.',icono='🎶',ficha_small='Toute l’année',producto='Ateliers Musicaux en Groupe',
 linea=linea(('Automne','La rentrée'),('Hiver','Noël, carnaval'),('Été','La fête')),
 campos=campos(('Atelier de Noël',O('Accueil en cercle avec les clochettes')),('Proposition à une école',O('Madame, Monsieur, je vous propose'))),
 frases=['Un thème par saison…','Un déroulé pas à pas…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Un groupe, ce n’est pas dix séances individuelles en même temps. Il faut gérer le bruit, l’attente et les différences de niveau.','<b>Chaque atelier est déjà organisé</b> : le matériel, le déroulé et le retour au calme.'),
 si='Oui, j’ajoute les Ateliers en Groupe',incluye=incluye(('Des ateliers pour toute l’année','Rentrée, Noël, carnaval, printemps, fête de la musique.'),('Des adaptations','Pour les enfants avec TSA ou retard de langage.'),('Les documents','Modèles de proposition et de devis à compléter.')),
 remate='Guide PDF à imprimer ou à suivre à l’écran.',cita='Une bonne idée anime dix minutes.<br>Un bon déroulé tient tout l’atelier.',mark='des ateliers prêts à proposer',pd=PD,no='Non merci, je termine ici')}
PR={1:119.80,2:79.80,3:41.80,4:119.80}; GANA={1:40,2:40,3:28,4:50}
DS={1:('Les demandes prêtes à copier pour préparer vos séances et rédiger vos écrits.','Non merci, je continue sans l’assistant'),2:('Le plan de 30 jours pour vous faire connaître près de chez vous.','Non merci, je continue sans ce plan'),3:('Des textes déjà rédigés pour présenter votre travail.','Non merci, je continue sans ce kit'),4:('Des ateliers en groupe clés en main pour toute l’année.','Non merci, je termine ici')}
base=os.path.expanduser('~/Desktop/Vidas Pasadas/frances/pospagos/paginas/DS1.html')
for n in U:
    h=T.armar('fr','violet','&#127925; +150 ACTIVITÉS DE MUSICOTHÉRAPIE','Se débloque en l’ajoutant à votre commande.',U[n]).replace('%%TACHADO%%','US$ '+('%.2f'%PR[n]).replace('.',','))
    open(f'{SAL}/UP{n}.html','w').write(h)
    d=open(base).read(); g=GANA[n]
    def r(a,b):
        global d
        assert a in d,a; d=d.replace(a,b)
    r('VIES <b>ANTÉRIEURES</b>','+150 <b>ACTIVITÉS</b>')
    d=re.sub(r'<div class="steps">.*?</div>','<div class="steps"><span class="ok">✓ Achat</span>'+''.join(f'<span class="{"now" if i==n else "ok" if i<n else ""}">{"🎁 "+str(i)+" sur 4" if i==n else "Étape "+str(i)}</span>' for i in range(1,5))+'</div>',d,flags=re.S)
    d=re.sub(r'<p class="lead">.*?</p>',f'<p class="lead">{DS[n][0]} Tournez la roue une fois.</p>',d,flags=re.S)
    r('Non merci, je continue sans le cahier',DS[n][1])
    d=re.sub(r'emp-(w|spin|res|cta)1\b',rf'emp-\g<1>{n}',d); r('var N = 1',f'var N = {n}'); r('__vaDs1',f'__mtDs{n}')
    gaj=[int(x) for x in re.findall(r'>(\d+)%<',d)]; assert gaj[3]==50
    lib=[x for x in (5,12,18,8,22,3) if x<g and x not in gaj]; nu=[g if i==3 else (v if v<g else lib.pop(0)) for i,v in enumerate(gaj)]; it=iter(nu)
    d=re.sub(r'>(\d+)%<',lambda m:f'>{next(it)}%<',d); r('GANA = 50, MAX = 50',f'GANA = {g}, MAX = {g}')
    for a,b in (('#e2312d','#6D28D9'),('#c42824','#5B21B6')): d=d.replace(a,b)
    open(f'{SAL}/DS{n}.html','w').write(d); print(n,len(h),len(d),nu)
print(re.sub(r'\s+',' ',re.sub(r'<(style|script).*?</\1>|<[^>]+>',' ',d,flags=re.S))); print(re.findall(r"'[^']*(?:\bt[ue]\b|\bton\b|\bta\b|\btes\b|t’)[^']*'",d))
