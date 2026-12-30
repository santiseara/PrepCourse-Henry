# -*- coding: utf-8 -*-
"""8 páginas de pospago de Le Secret de l'Insuline FR (vous): UP en TSL, DS con ruleta."""
import os,re,sys
V=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0,V)
import tsl_pospagos_todas as T
from tsl_textos import P,linea,campos,incluye,O
SAL=os.path.expanduser('~/Desktop/secret-insuline-fr/pospagos'); os.makedirs(SAL,exist_ok=True)
T.TEMAS['orange']=['#ffffff','#FFF7EF','#ffffff','#FFEBD6','#75695f','#C2560C','#4a3a2e','#C2560C','#16A34A','#E8761A','#2E1E12','rgba(46,30,18,.12)','rgba(217,98,15,.40)','rgba(217,98,15,.09)','rgba(217,98,15,.15)','#F3DFCB','rgba(22,163,74,.16)']
# Sin «valor normal»: estos productos nunca se vendieron a otro precio.
T.UI['fr'].update(eyebrow='Attendez &middot; ne fermez pas encore',cierre='Si vous ne prenez qu’une seule chose en plus, que ce soit',h1='Si vous prenez une chose de plus,<br>que ce soit <em>celle-ci</em>.',legal='Prix : {price}%%TACHADO%%. Paiement unique, prélevé sur la même carte que votre achat.<br>En touchant le bouton, vous acceptez les Conditions générales, y compris le prélèvement du montant indiqué sur cet écran pour cette offre supplémentaire.')
PD='Il s’ajoute à votre commande et arrive dans le même e-mail, sans ressaisir votre carte. La garantie de 30 jours s’applique aussi.'
U={
1:dict(carga='Préparation de votre routine…',relato=P('Votre routine de 21 jours est à vous.','Le verre du matin, c’est réglé.','Il reste la question de tous les jours : <em>« on mange quoi ? »</em>'),bajada='40 demandes prêtes à copier dans votre assistant IA.',icono='🤖',ficha_small='À copier-coller',producto='L’Assistante Menus',
 linea=linea(('1','Copier'),('2','Compléter'),('3','Cuisiner')),
 campos=campos(('Menus de la semaine',O('Propose-moi sept dîners simples pour')),('Avec ce qu’il reste au frigo',O('J’ai deux courgettes, des œufs et'))),
 frases=['Copiez la demande…','Complétez les crochets…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Le plus fatigant, ce n’est pas toujours de cuisiner. C’est de décider, chaque jour, avec ce qu’il y a dans le frigo et dans le budget.','<b>Ce guide vous donne les phrases exactes à copier</b> dans ChatGPT, Claude ou Gemini. Vous complétez, vous relisez, vous gardez ce qui vous plaît.'),
 si='Oui, j’ajoute L’Assistante Menus',incluye=incluye(('40 demandes prêtes à copier','Menus, restes du frigo, courses et imprévus.'),('La fiche « Mon profil »','Vos goûts, vos allergies et votre budget, à compléter une fois.'),('Le mode d’emploi pas à pas','Même si vous n’avez jamais utilisé une IA.')),
 remate='Guide PDF. Il s’utilise avec un assistant IA de votre choix, non inclus. Une IA peut se tromper : elle ne remplace ni un médecin ni un diététicien.',cita='Vous gardez la main sur vos repas.<br>L’assistante vous évite de chercher.',mark='des idées de repas, sans vous creuser la tête',pd=PD,no='Non merci, la routine me suffit'),
2:dict(carga='Enregistrement…',relato=P('Vous savez quoi prendre le matin.','Mais certains jours, après le repas…','<em>le ventre semble gonflé</em>.'),bajada='15 recettes en 5 minutes et des gestes doux pour ces jours-là.',icono='🌿',ficha_small='15 recettes · 5 minutes',producto='Ventre Confort',
 linea=linea(('Le matin','Doux'),('Le midi','Simple'),('Après','Bouger un peu')),
 campos=campos(('Recette nº 6',O('Riz tiède, carottes fondantes et')),('Le geste d’après-repas',O('Marchez cinq minutes, puis'))),
 frases=['Des recettes courtes…','Des gestes tout simples…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Manger vite, boire gazeux, ajouter trop de fibres d’un coup : ce sont des habitudes courantes, et on n’y pense pas toujours.','<b>Ce guide vous aide à repérer ce qui vous convient</b>, avec un carnet de 14 jours et des recettes prêtes en 5 minutes.'),
 si='Oui, j’ajoute Ventre Confort',incluye=incluye(('15 recettes en 5 minutes','Petits-déjeuners, plats, en-cas et boissons.'),('7 gestes doux','Marche, respiration et position assise.'),('Le carnet de 14 jours','Pour noter vos repas et votre ressenti.')),
 remate='Guide PDF. Ce n’est pas un traitement. Une douleur forte ou un gonflement qui dure doit être montré à un médecin.',cita='Chaque ventre est différent.<br>Le noter aide à mieux le comprendre.',mark='des repas simples pour les jours inconfortables',pd=PD,no='Non merci, je n’en ai pas besoin'),
3:dict(carga='Enregistrement…',relato=P('Le matin commence bien.','Puis arrive le soir, tard, fatiguée…','et <em>le dîner trop lourd</em>.'),bajada='14 dîners légers et une soirée plus calme.',icono='🌙',ficha_small='14 soirs',producto='Soirées Légères',
 linea=linea(('19 h','Dîner simple'),('21 h','Ralentir'),('22 h','Se poser')),
 campos=campos(('Dîner nº 3',O('Velouté de courgettes et œuf mollet')),('Les 30 dernières minutes',O('Baissez la lumière, puis préparez'))),
 frases=['Un dîner en 20 minutes…','Une demi-heure pour ralentir…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Le soir, on improvise. On grignote debout, on dîne tard, et on se couche l’estomac lourd.','<b>Ici, les 14 dîners sont déjà choisis</b>, avec la liste de courses et une petite routine pour finir la journée plus calmement.'),
 si='Oui, j’ajoute Soirées Légères',incluye=incluye(('14 dîners légers','Prêts en 20 minutes maximum.'),('Les petites faims du soir','6 idées simples et 5 boissons sans caféine.'),('La routine de 30 minutes','Minute par minute, avec des étirements doux.')),
 remate='Guide PDF. Il ne traite pas l’insomnie : si elle dure, parlez-en à votre médecin.',cita='Le matin se prépare la veille.<br>Un dîner simple, c’est déjà un bon début.',mark='des soirées plus simples et plus calmes',pd=PD,no='Non merci, mes soirées me conviennent'),
4:dict(carga='Dernière étape…',relato=P('Vous avez votre verre du matin.','Il reste le déjeuner et le dîner.','Et si <em>28 jours étaient déjà prêts</em> ?'),bajada='Déjeuners et dîners avec 3 ingrédients principaux.',icono='🍽️',ficha_small='28 jours complets',producto='Menus Complets 3 Ingrédients',
 linea=linea(('Semaine 1','Les bases'),('Semaine 2','Varier'),('Semaine 4','L’habitude')),
 campos=campos(('Jour 1 · déjeuner',O('Lentilles, tomates et feta, prêt en')),('Liste de courses 1',O('500 g de lentilles, 6 œufs, 1 kg de'))),
 frases=['28 déjeuners…','28 dîners…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Une bonne routine s’arrête souvent pour une raison toute bête : à midi, rien n’est prévu.','<b>Ces menus couvrent le reste de la journée</b> : 3 ingrédients principaux par plat, des étapes courtes et une liste de courses par semaine.'),
 si='Oui, j’ajoute les Menus Complets',incluye=incluye(('28 jours, un par un','Un déjeuner et un dîner chaque jour.'),('4 listes de courses','Une par semaine, avec des produits de supermarché.'),('Le tableau de remplacements','Sans viande, sans poisson, sans lactose ou sans gluten.')),
 remate='Guide PDF. Plus l’huile, le sel, les herbes et les épices. En cas de diabète ou de traitement, faites valider les menus par votre médecin.',cita='Ce qui est prévu se cuisine.<br>Ce qui ne l’est pas se commande.',mark='des repas déjà décidés pour 28 jours',pd=PD,no='Non merci, je termine ici')}
