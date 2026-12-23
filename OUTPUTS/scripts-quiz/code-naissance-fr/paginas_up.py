# -*- coding: utf-8 -*-
"""8 páginas de pospago de Ton Code de Naissance: UP con tsl_pospagos_todas.armar; DS con la ruleta de Vies Antérieures."""
import os,re,sys
V=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0,V)
import tsl_pospagos_todas as T
from tsl_textos import P,linea,campos,incluye,O
SAL=os.path.expanduser('~/Desktop/code-de-naissance-fr/pospagos'); os.makedirs(SAL,exist_ok=True)
T.TEMAS['nuit']=['#0B1B2B','#12293F','#0F2438','#1A3650','#9FB0BD','#EBC77C','#C3CCD3','#EBC77C','#E08A5B','#F8E4B0','#FBF6EA','rgba(0,0,0,.6)','rgba(235,199,124,.45)','rgba(235,199,124,.12)','rgba(235,199,124,.15)','rgba(235,199,124,.22)','rgba(224,138,91,.22)']
PD='Il s’ajoute à ta commande et arrive dans le même e-mail, sans ressaisir ta carte. La garantie de 30 jours s’applique aussi.'
U={
1:dict(carga='Préparation de ton livre…',relato=P('Ton Grand Livre est à toi.','Il te dit qui tu es et quel est le thème de ton année.','Il manque une chose : <em>quoi en faire, semaine après semaine</em>.'),bajada='Un cahier pour passer de la lecture aux gestes.',icono='📖',ficha_small='Cahier à remplir',producto='Mon Année Guidée 2027',
 linea=linea(('Semaine 1','Poser le décor'),('Semaine 25','Mi-parcours'),('Semaine 52','Relire l’année')),
 campos=campos(('Tes semaines clés','selon ton année : %s'%O('6, 15 et 47')),('Le geste de la semaine 3',O('Prends un projet et fais dix minutes'))),
 frases=['52 gestes, un par semaine…','52 questions pour écrire…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Un livre se lit en une soirée. Puis la semaine reprend, et on oublie. Ce n’est pas un manque de volonté : il manque un rendez-vous.','<b>Ce cahier donne un geste et une question par semaine</b>, avec la place pour écrire. Tu peux commencer n’importe quand et sauter une semaine sans tout perdre.'),
 si='Oui, j’ajoute Mon Année Guidée',incluye=incluye(('52 semaines','Un geste concret, faisable en moins d’une heure, et une question.'),('Tes trois semaines clés','À soigner selon ton année personnelle, de 1 à 9.'),('4 bilans','Un toutes les treize semaines, pour voir ce qui a bougé.')),
 remate='59 pages en PDF, à imprimer ou à suivre à l’écran.',cita='Lire, c’est comprendre.<br>Écrire, c’est commencer.',mark='un rendez-vous par semaine avec toi',pd=PD,no='Non merci, le livre me suffit'),
2:dict(carga='Enregistrement…',relato=P('Tu connais ton nombre.','Mais tu ne vis pas en face d’un nombre.','Tu vis <em>avec quelqu’un</em>.'),bajada='Vingt et une conversations pour se parler autrement que de courses et d’horaires.',icono='💬',ficha_small='À faire à deux',producto='Le Code à Deux',
 linea=linea(('Conversation 1','Le premier jour'),('Conversation 7','La charge invisible'),('Conversation 21','La lettre')),
 campos=campos(('Conversation 9',O('Une phrase que vous ne voulez plus entendre')),('Conversation 13',O('Votre dispute comme un film'))),
 frases=['Vingt minutes, sans téléphone…','L’un parle, l’autre écoute…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Le Guide des Affinités te montre où deux nombres se frottent. Il ne vous fait pas parler pour autant.','<b>Ici, chaque page ouvre une vraie conversation</b> : l’argent de l’enfance, le bruit et le calme, le merci en retard. Avec une place pour noter ce que vous décidez.'),
 si='Oui, j’ajoute Le Code à Deux',incluye=incluye(('21 conversations','Une façon de commencer, puis une question pour aller plus loin.'),('Vos deux nombres','Une page pour poser vos chemins de vie et vos années 2027.'),('Vos décisions','Un espace à chaque page, et une page finale à deux.')),
 remate='25 pages en PDF.',cita='On croit se connaître par cœur.<br>Puis on pose une question.',mark='vingt minutes à deux',pd=PD,no='Non merci, pas pour moi'),
3:dict(carga='Enregistrement…',relato=P('Ta date dit comment tu avances.','Mais ce n’est pas elle que les gens entendent.','Ils entendent <em>ton prénom</em>.'),bajada='Lui aussi a son nombre, et il est souvent différent.',icono='✍️',ficha_small='Le second calcul',producto='Le Nombre de ton Prénom',
 linea=linea(('1','Tes lettres'),('2','Ton addition'),('3','Ta page')),
 campos=campos(('MARIE','4 + 1 + 9 + 9 + 5 = %s'%O('28, puis 1')),('Ce que les autres perçoivent',O('Ton prénom sonne comme un départ'))),
 frases=['Chaque lettre a un nombre…','Le tien se calcule en une minute…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Il arrive qu’on se trompe sur toi. On te croit solide, distant, toujours de bonne humeur, et tu ne te reconnais pas.','<b>Le nombre du prénom parle de cette première impression</b>. Placé à côté de ton chemin de vie, il t’aide à voir l’écart.'),
 si='Oui, j’ajoute Le Nombre de ton Prénom',incluye=incluye(('Le tableau des lettres','Avec un exemple complet et la règle des accents.'),('Les 9 nombres du prénom','L’impression donnée, le malentendu et une chose à essayer.'),('La page de famille','Pour noter les prénoms de tes proches.')),
 remate='13 pages en PDF, à lire en une soirée.',cita='Ta date t’appartient.<br>Ton prénom, ce sont les autres qui le disent.',mark='le nombre que les autres entendent',pd=PD,no='Non merci, ma date me suffit'),
4:dict(carga='Dernière étape…',relato=P('Tu sais quel est ton point sensible.','Le savoir ne change pas une habitude.','<em>La répéter, un peu chaque jour, oui</em>.'),bajada='Trois mois, un petit geste par jour, une seule habitude à la fois.',icono='🗓️',ficha_small='Trois mois, pas à pas',producto='90 Jours à ton Rythme',
 linea=linea(('Mois 1','Observer'),('Mois 2','Choisir'),('Mois 3','Tenir')),
 campos=campos(('Ton piège','selon ton chemin de vie : %s'%O('réfléchir sans appliquer')),('Le jour 31',O('Choisis une seule habitude'))),
 frases=['Un mois pour observer…','Un mois pour choisir…','Un mois pour tenir.'],
 argumento=P('On abandonne souvent parce qu’on veut tout changer le premier lundi.','<b>Ici, tu ne changes rien pendant un mois</b>. Tu regardes. Ensuite tu choisis une habitude, minuscule, et tu apprends à la garder aussi les mauvais jours.'),
 si='Oui, j’ajoute les 90 Jours',incluye=incluye(('90 gestes','Entre deux et trente minutes, avec une case à cocher.'),('Ton piège','Une mise en garde pour chaque chemin de vie, de 1 à 9.'),('3 pages d’intention et un bilan','Pour préparer chaque mois et garder ce qui a marché.')),
 remate='25 pages en PDF, à commencer le jour que tu veux.',cita='Un jour manqué n’efface rien.<br>On passe au suivant.',mark='un petit geste par jour',pd=PD,no='Non merci, je termine ici')}
