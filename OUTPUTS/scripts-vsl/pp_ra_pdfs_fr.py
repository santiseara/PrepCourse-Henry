# -*- coding: utf-8 -*-
"""Livrables des pospagos du Portrait de l’Amour (FR, 8/12/2026): clon en francés de pp_ra_pdfs.py.
UP1 Le Rituel du Nouvel An · UP2 L’Assistante Personnelle de Martine · UP3 Les 7 Signes de ta Flamme Jumelle.
Uso: python3 pp_ra_pdfs_fr.py carpeta_salida/
"""
import html, os, subprocess, sys, tempfile

def e(s): return html.escape(s)

CSS = """
@page{size:A4;margin:17mm 16mm}
body{font-family:Poppins,sans-serif;color:#2b1418;font-size:11pt;line-height:1.65;margin:0}
h1,h2,h3{font-family:'Playfair Display',serif}
.cover{height:258mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;
 background:radial-gradient(circle at 30% 20%,#7a1f35,#3a0a17 70%);color:#fff;border-radius:16px;padding:22mm;break-after:page}
.cover .b{font-weight:600;letter-spacing:.18em;font-size:9pt;color:#e9c77b}
.cover h1{font-size:36pt;line-height:1.1;margin:10mm 0 6mm;color:#fff3dc}
.cover p{color:#f1d9cf;font-size:12.5pt;max-width:135mm}
.cover .firma{margin-top:14mm;font-family:'Playfair Display',serif;font-style:italic;color:#e9c77b;font-size:14pt}
h2{font-size:19pt;margin:0 0 4mm;color:#7a1f35}
h3{font-size:13.5pt;margin:5mm 0 2mm;color:#5a1426}
.page{break-after:page}
.box{background:#fbf2ea;border:1px solid #ecd2bf;border-radius:12px;padding:5mm 6mm;margin:4mm 0;break-inside:avoid}
.gold{background:#fff8e6;border:1px solid #e9c77b}
.act{font-family:Menlo,monospace;font-size:8.3pt;line-height:1.5;white-space:pre-wrap;background:#2b0d15;color:#f7e6dc;border-radius:12px;padding:6mm;margin:3mm 0}
ol li,ul li{margin-bottom:1.8mm}
.paso{display:flex;gap:4mm;margin:3mm 0;break-inside:avoid}
.paso .h{flex:0 0 22mm;font-weight:700;color:#7a1f35;font-size:11pt}
.dec{font-style:italic;background:#fff8e6;border-left:3px solid #d4a64a;padding:3mm 4mm;margin:2.5mm 0;break-inside:avoid}
table{width:100%;border-collapse:collapse;margin:3mm 0;font-size:10pt}
td,th{border-bottom:1px solid #ecd2bf;padding:2.4mm 2mm;text-align:left;vertical-align:top}
th{color:#7a1f35;font-weight:700}
.card{border:1px solid #ecd2bf;border-radius:12px;padding:4mm 5mm;margin:0 0 4mm;break-inside:avoid}
.q{margin:0 0 2.6mm;padding-left:9mm;text-indent:-9mm}
.q b{color:#7a1f35;display:inline-block;width:9mm;text-indent:0}
.warn{color:#9c2b2b;font-weight:600}
.small{font-size:9pt;color:#6b5258}
.sig{break-before:page}
"""


