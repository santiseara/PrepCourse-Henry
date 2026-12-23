# -*- coding: utf-8 -*-
import os
src=open('pdfs.py').read().split('if __name__!=')[0]; exec(src)
from up_textos import *
OUT=os.path.join(OUT,'pospagos'); os.makedirs(OUT,exist_ok=True)
assert len(SEM)==52 and len(COUPLE)==21 and [len(x) for x in J90]==[30,30,30],(len(SEM),len(COUPLE),[len(x) for x in J90])
L=lambda n:'<div class="f">'+'<div></div>'*n+'</div>'
# UP1
P=['<div class="k">Mode d’emploi</div><h2>Une page par semaine</h2><p>Chaque semaine propose un geste concret et une question. Le geste se fait en moins d’une heure. La question se garde en tête quelques jours, puis tu écris.</p><p>Tu peux commencer n’importe quelle semaine. Une semaine sautée n’est pas un échec : reprends à la suivante.</p><h3>Avant de commencer</h3><p>Note ton année personnelle 2027 et regarde, à la page suivante, les trois semaines à soigner.</p>'+L(3)+'<p style="margin-top:5mm">'+AVISO.replace('Ce livre','Ce cahier')+'</p>',
   '<div class="k">Selon ton année personnelle</div><h2>Tes trois semaines clés</h2>'+''.join(f'<div class="j"><b>{n}</b><span><b>{ANNEES[n][0]}.</b> {t}</span></div>' for n,t in ACC.items())]
for i,(t,a,q) in enumerate(SEM,1):
    P.append(f'<div class="big">{i}</div><div class="k">Semaine {i}</div><h2>{t}</h2><h3>Le geste</h3><p>{a}</p><h3>La question</h3><p>{q}</p><div style="clear:both"></div><h3>Mes notes</h3>{L(8)}')
    if i%13==0: P.append(f'<div class="k">Bilan des semaines {i-12} à {i}</div><h2>Où j’en suis</h2><h3>Ce qui a bougé</h3>{L(3)}<h3>Ce que j’arrête</h3>{L(3)}<h3>Ce que je continue</h3>{L(3)}')
doc('Mon Année Guidée 2027','52','Mon Année Guidée<br><i>2027</i>','52 semaines, 52 gestes, 52 questions',P)
# UP2
P=['<div class="k">Mode d’emploi</div><h2>Vingt et une conversations</h2><p>Choisissez un moment sans téléphone. Vingt minutes suffisent. L’un parle, l’autre écoute jusqu’au bout, puis vous échangez.</p><h3>Trois règles</h3><p>On parle de soi, pas des défauts de l’autre. On peut passer une question. On ne reprend pas la conversation dans une dispute.</p><h3>Et les nombres ?</h3><p>Calculez vos deux chemins de vie. Ils donnent un point de départ, jamais un verdict sur votre couple.</p><div class="cj"><b>À savoir.</b> Ce cahier ne convient pas à une relation où tu as peur. En France, le 3919 écoute gratuitement et anonymement les femmes victimes de violences.</div>',
   '<div class="k">Nos nombres</div><h2>Toi et moi</h2><div class="f">'+''.join(f'<div>{x}</div>' for x in ('Prénom','Chemin de vie','Année personnelle 2027'))+'</div><h3>Et</h3><div class="f">'+''.join(f'<div>{x}</div>' for x in ('Prénom','Chemin de vie','Année personnelle 2027'))+'</div><h3>Ce qu’on espère de ce cahier</h3>'+L(3)]
for i,(t,a,q) in enumerate(COUPLE,1): P.append(f'<div class="big">{i}</div><div class="k">Conversation {i}</div><h2>{t}</h2><h3>Pour commencer</h3><p>{a}</p><h3>Pour aller plus loin</h3><p>{q}</p><div style="clear:both"></div><h3>Ce que j’ai entendu</h3>{L(4)}<h3>Ce qu’on décide</h3>{L(2)}')
P.append('<div class="k">Pour finir</div><h2>Notre page à deux</h2><h3>Ce qu’on a découvert</h3>'+L(4)+'<h3>Ce qu’on garde chaque semaine</h3>'+L(3))
doc('Le Code à Deux','21','Le Code<br><i>à Deux</i>','21 conversations pour se parler autrement',P)
# UP3
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
tab=''.join('<div style="display:grid;grid-template-columns:14mm repeat(3,1fr);border-bottom:.25mm solid #E6D5AE;padding:2mm 0;font-weight:700"><span style="color:#C8683F;font:900 15pt Fraunces">%d</span>%s</div>'%(n,''.join(f'<span>{A[j]}</span>' for j in range(n-1,26,9))) for n in range(1,10))
mar=sum(( 'MARIE'and [A.index(c)%9+1 for c in 'MARIE']),0)
assert mar==28
P=['<div class="k">Le calcul</div><h2>Chaque lettre a un nombre</h2><p>Remplace chaque lettre de ton prénom par son nombre, additionne, puis réduis à un seul chiffre. Les accents ne comptent pas : É se lit E, Ç se lit C.</p>'+tab+'<div class="op">MARIE : 4 + 1 + 9 + 9 + 5 = 28<br>2 + 8 = 10, 1 + 0 = 1</div>',
   '<div class="k">À toi</div><h2>Mon prénom</h2><p>Utilise le prénom par lequel on t’appelle vraiment. Un surnom compte s’il est le tien depuis des années.</p><div class="f">'+''.join(f'<div>{x}</div>' for x in ('Mon prénom','Mon addition','Mon nombre','Mon surnom','Mon addition','Son nombre'))+'</div><h3>Prénom et chemin de vie</h3><p>Le chemin de vie parle de ta façon d’avancer. Le prénom parle de ce que les autres perçoivent d’abord. L’écart entre les deux est souvent la partie la plus intéressante.</p>']
