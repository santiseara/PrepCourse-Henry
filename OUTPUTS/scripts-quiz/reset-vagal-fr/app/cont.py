# cont.py : contenido de la app (fr, tu). De aca salen tambien los 3 PDF de regalo
EX={ # id: (que es / por que, cuidado)
'soupir':("Deux petites inspirations, puis une longue expiration. C’est le moyen le plus rapide de faire redescendre la pression.","Si la tête te tourne, arrête et respire normalement."),
'expire':("Souffler plus longtemps que tu n’inspires. C’est l’exercice de base de ton plan.","Ne retiens jamais ton souffle et ne force pas. Six temps au lieu de huit, c’est très bien aussi."),
'fredonne':("Le son allonge le souffle et fait vibrer la gorge et la poitrine.","Tout doucement. Ce n’est pas un exercice de chant."),
'eau':("De l’eau fraîche sur le visage pendant que tu souffles.","Fraîche, jamais glacée, et sans plonger la tête. À éviter en cas de problème de cœur."),
'nuque':("De tout petits mouvements, sans étirement.","Rien ne doit faire mal. Arrête si tu as des fourmis dans un bras ou la tête qui tourne."),
'machoire':("Pour décoller les dents et relâcher ce que tu serres sans t’en rendre compte.","Appuie très peu. Si ta mâchoire se bloque ou claque avec douleur, saute cet exercice."),
'epaules':("Monter, puis tout lâcher : le corps sent mieux la détente après l’effort.","Garde le mouvement dans une zone confortable."),
'regard':("La tête ne bouge pas, seuls les yeux bougent. À faire sur le dos.","Si la tête te tourne, ferme les yeux et reviens à la respiration."),
'main':("Regarder ta main monter et descendre. Rien à réussir.","Si te concentrer sur ton souffle te stresse, garde les yeux ouverts et regarde un objet."),
'energie':("Un peu de mouvement pour réveiller le corps sans l’épuiser.","Garde une chaise à côté de toi. Arrête en cas de douleur ou d’essoufflement."),
'point':("Fixer un point pendant que la tête bouge à peine. Toujours sur une chaise.","Si le vertige est nouveau, fort, ou s’il revient souvent, vois ton médecin avant de continuer."),
'cercles':("Un massage léger du ventre, dans le sens des aiguilles d’une montre.","Pas juste après un repas, ni enceinte, ni après une opération, ni en cas de douleur au ventre."),
'contre':("La nuque travaille sans bouger, contre ta main.","Une pression minuscule. À éviter en cas de hernie ou d’opération de la nuque."),
'sos1':("Quand la vague monte.",""),'sos2':("Dans le bus, au bureau, en réunion.",""),'sos3':("Quand ta tête s’emballe.",""),
'nuit1':("Quand tu viens de te réveiller.",""),'nuit2':("Quand ton corps est tendu.",""),'nuit3':("Quand tes pensées tournent.",""),
'dormir':("Dix minutes, dans ton lit, juste avant de dormir.",""),'dur':("Pour les jours sans énergie. Trois minutes et ta journée est validée.","")}
D=[ # titre, exercices (du plus important au bonus), geste du jour
("Le premier frein",['expire','soupir','main','epaules','fredonne','machoire'],"Pose un verre d’eau à l’endroit où tu feras ta séance demain. Ce sera ton rappel."),
("Le soupir qui libère",['soupir','expire','fredonne','main','epaules','machoire'],"Aujourd’hui, fais un double soupir avant d’ouvrir tes messages."),
("Fredonner, même faux",['fredonne','expire','soupir','main','epaules','machoire'],"Fredonne sous la douche ou en cuisine. Personne ne note."),
("Sous ta main",['main','expire','soupir','fredonne','epaules','machoire'],"Remarque une fois dans la journée si tu retiens ton souffle devant un écran."),
("L’eau fraîche",['eau','expire','fredonne','soupir','main','epaules'],"Passe tes poignets sous l’eau fraîche quand tu rentres chez toi."),
("Deux freins à la suite",['soupir','fredonne','expire','main','epaules','machoire'],"Choisis ton moment de la journée et garde-le pour la semaine prochaine."),
("Une semaine",['expire','fredonne','soupir','eau','main','epaules'],"Relis ton journal : quel jour a été le plus calme ? Que s’est-il passé ce jour-là ?"),
("La nuque, tout petit",['nuque','expire','soupir','epaules','machoire','fredonne'],"Monte ton écran à hauteur des yeux."),
("Décoller les dents",['machoire','expire','nuque','soupir','epaules','fredonne'],"Colle un petit papier sur ton ordinateur : « dents ? »"),
("Lâcher les épaules",['epaules','nuque','expire','machoire','soupir','fredonne'],"À chaque feu rouge ou à chaque porte, laisse tomber tes épaules."),
("Souffler et bouger",['nuque','fredonne','expire','machoire','epaules','soupir'],"Change ton sac d’épaule, ou vide-le de moitié."),
("Le visage aussi",['machoire','eau','nuque','expire','epaules','fredonne'],"Défronce les sourcils. Maintenant."),
("Tout le haut du corps",['epaules','machoire','nuque','expire','soupir','fredonne'],"Lève-toi une fois par heure, même trente secondes."),
("La moitié du chemin",['nuque','expire','epaules','fredonne','machoire','soupir'],"Refais ton test aujourd’hui et compare avec le jour 0."),
("Préparer la nuit",['regard','expire','fredonne','main','machoire','soupir'],"Ce soir, commence la routine « Dormir d’une traite »."),
("Le téléphone dort ailleurs",['expire','regard','machoire','main','fredonne','soupir'],"Mets ton téléphone à charger hors de portée du lit."),
("Vider la tête",['fredonne','main','regard','expire','epaules','soupir'],"Avant de te coucher, note trois choses pour demain. Puis ferme le carnet."),
("La lumière basse",['regard','expire','epaules','fredonne','main','machoire'],"Une heure avant de dormir, éteins le plafonnier et garde une petite lampe."),
("Si tu te réveilles",['expire','main','regard','soupir','fredonne','machoire'],"Écoute une fois un audio du module 3 h en journée. Tu le reconnaîtras la nuit."),
("Le café du matin",['regard','fredonne','expire','machoire','main','soupir'],"Aujourd’hui, le dernier café avant midi."),
("Trois semaines",['main','expire','regard','fredonne','epaules','soupir'],"Regarde ta courbe de sommeil dans le journal."),
("Tes préférés",['soupir','expire','fredonne','nuque','epaules','machoire'],"Note les deux exercices qui te font le plus de bien."),
("Le frein dans la vraie vie",['expire','nuque','soupir','fredonne','machoire','epaules'],"Utilise un exercice SOS une fois aujourd’hui, même sans crise. Pour t’entraîner."),
("Cinq minutes suffisent",['fredonne','expire','epaules','soupir','nuque','machoire'],"Accroche ta séance à une habitude : après les dents, après le café."),
("Un jour chargé",['soupir','machoire','expire','fredonne','nuque','epaules'],"Prévois ton « jour difficile » : quelle est la version de trois minutes ?"),
("Le corps se souvient",['nuque','fredonne','expire','eau','epaules','soupir'],"Raconte à quelqu’un un petit changement que tu as remarqué."),
("Ta routine à toi",['expire','fredonne','soupir','nuque','machoire','epaules'],"Écris ta routine de cinq minutes dans l’appli, page « Ma routine »."),
("Vingt-huit jours",['expire','soupir','fredonne','nuque','epaules','main'],"Refais ton test. Puis choisis le jour où tu recommences la semaine 1, si tu en as envie."),
]
SEM=[("Freiner","Le double soupir, l’expiration longue et le fredonnement."),("Relâcher","Nuque, mâchoire et épaules, avec de tout petits mouvements."),("Dormir","La routine du soir et le module 3 h du matin."),("Maintenir","Tu construis ta routine de 5 minutes pour la suite.")]
RUT={'energie':("Énergie",['energie','soupir'],"la fatigue"),'nuque':("Nuque et mâchoire",['contre','machoire'],"la nuque et la mâchoire"),'nuit':("Réveils nocturnes",['expire','regard'],"les réveils en pleine nuit"),'vertiges':("Vertiges et instabilité",['point','expire'],"les vertiges et l’instabilité"),'ventre':("Ventre et nerfs",['cercles','main'],"le ventre et le stress")}
TEST=["Je me réveille la nuit ou je dors mal.","Je me lève sans énergie, même après avoir dormi.","J’ai la nuque, la mâchoire ou les épaules raides.","Mon cœur s’emballe sans raison claire.","J’ai la tête dans le brouillard.","Je perds patience, puis je le regrette.","J’ai le ventre noué ou gonflé quand je stresse.","Je sursaute ou je reste sur mes gardes.","Je n’arrive pas à me détendre, même quand j’ai le temps.","Je repense sans arrêt aux mêmes choses."]
HAB=[("Le café de l’après-midi","La caféine reste dans le corps pendant des heures. Tu t’endors peut-être sans problème, mais ton sommeil peut être plus léger.","Bois ton dernier café avant midi pendant sept jours. Si tu en bois beaucoup, retire une tasse tous les deux ou trois jours, pas tout d’un coup.","L’après-midi, essaie un rooibos ou un verre d’eau fraîche."),
("Le téléphone au lit","Une mauvaise nouvelle, un message du travail, une vidéo de plus : ton corps se remet en mode jour au moment où il devait ralentir.","Fais charger ton téléphone à plus de trois mètres du lit. Pour le réveil, un petit réveil à dix euros suffit.","Si tu as besoin de l’appli la nuit, lance l’audio puis retourne l’écran."),
("Le souffle retenu","Devant un mail ou en conduisant, beaucoup de gens bloquent leur respiration sans s’en rendre compte.","Choisis un signal que tu croises souvent : une porte, un feu rouge, une notification. À chaque fois, souffle une fois, longuement.","Pas besoin de t’arrêter. Un seul souffle long, ça compte."),
("Les dents serrées","Au repos, les dents du haut et du bas ne devraient pas se toucher. Si elles se touchent toute la journée, la mâchoire, les tempes et la nuque travaillent sans pause.","Colle trois petites pastilles de couleur : sur l’écran, sur le frigo, dans la voiture. À chaque pastille : lèvres fermées, dents décollées.","Si tu te réveilles avec la mâchoire douloureuse, parles-en à ton dentiste."),
("Les journées sans pause","Quand tu passes d’une chose à l’autre sans respirer, le corps ne reçoit jamais le message que c’est fini.","Mets une fin à trois moments : fin du travail, fin du repas, fin de la soirée. Une minute chacun : tu t’assieds, tu souffles, tu passes à la suite.","Commence par un seul des trois. Les deux autres viendront.")]
ROUT=[("Minute 0","Baisse la lumière, pose ton téléphone, allonge-toi. Lance l’audio et retourne l’écran."),("Minutes 0 à 1","Un double soupir, puis respire normalement."),("Minutes 1 à 2","Monte les épaules, garde une seconde, lâche. Puis décolle les dents."),("Minutes 2 à 4","Fredonne en soufflant, la bouche fermée, tout doucement."),("Minutes 4 à 5 et demie","Inspire sur quatre, souffle sur huit. Six si c’est plus confortable."),("Minutes 5 et demie à 7","Pense à une chose simple et agréable de la journée. Laisse le reste pour demain."),("Minutes 7 à 10","Relâche le visage, les épaules, les mains, le ventre, les jambes.")]
REV=["Ne regarde pas l’heure. Savoir qu’il est 3 h 12 ne t’aide pas.","Garde la lumière éteinte et reste sous la couette.","Lance un audio du module 3 h, l’écran retourné.","Si tu ne dors toujours pas après un long moment et que ça t’agace, lève-toi. Fais quelque chose de calme avec une petite lampe, puis recouche-toi quand le sommeil revient.","Le matin, lève-toi à la même heure que d’habitude, même après une mauvaise nuit."]
AVANT=["Reset Vagal 28 est un programme éducatif. Il ne remplace pas une consultation médicale.","Ne modifie jamais un traitement sans en parler à ton médecin.","Demande l’avis de ton médecin avant de commencer si tu es enceinte, si tu as un problème de cœur ou de respiration, de l’épilepsie, une opération récente ou une douleur que personne n’a encore regardée."]
URG=["Douleur dans la poitrine, dans le bras ou dans la mâchoire, difficulté à respirer, malaise.","Visage qui tombe d’un côté, bras sans force, difficulté à parler.","Pour la première fois, le cœur qui s’emballe fort et ne ralentit pas."]
