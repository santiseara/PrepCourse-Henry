# regalos 2 (fechas 2027) y 3 (hojas) en FR y DA -> ../../../numerologia-L/ebooks ; uso: libros.py L
import datetime,calendar,subprocess,os,sys,tempfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L=sys.argv[1];red=lambda n: n if n<10 else red(sum(map(int,str(n))))
num=lambda d: red(red(d.day)+red(d.month)+red(d.year))
CSS='''@import url('https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;900&family=Noto+Sans:wght@400;600;800&display=swap');
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font:400 12.2pt/1.58 "Noto Sans";color:#22201d;-webkit-print-color-adjust:exact}
.p{width:210mm;height:297mm;padding:22mm 20mm 18mm;background:#faf5ef;page-break-after:always;position:relative;overflow:hidden}.p:after{content:attr(data-n);position:absolute;bottom:9mm;left:0;right:0;text-align:center;font-size:9pt;color:#a08a6a}
.tapa{background:radial-gradient(80% 60% at 50% 45%,#5a2a86,#2c0f4d 65%,#190730);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.tapa:after{content:""}.tapa .m{position:absolute;inset:11mm;border:1px solid #d9a648}.tapa h1{font:900 44pt/1.15 "Frank Ruhl Libre";color:#f3cd70;margin:8mm 0}.tapa p{font-size:16pt}.tapa .n{font:700 60pt "Frank Ruhl Libre";color:#f3cd70}
h2{font:900 24pt/1.2 "Frank Ruhl Libre";color:#3b1a63;margin-bottom:5mm;padding-bottom:3mm;border-bottom:2px solid #e0a03a}h3{font:700 15pt/1.3 "Frank Ruhl Libre";color:#a8690a;margin:4.5mm 0 1.5mm}p{margin-bottom:3mm}ol,ul{padding-left:7mm;margin-bottom:4mm}li{margin-bottom:1.6mm}
.c{background:#f3e9d6;border-left:4px solid #c08a2a;padding:4mm 5mm;margin:4mm 0;border-radius:3px}table{border-collapse:collapse;width:100%;margin:3mm 0}td,th{border:1px solid #cdb88f;text-align:center;padding:2mm}th{background:#3b1a63;color:#fff;font-weight:600}
.cal{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm 5mm}.cal div.q{background:#fff;border:1px solid #e4d5b8;border-radius:4px;padding:2mm}.cal b.t{display:block;text-align:center;color:#3b1a63;font-size:10.5pt}.cal .g{display:grid;grid-template-columns:repeat(7,1fr);font-size:8pt;line-height:4.5mm;text-align:center;color:#8c857a}.cal .g u{text-decoration:none;font-weight:600;color:#c08a2a}.cal .s{background:#e0a03a;color:#2a1240;font-weight:800;border-radius:50%}
.l{border-bottom:1px solid #a99b84;height:11mm}.k{display:grid;grid-template-columns:repeat(12,1fr)}.k i{border:1px solid #b9a478;height:11mm;background:#fff}.r{display:flex;align-items:center;gap:3mm;margin:3mm 0;font-size:12.6pt}.r s{text-decoration:none;flex:1;border-bottom:1.5px solid #6e6252;height:9mm}.x{display:inline-block;border:1.5px solid #6e6252;width:12mm;height:11mm;background:#fff;vertical-align:middle}'''
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def libro(nom,sal,P):
    b=''.join(f'<section class="p {"tapa" if i==0 else ""}" data-n="{i+1}">{x}</section>' for i,x in enumerate(P));f=f'mio/{L}_{nom}'
    open(f+'.html','w').write(f'<!doctype html><html lang={L}><meta charset=utf-8><title>{sal}</title><style>{CSS}</style>{b}</html>')
    subprocess.run([CH,'--headless=new','--no-pdf-header-footer','--virtual-time-budget=9000','--user-data-dir='+tempfile.mkdtemp(),'--print-to-pdf='+os.path.abspath(f+'.pdf'),'file://'+os.path.abspath(f+'.html')],stderr=subprocess.DEVNULL,timeout=60)
    import fitz;d=fitz.open(f+'.pdf');print(L,nom,len(d),'paginas, esperadas',len(P));os.makedirs(f'../../../numerologia-{L}/ebooks',exist_ok=True);d.save(f'../../../numerologia-{L}/ebooks/{sal}.pdf',garbage=4,deflate=True)
