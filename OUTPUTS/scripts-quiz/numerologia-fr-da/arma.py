# arma los quizzes fr y da a partir del quiz hebreo (mismo codigo y diseno; solo cambia idioma y sentido de lectura)
import base64,re,os,json
from PIL import Image
B=os.path.expanduser('~/Desktop/numerologia/');HE=B+'numerologia-he/.taller/'
css0=open(HE+'quiz/base.css').read();js0=open(HE+'quiz/quiz.js').read()
Tx={
'fr':dict(prod="L'Ancien Rituel de Numérologie Indienne",anaya='Anaya Sharma',volver='Retour',pie="Contenu numérique de développement personnel et de divertissement. Ne remplace pas un avis médical, juridique ou financier.",
 fecha='return (d === 1 ? "1er" : d) + " " + MESI[m - 1];',nombre='Hélène Lefèvre',t=dict(
 mesi="janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
 portada=dict(kicker="Numérologie indienne",h1_hi="3 nuits · 10 minutes",h1="Découvre ton nombre maître et libère les 3 nombres invisibles qui bloquent ton argent",sub="Un test gratuit de 2 minutes et l'ancien rituel indien des 3 nuits.",guia="Avec <b>Anaya Sharma</b>, guide en numérologie indienne",stats=[["2","minutes, la durée du test"],["10","minutes de rituel"],["3","nuits d'activation"]],reassure="Il faut juste ta date de naissance et ton nom.",boton="Commencer le test gratuit"),
 capa=dict(kicker="Numérologie indienne",h1="Découvre ton nombre maître",sub="Ce test indien va révéler les nombres qui bloquent ton abondance",alt="Anaya tient une tablette dorée avec le nombre 777",boton="Découvrir mon nombre"),
 mes=dict(h1="Choisis ton mois de naissance"),dia=dict(h1="Choisis ton jour de naissance",premio_cuerpo="Cette date a beaucoup à révéler…"),decada=dict(h1="Choisis la décennie de ta naissance"),anno=dict(h1="Choisis ton année de naissance",premio_cuerpo="Je calcule tes nombres sacrés…"),
 destino=dict(h2="✨ Je calcule tes nombres sacrés…",giorno="Ton jour :",mese="Ton mois :",anno="Ton année :",totale="Total :",label="🔢 Ton nombre du destin est le",titulo="Nombre du destin",copy=["En numérologie indienne, c'est le nombre le plus important de toute ta vie.","Il révèle le chemin qui était écrit pour toi avant même ta naissance : ta mission, tes forces et tes grands défis.","Et aussi ce qui bloque peut-être tout ce que tu essaies d'obtenir."],boton="Continuer"),
 nome=dict(h2="Mais la date ne révèle que la moitié de tes nombres",sub="En numérologie indienne, les lettres de ton nom portent aussi des nombres. Ce sont elles qui montrent les blocages que personne ne voit.",h_gold="Maintenant, écris ton nom complet",label="Nom :",placeholder="Prénom et nom…",error="Écris ton nom complet (prénom et nom).",boton="Calculer mes énergies",nota="Écris ton <b>nom complet</b>, exactement comme sur ta carte d'identité. S'il en manque une partie, le résultat ne sera pas précis."),
 letras=dict(h2="✨ Je calcule les lettres de ton nom…"),
 karma=dict(badge="🔴 3 nombres hors de leur place",h2="{Nome}, tes nombres ont révélé quelque chose de très sérieux…",card=["En numérologie indienne, ton destin s'est écrit nombre par nombre le jour de ta naissance.","Mais dans ton nom, il y a 3 nombres qui ne sont pas à leur place. Et en ce moment même, ils agissent contre toi.","C'est pour ça que l'argent te file entre les doigts. C'est pour ça que les factures arrivent toujours au pire moment. C'est pour ça que tu te sacrifies autant et qu'il ne te reste jamais rien.","Ce n'est pas de la malchance. En Inde, on appelle ça l'ombre karmique."],boton="Révéler mes nombres invisibles"),
 resultado=dict(h1="Les nombres invisibles qui bloquent ta vie",bloques=[["8","Nombre 8","blocage karmique"],["5","Nombre 5","difficultés avec l'argent"],["1","Nombre 1","manque de confiance"]],aria="Pyramide avec les nombres invisibles mis en évidence",boton="Libérer mes nombres"),
 loading=dict(head="Chargement…",p="Je prépare l'ancien rituel qui va libérer tes nombres ⏳"),
 vsl=dict(pildoras=["🔒 Découvre l'ancien rituel","qui élimine les 3 nombres","invisibles dès aujourd'hui."],sub="Regarde cette vidéo avec attention 👇👇",placeholder="La vidéo va commencer…",boton="Je veux mon rituel maintenant",boton_debajo="Paiement unique et sécurisé · Garantie satisfait ou remboursé 30 jours"))),
'da':dict(prod="Det Gamle Indiske Numerologiritual",anaya='Anaya Sharma',volver='Tilbage',pie="Digitalt indhold til personlig udvikling og underholdning. Erstatter ikke lægelig, juridisk eller økonomisk rådgivning.",
 fecha='return d + ". " + MESI[m - 1];',nombre='Søren Åkjær Mikkelsen',t=dict(
 mesi="januar februar marts april maj juni juli august september oktober november december".split(),
 portada=dict(kicker="Indisk numerologi",h1_hi="3 nætter · 10 minutter",h1="Find dit mestertal, og frigør de 3 usynlige tal, der holder dine penge tilbage",sub="En gratis test på 2 minutter og det gamle indiske ritual over 3 nætter.",guia="Med <b>Anaya Sharma</b>, vejleder i indisk numerologi",stats=[["2","minutter tager testen"],["10","minutter til ritualet"],["3","nætters aktivering"]],reassure="Du skal kun bruge din fødselsdato og dit navn.",boton="Start den gratis test"),
 capa=dict(kicker="Indisk numerologi",h1="Find dit mestertal",sub="Denne indiske test afslører de tal, der blokerer din overflod",alt="Anaya holder en gylden tavle med tallet 777",boton="Find mit tal"),
 mes=dict(h1="Vælg din fødselsmåned"),dia=dict(h1="Vælg din fødselsdag",premio_cuerpo="Den dato har meget at afsløre…"),decada=dict(h1="Vælg det årti, du er født i"),anno=dict(h1="Vælg dit fødselsår",premio_cuerpo="Jeg beregner dine hellige tal…"),
 destino=dict(h2="✨ Jeg beregner dine hellige tal…",giorno="Din dag:",mese="Din måned:",anno="Dit år:",totale="I alt:",label="🔢 Dit skæbnetal er",titulo="Skæbnetal",copy=["I indisk numerologi er det her det vigtigste tal i hele dit liv.","Det afslører den vej, der var skrevet til dig, allerede før du blev født: din mission, dine styrker og dine store udfordringer.","Og også det, der måske blokerer alt det, du prøver at opnå."],boton="Fortsæt"),
 nome=dict(h2="Men datoen afslører kun halvdelen af dine tal",sub="I indisk numerologi bærer bogstaverne i dit navn også tal. Det er dem, der viser de blokeringer, som ingen ser.",h_gold="Skriv nu dit fulde navn",label="Navn:",placeholder="Fornavn og efternavn…",error="Skriv dit fulde navn (fornavn og efternavn).",boton="Beregn mine energier",nota="Skriv dit <b>fulde navn</b>, præcis som det står i dit pas. Hvis der mangler en del, bliver resultatet ikke præcist."),
 letras=dict(h2="✨ Jeg beregner bogstaverne i dit navn…"),
 karma=dict(badge="🔴 3 tal er ude af plads",h2="{Nome}, dine tal har afsløret noget meget alvorligt…",card=["I indisk numerologi blev din skæbne skrevet tal for tal den dag, du blev født.","Men i dit navn er der 3 tal, som ikke er på deres plads, og lige nu arbejder de imod dig.","Det er derfor, pengene glider ud mellem fingrene på dig. Det er derfor, regningerne altid kommer på det værste tidspunkt. Det er derfor, du ofrer så meget, og der aldrig er noget tilbage til dig.","Det er ikke uheld. I Indien kalder man det den karmiske skygge."],boton="Afslør mine usynlige tal"),
 resultado=dict(h1="De usynlige tal, der blokerer dit liv",bloques=[["8","Tallet 8","karmisk blokering"],["5","Tallet 5","problemer med penge"],["1","Tallet 1","manglende selvtillid"]],aria="Pyramide med de usynlige tal fremhævet",boton="Frigør mine tal"),
 loading=dict(head="Indlæser…",p="Jeg forbereder det gamle ritual, der frigør dine tal ⏳"),
 vsl=dict(pildoras=["🔒 Opdag det gamle ritual","der fjerner de 3 usynlige","tal allerede i dag."],sub="Se denne video opmærksomt 👇👇",placeholder="Videoen begynder om lidt…",boton="Jeg vil have mit ritual nu",boton_debajo="Én sikker betaling · 30 dages pengene tilbage-garanti")))}