for n,(t,a,b,c) in NOM.items():
    P.append(f'<div class="big">{n}</div><div class="k">Prénom {n}</div><h2>{t}</h2><p>{a}</p><h3>Le malentendu</h3><p>{b}</p><h3>À essayer</h3><p>{c}</p><h3>Si ton chemin de vie est aussi le {n}</h3><p>Ce que tu montres et ce que tu vis se ressemblent. On te comprend vite, et l’on te met facilement dans une case.</p><h3>S’il est différent</h3><p>Relis ton chemin de vie et cherche une situation où l’on s’est trompé sur toi.</p>{L(3)}')
P.append('<div class="k">Les prénoms de la famille</div><h2>Qui porte quoi</h2><div class="f">'+'<div style="justify-content:space-between"><span>Prénom</span><span>Nombre</span><span>Chemin de vie</span></div>'*12+'</div>')
doc('Le Nombre de ton Prénom','A','Le Nombre<br>de ton <i>Prénom</i>','Ce que les autres perçoivent en premier',P)
# UP4
P=['<div class="k">Mode d’emploi</div><h2>Trois mois, un geste par jour</h2><p>Le premier mois, tu observes. Le deuxième, tu choisis une seule habitude. Le troisième, tu la fais tenir.</p><p>Chaque geste prend entre deux et trente minutes. Coche la case, écris un mot si tu veux. Si tu manques un jour, passe au suivant.</p><p>'+AVISO.replace('Ce livre','Ce cahier')+'</p>',
   '<div class="k">Selon ton chemin de vie</div><h2>Ton piège pendant 90 jours</h2>'+''.join(f'<div class="j"><b>{n}</b><span>Ton piège : {t}</span></div>' for n,t in PIEGE.items())]
TI=['Observer','Choisir','Tenir']
for m,b in enumerate(J90):
    P.append(f'<div class="big">{m+1}</div><div class="k">Jours {m*30+1} à {m*30+30}</div><h2>{TI[m]}</h2><p>'+['Ne change rien encore. Regarde comment tu vis vraiment tes journées.','Une seule habitude, petite et précise. Tu la choisis au jour 31.','L’élan retombe, c’est normal. Ce mois sert à prévoir les mauvais jours.'][m]+'</p><div style="clear:both"></div><h3>Mon intention pour ce mois</h3>'+L(4)+'<h3>Ce qui pourrait me gêner</h3>'+L(3))
    for j in range(0,30,5): P.append(f'<div class="k">{TI[m]}</div><h2>Jours {m*30+j+1} à {m*30+j+5}</h2>'+''.join(f'<div style="padding:2.6mm 0;border-bottom:.25mm solid #E6D5AE"><div style="display:flex;gap:4mm;align-items:center"><span style="width:5mm;height:5mm;border:.5mm solid #C8683F;border-radius:1mm;flex:none"></span><b style="color:#C8683F;flex:0 0 14mm">Jour {m*30+j+i+1}</b><span>{x}</span></div><div style="height:12mm;border-bottom:.2mm dotted #b9a77d"></div></div>' for i,x in enumerate(b[j:j+5])))
P.append('<div class="k">Jour 91</div><h2>Et maintenant ?</h2><h3>Ce qui a changé</h3>'+L(4)+'<h3>La phrase que je garde</h3>'+L(2)+'<h3>La suite</h3>'+L(3))
doc('90 Jours à ton Rythme','90','90 Jours<br><i>à ton Rythme</i>','Un geste par jour : observer, choisir, tenir',P)