A=[11,22,33,44,88];ABC=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ',(list(range(1,10))*3)[:26]))
def suma(n): return sum(ABC.get(c,0) for c in n.upper())
_=list(ABC.items());TL='<table>'+''.join('<tr>'+''.join(f'<td style="font-size:14pt"><b>{a}</b> = {n}</td>' for a,n in _[i:i+6])+'</tr>' for i in range(0,26,6))+'</table>'
R=lambda t:f'<div class="r">{t}<s></s></div>';B='<span class="x"></span>'
if L=='fr':
    MES='Janvier Février Mars Avril Mai Juin Juillet Août Septembre Octobre Novembre Décembre'.split();DS='LMMJVSD';ou='ou'
    marca='Numérologie Indienne · Anaya Sharma';ej='Claire Martin'
    DISC='<div class="c">Contenu de développement personnel et de divertissement. Il ne remplace pas un avis médical, juridique ou financier.</div>'
    GOR='<ol><li>Réduis le jour à un seul chiffre. Par exemple 14 : 1 + 4 = <b>5</b></li><li>Réduis le mois à un seul chiffre. Par exemple mars : <b>3</b></li><li>Réduis l’année à un seul chiffre. Par exemple 1968 : 1 + 9 + 6 + 8 = 24, puis 2 + 4 = <b>6</b></li><li>Additionne les trois résultats : 5 + 3 + 6 = 14</li><li>Réduis encore : 1 + 4 = <b>5</b>. C’est ton nombre du destin.</li></ol>'
    TMh=('Dernier chiffre du résultat','Ton nombre maître')
    ACC={1:('Commencer','Un jour pour commencer une seule chose : ouvrir un dossier, envoyer un premier message, déposer une demande. Choisis une tâche et termine sa première étape.','Quelle chose est-ce que je repousse depuis plus d’un mois ?'),
2:('Partager','Un jour pour une conversation calme : clarifier les attentes, demander de l’aide, régler un malentendu avec quelqu’un qui partage tes dépenses.','À qui dois-je parler avant de décider ?'),
3:('Parler','Un jour pour les mots : appeler, expliquer, présenter une idée, demander un devis. Prépare à l’avance une phrase d’ouverture.','Qu’est-ce que je veux demander, en une phrase ?'),
4:('Ranger','Un jour pour les papiers : vérifier les prélèvements, classer les documents, résilier ce qui ne sert plus. Vingt minutes suffisent.','Quel prélèvement est-ce que je ne reconnais pas ?'),
5:('Bouger','Un jour pour explorer les options : comparer des prix, demander ce qui peut changer, ouvrir une porte sans t’engager.','Quelle option n’ai-je pas encore regardée ?'),
6:('Prendre soin','Un jour pour les affaires de la maison : paiements de la famille, engagements, accords. On ne signe qu’après avoir lu jusqu’au bout.','Qu’est-ce que je paie aussi pour les autres ?'),
7:('Vérifier','Un jour tranquille : lire les petites lignes, réunir les informations, ne pas se presser. Tu as le droit de le finir sans décision.','Quel détail me manque ?'),
8:('Planifier','Un jour pour les chiffres : le budget, un objectif pour le mois prochain, une négociation. Assieds-toi avec les vrais montants devant toi.','Combien entre, combien sort, et que reste-t-il ?'),
9:('Terminer','Un jour pour finir : clôturer un vieux compte, rendre ce que tu as promis, dire au revoir à ce qui ne te sert plus.','Qu’est-ce que je peux terminer aujourd’hui ?')}
    T2=dict(tapa='<p>Cadeau 2</p><h1>Les Dates Secrètes<br>de l’Argent</h1>',
    p1=f'<h2>Avant de commencer</h2><p>Dans ce carnet, tu trouves tes jours forts de 2027, une fois ton nombre du destin calculé. Un jour fort est un jour dont le nombre est le même que ton nombre du destin.</p><p>Moi, j’utilise ces jours pour choisir <b>quand</b> faire une chose que j’ai déjà décidé de faire. Ils ne décident pas à ma place, ni à la tienne.</p><h3>Comment utiliser ce carnet</h3><ol><li>Calcule ton nombre du destin à la page suivante.</li><li>Va à la page de ton nombre. Les jours marqués en doré sont tes jours forts.</li><li>Recopie-les dans ton agenda.</li><li>La veille de chaque jour fort, prépare une seule action.</li><li>À la fin de chaque mois, remplis la feuille de suivi.</li></ol>{DISC}<div class="c">Avant toute décision d’argent, vérifie les vrais chiffres et, si besoin, demande conseil à un professionnel. Même un jour fort.</div>',
    p2=f'<h2>Ton nombre du destin</h2><p>Exemple avec la date 14/03/1968 :</p>{GOR}<h3>À toi</h3>{R("Mon jour, réduit :")}{R("Mon mois, réduit :")}{R("Mon année, réduite :")}{R("Total :")}{R("<b>Mon nombre du destin :</b>")}<p style="margin-top:5mm">Si ton mois est le 10, le 11 ou le 12, réduis-le aussi : 10 donne 1, 11 donne 2, 12 donne 3.</p>',
    acc='Quelle action pour quel nombre',
    p5='<h2>La veille et le jour même</h2><h3>La veille au soir, dix minutes</h3><ul><li>Écris une action pour demain. Une seule.</li><li>Prépare les documents et les montants dont tu auras besoin.</li><li>Note une question à laquelle tu veux une réponse.</li><li>Pose tout au même endroit.</li></ul><h3>Le jour même</h3><ul><li>Une grande respiration avant de commencer.</li><li>Vérifie encore le montant, la date et les conditions.</li><li>Fais l’action.</li><li>Écris deux lignes : ce que j’ai fait, et la prochaine étape.</li></ul><div class="c">Si quelqu’un te presse de signer tout de suite, c’est le signe qu’il faut s’arrêter. Même un jour fort, on ne signe pas sans lire.</div><h3>Ma phrase pour un jour fort</h3><p>« Aujourd’hui, je fais un pas, les yeux ouverts. »</p><h3>Tu as raté un jour ?</h3><p>Ce n’est pas grave. Les jours forts reviennent à peu près tous les neuf jours. Passe au suivant.</p>',
    cab=lambda k,n:f'Nombre du destin {k} · {n} jours forts en 2027',q='Ta question pour la veille :',seg='Feuille de suivi',mis='Mes jours forts ce mois-ci :',th=('Date','Ce que j’avais prévu','Ce que j’ai fait','Prochaine étape'),apr='Ce que j’ai appris ce mois-ci :')
    n1,n2='Claire','Martin'
    T3=dict(tapa='<p>Cadeau 3</p><h1>Les feuilles de calcul<br>à imprimer</h1>',p1=f'<h2>Avant d’imprimer</h2><p>Voici les feuilles qui accompagnent ton rituel. Imprime-les sur du papier A4 normal, en noir et blanc ou en couleur. Tu peux imprimer chaque feuille autant de fois que tu veux.</p><ul><li>La feuille du nombre du destin</li><li>La feuille du nombre du nom</li><li>La feuille du nombre maître</li><li>Une feuille pour chacune des trois nuits</li><li>Une feuille de suivi de 7 jours</li></ul>{DISC}<h3>Le tableau des lettres</h3>{TL}<p>Les accents ne comptent pas : É vaut E, Ç vaut C. La lettre œ se compte comme O + E.</p>',
    quien=('Le mien','Une autre personne'),des='Nombre du destin',nom='Nom :',fn='Date de naissance :',pas=('1. Le jour','2. Le mois','3. L’année','4. Le total'),si='si tu obtiens deux chiffres :',lu='puis',nota='Continue d’additionner jusqu’à obtenir un seul chiffre. Exemple : 14/03/1968 donne 5 + 3 + 6 = 14, donc 5.',
    nn='Nombre du nom',lv=('Lettre','Valeur'),part=('Prénom','Nom de famille','Autre nom'),sl='Somme de toutes les lettres :',rl='Réduite à un seul chiffre :',ejn='Exemple',ej2='Réduit',
    ma='Mon nombre maître',ml=('Somme des lettres du nom × 2 =','Jour de naissance × 3 =','Année de naissance =','Total :','Dernier chiffre :','<b>Mon nombre maître :</b>'),mej='Exemple : somme du nom 38, née le 14, en 1968. 76 + 42 + 1968 = 2086. Le dernier chiffre est 6, donc le nombre maître est 22.',
    no=(('Première nuit','ouvrir'),('Deuxième nuit','écouter'),('Troisième nuit','refermer')),fh='Date et heure :',a1=['J’ai écrit mon nombre maître au centre d’une feuille blanche','J’ai dit le mantra : Om Gam Ganapataye Namaha','J’ai plié la feuille 3 fois','Je l’ai glissée sous mon matelas'],a2=['La feuille est sous mon matelas','J’ai dit le mantra : Om Gam Ganapataye Namaha','J’ai pris trois respirations lentes'],a3='Demain matin, je retire la feuille',an='Avant de dormir : ce que je veux laisser partir',ma2='Le matin : ce dont je me souviens',
    s7='Les 7 jours d’après',th7=('Jour','Ce que j’ai remarqué','Une petite action'))
    S=('regalo-2-fechas-2027','regalo-3-hojas')
