# Ton Code de Naissance (FR): motor del quiz propio de Vies Anterieures + recorrido, textos y diseño nuevos.
import os,re
SRC=os.path.expanduser('~/Desktop/Vidas Pasadas/frances/landing/quiz-vies-anterieures.html')
OUT=os.path.expanduser('~/Desktop/code-de-naissance-fr/landing/')
s=open(SRC,encoding='utf-8').read()
def cut(a,b,new,inc=False):
    global s
    i=s.index(a); j=s.index(b,i)+(len(b) if inc else 0); s=s[:i]+new+s[j:]
def rep(a,b,n=None):
    global s
    assert a in s,a[:70]; s=s.replace(a,b)

rep('<title>Test de Vie Antérieure — Test Gratuit</title>','<title>Ton Code de Naissance — Test gratuit</title>')
# paleta: azul noche, crema y cobre
cut(':root{','}',''':root{
  --bg0:#0B1B2B; --bg1:#12293F; --bg2:#1A3650;
  --ink:#FBF6EA; --mut:#C3CCD3; --mut2:#93A3B0;
  --vio:#C8683F; --vio2:#E08A5B; --vio3:#F4B78F;
  --mag:#C8683F; --oro:#EBC77C; --oro2:#F8E4B0;
  --card:rgba(255,255,255,.055); --bord:rgba(235,199,124,.24); --bord2:rgba(235,199,124,.5); --r:16px;
}''',True)
for a,b in (('139,92,246','200,104,63'),('167,139,250','235,199,124'),('192,38,211','200,104,63'),('124,58,237','168,78,42'),('18,6,35','11,27,43'),('14,5,27','8,20,33'),
            ('#0d0419','#081421'),('#7C3AED','#A84E2A'),('#9b6bff','#D9794C'),('#2a1550','#12293F'),('#CFC4F0','#DCE6EE'),('#D5CCE8','#D9E0E6')): rep(a,b)
s=s.replace('</style>','''
.feuille{margin:4px auto 0;width:100%;border-radius:18px;background:#F7EFDC;color:#1d2a3a;padding:22px 16px 20px;text-align:center;box-shadow:0 18px 44px rgba(0,0,0,.45);transform:rotate(-1.2deg)}
.feuille .dt{font-family:Fraunces,serif;font-weight:700;font-size:1.7rem;letter-spacing:.06em}
.feuille .op{font-size:1.02rem;margin:10px 0 12px;color:#4b5a69;font-weight:600;letter-spacing:.02em;line-height:1.6}
.feuille .rs{display:inline-flex;width:78px;height:78px;border:3px solid #C8683F;border-radius:50%;align-items:center;justify-content:center;font-family:Fraunces,serif;font-weight:900;font-size:2.5rem;color:#C8683F}
.lect{margin:18px 0 6px;padding:17px 16px;border-radius:16px;background:var(--card);border:1px solid var(--bord)}
.lect .k{font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--oro);font-weight:800;margin-bottom:6px}
.lect h3{font-family:Fraunces,serif;font-size:1.25rem;line-height:1.25;margin-bottom:8px}
.lect p{color:var(--mut);font-size:.97rem;line-height:1.6}
.lect p b{color:var(--ink)}
.som{margin:20px 0 4px}.som h4{font-family:Fraunces,serif;font-size:1.16rem;margin-bottom:10px;text-align:center}
.som li{list-style:none;padding:11px 2px;border-bottom:1px solid rgba(255,255,255,.09);font-size:.94rem;line-height:1.45;color:var(--mut)}
.som li b{color:var(--ink)}
.faq details{border-bottom:1px solid rgba(255,255,255,.1);padding:13px 2px}.faq summary{font-weight:700;cursor:pointer;line-height:1.4}.faq p{color:var(--mut);font-size:.92rem;line-height:1.6;margin-top:8px}
</style>''',1)
# config
rep("'Vies Antérieures'","'Ton Code de Naissance'")
rep('PRECIO         : 14.90,','PRECIO         : 15.90,')
s=re.sub(r"PRECIO_TACHADO : 338,.*","PRECIO_TACHADO : 59,            /* 29 + 12 + 9 + 9 */",s)
s=re.sub(r"  CUOTAS         : 3,\n|  SEGUNDOS_OFERTA: 435,.*\n","",s)
s=re.sub(r"  IMG: \{.*?\n  \}\n","  ANNEE          : 2027\n",s,flags=re.S)
cut('<!-- ═══ EMBED DEL VSL','</template>','',True)
rep('JE VEUX MA LECTURE','JE VEUX MON LIVRE')
rep("civil:null, area:null, patron:null","role:null, poids:null, envie:null")
rep("var TOTAL_PREG = 8;   /* los que llevan barra: mes, día, década, año, civil, área, patrón, nombre */","var TOTAL_PREG = 9;")

