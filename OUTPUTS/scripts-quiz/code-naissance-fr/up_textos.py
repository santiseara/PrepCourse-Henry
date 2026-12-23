# -*- coding: utf-8 -*-
SEM=[l.split('|') for l in """Poser le décor|Range un seul endroit : un tiroir, une table, un sac.|De quoi ai-je envie de me séparer cette année ?
Le mot de l’année|Choisis un mot et écris-le là où tu le verras chaque matin.|Pourquoi ce mot et pas un autre ?
Le premier pas|Prends un projet et fais une action de dix minutes.|Qu’est-ce que j’attendais pour commencer ?
Les vraies priorités|Écris dix choses à faire. Barre-en cinq.|Qu’est-ce que je faisais par habitude ?
Le oui facile|Avant chaque oui, attends une nuit.|À qui ai-je dit oui sans en avoir envie ?
Un appel|Téléphone à quelqu’un qui te manque.|Qu’est-ce qui nous avait éloignés ?
La main qui aide|Demande un service, sans t’excuser.|Pourquoi est-ce difficile de demander ?
Le corps d’abord|Prends le rendez-vous de santé que tu repousses.|Quel signe de fatigue ai-je ignoré ?
Le ménage des écrans|Trois soirs sans téléphone après 21 heures.|Qu’est-ce que j’ai fait de ce temps ?
La lettre|Écris à quelqu’un une lettre que tu n’enverras pas.|Qu’est-ce que je n’avais jamais formulé ?
Le budget calme|Regarde tes comptes vingt minutes, avec un café.|Quelle dépense m’a fait du bien ?
Dehors|Marche une demi-heure, trois fois.|À quoi ai-je pensé en marchant ?
Bilan du printemps|Relis les douze premières semaines.|Qu’est-ce qui a déjà changé ?
Une chose finie|Termine un travail commencé.|Qu’est-ce que je ressens quand c’est fini ?
La table|Invite quelqu’un à un repas simple.|De quoi avons-nous parlé qui comptait ?
La vieille histoire|Raconte un souvenir d’enfance à un proche.|Qu’est-ce que cet enfant voulait ?
Le silence|Dix minutes par jour sans rien.|Quelle pensée revient toujours ?
Dire merci|Remercie une personne avec une phrase précise.|Qui m’a aidé sans que je le dise ?
Apprendre|Consacre deux heures à quelque chose de nouveau.|Qu’est-ce que j’aimais apprendre avant ?
Le non clair|Refuse une chose avec une phrase courte.|Que s’est-il vraiment passé après ?
La photo|Choisis une photo de famille et note les noms au dos.|Qui manque sur cette image ?
La chambre|Change un détail de la pièce où tu dors.|Comment est-ce que je dors en ce moment ?
Le détour|Prends un autre chemin que d’habitude.|Où est-ce que je tourne en rond ?
La dette morale|Tiens une promesse ancienne, même petite.|À qui dois-je encore une parole ?
Mi-parcours|Relis ton mot de l’année.|Est-il toujours le bon ?
Le grand tri|Donne cinq objets qui ne servent plus.|Qu’est-ce que je gardais par peur ?
La fête|Prévois un plaisir sans occasion.|Quand ai-je ri pour la dernière fois ?
Le rythme d’été|Supprime une obligation cette semaine.|Qu’est-ce qui s’est écroulé ? Rien ?
La liste des fiertés|Note sept choses que tu as réussies.|Laquelle personne ne connaît ?
Le parent|Pose à un aîné une question sur sa jeunesse.|Qu’est-ce que je tiens de lui ou d’elle ?
Le miroir|Écris trois qualités, sans « mais ».|Laquelle ai-je eu du mal à écrire ?
Le lieu|Retourne dans un endroit que tu aimais.|Qu’est-ce qui a changé, lui ou moi ?
L’enfant|Joue une heure, avec ou sans enfant.|À quoi est-ce que je jouais ?
La pause d’avis|Trois jours sans donner de conseil.|Qu’ai-je entendu en écoutant ?
Préparer la rentrée|Choisis une seule habitude à installer.|Pourquoi celle-ci ?
Les papiers|Règle un dossier administratif.|Combien de temps a-t-il vraiment pris ?
Le voisin|Parle dix minutes à quelqu’un du quartier.|Qu’est-ce que j’ignorais de cette personne ?
Bilan de l’été|Relis les pages depuis la semaine 26.|Quelle semaine voudrais-je refaire ?
Le désaccord|Dis ton avis calmement, une fois.|M’a-t-on entendu ? Et moi, ai-je écouté ?
L’objet réparé|Répare ou fais réparer une chose.|Qu’est-ce qui mérite d’être gardé ?
La colère|Écris ta colère, puis marche.|Quel besoin se cachait dessous ?
Le cadeau|Offre quelque chose que tu as fait.|Ai-je attendu quelque chose en retour ?
Le soir|Couche-toi une heure plus tôt, trois fois.|Comment étaient mes matins ?
La mémoire|Allume une bougie ou raconte un absent.|Qu’est-ce qu’il ou elle m’a laissé ?
Le courage|Fais la chose que tu repousses depuis le printemps.|De quoi avais-je peur ?
Le budget des fêtes|Fixe une somme avant d’acheter.|Quel cadeau ne coûte rien ?
La réconciliation|Fais un petit geste, sans rien exiger.|Est-ce que je veux renouer ou avoir raison ?
Le vide|Garde une journée sans programme.|Qu’est-ce qui est venu tout seul ?
Les mains|Cuisine, couds, bricole ou plante.|À quoi mes mains pensent-elles ?
La transmission|Apprends quelque chose à quelqu’un.|Qu’est-ce que je sais faire sans le remarquer ?
Fermer|Clos trois petites choses en suspens.|Laquelle prenait le plus de place ?
Relire l’année|Relis tout ton cahier d’une traite.|Que dirais-je à la personne de janvier ?""".split('\n')]
ACC={1:'Choisis les semaines qui demandent un premier geste : 3, 19, 35.',2:'Donne du temps aux semaines de lien : 6, 15, 47.',3:'Insiste sur les semaines de parole : 10, 16, 39.',4:'Prends au sérieux les semaines d’ordre : 4, 11, 36.',5:'Profite des semaines de mouvement : 12, 23, 32.',6:'Soigne les semaines de famille : 15, 21, 30.',7:'Garde les semaines de calme : 9, 17, 48.',8:'Applique-toi aux semaines de décision : 20, 45, 46.',9:'Ne saute pas les semaines de tri : 14, 26, 51.'}
COUPLE=[l.split('|') for l in """Le premier jour|Chacun raconte la première rencontre, sans corriger l’autre.|Quel détail avais-tu oublié ?
Nos deux nombres|Lisez à voix haute vos deux chemins de vie.|Qu’est-ce qui est juste ? Qu’est-ce qui ne l’est pas ?
Le matin|Décrivez votre matin idéal.|Que peut-on changer dès demain ?
Le merci en retard|Remerciez l’autre pour une chose ancienne.|Pourquoi ne pas l’avoir dit avant ?
Le bruit et le calme|Dites de combien de temps seul chacun a besoin.|Comment le demander sans blesser ?
L’argent de l’enfance|Racontez comment on parlait d’argent chez vous.|Qu’avez-vous gardé de cette époque ?
La charge invisible|Listez ce que chacun fait à la maison.|Quelle tâche peut changer de mains ?
Le rire|Racontez un moment où vous avez ri à deux.|Qu’est-ce qui rendait cela possible ?
La phrase qui blesse|Nommez une phrase que vous ne voulez plus entendre.|Par quoi la remplacer ?
Le geste|Dites le geste qui vous touche le plus.|Quand l’as-tu reçu la dernière fois ?
La famille de l’autre|Parlez d’une limite à poser.|Qui la pose, et comment ?
Le rêve rangé|Partagez un rêve que vous avez laissé de côté.|Quelle petite partie est encore possible ?
La dispute type|Décrivez votre dispute habituelle comme un film.|À quel moment peut-on couper la scène ?
Le corps|Dites ce qui vous fait du bien, simplement.|Qu’aimerais-tu retrouver ?
La peur|Dites une peur, sans demander de solution.|Que ressent-on quand l’autre écoute seulement ?
Notre maison|Choisissez un coin à transformer.|Que doit-on y ressentir ?
L’année de chacun|Comparez vos deux années personnelles 2027.|Qui aura besoin de soutien, et quand ?
Le pardon possible|Nommez une petite chose à refermer.|Que faut-il pour la refermer vraiment ?
Le projet|Choisissez un projet de trois mois.|Quelle est la première étape ?
La fête à nous|Inventez une date que vous seuls fêterez.|Que ferez-vous ce jour-là ?
La lettre|Écrivez-vous une demi-page et échangez-la.|Quelle phrase veux-tu garder ?""".split('\n')]
NOM={1:("L’élan","Ton prénom sonne comme un départ. On attend de toi une décision, parfois avant que tu l’aies prise.","On te prête plus d’assurance que tu n’en as.","Dis aussi tes hésitations."),
2:("L’accueil","Ton prénom met les gens à l’aise. On te raconte beaucoup de choses.","On te croit toujours disponible.","Annonce l’heure de fin."),
3:("La parole","Ton prénom attire la conversation. On se souvient de tes phrases.","On te croit toujours de bonne humeur.","Laisse voir un jour gris."),
4:("La confiance","Ton prénom inspire confiance. On te confie les choses sérieuses.","On oublie que tu te fatigues aussi.","Rends une des clés."),
5:("Le mouvement","Ton prénom évoque le mouvement. On aime ta curiosité.","On doute parfois que tu restes.","Dis clairement à quoi tu tiens."),
6:("Le foyer","Ton prénom évoque la maison. On vient vers toi pour régler les brouilles.","On te prend pour l’arbitre.","Refuse de choisir un camp."),
7:("Le mystère","Ton prénom garde un mystère. On écoute quand tu parles.","On prend ta réserve pour de la distance.","Pose la première question."),
8:("Le cap","Ton prénom a du poids. On te suit dans les moments difficiles.","On n’ose pas te contredire.","Demande un avis, et attends."),
9:("L’ouverture","Ton prénom évoque l’ouverture. On se confie à toi sans te connaître.","On te charge de peines qui ne sont pas à toi.","Écoute sans emporter.")}
J90=[[x for x in b.split('\n')] for b in """Note l’heure à laquelle tu te sens le mieux.
Écris ton chemin de vie sur la première page d’un carnet.
Bois ton café sans rien faire d’autre.
Repère un oui que tu regrettes.
Note une phrase que tu te répètes.
Marche dix minutes sans téléphone.
Écris ce qui t’a pesé cette semaine.
Observe qui te donne de l’énergie.
Observe qui t’en prend.
Range la première chose que tu vois en rentrant.
Compte les fois où tu dis « il faut ».
Mange un repas lentement.
Note une chose que tu fais bien sans y penser.
Regarde une vieille photo de toi. Que voulait cette personne ?
Relis tes notes des deux semaines.
Repère le moment où tu te fatigues chaque jour.
Laisse un message sans réponse jusqu’à demain.
Note ce que tu as acheté pour te consoler.
Écoute quelqu’un sans donner de conseil.
Écris une peur en une ligne.
Écris à côté ce que tu ferais sans elle.
Note un compliment reçu. Accepte-le.
Couche-toi trente minutes plus tôt.
Repère une habitude qui vient de tes parents.
Décide si tu la gardes.
Note un endroit où tu respires bien.
Vas-y, ou prévois une date.
Écris trois choses qui n’ont pas besoin de changer.
Écris une chose qui doit changer.
Relis tout ton mois en une fois.
@
Choisis une seule habitude pour les soixante jours à venir.
Écris pourquoi elle compte, en une phrase.
Fais-la en version minuscule : deux minutes.
Prépare ce soir ce qui t’aidera demain.
Dis ton choix à une personne de confiance.
Retire un obstacle.
Fais ton premier bilan : combien de jours sur sept ?
Dis non à une demande.
Remplace un « il faut » par « je choisis ».
Fais une pause avant la fatigue.
Demande de l’aide pour une tâche.
Fais attendre une décision jusqu’au lendemain.
Règle un papier en retard.
Écris une limite que tu veux poser.
Pose-la, avec une phrase courte.
Note ce qui s’est vraiment passé.
Recommence ton habitude si tu l’as laissée. Sans reproche.
Vois quelqu’un qui te fait du bien.
Regarde tes comptes, vingt minutes.
Choisis une dépense à arrêter.
Garde une dépense qui te réjouit.
Range un objet lié à une vieille histoire.
Écris à la personne que tu étais il y a dix ans.
Fais une chose à ton rythme, pas à celui des autres.
Accepte qu’un travail soit seulement correct.
Dis une chose tendre à voix haute.
Passe une soirée sans écran.
Relis ta phrase du jour 32.
Corrige-la si elle n’est plus vraie.
Relis ton deuxième mois.
@
Allonge ton habitude de cinq minutes.
Note le moment où tu as failli abandonner.
Prévois ce que tu feras un mauvais jour.
Rends une chose empruntée.
Reprends contact avec quelqu’un.
Fais ton habitude dans un autre lieu.
Compte tes jours tenus. Dis bravo.
Apprends ta méthode à quelqu’un.
Refuse une urgence qui n’est pas la tienne.
Repose-toi sans l’avoir mérité.
Relis la page « argent » de ton chemin de vie.
Relis la page « amour ».
Fais ce que propose l’encadré « À essayer ».
Écris ce qui est plus facile qu’au jour 1.
Écris ce qui reste difficile.
Demande à un proche ce qu’il a remarqué.
Écoute la réponse sans te défendre.
Termine une petite chose en suspens.
Et une deuxième.
Prépare un repas pour toi, avec soin.
Choisis ce que tu arrêtes de porter.
Dis-le à la personne concernée, si c’est utile.
Écris ta règle pour les jours pleins.
Écris ta règle pour les jours vides.
Marche en pensant aux trois mois passés.
Choisis la prochaine habitude, ou aucune.
Relis le jour 28 : est-ce toujours vrai ?
Écris une lettre à toi-même pour dans un an.
Fête ces quatre-vingt-dix jours.
Relis tout. Garde une phrase.""".split('\n@\n')]
PIEGE={1:'vouloir tout faire dès le premier jour.',2:'attendre l’accord des autres.',3:'commencer trois habitudes à la fois.',4:'te punir au premier jour manqué.',5:'arrêter dès que la nouveauté passe.',6:'aider les autres à la place.',7:'réfléchir à la méthode sans l’appliquer.',8:'en faire une performance.',9:'garder toutes les anciennes habitudes en plus.'}