def im(f,w,q):
    i=Image.open(HE+'orig/'+f).convert('RGB');i=i.resize((w,round(w*i.height/i.width)),Image.LANCZOS);p='/tmp/_t.webp';i.save(p,quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
A=im('1797605928786_anaya-retrato-bb9ddda6.webp',420,82);S7=im('1797605921127_anaya-777-e2ed8a62.webp',860,80)
def sub1(s,a,b,n=1): assert s.count(a)>=1,a;return s.replace(a,b)
css=sub1(css0,'translateX(-18px)','translateX(18px)');css=sub1(css,'margin-right: -8px','margin-left: -8px');css=sub1(css,'text-align: right','text-align: left')
for L,c in Tx.items():
    D=B+f'numerologia-{L}/';q=D+'.taller/quiz/';rd=lambda f,d:open(q+f).read().strip() if os.path.exists(q+f) else d
    js=js0;a=js.index('var CFG = {');b=js.index('(function () {\n  "use strict"')
    js=js[:a]+'var CFG = '+json.dumps(dict(producto=c['prod'],precio=16.9,moneda='USD',checkout='/checkout',img_anaya=A,img_777=S7,t=c['t']),ensure_ascii=False)+';\n\n'+js[b:]
    js=js.replace('@@SEG@@',rd('seg.txt','1200'));js=re.sub(r'function dataIt\(d, m\) \{[^}]*\}',lambda m:'function dataIt(d, m) { '+c['fecha']+' }',js)
    js=js.replace('אנאיה שארמה',c['anaya']);js=sub1(js,'.replace(/ß/g, "ss")','.replace(/ß/g, "ss").replace(/ø/g, "o").replace(/Ø/g, "O")')
    js=re.sub(r'"[א-ת]":\d,?','',js);js=js.replace('א-ת','')
    h=f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['prod']}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;800&family=Heebo:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{css}
</head>
<body>
<div class="mandala-bg" id="mbg" aria-hidden="true"></div>
<header class="topbar" id="topbar"><div class="topbar-inner"><button type="button" class="back" id="back" aria-label="{c['volver']}"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><span class="back-spacer"></span></div><div class="track"><div class="fill" id="progress"></div></div></header>
<main id="app" class="wrap"></main>
<div class="foot">© 2026 · {c['prod']}<br>{c['pie']}</div>
<div id="reward" class="reward" aria-live="polite"><div class="reward-card"><div class="reward-om">✦</div><div class="reward-title" id="reward-title"></div><div class="reward-body" id="reward-body"></div></div></div>
<!-- ACÁ VA SOLO EL IFRAME DE PANDA -->
<template id="vsl-template">{rd('embed.txt','')}</template>
{js}
</body>
</html>'''
    assert not re.search('[א-ת]',h),re.search('.{30}[א-ת].{30}',h)
    open(D+'landing/index.html','w').write(h);print(L,len(h.encode())//1024,'KB')
    open(q+'prueba.py','w').write(open(HE+'quiz/prueba.py').read().replace('numerologia-he','numerologia-'+L).replace('רותם בן דוד',c['nombre']))
