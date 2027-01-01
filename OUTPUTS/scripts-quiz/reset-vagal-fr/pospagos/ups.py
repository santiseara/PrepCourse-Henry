"""8 páginas de pospago de Reset Vagal 28 FR (tu): UP en TSL, DS con ruleta."""
import os,re,sys
V=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0,V)
import tsl_pospagos_todas as T
from tsl_textos import P,linea,campos,incluye,O
SAL='../../pospagos'
T.TEMAS['nuit']=['#ffffff','#FBF6EE','#ffffff','#F6ECD6','#5b6b78','#8a6414','#3b4c5b','#8a6414','#2F6B62','#C8A24A','#12293f','rgba(18,41,63,.12)','rgba(200,162,74,.40)','rgba(200,162,74,.10)','rgba(200,162,74,.18)','#EADFCB','rgba(47,107,98,.16)']
T.UI['fr'].update(eyebrow='Attends &middot; ne ferme pas encore',cierre='Si tu ne prends qu’une seule chose en plus, que ce soit',h1='Si tu prends une chose de plus,<br>que ce soit <em>celle-ci</em>.',legal='Prix : {price}%%TACHADO%%. Paiement unique, prélevé sur la même carte que ton achat.<br>En touchant le bouton, tu acceptes les Conditions générales, y compris le prélèvement du montant indiqué sur cet écran pour cette offre supplémentaire.')
PD='Il s’ajoute à ta commande et arrive par e-mail, sans ressaisir ta carte. La garantie de 30 jours s’applique aussi.'
U={
1:dict(carga='Préparation de ton programme…',relato=P('Tes 28 jours sont prêts.','Tu sais comment calmer ton corps.','Il reste <em>la tête qui ne s’arrête pas</em>.'),bajada='40 demandes prêtes à copier dans ton assistant IA.',icono='💬',ficha_small='À copier-coller',producto='L’Assistante Calme',
 linea=linea(('Le soir','Vider ta tête'),('Demain','Te préparer'),('Après','Dire non')),
 campos=campos(('Demande nº 1',O('Je vais te dire en vrac tout ce que')),('Demande nº 12',O('J’ai rendez-vous chez le médecin et'))),
 frases=['Copie la demande…','Remplace les crochets…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Le soir, tout revient : le message pas envoyé, le rendez-vous de demain, la phrase qu’on t’a dite. Tu sais que ça t’aiderait de poser tout ça quelque part, mais tu ne sais pas par où commencer.','<b>Ce guide te donne les phrases exactes à copier</b> dans ChatGPT, Claude ou Gemini. Tu complètes, tu relis, tu gardes ce qui te sert.'),
 si='Oui, j’ajoute L’Assistante Calme',incluye=incluye(('40 demandes prêtes à copier','Pour vider ta tête, préparer un moment difficile, dire non et garder ta routine.'),('La fiche « Mon profil »','À remplir une seule fois.'),('Le mode d’emploi pas à pas','Même si tu n’as jamais utilisé une IA.')),
 remate='Guide PDF. Il s’utilise avec un assistant IA de ton choix, non inclus. Une IA peut se tromper : ce n’est ni une personne, ni un médecin, ni un psychologue.',cita='Une pensée écrite tourne moins.<br>Encore faut-il savoir quoi écrire.',mark='de quoi vider ta tête avant de dormir',pd=PD,no='Non merci, le programme me suffit'),
2:dict(carga='Enregistrement…',relato=P('Ton programme s’occupe de la nuque et des épaules.','Mais quand on est tendu depuis longtemps…','<em>le bas du dos se crispe aussi</em>.'),bajada='21 jours de mouvements doux, 10 minutes par jour.',icono='🌿',ficha_small='21 jours',producto='Dos Léger',
 linea=linea(('Semaine 1','Relâcher'),('Semaine 2','Mobiliser'),('Semaine 3','Renforcer')),
 campos=campos(('Mouvement nº 5',O('À quatre pattes, souffle et arrondis')),('Au bureau, 3 minutes',O('Sur ta chaise, redresse puis'))),
 frases=['Un tapis et une chaise…','Quatre mouvements par jour…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Quand le dos est raide, on bouge moins. Et moins on bouge, plus il est raide.','<b>Ici, tu n’as rien à décider</b> : quatre petits mouvements par jour, dessinés et expliqués, avec une version assise ou debout pour chacun.'),
 si='Oui, j’ajoute Dos Léger',incluye=incluye(('12 mouvements doux','Avec un dessin, les étapes et l’erreur fréquente.'),('21 jours, un par un','Quatre mouvements par jour, 10 minutes environ.'),('La routine express de 3 minutes','À faire au bureau, sur ta chaise.')),
 remate='Guide PDF. Ce n’est pas un traitement. Si ton dos te fait mal, demande d’abord l’avis de ton médecin.',cita='Ton dos n’a pas besoin d’un grand effort.<br>Il a besoin de petits mouvements, souvent.',mark='10 minutes douces pour ton dos',pd=PD,no='Non merci, mon dos va bien'),
3:dict(carga='Enregistrement…',relato=P('Tu as la routine du soir.','Mais avant, il y a le dîner…','tard, lourd, <em>avalé debout</em>.'),bajada='14 dîners simples pour des soirées plus calmes.',icono='🍲',ficha_small='14 soirs',producto='L’Assiette Apaisante',
 linea=linea(('19 h 30','Dîner simple'),('21 h','Boisson chaude'),('22 h','Ta routine')),
 campos=campos(('Soir 5',O('Poulet au citron et semoule, avec')),('Boisson nº 2',O('Rooibos orange : laisse infuser'))),
 frases=['Un dîner en 25 minutes…','Une boisson sans caféine…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Après une longue journée, choisir quoi manger, c’est encore une décision de plus.','<b>Ici, les 14 dîners sont déjà choisis</b>, avec les quantités pour deux personnes et les listes de courses.'),
 si='Oui, j’ajoute L’Assiette Apaisante',incluye=incluye(('14 dîners simples','Prêts en 25 minutes maximum.'),('7 boissons et 7 petits en-cas','Pour la fin de soirée.'),('2 listes de courses','Une par semaine, avec les quantités.')),
 remate='Guide PDF. Ce n’est pas un régime. En cas de maladie, de traitement ou de grossesse, demande l’avis de ton médecin.',cita='Une soirée calme commence dans la cuisine.<br>Avec une décision de moins.',mark='14 dîners déjà choisis',pd=PD,no='Non merci, mes dîners me conviennent'),
4:dict(carga='Dernière étape…',relato=P('Ton corps va apprendre à freiner.','Reste ce qui appuie sur l’accélérateur :','<em>tout ce que tu portes dans ta tête</em>.'),bajada='28 jours pour alléger ta charge mentale.',icono='📓',ficha_small='28 jours',producto='Moins de Charge Mentale',
 linea=linea(('Semaine 1','Tout poser'),('Semaine 2','Supprimer'),('Semaine 3','Partager')),
 campos=campos(('Phrase nº 2',O('J’ai besoin que tu prennes ça en')),('Jour 8',O('Barre trois choses qui ne manqueraient'))),
 frases=['Dix minutes par jour…','Une action, une question…','Il ne reste qu’à l’ajouter.'],
 argumento=P('Le linge, le dentiste, l’anniversaire de samedi, le dossier de lundi. Faire, c’est une chose. Y penser tout le temps, c’en est une autre.','<b>Ce programme t’aide à sortir tout ça de ta tête</b>, à en supprimer une partie et à en confier une autre, avec les mots pour le demander.'),
 si='Oui, j’ajoute Moins de Charge Mentale',incluye=incluye(('28 jours, un par un','Une action de 10 minutes et une question à compléter.'),('25 phrases prêtes à dire','15 pour partager une tâche, 10 pour dire non.'),('Le tableau « qui fait quoi »','Et la réunion de famille de 15 minutes.')),
 remate='Guide PDF. Ce n’est pas une thérapie. Si la fatigue ou la tristesse dure plus de deux semaines, parles-en à ton médecin.',cita='Tu n’as pas à mieux t’organiser.<br>Tu as à en porter moins.',mark='moins de choses à porter dans ta tête',pd=PD,no='Non merci, je termine ici')}
