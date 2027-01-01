# bonos + asistente
import sys;sys.path.insert(0,'../app')
from cont import HAB,ROUT,REV
from base import *
def dormir():
    return cap('La routine de 10 minutes',p('Fais-la dans ton lit, lumière éteinte. L’audio t’accompagne dans l’appli : lance-le, retourne l’écran et laisse-toi guider.')+tab([(f'<b>{a}</b>',b) for a,b in ROUT]))+cap('Prépare ta soirée',ul(['Une heure avant : éteins le plafonnier, garde une petite lampe.','Mets ton téléphone à charger loin du lit.','Note trois choses pour demain, puis ferme le carnet.','Chambre fraîche, aérée cinq minutes.','Un dîner simple, au moins deux heures avant de te coucher.'])+note('Tu n’as pas besoin de tout faire. Choisis-en deux ce soir.'))+cap('Si tu te réveilles à 3 h',ol(REV)+note('L’appli a trois audios pour ce moment-là : le souffle dans le noir, de la tête aux pieds, et compter à l’envers.'))+cap('Mes 7 soirs',p('Coche ce que tu as fait. Le matin, note ta nuit de 0 à 10.')+grid(['Soir','Routine','Heure du coucher','Réveils','Ma nuit /10'],[[str(i)]+['']*4 for i in range(1,8)]))+cap('Quand en parler à ton médecin',ul(['Tu dors mal au moins trois nuits par semaine depuis plus de trois mois.','On te dit que tu ronfles fort ou que tu arrêtes de respirer en dormant.','Tu t’endors dans la journée sans le vouloir, surtout au volant.','Tu prends un médicament pour dormir : ne l’arrête jamais sans son avis.']))
def journal():
    s=cap('Comment t’en servir',p('Une page par jour, une minute. Le soir, entoure deux chiffres et écris deux lignes. Rien de plus.')+ul(['<b>Alerte :</b> 0 = calme, 10 = très haut.','<b>Nuit :</b> 0 = très mauvaise, 10 = excellente.','<b>Ce qui a allumé l’alarme :</b> un appel, un repas sauté, une dispute, rien de clair.','<b>Ce qui l’a fait redescendre :</b> un exercice, une marche, un coup de fil.'])+note('Si tu préfères ton téléphone, le même journal est dans l’appli, avec ta courbe.'))
    for d in range(1,29):
        s+=f'<section class="pg"><p class="kk">Semaine {(d-1)//7+1}</p><h1>Jour {d}</h1><p>Date : ____ / ____</p><p class="lb">Mon niveau d’alerte</p>{ech()}<p class="lb">Ma nuit</p>{ech()}<p class="lb">Ce qui a allumé l’alarme</p>{lig(3)}<p class="lb">Ce qui l’a fait redescendre</p>{lig(3)}<p class="lb">Ma séance</p><p>☐ Faite &nbsp;&nbsp; ☐ Jour difficile (3 minutes) &nbsp;&nbsp; ☐ Pas aujourd’hui</p></section>'
        if d%7==0: s+=f'<section class="pg"><p class="kk">Bilan</p><h1>Semaine {d//7}</h1><p class="lb">Mon jour le plus calme, et pourquoi</p>{lig(3)}<p class="lb">Ce qui revient le plus souvent quand l’alarme s’allume</p>{lig(3)}<p class="lb">L’exercice qui m’aide le plus</p>{lig(2)}<p class="lb">Une chose que je garde la semaine prochaine</p>{lig(2)}</section>'
    return s
def habitudes():
    s=cap('Avant de commencer',p('Ces cinq habitudes sont très courantes. Tu en as sûrement une ou deux. N’essaie pas de tout changer : choisis-en une par semaine, et commence par la plus facile.')+note('Aucune de ces habitudes n’explique tout. Si un symptôme te gêne, parles-en à ton médecin.'))
    for i,(t,a,b,c) in enumerate(HAB,1): s+=cap(f'{i}. {t}',p(a)+'<h3>Le petit changement</h3>'+p(b)+note(c)+'<h3>Mes 7 jours</h3>'+grid(['L','M','M','J','V','S','D'],[['']*7])+'<h3>Ce que j’ai remarqué</h3>'+lig(4))
    return s+cap('Mon plan des 5 semaines',grid(['Semaine','L’habitude que je change','Je la garde ?'],[[str(i),'',''] for i in range(1,6)]))