else:
    MES='Januar Februar Marts April Maj Juni Juli August September Oktober November December'.split();DS='MTOTFLS';ou='eller'
    marca='Indisk Numerologi · Anaya Sharma'
    DISC='<div class="c">Indhold til personlig udvikling og underholdning. Det erstatter ikke lægelig, juridisk eller økonomisk rådgivning.</div>'
    GOR='<ol><li>Reducer dagen til ét ciffer. For eksempel 14: 1 + 4 = <b>5</b></li><li>Reducer måneden til ét ciffer. For eksempel marts: <b>3</b></li><li>Reducer året til ét ciffer. For eksempel 1968: 1 + 9 + 6 + 8 = 24, og så 2 + 4 = <b>6</b></li><li>Læg de tre resultater sammen: 5 + 3 + 6 = 14</li><li>Reducer igen: 1 + 4 = <b>5</b>. Det er dit skæbnetal.</li></ol>'
    TMh=('Sidste ciffer i resultatet','Dit mestertal')
    ACC={1:('Begynd','En dag til at begynde på én ting: åbne en sag, sende den første henvendelse, indgive en ansøgning. Vælg kun én opgave, og gør det første skridt færdigt.','Hvad har jeg udskudt i mere end en måned?'),
2:('Del','En dag til en rolig samtale: afstemme forventninger, bede om hjælp, rydde en misforståelse af vejen med en, du deler udgifter med.','Hvem skal jeg tale med, før jeg beslutter mig?'),
3:('Tal','En dag til ordene: ringe, forklare, præsentere en idé, bede om et tilbud. Skriv en åbningssætning på forhånd.','Hvad vil jeg bede om, i én sætning?'),
4:('Ryd op','En dag til papirerne: gennemgå betalinger, sortere dokumenter, opsige det, du ikke længere bruger. Tyve minutter er nok.','Hvilken betaling kan jeg ikke genkende?'),
5:('Bevæg dig','En dag til at undersøge muligheder: sammenligne priser, spørge, hvad der kan ændres, åbne en ny dør uden at binde dig.','Hvilken mulighed har jeg ikke undersøgt endnu?'),
6:('Tag ansvar','En dag til hjemmets anliggender: familiens betalinger, forpligtelser, aftaler. Skriv først under, når du har læst det hele.','Hvad betaler jeg også for andre?'),
7:('Undersøg','En stille dag: læse det med småt, samle oplysninger, ikke skynde sig. Det er helt i orden at slutte dagen uden en beslutning.','Hvilken detalje mangler jeg?'),
8:('Planlæg','En dag til tallene: budget, et mål for næste måned, en forhandling om vilkår. Sæt dig med de rigtige beløb foran dig.','Hvor meget kommer ind, hvor meget går ud, og hvad er der tilbage?'),
9:('Afslut','En dag til at blive færdig: lukke en gammel konto, aflevere det, du har lovet, sige farvel til det, der ikke længere gavner dig.','Hvad kan jeg afslutte i dag?')}
    T2=dict(tapa='<p>Gave 2</p><h1>Pengenes<br>Hemmelige Datoer</h1>',
    p1=f'<h2>Før du begynder</h2><p>I dette hæfte finder du dine stærke dage i 2027, når du har beregnet dit skæbnetal. En stærk dag er en dag, hvis tal er det samme som dit skæbnetal.</p><p>Jeg bruger disse dage til at vælge, <b>hvornår</b> jeg gør noget, jeg allerede har besluttet mig for. De bestemmer ikke for mig, og heller ikke for dig.</p><h3>Sådan bruger du hæftet</h3><ol><li>Beregn dit skæbnetal på næste side.</li><li>Gå til siden med dit tal. Dagene markeret med guld er dine stærke dage.</li><li>Skriv dem ind i din kalender.</li><li>Forbered én handling aftenen før hver stærk dag.</li><li>Udfyld opfølgningsarket i slutningen af hver måned.</li></ol>{DISC}<div class="c">Før enhver beslutning om penge skal du se på de rigtige tal og om nødvendigt tale med en fagperson. Også på en stærk dag.</div>',
    p2=f'<h2>Dit skæbnetal</h2><p>Eksempel med datoen 14.3.1968:</p>{GOR}<h3>Nu er det din tur</h3>{R("Min dag, reduceret:")}{R("Min måned, reduceret:")}{R("Mit år, reduceret:")}{R("I alt:")}{R("<b>Mit skæbnetal:</b>")}<p style="margin-top:5mm">Hvis din måned er 10, 11 eller 12, skal den også reduceres: 10 bliver 1, 11 bliver 2, 12 bliver 3.</p>',
    acc='Hvilken handling passer til hvert tal',
    p5='<h2>Aftenen før og selve dagen</h2><h3>Aftenen før, ti minutter</h3><ul><li>Skriv én handling til i morgen. Kun én.</li><li>Find de dokumenter og beløb frem, du får brug for.</li><li>Skriv et spørgsmål, du gerne vil have svar på.</li><li>Læg det hele samme sted.</li></ul><h3>Selve dagen</h3><ul><li>Én dyb indånding, før du begynder.</li><li>Tjek beløbet, datoen og vilkårene igen.</li><li>Udfør handlingen.</li><li>Skriv to linjer: hvad jeg gjorde, og hvad næste skridt er.</li></ul><div class="c">Hvis nogen presser dig til at skrive under med det samme, er det et tegn på, at du skal stoppe op. Heller ikke på en stærk dag skriver man under uden at læse.</div><h3>Min sætning til en stærk dag</h3><p>”I dag tager jeg ét skridt med åbne øjne.”</p><h3>Sprang du en dag over?</h3><p>Det gør ikke noget. De stærke dage kommer igen cirka hver niende dag. Gå videre til den næste.</p>',
    cab=lambda k,n:f'Skæbnetal {k} · {n} stærke dage i 2027',q='Dit spørgsmål til aftenen før:',seg='Opfølgningsark',mis='Mine stærke dage i denne måned:',th=('Dato','Det planlagde jeg','Det gjorde jeg','Næste skridt'),apr='Det lærte jeg i denne måned:')
    n1,n2='Mette','Holm'
    T3=dict(tapa='<p>Gave 3</p><h1>Beregningsark<br>til print</h1>',p1=f'<h2>Før du printer</h2><p>Her er de ark, der hører til dit ritual. Print dem på almindeligt A4-papir i sort-hvid eller farver. Du kan printe hvert ark lige så mange gange, du vil.</p><ul><li>Arket til skæbnetallet</li><li>Arket til navnetallet</li><li>Arket til mestertallet</li><li>Et ark til hver af de tre nætter</li><li>Et opfølgningsark til 7 dage</li></ul>{DISC}<h3>Bogstavtabellen</h3>{TL}<p>Æ tælles som A + E, Ø tælles som O, og Å tælles som A.</p>',
    quien=('Mit eget','En anden person'),des='Skæbnetal',nom='Navn:',fn='Fødselsdato:',pas=('1. Dagen','2. Måneden','3. Året','4. I alt'),si='hvis du får to cifre:',lu='og så',nota='Bliv ved med at lægge sammen, til der kun er ét ciffer tilbage. Eksempel: 14.3.1968 giver 5 + 3 + 6 = 14, altså 5.',
    nn='Navnetal',lv=('Bogstav','Værdi'),part=('Fornavn','Efternavn','Andet navn'),sl='Summen af alle bogstaver:',rl='Reduceret til ét ciffer:',ejn='Eksempel',ej2='Reduceret',
    ma='Mit mestertal',ml=('Summen af navnets bogstaver × 2 =','Fødselsdag × 3 =','Fødselsår =','I alt:','Sidste ciffer:','<b>Mit mestertal:</b>'),mej='Eksempel: Navnets sum er 38, født den 14. i 1968. 76 + 42 + 1968 = 2086. Det sidste ciffer er 6, altså er mestertallet 22.',
    no=(('Første nat','åbne'),('Anden nat','lytte'),('Tredje nat','lukke')),fh='Dato og klokkeslæt:',a1=['Jeg har skrevet mit mestertal midt på et hvidt stykke papir','Jeg har sagt mantraet: Om Gam Ganapataye Namaha','Jeg har foldet papiret 3 gange','Jeg har lagt det under madrassen'],a2=['Papiret ligger under madrassen','Jeg har sagt mantraet: Om Gam Ganapataye Namaha','Jeg har taget tre langsomme åndedrag'],a3='I morgen tidlig tager jeg papiret frem',an='Før jeg sover: det vil jeg give slip på',ma2='Om morgenen: det kan jeg huske',
    s7='De 7 dage bagefter',th7=('Dag','Det lagde jeg mærke til','Én lille handling'))
    S=('regalo-2-fechas-2027','regalo-3-hojas')