GANA={1:40,2:40,3:28,4:50}
DS={1:('40 demandes prêtes à copier pour organiser vos repas.','Non merci, je continue sans l’assistante'),2:('15 recettes en 5 minutes et des gestes doux après les repas.','Non merci, je continue sans ce guide'),3:('14 dîners légers et une routine du soir.','Non merci, je continue sans ces dîners'),4:('28 jours de déjeuners et de dîners déjà choisis.','Non merci, je termine ici')}
base=os.path.expanduser('~/Desktop/Vidas Pasadas/frances/pospagos/paginas/DS1.html')
for n in U:
    h=T.armar('fr','orange','&#127822; LE SECRET DE L’INSULINE','Se débloque en l’ajoutant à votre commande.',U[n]).replace('%%TACHADO%%','')
    open(f'{SAL}/UP{n}.html','w').write(h)
    d=open(base).read(); g=GANA[n]
    def r(a,b):
        global d
        assert a in d,a; d=d.replace(a,b)
    r('VIES <b>ANTÉRIEURES</b>','LE SECRET DE <b>L’INSULINE</b>')
    d=re.sub(r'<div class="steps">.*?</div>','<div class="steps"><span class="ok">✓ Achat</span>'+''.join(f'<span class="{"now" if i==n else "ok" if i<n else ""}">{"🎁 "+str(i)+" sur 4" if i==n else "Étape "+str(i)}</span>' for i in range(1,5))+'</div>',d,flags=re.S)
    d=re.sub(r'<p class="lead">.*?</p>',f'<p class="lead">{DS[n][0]} Tournez la roue une fois.</p>',d,flags=re.S)
    d=re.sub(r'\bAttends\b','Attendez',d)
    r('Non merci, je continue sans le cahier',DS[n][1])
    d=re.sub(r'emp-(w|spin|res|cta)1\b',rf'emp-\g<1>{n}',d); r('var N = 1',f'var N = {n}'); r('__vaDs1',f'__siDs{n}')
    gaj=[int(x) for x in re.findall(r'>(\d+)%<',d)]; assert gaj[3]==50
    lib=[x for x in (5,12,18,8,22,3) if x<g and x not in gaj]; nu=[g if i==3 else (v if v<g else lib.pop(0)) for i,v in enumerate(gaj)]; it=iter(nu)
    d=re.sub(r'>(\d+)%<',lambda m:f'>{next(it)}%<',d); r('GANA = 50, MAX = 50',f'GANA = {g}, MAX = {g}')
    for a,b in (('#e2312d','#D9620F'),('#c42824','#B4500F')): d=d.replace(a,b)
    open(f'{SAL}/DS{n}.html','w').write(d); print(n,len(h),len(d),nu)
print(re.sub(r'\s+',' ',re.sub(r'<(style|script).*?</\1>|<[^>]+>',' ',d,flags=re.S))); print(re.findall(r"'[^']*(?:\bt[ue]\b|\bton\b|\bta\b|\btes\b|t’)[^']*'",d))