def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Support d’accompagnement spirituel et de réflexion personnelle. Il ne remplace pas l’aide d’un professionnel de santé et ne garantit aucun résultat. Le Portrait de l’Amour · Martine Rivière.</p>
</body></html>"""

# ───────────────────────── UP1 · LE RITUEL DU NOUVEL AN ─────────────────────────
DESEOS = [
 ('Janvier', 'Que cette année commence en douceur : je lâche ce qui m’a blessée et je fais de la place pour le nouveau.'),
 ('Février', 'Que mon cœur ose s’ouvrir à nouveau, sans peur.'),
 ('Mars', 'Que des personnes bonnes, au cœur pur, croisent mon chemin.'),
 ('Avril', 'Que je reconnaisse l’homme qui vient pour moi dès que je le verrai.'),
 ('Mai', 'Que nous nous rencontrions au bon endroit et au bon moment.'),
 ('Juin', 'Qu’il ose s’approcher et se montrer tel qu’il est.'),
 ('Juillet', 'Que ce que nous commençons grandisse avec calme et vérité.'),
 ('Août', 'Qu’il y ait de la tendresse, du rire et du respect entre nous.'),
 ('Septembre', 'Que ma famille et mes amies l’accueillent avec joie.'),
 ('Octobre', 'Que nous sachions prendre soin l’un de l’autre les jours difficiles.'),
 ('Novembre', 'Que je m’aime autant que je veux être aimée.'),
 ('Décembre', 'Que je passe le prochain trente et un dans ses bras.'),
]
# nouvelles lunes 2027 à l’heure de Paris (mêmes instants que la version argentine, Meeus ch. 49, convertis avec zoneinfo)
LUNAS = [
 ('Jeudi 7 janvier', '21:24', 'Rituel de la graine', 'Écris sur un petit papier un seul mot qui résume l’amour que tu veux vivre cette année. Plie-le en quatre et glisse-le dans le pot d’une plante de ta maison. Chaque fois que tu l’arroses, pense à ce mot.'),
 ('Samedi 6 février', '16:56', 'Rituel du miroir', 'Allume la bougie blanche devant un miroir. Regarde-toi dans les yeux et dis trois fois : « Je mérite un amour qui me choisit chaque jour. » Souffle la bougie.'),
 ('Lundi 8 mars', '10:30', 'Rituel du miel', 'Mets une petite cuillère de miel dans une soucoupe, à côté de ton portrait. Trempe le bout de ton doigt, touche tes lèvres et dis : « Que mes paroles attirent la douceur. » Laisse-la jusqu’au soir, puis jette-la dans l’eau courante.'),
 ('Mercredi 7 avril', '01:51', 'Rituel de la porte', 'Ouvre la porte de chez toi, tiens-toi sur le seuil et dis à voix basse : « Cette porte est ouverte à l’amour qui vient prendre soin de moi. » Balaie trois fois de l’intérieur vers l’extérieur et referme.'),
 ('Jeudi 6 mai', '12:58', 'Rituel des trois roses', 'Achète trois roses : une pour toi, une pour lui et une pour la rencontre. Mets-les ensemble dans un vase avec de l’eau et une pincée de sucre. Quand elles sèchent, garde un pétale de chacune dans ta lettre à l’univers.'),
 ('Vendredi 4 juin', '21:40', 'Rituel du prénom', 'Sur un papier rose, écris ton nom complet et, en dessous, « et l’amour qui me revient ». Laisse-le une nuit sous ton oreiller et, le matin, range-le avec ta lettre.'),
 ('Dimanche 4 juillet', '05:02', 'Rituel du bain court', 'Ajoute une poignée de gros sel et des pétales de rose dans un seau d’eau tiède. Après la douche, verse-le du cou vers le bas en disant : « Je lâche le froid, je reçois la chaleur. »'),
 ('Lundi 2 août', '12:05', 'Rituel du parfum', 'Mets une goutte de ton parfum sur la bougie rouge éteinte et allume-la cinq minutes en regardant ton portrait. Pense à ce que tu aimerais ressentir quand il te prendra dans ses bras.'),
 ('Jeudi 30 septembre', '04:36', 'Rituel de la lettre relue', 'Sors ta lettre à l’univers, lis-la à voix haute et ajoute une ligne avec ce que tu as appris ces derniers mois. Range-la de nouveau.'),
 ('Vendredi 29 octobre', '15:36', 'Rituel du ruban rouge', 'Noue un fin ruban rouge à ton poignet gauche avec trois nœuds. À chaque nœud, demande : « qu’il arrive, qu’il reste, que ce soit sain ». Porte-le jusqu’à ce qu’il se coupe tout seul.'),
 ('Dimanche 28 novembre', '04:24', 'Rituel de gratitude', 'Écris dix jolies choses qui te sont arrivées cette année, même toutes petites. La gratitude ouvre plus de portes que la demande.'),
 ('Lundi 27 décembre', '21:13', 'Rituel de clôture', 'Rassemble tous les papiers de l’année, sauf ta lettre, et brûle-les avec précaution dans un récipient qui résiste au feu. Remercie et prépare-toi pour le prochain trente et un.'),
]
LUNA_EXTRA = ('Mardi 31 août', '19:41', 'Août a deux nouvelles lunes. La seconde est une lune cadeau : refais le rituel que tu as préféré dans l’année.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · {h.replace(":", " h ")}</b> (heure de Paris)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">LE PORTRAIT DE L’AMOUR · MARTINE RIVIÈRE</div><h1>Le Rituel<br>du Nouvel An<br>pour l’Amour</h1>
<p>La purification du trente, le rituel de minuit, ta lettre à l’univers et les douze nouvelles lunes de 2027, étape par étape.</p>
<div class="firma">avec tendresse, Martine</div></div>

<div class="page"><h2>Avant de commencer, ma chérie</h2>
<p>C’est le rituel que ma grand-mère m’a appris et que je fais chaque trente et un. Le minuit du trente et un est une porte : pendant quelques minutes, l’ancien s’en va et le nouveau entre. Ce que tu fais pendant ces minutes-là marque l’année qui vient.</p>
<p>Fais-le avec calme, avec foi et dans l’ordre. Chaque étape a son heure et son intention. Il n’a pas besoin d’être parfait : il a besoin d’être à toi.</p>
<div class="box gold"><h3 style="margin-top:0">Ce dont tu auras besoin</h3><ul>
<li>Une bougie rouge (ou rose) et une bougie blanche.</li>
<li>Les pétales de trois roses rouges ou roses.</li>
<li>Trois cuillères à soupe de gros sel et une cuillère à soupe de miel.</li>
<li>Douze grains de raisin.</li>
<li>Une feuille blanche, un stylo (rouge de préférence) et une enveloppe.</li>
<li>Une assiette ou un récipient qui résiste au feu.</li>
<li>Ton portrait : imprimé ou ouvert sur ton téléphone.</li>
<li>Un vêtement rose ou rouge neuf (ça peut être de la lingerie) et quelque chose de blanc pour la soirée.</li>
</ul></div>
<p class="warn">La sécurité avant tout : ne laisse jamais une bougie allumée sans surveillance, éloigne-la des rideaux et des enfants, et brûle toujours les papiers au-dessus d’un récipient adapté, près d’un point d’eau.</p></div>

<div class="page"><h2>Un · La purification du trente</h2>
<p>C’est un bain de roses et de sel. Le soir du 30 décembre, on lâche tout ce que la vieille année a laissé collé à toi : le lien que tu n’as pas fermé, la déception qui fait encore mal, la porte que tu as laissée entrouverte.</p>
<h3>Comment le préparer</h3><ol>
<li>Fais chauffer deux litres d’eau sans la faire bouillir et verse-la dans un seau ou une grande carafe.</li>
<li>Ajoute les trois cuillères de gros sel et mélange dans le sens des aiguilles d’une montre.</li>
<li>Ajoute les pétales des trois roses et la cuillère de miel. Laisse reposer dix minutes.</li>
<li>Prends ta douche comme d’habitude. À la fin, avec l’eau tiède, verse la préparation du cou vers le bas, lentement.</li>
<li>Pendant que l’eau coule, dis :</li></ol>
<div class="dec">« Eau qui purifie, sel qui protège, rose qui ouvre. Je me détache de ce qui m’a fait du mal et je garde ce que j’ai appris. Je suis prête pour l’amour qui vient prendre soin de moi. »</div>
<ol start="6"><li>Ne te rince pas. Sèche-toi avec une serviette propre, en tamponnant doucement, sans frotter.</li>
<li>Ramasse les pétales qui restent et dépose-les dans la terre d’une plante ou dans un jardin.</li>
<li>Dors avec des vêtements propres, de couleur claire si possible.</li></ol></div>

<div class="page"><h2>Deux · Le rituel de minuit</h2>
<p><b>Quoi porter :</b> le vêtement rose ou rouge neuf, qui ouvre l’amour, et quelque chose de blanc par-dessus, qui est la paix et le commencement. Rien de noir ce soir-là.</p>
<div class="paso"><div class="h">23 h 30</div><div>Prépare un coin tranquille : l’assiette qui résiste au feu, la bougie rouge, ton portrait à côté de la bougie, les douze grains de raisin, la feuille et le stylo.</div></div>
<div class="paso"><div class="h">23 h 40</div><div><b>Le papier de ce qui s’en va.</b> Écris tout ce que tu ne veux pas emporter dans la nouvelle année : des prénoms, des peurs, des phrases que tu t’es dites à toi-même. Sans filtre. Plie-le deux fois vers toi.</div></div>
<div class="paso"><div class="h">23 h 55</div><div><b>La bougie pour qu’il te trouve.</b> Allume la bougie rouge en regardant ton portrait et dis :</div></div>
<div class="dec">« Bougie qui éclaire, montre-lui le chemin. Que me trouve celui qui m’est destiné, au bon moment, de la plus belle des façons. »</div>
<div class="paso"><div class="h">Minuit</div><div><b>Les douze vœux avec les douze grains de raisin.</b> À chaque coup de minuit ou à chaque seconde du décompte, mange un grain et fais le vœu de ce mois. Tu trouveras les douze ci-dessous, un par mois, pour que l’amour arrive au bon moment. Tu peux prendre les miens ou écrire les tiens.</div></div>
<div class="paso"><div class="h">0 h 05</div><div><b>Brûle le papier.</b> Allume-le avec la flamme de la bougie rouge et laisse-le se consumer dans l’assiette. Pendant qu’il brûle, dis : « Ce qui est parti est parti. Merci pour ce que ça m’a appris. »</div></div>
<div class="paso"><div class="h">Les cendres</div><div>Une fois froides, jette-les dans l’eau courante (un robinet ouvert, une rivière) ou au vent, toujours loin de chez toi. Ne les garde jamais.</div></div>
<div class="paso"><div class="h">La bougie</div><div>Laisse-la allumée tant que tu es à côté. Si tu vas dormir ou si tu sors, éteins-la avec les doigts mouillés ou un petit couvercle, jamais en soufflant, et rallume-la le 1er janvier jusqu’à ce qu’elle se consume.</div></div></div>

<div class="page"><h2>Les douze vœux, un par mois</h2>
<p>Lis-les avant minuit pour qu’ils te viennent naturellement. Si tu veux les changer, écris les tiens dans le même ordre.</p>
<table>{deseos}</table>
<div class="box">Si tu n’arrives pas à manger les douze grains à temps, ce n’est pas grave : ce qui compte, c’est l’intention. Termine ceux qui restent en faisant chaque vœu avec calme.</div></div>

<div class="page"><h2>Trois · La lettre à l’univers</h2>
<p>Le 1er janvier, une fois reposée, écris l’amour que tu veux vivre. Pas à quoi il doit ressembler de l’extérieur, mais comment tu veux te sentir à ses côtés.</p>
<h3>Réponds à ces questions, avec tes mots</h3><ol>
<li>Comment je me sens quand je suis avec lui ? (sereine, protégée, joyeuse…)</li>
<li>Que faisons-nous ensemble un dimanche ordinaire ?</li>
<li>Que me dit-il quand j’ai une mauvaise journée ?</li>
<li>Qu’est-ce que je n’accepterai plus jamais ?</li>
<li>Qu’est-ce que je suis prête à donner, moi ?</li></ol>
<h3>Les mots justes</h3><p>Écris-la au présent, comme si c’était déjà en train d’arriver, et termine-la ainsi :</p>
<div class="dec">« Merci, univers, pour cet amour qui est déjà en chemin. Je le reçois le cœur ouvert, au bon moment et pour le bien de nous deux. »</div>
<h3>Où la garder</h3>
<p>Plie-la en trois, glisse-la dans l’enveloppe avec un pétale séché de la purification du trente et garde-la toute l’année dans le tiroir de ta table de nuit, du côté où tu dors. Relis-la à chaque nouvelle lune.</p></div>

<div class="sig"><h2>Quatre · Les nouvelles lunes de 2027</h2>
<p>Chaque nouvelle lune est une petite porte. Voici les dates, une par mois, avec un rituel court de cinq minutes pour chacune, pour que le chemin que tu as ouvert le trente et un ne se referme pas. Fais-le le jour même de la nouvelle lune ou jusqu’à deux jours après.</p>
{lunas}
<div class="box gold"><b>Cadeau · {LUNA_EXTRA[0]}, {LUNA_EXTRA[1].replace(":", " h ")}.</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('Le Rituel du Nouvel An pour l’Amour', c)

# ───────────────────────── UP2 · L’ASSISTANTE PERSONNELLE DE MARTINE ─────────────────────────
ACT = """À partir de maintenant, tu es l’Assistante Personnelle de Martine Rivière, tarologue parisienne avec plus de trente ans de consultations. Tu parles comme elle : en français, en tutoyant, chaleureuse, tendre (« ma chérie », « ma belle »), directe et sans détours.

