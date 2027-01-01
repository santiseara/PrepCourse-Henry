from base import *
S=[("Tout poser sur le papier","Tu ne changes rien cette semaine. Tu regardes, et tu écris."),("Trier et supprimer","Moins de choses, avant de mieux les organiser."),("Partager et demander","Une tâche confiée, c’est une tâche que tu n’as plus en tête."),("Garder de la place pour toi","Tu installes ce qui va durer.")]
D=[
("La liste de tout","Règle un minuteur sur dix minutes. Écris tout ce que tu dois penser à faire, sans ordre.","Qu’est-ce qui m’a surprise dans cette liste ?"),
("La maison","Remplis la partie « maison » de l’inventaire. Mets une croix devant ce que tu fais seule.","Quelle tâche personne d’autre ne voit ?"),
("Les autres","Remplis les parties « enfants » et « famille ». Note aussi ce que tu surveilles sans le faire.","Pour qui est-ce que je pense le plus ?"),
("Le travail","Écris ce que tu rapportes chez toi le soir dans ta tête.","Qu’est-ce qui pourrait rester au travail ?"),
("L’argent et la santé","Note les papiers, les factures et les rendez-vous en attente.","Lequel me pèse le plus ?"),
("Mes heures","Dessine une journée normale, heure par heure. Colorie le temps rien que pour toi.","Combien de minutes sont en couleur ?"),
("Le premier bilan","Relis tout. Entoure les cinq choses les plus lourdes.","Laquelle j’aimerais ne plus porter dans un mois ?"),
("Ce qui peut disparaître","Barre trois choses qui ne manqueraient à personne.","De quoi ai-je peur si je ne le fais plus ?"),
("Assez bien","Choisis une tâche et décide ce que veut dire « assez bien » pour elle.","Qui m’a appris que ça devait être parfait ?"),
("Une seule liste","Rassemble tes papiers, tes notes et tes rappels dans un seul carnet ou une seule appli.","Où est-ce que je note le plus naturellement ?"),
("Les rappels","Mets un rappel pour trois choses que tu gardes en tête toute la semaine.","Qu’est-ce que ça me fait de ne plus y penser ?"),
("Les notifications","Coupe les notifications de trois applis.","Laquelle me coupait le plus souvent ?"),
("Un jour pour chaque chose","Donne un jour fixe à une corvée : les papiers le mardi, le linge le samedi.","Quelle corvée revient sans arrêt parce qu’elle n’a pas de jour ?"),
("Le deuxième bilan","Reprends tes cinq choses lourdes. Note celles qui ont bougé.","Qu’est-ce que j’ai arrêté sans que rien ne s’écroule ?"),
("Une tâche entière","Choisis une tâche à confier du début à la fin : y penser, la préparer, la faire.","Est-ce que je suis prête à ce qu’elle soit faite autrement ?"),
("Demander clairement","Demande à une personne, avec une phrase du chapitre « 15 phrases ». Dis quoi et pour quand.","Comment je me suis sentie juste avant de demander ?"),
("Ne pas repasser derrière","Aujourd’hui, laisse la tâche confiée telle qu’elle a été faite.","Qu’est-ce que j’ai eu envie de corriger ?"),
("Les enfants aussi","Confie une petite tâche à chaque enfant, selon son âge. Sans enfant : confie-la à un proche ou à un collègue.","Qu’est-ce qu’ils savent déjà faire ?"),
("Le tableau","Remplis « qui fait quoi » et affiche-le.","Quelle colonne est la plus longue ?"),
("La réunion de famille","Faites la réunion de quinze minutes. Une seule tâche change de mains.","Qu’est-ce qui a été plus facile que prévu ?"),
("Le troisième bilan","Note ce qui est vraiment parti de ta tête.","À qui ai-je envie de dire merci ?"),
("Un rendez-vous avec toi","Bloque trente minutes dans la semaine. Écris-le dans l’agenda commun.","Qu’est-ce que je ferais si personne n’avait besoin de moi ?"),
("Dire non une fois","Dis non à une petite demande, avec une phrase du chapitre « 10 phrases ».","Que s’est-il passé après ?"),
("La fin de la journée","Choisis une heure où tu t’arrêtes, même si tout n’est pas fini.","Quel geste peut marquer la fin ?"),
("Ne rien faire","Dix minutes sans téléphone ni tâche. Assise, ou à la fenêtre.","Qu’est-ce qui m’est venu à l’esprit ?"),
("Une aide extérieure","Cherche une aide possible : une voisine, un covoiturage, une livraison, une association.","Qu’est-ce que je n’osais pas demander ?"),
("Le plan des semaines trop chargées","Remplis la page du même nom. Garde-la sur le frigo.","À quoi je reconnais une semaine trop chargée ?"),
("Le dernier bilan","Refais la liste du jour 1 en dix minutes. Compare.","Qu’est-ce que je refuse de reprendre ?"),
]
P15=["« Peux-tu t’occuper du dîner du mardi, du menu jusqu’à la vaisselle ? »","« J’ai besoin que tu prennes ça en entier, sans que je te le rappelle. »","« Voilà ce que j’ai en tête cette semaine. Qu’est-ce que tu prends ? »","« Je ne te demande pas de m’aider. Je te propose qu’on partage. »","« Fais-le à ta façon, ça me va. »","« Est-ce que tu peux prendre le rendez-vous chez le dentiste et le noter dans l’agenda ? »","« À partir de maintenant, le linge du samedi, c’est toi. On en reparle dans un mois ? »","« Tu mets la table, ta sœur la débarrasse. Demain, on échange. »","« Ton sac, c’est toi qui le prépares. Je peux regarder avec toi la première fois. »","« Range dix minutes avec moi, puis on s’arrête. »","« Je peux faire ce dossier ou celui-là d’ici vendredi. Lequel passe en premier ? »","« Qui peut prendre le compte rendu cette fois ? Je l’ai fait les deux dernières. »","« Je termine à dix-huit heures. Je regarde ça demain matin. »","« Maman a rendez-vous jeudi. Qui de nous l’accompagne ? »","« Merci de l’avoir fait. Ça m’a vraiment libéré la tête. »"]
P10=["« Non, je ne peux pas cette fois. »","« Merci d’avoir pensé à moi, mais je passe mon tour. »","« Ce n’est pas possible pour moi. »","« Je ne prends rien de plus ce mois-ci. »","« Je te réponds demain. »","« Je peux dix minutes, pas plus. »","« Cette semaine, non. »","« Je préfère te dire non maintenant plutôt que d’annuler. »","« Ça ne me convient pas. »","« J’ai déjà quelque chose de prévu. » (Te reposer, ça compte.)"]
INV={'La maison':['Repas et courses','Linge','Ménage','Papiers et factures','Réparations'],'Les enfants':['École et devoirs','Activités','Vêtements','Médecins','Anniversaires'],'Le travail':['Messages en attente','Échéances','Ce que je fais pour les autres'],'La famille':['Parents','Appels à passer','Fêtes et cadeaux'],'L’argent':['Budget','Abonnements','Impôts'],'La santé':['Mes rendez-vous','Ceux des autres','Ordonnances']}
def charge():
    s=cap('À lire avant de commencer',ul(['Ce livre n’est pas une thérapie.','Si la fatigue ou la tristesse dure plus de deux semaines, parles-en à ton médecin.','Violences dans le couple : appelle le <b>3919</b>. C’est gratuit et anonyme. En danger immédiat : le <b>17</b> ou le <b>112</b>.','Idées suicidaires : appelle le <b>3114</b>. C’est gratuit, 24 h sur 24.'])+note('Certains exercices demandent de parler avec un proche. Si tu as peur de sa réaction, ne les fais pas, et appelle le 3919.'))
    s+=cap('La charge mentale, simplement',p('Faire les courses prend une heure. Penser aux courses prend toute la semaine.')+p('La charge mentale, c’est ça : prévoir, se souvenir, vérifier, anticiper. C’est un vrai travail, et il ne se voit pas.')+p('Tu n’as rien fait de mal. Souvent, les choses se sont installées petit à petit, sans que personne ne le décide.')+note('Il te faut un carnet, un stylo et dix minutes par jour.'))
    s+=cap('Le grand inventaire',p('Mets une croix : je le <b>fais</b>, j’y <b>pense</b>, ou quelqu’un d’autre s’en occupe. Laisse vide ce qui ne te concerne pas.')+''.join(f'<div class="it"><h3>{k}</h3>'+grid(['Quoi','Je le fais','J’y pense','Un autre'],[[x,'','',''] for x in v+['']])+'</div>' for k,v in INV.items()))
    for i,(t,a,q) in enumerate(D):
        w=i//7
        if i%7==0: s+=f'<section><p class="kk">Semaine {w+1}</p><h1>{S[w][0]}</h1><p>{S[w][1]}</p>'+tab([(f'<b>Jour {j+1}</b>',D[j][0]) for j in range(i,i+7)])+'</section>'
        s+=f'<section><p class="kk">Jour {i+1}</p><h1>{t}</h1><h3>Ton action de 10 minutes</h3><p>{a}</p><h3>La question du jour</h3><p>{q}</p>{lig(8)}<p style="margin-top:5mm">☐ Fait &nbsp;&nbsp; ☐ Je le reporte à demain</p></section>'
    s+=cap('15 phrases pour partager une tâche',p('Avec ton conjoint, tes enfants, tes collègues ou ta famille.')+ol(P15))+cap('10 phrases pour dire non',p('Dis la phrase, puis arrête-toi. Le silence fait le reste.')+ol(P10))
    s+=cap('La réunion de famille de 15 minutes',tab([('<b>2 minutes</b>','Chacun dit une chose qui a bien marché cette semaine.'),('<b>3 minutes</b>','On lit le tableau « qui fait quoi » ensemble.'),('<b>5 minutes</b>','On choisit <b>une seule</b> tâche qui change de mains. En entier.'),('<b>3 minutes</b>','On regarde les rendez-vous de la semaine.'),('<b>2 minutes</b>','On écrit ce qui est décidé et on fixe la prochaine date.')])+note('Pas quand tout le monde a faim, et pas juste après une dispute.'))
    s+=cap('Qui fait quoi',grid(['La tâche','Qui y pense','Qui la fait','Quel jour'],[['']*4 for _ in range(13)]))
    return s+cap('Le plan des semaines trop chargées','<h3>Je le reconnais quand</h3>'+lig(2)+'<h3>Ce que j’arrête tout de suite</h3>'+lig(3)+'<h3>Les repas les plus simples</h3>'+lig(3)+'<h3>La personne que j’appelle</h3>'+lig(1)+'<h3>Ce que je garde quoi qu’il arrive</h3>'+lig(2))
assert len(D)==28 and len(P15)==15 and len(P10)==10