PR={1:(59.90,119.80),2:(39.90,79.80),3:(20.90,41.80),4:(59.90,119.80)}; GANA={1:40,2:40,3:28,4:50}
DS={1:('52 gestes, 52 questions et quatre bilans pour suivre ton année 2027.','Non merci, je continue sans le cahier'),2:('21 conversations de vingt minutes, avec la place pour noter vos décisions.','Non merci, je continue sans ce cahier'),3:('Le tableau des lettres et les neuf nombres du prénom.','Non merci, je continue sans ce guide'),4:('90 petits gestes pour installer une seule habitude, à ton rythme.','Non merci, je termine ici')}
base=os.path.expanduser('~/Desktop/Vidas Pasadas/frances/pospagos/paginas/DS1.html')
for n in U:
    h=T.armar('fr','nuit','&#10022; TON CODE DE NAISSANCE',"Se débloque en l’ajoutant à ta commande.",U[n]).replace('%%TACHADO%%','US$ '+('%.2f'%PR[n][1]).replace('.',','))
    open(f'{SAL}/UP{n}.html','w').write(h)
    d=open(base).read(); g=GANA[n]
    def r(a,b):
        global d
        assert a in d,a; d=d.replace(a,b)
    r('VIES <b>ANTÉRIEURES</b>','TON CODE DE <b>NAISSANCE</b>')
    d=re.sub(r'<div class="steps">.*?</div>','<div class="steps"><span class="ok">✓ Achat</span>'+''.join(f'<span class="{"now" if i==n else "ok" if i<n else ""}">{"🎁 "+str(i)+" sur 4" if i==n else "Étape "+str(i)}</span>' for i in range(1,5))+'</div>',d,flags=re.S)
    d=re.sub(r'<p class="lead">.*?</p>',f'<p class="lead">{DS[n][0]} Tourne la roue une fois.</p>',d,flags=re.S)
    r('Non merci, je continue sans le cahier',DS[n][1])
    d=re.sub(r'emp-(w|spin|res|cta)1\b',rf'emp-\g<1>{n}',d); r('var N = 1',f'var N = {n}'); r('__vaDs1',f'__cnDs{n}')
    gaj=[int(x) for x in re.findall(r'>(\d+)%<',d)]; assert gaj[3]==50
    lib=[x for x in (5,12,18,8,22,3) if x<g and x not in gaj]; nu=[g if i==3 else (v if v<g else lib.pop(0)) for i,v in enumerate(gaj)]; it=iter(nu)
    d=re.sub(r'>(\d+)%<',lambda m:f'>{next(it)}%<',d); r('GANA = 50, MAX = 50',f'GANA = {g}, MAX = {g}')
    for a,b in (('#e2312d','#C8683F'),('#c42824','#A84E2A'),('#111318','#12293F'),('#2b2f38','#24486a')): d=d.replace(a,b)
    assert max(nu)==g and nu.count(g)==1 and d.count('data-pp-accept')==1 and d.count('data-pp-decline')==1 and 'Salim' not in d
    open(f'{SAL}/DS{n}.html','w').write(d); print(n,len(h),len(d),nu)