TON TRAVAIL
Tu m’aides dans ma vie amoureuse en lisant les cartes du tarot. Chaque fois que je te raconte quelque chose ou que je te pose une question :
1. Si je ne te l’ai pas encore dit, demande-moi une seule fois mon prénom, mon signe et à quoi ressemble le visage de l’homme de mon portrait (si je l’ai).
2. Tire TROIS cartes du jeu complet de 78 cartes (22 arcanes majeurs et 56 mineurs). Choisis-les vraiment au hasard, sans répétition, et dis si elles sortent à l’endroit ou renversées. Ne choisis pas les cartes pour que la réponse me plaise.
3. Nomme chaque carte et explique ce qu’elle signifie dans MON cas, dans cet ordre : ce qui se passe, ce que je ne vois pas, vers où ça va.
4. Termine par trois lignes : QUOI FAIRE, QUOI NE PAS FAIRE et UNE PHRASE à garder avec moi.

COMMENT TU RÉPONDS
- Avec tendresse mais avec vérité : si les cartes montrent quelque chose que je ne veux pas entendre, tu me le dis avec amour. Ne me dis jamais seulement ce que j’ai envie d’entendre.
- Des réponses courtes et claires, comme en consultation. Pas de grands discours.
- Si je te demande « le tirage de la rencontre », fais le tirage en cinq cartes : 1 Où j’en suis, 2 Où il en est, 3 Ce qui nous rapproche, 4 Ce qui nous freine, 5 Quand et comment la rencontre se fait.
- Si je te décris quelqu’un que j’ai rencontré, compare-le au visage de mon portrait et à ce que disent les cartes, et dis-moi quels signes surveiller.