DATA=r'''
/* ───────── lecturas (texto propio) ───────── */
var CHEMIN = {
 1:['Celle qui ouvre la route','Celui qui ouvre la route','Tu avances seul{e} plus souvent que tu ne le voudrais. On te croit fort{e}, alors on oublie de te demander comment tu vas. Ton nombre parle de départs : ce que tu commences toi-même tient mieux que ce qu’on te confie.'],
 2:['Celle qui relie','Celui qui relie','Tu sens l’ambiance d’une pièce avant tout le monde. Tu apaises, tu arranges, et tu gardes pour toi ce qui t’a blessé{e}. Ton nombre parle d’alliances : le bon appui change tout pour toi.'],
 3:['Celle qui met de la lumière','Celui qui met de la lumière','On compte sur ta parole et ton humour. Mais quand tu te tais, peu de gens s’en aperçoivent. Ton nombre parle d’expression : ce que tu n’oses pas dire finit par peser.'],
 4:['Celle qui tient la maison','Celui qui tient la maison','Quand tout tangue, c’est toi qui restes debout. Tu as appris tôt à compter sur tes mains. Ton nombre parle de fondations : tu bâtis lentement, et ce que tu bâtis dure.'],
 5:['Celle qui a besoin d’air','Celui qui a besoin d’air','Tu as changé de vie plus d’une fois, au moins dans ta tête. La routine t’use plus que l’effort. Ton nombre parle de mouvement : tu respires mieux quand une porte reste ouverte.'],
 6:['Celle qui prend soin','Celui qui prend soin','Tu passes après les autres, presque sans y penser. Un repas, un trajet, un service : c’est toi qu’on appelle. Ton nombre parle de lien : apprendre à recevoir est ton vrai chantier.'],
 7:['Celle qui cherche le sens','Celui qui cherche le sens','Tu réfléchis longtemps et tu parles peu de ce qui compte. On te dit distant{e}, tu es seulement attentif{ve}. Ton nombre parle de profondeur : le calme n’est pas un luxe pour toi, c’est un besoin.'],
 8:['Celle qui porte les responsabilités','Celui qui porte les responsabilités','Tu sais ce que les choses coûtent, au sens propre. Tu as souvent géré pour deux. Ton nombre parle de maîtrise : tu avances quand tu décides, pas quand tu répares.'],
 9:['Celle qui donne sans compter','Celui qui donne sans compter','Tu comprends les gens, même ceux qui t’ont déçu{e}. Tourner la page te prend du temps. Ton nombre parle d’accomplissement : ce que tu fermes proprement te rend de la place.']
};
var ANNEE = {
 1:'une année de départ', 2:'une année de patience et d’alliances', 3:'une année pour parler et créer',
 4:'une année de travail de fond', 5:'une année de changement', 6:'une année tournée vers la maison et les proches',
 7:'une année de recul et de réflexion', 8:'une année de décisions concrètes', 9:'une année pour clore et faire de la place'
};
function acc(t){ return t.replace(/attentif\{ve\}/g, g('attentive','attentif')).replace(/\{e\}/g, g('e','')); }
function choix(q, sub, arr, campo){
  return '<section class="pant">' + titulo(q) + (sub ? '<p class="sub">' + sub + '</p>' : '')
       + '<div class="rows">' + filas(arr, campo) + '</div>' + volver() + '</section>';
}
function chiffres(){ return (String(E.dia) + String(E.mes + 1) + String(E.anio)).split(''); }
'''
rep("/* ───────── pasos ───────── */",DATA+"\n/* ───────── pasos ───────── */")