Q=[("Vider ta tête le soir",[
("Tout poser","Je vais te dire en vrac tout ce que j’ai en tête : [écris tout, sans ordre]. Range-le en trois listes : à faire demain, à faire plus tard, à laisser tomber. Ne rajoute rien."),
("Trois choses pour demain","Voici mes tâches : [liste]. Choisis les trois plus importantes pour demain, avec une durée réaliste pour chacune. J’ai [nombre] heures libres."),
("La phrase qui tourne","Cette pensée tourne en boucle : [pensée]. Pose-moi trois questions courtes, une par une, pour m’aider à la regarder autrement. Attends ma réponse à chaque fois."),
("Fait ou supposition","Voici ce qui m’inquiète : [situation]. Sépare en deux colonnes ce que je sais vraiment et ce que je suppose."),
("Ce qui dépend de moi","Je m’inquiète pour [sujet]. Fais deux listes : ce que je peux faire cette semaine, et ce qui ne dépend pas de moi."),
("Clore la journée","Aide-moi à fermer ma journée. Demande-moi une chose faite, une chose qui peut attendre et une chose agréable. Puis résume en trois lignes."),
("La liste trop longue","Ma liste fait [nombre] lignes : [liste]. Dis-moi lesquelles je peux supprimer, déléguer ou repousser, et pourquoi en une phrase."),
("Une histoire calme","Écris une histoire très calme de 300 mots qui se passe dans [lieu que j’aime]. Pas de suspense, pas de danger, des phrases courtes."),
("Demain matin plus simple","Mes matins sont compliqués parce que [raison]. Propose cinq choses à préparer ce soir en moins de quinze minutes au total."),
("Le mot gentil","Aujourd’hui, je m’en veux pour [situation]. Écris-moi ce que dirait une amie bienveillante, en cinq lignes, sans exagérer.")]),
("Préparer un moment difficile",[
("La réunion","J’ai une réunion sur [sujet] avec [rôle des personnes]. Prépare trois points à dire, une question à poser et une phrase pour gagner du temps si je bloque."),
("Le rendez-vous médical","J’ai rendez-vous chez le médecin. Voici ce que je ressens et depuis quand : [description]. Aide-moi à le résumer en huit lignes et à préparer cinq questions. Ne donne pas de diagnostic."),
("Le repas de famille","Au prochain repas de famille, je redoute [situation]. Donne-moi quatre réponses courtes et polies pour changer de sujet."),
("Le trajet","Je dois faire ce trajet : [trajet], et il m’inquiète parce que [raison]. Fais-moi un plan simple : avant, pendant, en arrivant."),
("L’appel que je repousse","Je dois appeler [service ou rôle] pour [raison]. Écris ce que je peux dire, mot pour mot, en six phrases maximum."),
("Répéter avant","Joue le rôle de [rôle de la personne]. Je m’entraîne à lui dire [message]. Réponds de façon réaliste, une réplique à la fois, puis donne-moi un conseil."),
("Le pire et le probable","J’ai peur que [crainte] arrive. Décris le scénario probable, puis ce que je ferais si ça se passait mal. Reste concret et bref."),
("La journée chargée","Voici ma journée : [horaires]. Place trois pauses de trois minutes et dis-moi ce que je peux raccourcir."),
("La nouvelle à annoncer","Je dois annoncer à [personne] que [nouvelle]. Propose deux façons de le dire : une très courte, une plus douce."),
("Après le moment difficile","Je viens de vivre ça : [situation]. Aide-moi à noter ce qui s’est bien passé, ce que je ferais autrement, et une chose à lâcher.")]),
("Dire non et demander de l’aide",[
("Un non poli","On me demande [demande]. Je veux dire non sans me justifier. Donne-moi trois versions : très courte, chaleureuse, ferme."),
("Le message délicat","Réécris ce message pour qu’il soit clair et calme, sans reproche : [message]."),
("Demander un coup de main","J’ai besoin que [personne] m’aide pour [tâche]. Écris un message simple avec ce que je demande, pour quand, et pourquoi c’est utile."),
("Partager les tâches","À la maison, je fais [liste]. Nous sommes [nombre] personnes. Propose un partage juste, avec des tâches adaptées à [âges]."),
("Répondre plus tard","Écris trois phrases pour dire que je répondrai plus tard, sans m’excuser trop : une pour le travail, une pour la famille, une pour une amie."),
("Poser une limite","[Personne] fait souvent [comportement] et ça me fatigue. Aide-moi à formuler : ce qui se passe, ce que je ressens, ce que je demande."),
("La réponse à froid","J’ai reçu ce message et je suis en colère : [message sans les noms]. Propose une réponse courte que je ne regretterai pas demain."),
("Demander du temps au travail","J’ai trop de tâches : [liste]. Écris un message à mon responsable pour lui demander lesquelles sont prioritaires."),
("Annuler sans culpabiliser","Je dois annuler [rendez-vous ou sortie] parce que [raison]. Écris un message honnête en trois phrases, avec une autre date possible."),
("Dire merci","[Personne] m’a aidée pour [action]. Écris un merci sincère en quatre lignes, sans grands mots.")]),
("Garder ta routine les jours chargés",[
("Trouver mes 7 minutes","Voici ma journée type : [horaires]. Trouve trois moments où je peux placer sept minutes de respiration, et classe-les du plus facile au plus difficile."),
("Le plan B","Quand je n’arrive pas à faire ma séance, c’est à cause de [raison]. Propose une version de trois minutes et une version d’une minute."),
("L’accrocher à une habitude","Chaque jour, je fais toujours [habitude]. Aide-moi à placer ma respiration juste avant ou juste après, avec une phrase de rappel."),
("Les jours de voyage","Je pars [durée] à [type de lieu]. Fais-moi un mini-plan pour garder ma routine, avec trois idées discrètes."),
("La semaine en un tableau","Fais un tableau de lundi à dimanche avec ma séance de sept minutes, selon ces contraintes : [contraintes]."),
("J’ai sauté trois jours","J’ai arrêté ma routine depuis [durée]. Aide-moi à reprendre demain avec un objectif très petit. Pas de morale."),
("Ce que dit mon journal","Voici mes notes de la semaine (alerte et sommeil sur 10) : [notes]. Dis-moi ce qui se répète. Ne donne pas d’avis médical."),
("Expliquer à mes proches","Écris un message à ma famille pour expliquer que j’ai besoin de sept minutes de calme par jour, et comment ils peuvent m’aider."),
("Mes petites pauses","Donne-moi dix pauses d’une minute à faire [au bureau, à la maison, dans les transports], sans matériel."),
("Le bilan du mois","Pose-moi six questions, une par une, pour faire le bilan de mes 28 jours. À la fin, résume ce que je garde.")])]
def assistante():
    s=cap('À lire avant de commencer',ul(['Une intelligence artificielle n’est ni une personne, ni un médecin, ni un psychologue. Elle peut se tromper.','Douleur dans la poitrine, malaise ou difficulté à respirer : appelle le <b>15</b> ou le <b>112</b>.','Idées suicidaires : appelle le <b>3114</b>. C’est gratuit, 24 h sur 24.','Ne modifie jamais un traitement sans ton médecin.'])+'<h3>Ce que tu n’écris jamais</h3>'+ul(['Ton nom complet, ton adresse, ton numéro de sécurité sociale.','Tes mots de passe et tes coordonnées bancaires.','Tes résultats d’analyses ou tes documents médicaux.','Le nom des autres : écris « ma sœur », « mon responsable ».']))
    s+=cap('Ouvrir ton assistant',ol(['Choisis-en un : ChatGPT, Claude ou Gemini. Ils ont une version gratuite. Leurs conditions et leurs limites peuvent changer.','Ouvre l’application ou le site officiel, puis crée ton compte si on te le demande.','Touche la zone de texte, en bas de l’écran.','Copie une demande de ce livre et colle-la.','Remplace ce qui est entre crochets [ ] par tes mots à toi.','Envoie, lis, et garde seulement ce qui te sert.'])+note('L’assistant n’est pas inclus dans ce livre. Le livre te donne les textes à copier.'))
    s+=cap('Ta fiche « Mon profil »',p('Remplis-la une fois. Colle-la au début d’une conversation pour ne pas tout répéter.')+cod('Parle-moi en français, tutoie-moi, avec des phrases courtes.<br>Mon rythme : je me lève à [heure], je me couche à [heure].<br>Mes journées : [travail, enfants, maison].<br>Ce qui me stresse le plus : [trois choses].<br>Ce qui m’apaise : [trois choses].<br>Mon temps libre par jour : [minutes].<br>Ne pose pas de diagnostic et ne parle pas de médicaments. Si je décris une urgence, dis-moi d’appeler le 15 ou le 112.'))
    n=0
    for t,l in Q:
        b=''
        for a,c in l: n+=1;b+=f'<div class="it"><h3><span class="num">{n}</span>{a}</h3>{cod(c)}</div>'
        s+=cap(t,p(f'Demandes {n-9} à {n}.')+b)
    assert n==40
    return s+cap('Si la réponse ne te convient pas',p('Pas besoin de tout recommencer. Réponds simplement :')+ul(['« Plus court. »','« Avec des mots plus simples. »','« Ce n’est pas mon cas : [explique]. »','« Donne-moi trois autres idées. »','« Pose-moi des questions avant de répondre. »','« Tu es sûr ? Dis-moi ce que tu ne sais pas. »']))+cap('Ta fiche mémo',tab([('<b>Le soir, ça tourne</b>','Demandes 1, 3 et 6'),('<b>Demain m’inquiète</b>','Demandes 11, 17 et 18'),('<b>Rendez-vous médical</b>','Demande 12'),('<b>Je n’ose pas dire non</b>','Demandes 21 et 26'),('<b>Je fais tout à la maison</b>','Demandes 23 et 24'),('<b>Je n’ai pas le temps</b>','Demandes 31 et 32')])+note('Et si tu ne vas vraiment pas bien, parle à une personne : un proche, ton médecin, ou le 3114.'))