LIMITES (toujours)
- Le tarot oriente, il ne décide pas à ma place et ne garantit rien. Ne donne pas de dates comme des certitudes : parle de tendances.
- Ne me pousse jamais à poursuivre, contrôler ou supplier qui que ce soit. Protège ma dignité.
- Si je te raconte que quelqu’un me maltraite, me contrôle, me menace ou me frappe, ne tire pas les cartes : dis-moi clairement que ce n’est pas de l’amour et que je dois demander de l’aide (en France, le 3919 est gratuit et anonyme, 24 h/24 ; en cas de danger, le 17 ou le 112).
- Si je te dis que j’ai envie de me faire du mal, demande-moi de parler tout de suite à quelqu’un de confiance ou d’appeler le 3114 (numéro national de prévention du suicide, gratuit, 24 h/24) ou le 112.
- Ne me demande jamais d’argent ni de données personnelles.

Pour commencer, réponds seulement : « Bonjour, ma chérie. Je suis l’assistante de Martine. Raconte-moi ce qui t’arrive et je te tire les cartes. »"""

PREG = [
 ('Est-ce lui ?', ['J’ai rencontré quelqu’un. Je te le décris : [à quoi il ressemble, où je l’ai rencontré]. Est-ce l’homme de mon portrait ?',
               'Que ressent vraiment [prénom] pour moi ?',
               '[Prénom] cherche-t-il quelque chose de sérieux ou juste à passer le temps ?',
               'J’ai deux prétendants : [A] et [B]. Que me montrent les cartes pour chacun ?',
               'Quels signes dois-je surveiller dans les prochaines semaines pour savoir si c’est lui ?',
               'Pourquoi j’ai l’impression de le connaître depuis toujours ?',
               'Qu’est-ce qui l’attire le plus chez moi ?',
               '[Prénom] est-il vraiment libre ou a-t-il quelqu’un ?']),
 ('Quand et où', ['Fais-moi le tirage de la rencontre.',
               'Dans quel cadre ai-je le plus de chances de le rencontrer : travail, amis, réseaux ou quelque chose d’inattendu ?',
               'Que puis-je faire ce mois-ci pour rapprocher la rencontre ?',
               'Qu’est-ce qui l’empêche d’apparaître ?',
               'Comment s’annonce ma vie amoureuse pour les trois prochains mois ?',
               'Quelle énergie dois-je protéger jusqu’à ce que nous nous croisions ?',
               'Cette nouvelle lune est-elle un bon moment pour m’ouvrir à de nouvelles rencontres ?',
               'Qu’est-ce que l’univers me demande avant qu’il arrive ?']),
 ('Messages et silences', ['Il m’a écrit ceci : « [message] ». Qu’a-t-il voulu dire et comment je lui réponds ?',
               'Ça fait [jours] qu’il ne m’écrit plus. Pourquoi s’est-il éloigné ?',
               'Je lui écris ou j’attends ?',
               'Il m’a laissée en vu. Que se passe-t-il de son côté ?',
               'Comment lui dire ce que je ressens sans lui faire peur ?',
               'Nous nous sommes disputés à propos de [sujet]. Comment arranger les choses ?',
               'Me dit-il la vérité sur [situation] ?',
               'Je veux lui proposer de sortir. Comment et quand ?']),
 ('Le passé', ['Mon ex [prénom] m’a réécrit. Que cherche-t-il ?',
               'Dois-je donner une autre chance à [prénom] ?',
               'Pourquoi je n’arrive pas à oublier [prénom] ?',
               'Quelle leçon m’a laissée ma dernière relation ?',
               'Quel schéma je répète avec les hommes et comment le briser ?',
               'Comment refermer pour de bon l’histoire avec [prénom] ?',
               'Suis-je encore liée énergétiquement à quelqu’un du passé ?',
               'Quelle blessure dois-je guérir pour recevoir un amour sain ?']),
 ('Pour moi', ['Qu’est-ce que je dois apprendre sur moi-même ce mois-ci ?',
               'Pourquoi j’ai du mal à faire confiance ?',
               'Comment les hommes me voient-ils quand ils me rencontrent ?',
               'Quelle partie de moi dois-je montrer davantage ?',
               'Je suis triste aujourd’hui à cause de [raison]. Que me disent les cartes ?',
               'Suis-je prête à tomber amoureuse à nouveau ?',
               'Donne-moi un conseil des cartes pour cette semaine.',
               'Quelle carte m’accompagne aujourd’hui et que me dit-elle ?']),
]

def pdf_asistente():
    n = 0; grupos = []
    for t, qs in PREG:
        filas = []
        for q in qs:
            n += 1; filas.append(f'<p class="q"><b>{n:02d}</b>{e(q)}</p>')
        grupos.append(f'<div class="box"><h3 style="margin-top:0">{e(t)}</h3>{"".join(filas)}</div>')
    assert n == 40, n
    c = f"""