TM=f'<table><tr><th>{TMh[0]}</th><th>{TMh[1]}</th></tr>'+''.join(f'<tr><td style="font-size:14pt">{i} {ou} {i+5}</td><td style="font-size:16pt"><b>{A[i]}</b></td></tr>' for i in range(5))+'</table>'
def cal(k):
    o='';n=0;c=calendar.Calendar(firstweekday=0)
    for m in range(1,13):
        g=''.join(f'<u>{x}</u>' for x in DS)
        for d in c.itermonthdates(2027,m):
            if d.month!=m: g+='<span></span>'
            elif num(d)==k: g+=f'<span class="s">{d.day}</span>';n+=1
            else: g+=f'<span>{d.day}</span>'
        o+=f'<div class="q"><b class="t">{MES[m-1]}</b><div class="g">{g}</div></div>'
    return f'<div class="cal">{o}</div>',n
def b2():
    t=T2;I=list(ACC.items());P=[f'<div class="m"></div>{t["tapa"]}<div class="n">2027</div><p>{marca}</p>',t['p1'],t['p2']]
    for z in(I[:5],I[5:]): P.append(f'<h2>{t["acc"]}</h2>'+''.join(f'<h3>{k} · {a}</h3><p>{b}</p>' for k,(a,b,c) in z))
    P.append(t['p5']);tot=0
    for k in range(1,10):
        c,n=cal(k);tot+=n;a,b,q=ACC[k];P.append(f'<h2>{t["cab"](k,n)}</h2>{c}<p style="margin-top:5mm"><b>{a}.</b> {b}</p><div class="c"><b>{t["q"]}</b> {q}</div>')
    assert tot==365
    for i in range(12): P.append(f'<h2>{t["seg"]} · {MES[i]} 2027</h2>{R(t["mis"])}<table><tr><th style="width:22mm">{t["th"][0]}</th>'+''.join(f'<th>{x}</th>' for x in t['th'][1:])+'</tr>'+'<tr><td style="height:24mm"></td><td></td><td></td><td></td></tr>'*5+f'</table>{R(t["apr"])}{R("")}')
    libro('B2',S[0],P)