GANA={1:40,2:40,3:28,4:50}
DS={1:('40 demandes prêtes à copier pour vider ta tête.','Non merci, je continue sans l’assistante'),2:('21 jours de mouvements doux pour ton dos.','Non merci, je continue sans ce guide'),3:('14 dîners simples et 7 boissons du soir.','Non merci, je continue sans ces dîners'),4:('28 jours pour alléger ta charge mentale.','Non merci, je termine ici')}
base=os.path.expanduser('~/Desktop/Vidas Pasadas/frances/pospagos/paginas/DS1.html')
for n in U:
    h=T.armar('fr','nuit','RESET VAGAL 28','Se débloque en l’ajoutant à ta commande.',U[n]).replace('%%TACHADO%%','')
    open(f'{SAL}/UP{n}.html','w').write(h)
    d=open(base).read(); g=GANA[n]
    def r(a,b):
        global d
        assert a in d,a; d=d.replace(a,b)
    r('VIES <b>ANTÉRIEURES</b>','RESET VAGAL <b>28</b>')
    d=re.sub(r'<div class="steps">.*?</div>','<div class="steps"><span class="ok">✓ Achat</span>'+''.join(f'<span class="{"now" if i==n else "ok" if i<n else ""}">{"🎁 "+str(i)+" sur 4" if i==n else "Étape "+str(i)}</span>' for i in range(1,5))+'</div>',d,flags=re.S)
    d=re.sub(r'<p class="lead">.*?</p>',f'<p class="lead">{DS[n][0]} Tourne la roue une fois.</p>',d,flags=re.S)
    r('Non merci, je continue sans le cahier',DS[n][1])
    d=re.sub(r'emp-(w|spin|res|cta)1\b',rf'emp-\g<1>{n}',d); r('var N = 1',f'var N = {n}'); r('__vaDs1',f'__rvDs{n}')
    gaj=[int(x) for x in re.findall(r'>(\d+)%<',d)]; assert gaj[3]==50
    lib=[x for x in (5,12,18,8,22,3) if x<g and x not in gaj]; nu=[g if i==3 else (v if v<g else lib.pop(0)) for i,v in enumerate(gaj)]; it=iter(nu)
    d=re.sub(r'>(\d+)%<',lambda m:f'>{next(it)}%<',d); r('GANA = 50, MAX = 50',f'GANA = {g}, MAX = {g}')
    for a,b in (('#e2312d','#1d3d57'),('#c42824','#12293f')): d=d.replace(a,b)
    open(f'{SAL}/DS{n}.html','w').write(d); print(n,len(h),len(d),nu)
    for k,x in (('UP',h),('DS',d)):
        t=re.sub(r'<style.*?</style>|<[^>]+>',' ',x,flags=re.S); v=re.findall(r'.{0,30}\b(?:vous|votre|vos)\b.{0,20}',t.replace('rendez-vous',''),re.I)
        if v: print(k,n,'VOUS',v[:4])
        for w in ('insuline','antérieure','Élias','vie passée','Marc','réincarn'):
            if w.lower() in t.lower(): print(k,n,'RESTO',w)
print(re.sub(r'\s+',' ',re.sub(r'<(style|script).*?</\1>|<[^>]+>',' ',d,flags=re.S)))