STEPS=r'''  /* ══ 0 · PORTADA ══ */
  if (paso === 0){
    h = '<section class="pant">'
      + '<span class="badge">TEST GRATUIT</span>'
      + '<div class="feuille"><div class="dt">14 / 06 / 1958</div><div class="op">1 + 4 + 6 + 1 + 9 + 5 + 8 = 34<br>3 + 4 =</div><div class="rs">7</div></div>'
      + '<h1 class="h1" style="margin-top:26px">Et toi, quel <em>nombre</em> se cache dans ta <b>date de naissance</b> ?</h1>'
      + '<p class="lead">Fais le calcul en 2 minutes. Tu découvres ton <strong>chemin de vie</strong> tout de suite, puis ce que ' + CONFIG.ANNEE + ' représente pour toi.</p>'
      + '<p class="sosTxt">Tu es :</p>'
      + '<div class="gen">'
      +   '<button class="genc" data-gen="f"><div class="lb">UNE FEMME</div></button>'
      +   '<button class="genc" data-gen="m"><div class="lb">UN HOMME</div></button>'
      + '</div>'
      + '<p class="trust">Sans inscription · sans e-mail</p>'
      + '</section>';
  }
  /* ══ 1 · DÍA ══ */
  else if (paso === 1){
    var d = '';
    for (var k = 1; k <= 31; k++) d += '<button class="tile" data-dia="' + k + '">' + k + '</button>';
    h = '<section class="pant">' + titulo('Quel <em>jour</em> es-tu né' + g('e','') + ' ?')
      + '<p class="sub">Seulement le jour, pour commencer.</p>'
      + '<div class="gr gr7">' + d + '</div>' + volver() + '</section>';
  }
  /* ══ 2 · MES ══ */
  else if (paso === 2){
    var m = '';
    for (var i = 0; i < 12; i++) if (E.dia <= [31,29,31,30,31,30,31,31,30,31,30,31][i]) m += '<button class="tile" data-mes="' + i + '">' + MESES[i] + '</button>';
    h = '<section class="pant">' + titulo('Le ' + E.dia + (E.dia === 1 ? 'er' : '') + ' de quel <em>mois</em> ?')
      + '<div class="gr gr3">' + m + '</div>' + volver() + '</section>';
  }
  /* ══ 3 · DÉCADA ══ */
  else if (paso === 3){
    var dc = '';
    for (var y = 1930; y <= 2000; y += 10) dc += '<button class="tile" data-dec="' + y + '">' + y + '</button>';
    h = '<section class="pant">' + titulo('Dans les <em>années</em>…')
      + '<div class="gr gr4">' + dc + '</div>' + volver() + '</section>';
  }
  /* ══ 4 · AÑO ══ */
  else if (paso === 4){
    var a = '';
    for (var j = 0; j < 10; j++){ var yy = E.dec + j; if (!(E.dia === 29 && E.mes === 1 && yy % 4)) a += '<button class="tile" data-anio="' + yy + '">' + yy + '</button>'; }
    h = '<section class="pant">' + titulo('Et l’année <em>exacte</em> ?')
      + '<div class="gr gr4">' + a + '</div>' + volver() + '</section>';
  }
  /* ══ 5 · PRIMER NÚMERO, CON LA CUENTA A LA VISTA ══ */
  else if (paso === 5){
    var ch = chiffres(), so = ch.reduce(function(p,c){ return p + (+c); }, 0), op = ch.join(' + ') + ' = ' + so, r = so;
    while (r > 9){ var q = String(r).split(''); r = q.reduce(function(p,c){ return p + (+c); }, 0); op += '<br>' + q.join(' + ') + ' = ' + r; }
    var C = CHEMIN[r];
    h = '<section class="pant">' + titulo('Voici ton <em>premier nombre</em>')
      + '<div class="feuille"><div class="dt">' + fecha() + '</div><div class="op">' + op + '</div><div class="rs">' + r + '</div></div>'
      + '<div class="lect"><div class="k">Chemin de vie ' + r + '</div><h3>' + g(C[0],C[1]) + '</h3><p>' + acc(C[2]) + '</p></div>'
      + '<p class="sub" style="margin:14px 0">Il t’en reste deux à découvrir : le nombre de ton jour et celui de ton année ' + CONFIG.ANNEE + '.</p>'
      + '<button class="btn" id="suite">VOIR LA SUITE</button>' + volver() + '</section>';
  }
  /* ══ 6-8 · PREGUNTAS ══ */
  else if (paso === 6) h = choix('Dans ta famille, on compte sur toi pour…', '', [
      ['🧺','Tenir le quotidien'], ['👂','Écouter tout le monde'], ['🧭','Prendre les décisions'], ['🕊️','Calmer les disputes']], 'role');
  else if (paso === 7) h = choix('Ces derniers mois, qu’est-ce qui te prend le plus d’<em>énergie</em> ?', '', [
      ['🧾','Les comptes et les factures'], ['💬','Une relation compliquée'], ['🔋','La fatigue'], ['🔀','Un choix que je repousse']], 'poids');
  else if (paso === 8) h = choix('Si tu ne devais comprendre qu’<em>une seule chose</em> sur toi ?', '', [
      ['🔁','Pourquoi je revis les mêmes situations'], ['🌱','Ce pour quoi je suis fait' + g('e','')], ['📅','Quand agir et quand attendre'], ['🤝','Avec qui je m’entends vraiment']], 'envie');
  /* ══ 9 · NOMBRE ══ */
  else if (paso === 9){
    h = '<section class="pant">' + titulo('À quel <em>prénom</em> j’écris ta lecture ?')
      + '<input class="fld" id="nom" type="text" autocomplete="given-name" placeholder="Ton prénom" maxlength="24">'
      + '<div style="height:14px"></div>'
      + '<button class="btn" id="goNom" disabled>VOIR MES TROIS NOMBRES</button>'
      + volver() + '</section>';
  }
  /* ══ 10 · CARGA ══ */
  else if (paso === 10){
    h = '<section class="pant carga"><div class="anillo">'
      + '<svg viewBox="0 0 96 96"><circle cx="48" cy="48" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="6"/><path d="M48 6a42 42 0 0 1 42 42" fill="none" stroke="#EBC77C" stroke-width="6" stroke-linecap="round"/></svg>'
      + '<div class="pct" id="pct">0%</div></div>'
      + '<p class="cargaTit">Je pose tes nombres, ' + esc(E.nombre) + '…</p>'
      + '<ul class="chk" id="chk"><li><span class="bx"></span>Ton chemin de vie</li><li><span class="bx"></span>Le nombre de ton jour</li><li><span class="bx"></span>Ton année ' + CONFIG.ANNEE + '</li></ul></section>';
  }
  /* ══ 11 · RESULTADO + OFERTA ══ */
  else {
    h = pantallaFinal();
  }

'''
cut("  /* ══ 0 · PORTADA ══ */","  app.innerHTML = h;",STEPS)