def b3():
    t=T3;Q=[f'<div class="m"></div>{t["tapa"]}<p>{marca}</p>',t['p1']]
    for w in t['quien']: Q.append(f'<h2>{t["des"]} · {w}</h2>{R(t["nom"])}{R(t["fn"])}<h3>{t["pas"][0]}</h3><p>{B} + {B} = {B} &nbsp; {t["si"]} {B} + {B} = {B}</p><h3>{t["pas"][1]}</h3><p>{B} + {B} = {B}</p><h3>{t["pas"][2]}</h3><p>{B} + {B} + {B} + {B} = {B} &nbsp; {t["lu"]} {B} + {B} = {B}</p><h3>{t["pas"][3]}</h3><p>{B} + {B} + {B} = {B} &nbsp; {t["lu"]} {B} + {B} = {B}</p><h3>{t["des"]}</h3><p><span class="x" style="width:32mm;height:24mm"></span></p><div class="c">{t["nota"]}</div>')
    K=lambda x:f'<h3>{x}</h3><p style="margin:0">{t["lv"][0]}</p><div class="k">{"<i></i>"*12}</div><p style="margin:0">{t["lv"][1]}</p><div class="k">{"<i></i>"*12}</div>'
    v=[ABC[c] for c in (n1+n2).upper()];s=sum(v);r=f'{" + ".join(str(s))} = {red(s)}' if s%10+s//10<10 else f'{" + ".join(str(s))} = {sum(map(int,str(s)))}, {" + ".join(str(sum(map(int,str(s)))))} = {red(s)}'
    for w in t['quien']: Q.append(f'<h2>{t["nn"]} · {w}</h2>'+''.join(K(x) for x in t['part'])+f'{R(t["sl"])}{R(t["rl"])}<div class="c">{t["ejn"]}{"&nbsp;:" if L=="fr" else ":"} {n1} {n2} = {" + ".join(map(str,v))} = {s}. {t["ej2"]}{"&nbsp;:" if L=="fr" else ":"} {r}.</div>')
    m=t['ml'];Q.append(f'<h2>{t["ma"]}</h2>'+''.join(map(R,m[:5]))+TM+R(m[5])+f'<div class="c">{t["mej"]}</div>')
    for i,(n,z) in enumerate(t['no']): Q.append(f'<h2>{n} · {z}</h2>{R(t["fh"])}<ul>'+''.join(f'<li>{x}</li>' for x in (t['a1'] if i==0 else t['a2']+([t['a3']] if i==2 else [])))+f'</ul><h3>{t["an"]}</h3>'+'<div class="l"></div>'*4+f'<h3>{t["ma2"]}</h3>'+'<div class="l"></div>'*5)
    Q.append(f'<h2>{t["s7"]}</h2><table><tr><th style="width:18mm">{t["th7"][0]}</th><th>{t["th7"][1]}</th><th>{t["th7"][2]}</th></tr>'+''.join(f'<tr><td style="height:26mm"><b>{i}</b></td><td></td><td></td></tr>' for i in range(1,8))+'</table>')
    libro('B3',S[1],Q)
if __name__=='__main__': b2();b3()