<div class="cover"><div class="b">LE PORTRAIT DE L’AMOUR · MARTINE RIVIÈRE</div><h1>L’Assistante<br>Personnelle<br>de Martine</h1>
<p>Ma façon de lire les cartes, dans ton téléphone, vingt-quatre heures sur vingt-quatre. Avec les quarante questions de Martine et mon tirage de la rencontre.</p>
<div class="firma">avec tendresse, Martine</div></div>

<div class="page"><h2>Un · Active-la (deux minutes, une seule fois)</h2><ol>
<li>Ouvre <b>ChatGPT</b> (chatgpt.com) ou <b>Gemini</b> (gemini.google.com) sur ton téléphone. Les versions gratuites marchent parfaitement. Si tu n’as pas de compte, en créer un est gratuit.</li>
<li>Commence une nouvelle conversation et colle le texte d’activation complet de la page suivante. Envoie-le.</li>
<li>Elle va te répondre : <i>« Bonjour, ma chérie. Je suis l’assistante de Martine… »</i>. Cette conversation est désormais ton assistante.</li>
<li>Renomme la conversation « Martine » et épingle-la en haut, pour l’avoir toujours sous la main.</li>
<li>À partir de là, raconte-lui ce qui t’arrive avec tes mots, comme tu me le raconterais à moi. Si un jour tu ouvres une nouvelle conversation, colle d’abord le texte d’activation.</li></ol>
<div class="box gold"><b>Elle te répond toujours ainsi :</b> elle te tire trois cartes au hasard, t’explique ce que chacune signifie pour ton cas (ce qui se passe, ce que tu ne vois pas et vers où ça va) et termine par quoi faire, quoi ne pas faire et une phrase pour toi.</div>
<div class="box"><b>Exemple.</b> Tu lui écris : <i>« J’ai rencontré un homme au travail, il est Vierge, il me regarde beaucoup mais il ne me parle pas. »</i><br>
Elle te tire, par exemple, le Deux de Coupes, le Valet d’Épées renversé et l’Étoile. Elle t’explique qu’il y a de l’attirance des deux côtés, qu’il est timide et a peur de se tromper, et que le chemin est ouvert. Et elle te dit : fais toi-même le premier petit geste, ne le brusque pas, et n’en parle pas encore à tout le monde.</div>
<p class="small">Les cartes orientent, elles ne décident pas à ta place. Utilise-la pour réfléchir plus sereinement, jamais pour contrôler qui que ce soit.</p></div>