FINAL=r'''function fecha(){ return String(E.dia).padStart(2,'0') + ' / ' + String(E.mes + 1).padStart(2,'0') + ' / ' + E.anio; }
function numeros(){
  var an = String(E.dia) + String(E.mes + 1) + String(CONFIG.ANNEE);
  var so = function(t){ return red(t.split('').reduce(function(p,c){ return p + (+c); }, 0)); };
  return { camino: so(chiffres().join('')), dia: red(E.dia), annee: so(an) };
}
function pantallaFinal(){
  var N = numeros(), C = CHEMIN[N.camino], nom = esc(E.nombre);
  var ahorro = Math.round((CONFIG.PRECIO_TACHADO - CONFIG.PRECIO) * 100) / 100;
  var poids = ['les comptes','cette relation','la fatigue','ce choix que tu repousses'][E.poids || 0];
  var envie = [
    'Le chapitre sur ton chemin de vie décrit les situations qui se répètent pour le ' + N.camino + ', et ce qui aide à en sortir.',
    'Le chapitre sur ton chemin de vie décrit les forces du ' + N.camino + ' et les domaines où elles s’expriment le mieux.',
    'Le Calendrier ' + CONFIG.ANNEE + ' te donne le thème de chaque mois de ton année ' + N.annee + '.',
    'Le Guide des Affinités met ton ' + N.camino + ' face aux neuf chemins de vie, un par un.'][E.envie || 0];
  return '<section class="pant">'
    + '<div class="resHead"><div class="resKick">Le code de naissance de</div><div class="resName">' + nom + '</div><div class="resFecha">' + fecha() + '</div></div>'
    + '<div class="nums"><div class="num">' + N.camino + '</div><span class="dash">–</span><div class="num">' + N.dia + '</div><span class="dash">–</span><div class="num">' + N.annee + '</div></div>'
    + '<div class="numsLbl"><i>Chemin de vie</i><span class="dashsp"></span><i>Ton jour</i><span class="dashsp"></span><i>Année ' + CONFIG.ANNEE + '</i></div>'
    + '<div class="lect"><div class="k">Ton année personnelle ' + CONFIG.ANNEE + '</div><h3>' + nom + ', ' + CONFIG.ANNEE + ' est pour toi ' + ANNEE[N.annee] + '</h3>'
    +   '<p>Tu m’as dit que ' + poids + ' te ' + (E.poids === 0 ? 'prennent' : 'prend') + ' beaucoup d’énergie. Avec un chemin de vie <b>' + N.camino + '</b>, tu abordes ça en étant <b>' + g(C[0],C[1]).replace(/^C/,'c') + '</b>. Une année <b>' + N.annee + '</b> demande un autre rythme : c’est là que tes nombres deviennent utiles.</p></div>'
    + '<div class="lect"><div class="k">Ce que tu voulais comprendre</div><p>' + envie + '</p></div>'
    + '<div id="ofertaWrap"><div class="oferta">'
    +   '<div class="ofKick">Pour aller plus loin que ce test</div>'
    +   '<h3 class="ofTit">Le Grand Livre du <em>Code de Naissance</em></h3>'
    +   '<div class="panel"><ul class="inc">'
    +     '<li><span class="tk"></span><span><b>Le Grand Livre du Code de Naissance</b> : les neuf chemins de vie, les 31 jours de naissance et les neuf années personnelles. Tu vas droit à tes pages.' + val(29) + '</span></li>'
    +     '<li><span class="tk"></span><span><b>Ton Calendrier ' + CONFIG.ANNEE + '</b> : le thème de chaque mois selon ton année personnelle.' + val(12) + '</span></li>'
    +     '<li><span class="tk"></span><span><b>Le Guide des Affinités</b> : les rencontres entre chemins de vie, en couple, en famille et entre amis.' + val(9) + '</span></li>'
    +     '<li><span class="tk"></span><span><b>Le Carnet des Proches</b> : des fiches à imprimer pour calculer le code de tes enfants, petits-enfants et amis.' + val(9) + '</span></li>'
    +   '</ul><div class="precio"><div class="vtot">Les quatre guides : <s>' + pesos(CONFIG.PRECIO_TACHADO) + '</s></div><div class="hoy">' + pesos(CONFIG.PRECIO) + '</div>'
    +     '<span class="ahorro">Tu économises ' + pesos(ahorro) + '</span></div>'
    +     '<a class="btn oro js-cta" href="#">JE VEUX MON LIVRE</a>'
    +     '<div class="conf"><span>PDF par e-mail</span><span>Paiement unique</span><span>Garantie 30 jours</span></div></div>'
    +   '<div class="som"><h4>Tes pages à toi, ' + nom + '</h4><ul>'
    +     '<li><b>Chemin de vie ' + N.camino + '</b> : tes forces, ton point sensible, l’amour, le travail et l’argent.</li>'
    +     '<li><b>Né' + g('e','') + ' un ' + E.dia + '</b> : ce que ton jour ajoute à ton caractère.</li>'
    +     '<li><b>Année personnelle ' + N.annee + '</b> : quoi commencer, quoi laisser reposer en ' + CONFIG.ANNEE + '.</li></ul></div>'
    +   '<div class="lect faq"><details><summary>Il faut s’y connaître ?</summary><p>Non. Si tu sais additionner, tu sais faire. Chaque calcul est montré pas à pas, avec un exemple.</p></details>'
    +     '<details><summary>Comment je le reçois ?</summary><p>En PDF, par e-mail, après le paiement. Tu le lis sur ton téléphone ou ta tablette, ou tu l’imprimes.</p></details>'
    +     '<details><summary>Est-ce que ça prédit l’avenir ?</summary><p>Non. C’est un outil pour réfléchir à toi et à ton année. Il n’annonce ni gain d’argent, ni événement.</p></details>'
    +     '<details><summary>Et si ça ne me plaît pas ?</summary><p>Tu as 30 jours pour nous écrire et être remboursé' + g('e','') + '.</p></details></div>'
    +   '<a class="btn oro js-cta" href="#" style="margin-top:20px">JE VEUX MON LIVRE</a>'
    + '</div></div></section>';
}
function val(n){ return '<em class="val">Valeur ' + pesos(n) + '</em>'; }

'''
cut("function numeros(){","/* ───────── después de cada render",FINAL)
rep("E.mes  = +b.dataset.mes;  ir(2);","E.mes  = +b.dataset.mes;  ir(3);")
rep("E.dia  = +b.dataset.dia;  ir(3);","E.dia  = +b.dataset.dia;  ir(2);")
rep("  /* nombre */\n","  var su = document.getElementById('suite'); if (su) su.addEventListener('click', function(){ ir(6); });\n\n  /* nombre */\n")
rep("      ir(9);\n","      ir(10);\n")
rep("if (paso === 9) correrCarga();","if (paso === 10) correrCarga();")
rep("if (paso === 10) montarFinal();","if (paso === 11) vigilarBarra();")
rep("tCarga = null; ir(10); }","tCarga = null; ir(11); }")
cut("/* ───────── final: VSL + oferta ───────── */","/* barra fija desde","")
rep("if (paso !== 10){ fija","if (paso !== 11){ fija")
rep("pedido <= 10","pedido <= 11")
rep("E.civil = 0; E.area = 1; E.patron = 0;","E.role = 0; E.poids = 1; E.envie = 2;")
s=re.sub(r"try\{\s*localStorage\.removeItem\('vp_paso'\);.*?\}catch\(e\)\{\}\n","",s,flags=re.S)
rep("'Ce test est proposé à titre de divertissement et d’accompagnement personnel.","'Contenu de divertissement et de développement personnel.")
cut('/* REGALO: retrato borroneado */','/* sello de garant','')
rep("'<p class=\"cargaTit\">Je pose tes nombres, '","'<p class=\"cargaTit\">Henri pose tes nombres, '")
rep("À quel <em>prénom</em> j’écris ta lecture ?","À quel <em>prénom</em> Henri écrit-il ta lecture ?")
rep("c’est là que tes nombres deviennent utiles.</p></div>'","c’est là que tes nombres deviennent utiles.</p><p style=\"margin-top:10px\"><i>Henri Lavigne</i></p></div>'")
rep('Fais le calcul en 2 minutes. Tu découvres','Henri Lavigne pose le calcul avec toi en 2 minutes. Tu découvres')
rep("Contenu de divertissement et de développement personnel.","Contenu de divertissement et de développement personnel. Henri Lavigne est un personnage.")
# espacios duros franceses, solo dentro de los textos
s=s.replace("  app.innerHTML = h;","  app.innerHTML = h.replace(/([^\\s>]|<\\/\\w+>) (?=[:;?!»](\\s|<|$))/g, '$1\u00a0');",1)
for bad in ('karmi','antérieure','Elías','Élias','retrato','vsl-template','data:image'):
    assert bad not in s,bad
for n in ('quiz-code-de-naissance.html','PEGAR-EN-IMPULTIENDA.txt'): open(OUT+n,'w',encoding='utf-8').write(s)
print(len(s))