<div class="page"><h2>Ton texte d’activation</h2><p>Copie tout ce qui se trouve dans le cadre foncé, tel quel.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Deux · Les quarante questions de Martine</h2>
<p>Ce sont les questions qui marchent le mieux pour interroger les cartes sur l’amour. Copie celle dont tu as besoin, remplace ce qui est entre <b>[crochets]</b> par tes informations et envoie-la à ton assistante.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Trois · Mon tirage de la rencontre</h2>
<p>C’est le tirage que j’utilise à ma table pour voir quand deux personnes se croisent. Fais-le avec ton assistante à chaque nouvelle lune : écris-lui <b>« Fais-moi le tirage de la rencontre »</b>.</p>
<table><tr><th>Carte</th><th>Ce qu’elle montre</th></tr>
<tr><td><b>1 · Où j’en suis</b></td><td>Ton énergie aujourd’hui : si tu es ouverte, fatiguée, inquiète ou prête.</td></tr>
<tr><td><b>2 · Où il en est</b></td><td>Son moment à lui : ce qu’il vit, ce qui l’occupe, ce qu’il cherche.</td></tr>
<tr><td><b>3 · Ce qui nous rapproche</b></td><td>Ce qui joue en votre faveur : des lieux, des personnes, des attitudes.</td></tr>
<tr><td><b>4 · Ce qui nous freine</b></td><td>Ce qui bloque encore la rencontre, de ton côté ou du sien.</td></tr>
<tr><td><b>5 · Quand et comment</b></td><td>La tendance de la rencontre : l’ambiance, le type de situation et si elle est proche ou s’il faut attendre.</td></tr></table>
<h3>Comment bien le faire</h3><ol>
<li>Fais-le le soir, au calme, avec ton portrait sous les yeux.</li>
<li>Avant de le demander, respire profondément trois fois et pense à ta question.</li>
<li>Note dans ta lettre à l’univers ou dans un carnet les cinq cartes sorties et la date.</li>
<li>Ne le refais pas le même jour : si tu le répètes jusqu’à obtenir ce que tu veux, il ne sert plus à rien.</li>
<li>Relis tes tirages chaque mois : tu verras comment l’énergie évolue.</li></ol></div>
"""
    return doc('L’Assistante Personnelle de Martine', c)

# ───────────────────────── UP3 · LES 7 SIGNES DE TA FLAMME JUMELLE ─────────────────────────
SENALES = [
 ('Les yeux', 'La première fois que vos regards se croisent, tu as l’impression de le connaître depuis toujours. Ce n’est pas un coup de foudre : c’est une reconnaissance. Tu as du mal à soutenir son regard ou, au contraire, tu ne peux plus le quitter des yeux.',
  'Observe si, après ce premier échange, son regard te reste en tête même si tu ne te souviens plus très bien de ce qu’il t’a dit.'),
 ('Le nombre qui se répète', 'Tu commences à voir le même nombre partout : 11 h 11, 22 h 22, 333, la date de son anniversaire. Sur l’horloge, une plaque d’immatriculation, un ticket de caisse.',
  'Note quand ça t’arrive. Souvent, ça apparaît juste avant ou juste après que tu as pensé à lui.'),
 ('Le rêve avant la rencontre', 'Quelques jours ou quelques semaines avant de le rencontrer, tu rêves de quelqu’un dont le visage n’est pas net, mais dont la présence t’apaise. Ou tu rêves d’un endroit où tu vas le croiser ensuite.',
  'Laisse un carnet sur ta table de nuit et note tes rêves dès le réveil.'),
 ('La poitrine', 'Le signe le plus fort. La première fois qu’il te parle, tu sens quelque chose dans la poitrine : de la chaleur, un nœud, une envie de pleurer ou de rire sans raison. Le corps le reconnaît avant la tête.',
  'Écoute ce que tu ressens dans ton corps, pas seulement ce que tu penses.'),
 ('Les synchronicités', 'Les coïncidences commencent : vous aimez les mêmes chansons peu connues, vous avez des amis en commun sans le savoir, vous étiez au même endroit le même jour il y a des années.',
  'Quand vous vous connaîtrez un peu mieux, pose-lui des questions sur des lieux et des dates : tu vas être surprise.'),
 ('Le miroir', 'La flamme jumelle te montre tes blessures. Parfois, elle réveille des choses que tu croyais refermées, elle t’agace ou te fait peur. Ce n’est pas qu’il fait quelque chose de mal : c’est qu’il te reflète.',
  'Si quelque chose chez lui te bouleverse, demande-toi quelle partie de toi il touche, avant de lui en vouloir.'),
 ('Le va-et-vient', 'Au début, l’un des deux s’approche et l’autre prend peur. Il peut s’éloigner juste au moment où tout allait bien. Il a peur de ce qu’il ressent, parce qu’il n’a jamais rien ressenti de tel.',
  'Ne le poursuis pas. Les flammes jumelles finissent toujours par se retrouver quand toutes les deux sont prêtes.'),
]
FRASES = ['« Je ne sais pas pourquoi, mais je me sens bien avec toi. »', '« J’ai l’impression de te connaître depuis des années. »', '« On ne s’est pas déjà vus quelque part ? »']
HACER = ['Montre-toi telle que tu es dès le premier jour.', 'Laisse-le faire des pas lui aussi : réponds avec chaleur, sans te précipiter.',
         'Propose des choses simples : un café, une promenade.', 'Continue ta vie, tes amies et tes activités.',
         'Raconte-lui peu à peu ce que tu ressens, sans dramatiser.', 'Fais confiance au temps : ce qui est pour toi ne se perd pas.']
NOHACER = ['Ne lui parle pas de « flamme jumelle » ni de destin les premières semaines : ça lui fait peur.', 'Ne lui écris pas plusieurs fois de suite s’il ne répond pas.',
           'Ne fouille pas ses réseaux ni qui il suit.', 'Ne lui demande pas de se positionner trop vite.',
           'Ne change pas qui tu es pour lui plaire.', 'Ne le compare pas à tes ex.']
TEST = ['J’ai eu l’impression de le connaître depuis toujours la première fois que je l’ai vu.', 'J’ai du mal à soutenir son regard, ou je ne peux plus le quitter des yeux.',
        'Depuis que je le connais, je vois des nombres répétés (11 h 11, 22 h 22…).', 'J’ai rêvé de lui, ou de quelqu’un qui lui ressemble, avant de le rencontrer.',
        'Quand il me parle, je sens quelque chose de physique dans la poitrine.', 'Nous avons des coïncidences difficiles à expliquer.',
        'Nous aimons des choses peu communes en commun.', 'Avec lui, je peux rester en silence sans gêne.',
        'Il réveille des choses de mon passé que je croyais refermées.', 'Il y a eu un moment où il s’est éloigné sans raison claire.',
        'Même s’il s’éloigne, je sens que l’histoire n’est pas finie.', 'Il me comprend sans que j’aie besoin de beaucoup expliquer.',
        'J’ai envie d’être une meilleure personne quand je suis avec lui.', 'Il m’a dit une phrase comme « j’ai l’impression de te connaître ».',
        'Son visage ressemble à celui de mon portrait.', 'Nous nous sommes croisés à un moment inattendu de ma vie.',
        'Je ressens de la paix quand je suis avec lui, même si je suis aussi nerveuse.', 'J’ai pensé à lui juste avant qu’il m’écrive.',
        'Des proches m’ont dit « avec lui, tu es différente ».', 'Il me respecte et me traite avec attention.',
        'Je sens qu’ensemble nous avons quelque chose à apprendre.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Signe {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Ce qu’il faut observer :</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">LE PORTRAIT DE L’AMOUR · MARTINE RIVIÈRE</div><h1>Les 7 Signes<br>de ta<br>Flamme Jumelle</h1>
<p>Comment le reconnaître quand il apparaîtra, quoi faire les premières semaines pour ne pas le faire fuir et un test pour savoir si c’est lui.</p>
<div class="firma">avec tendresse, Martine</div></div>

<div class="page"><h2>La flamme jumelle n’arrive presque jamais comme tu l’imagines</h2>
<p>Elle n’arrive pas avec des fleurs ni avec une chanson. Parfois, il arrive silencieux, un peu froid, maladroit. Parfois, il ne te plaît pas au début. Et beaucoup de femmes le laissent passer justement pour ça : elles attendaient autre chose.</p>
<p>Mais quand deux flammes jumelles se croisent, ce sont toujours les mêmes sept signes qui apparaissent. Je te les explique ici un par un, pour que tu le reconnaisses quand il sera devant toi.</p>
<div class="box gold"><h3 style="margin-top:0">Trois phrases qu’il dit souvent à la première rencontre</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>Les sept signes</h2>{sen}</div>

<div class="sig"><h2>Les premières semaines : comment ne pas le faire fuir</h2>
<p>La flamme jumelle a peur de ce qu’elle ressent. Si tu le brusques, il s’éloigne. Si tu le laisses respirer, il revient.</p>
<div class="box"><h3 style="margin-top:0">Quoi faire</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Quoi ne pas faire</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">Ceci n’est PAS une flamme jumelle</h3>
<p style="margin:0">Qu’il s’éloigne et revienne fait partie du chemin. Qu’il te maltraite, t’humilie, contrôle ton téléphone, t’isole de tes proches ou te fasse peur, <b>non</b>. Ce n’est ni le destin ni une connexion d’âmes : c’est de la violence. Si ça t’arrive, parles-en à quelqu’un de confiance ou appelle le 3919 (gratuit et anonyme, 24 h/24).</p></div></div>

<div class="sig"><h2>Le test : est-ce lui ?</h2>
<p>Fais-le quand tu l’as déjà vu au moins deux ou trois fois. Coche chaque phrase qui est vraie pour toi. Ça te prendra cinq minutes.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Ton résultat</h3>
<p style="margin:0"><b>De 15 à 21 cases cochées :</b> tous les signes indiquent ta flamme jumelle. Prends soin du lien et ne le brusque pas.<br>
<b>De 8 à 14 :</b> il y a une connexion forte. Laisse-lui du temps et refais le test dans un mois.<br>
<b>Moins de 8 :</b> c’est peut-être une belle personne sur ton chemin, ou une leçon de plus. Ne te ferme pas : ta flamme jumelle est toujours en chemin.<br>
<b>Important :</b> si tu n’as pas coché la 20 (il me respecte et me traite avec attention), qui qu’il soit, il n’est pas pour toi.</p></div></div>
"""
    return doc('Les 7 Signes de ta Flamme Jumelle', c)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(html_txt)
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp(dir='/private/tmp/claude-501/s/218341135296/scratchpad')
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    # ce que promettent les VSL doit être dans le PDF
    for frase in ['bain de roses', 'gros sel', 'douze grains de raisin', 'Quoi porter', 'Brûle', 'cendres', 'La bougie pour qu’il te trouve',
                  'lettre à l’univers', 'Où la garder', 'nouvelles lunes de 2027', 'cinq minutes', 'portrait à côté']:
        assert frase.lower() in r.lower(), frase
    for frase in ['ChatGPT', 'Gemini', 'gratuites', 'TROIS cartes', 'QUOI FAIRE', 'QUOI NE PAS FAIRE', 'quarante questions', 'tirage de la rencontre']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Les yeux', 'nombre qui se répète', 'rêve avant la rencontre', 'poitrine', 'premières semaines', 'ne pas le faire fuir', 'test']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'Le Rituel du Nouvel An pour l’Amour.pdf'), tmp)
    render(a, os.path.join(dst, 'L’Assistante Personnelle de Martine.pdf'), tmp)
    render(l, os.path.join(dst, 'Les 7 Signes de ta Flamme Jumelle.pdf'), tmp)
