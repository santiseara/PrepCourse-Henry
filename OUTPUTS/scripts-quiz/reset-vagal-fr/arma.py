# arma landing/index.html: quiz + pagina del plan del original en un solo archivo, en frances
import json,re,base64,io,os
from PIL import Image
S='../src/';C=json.load(open('config.json'));es=json.load(open('es.json'));fr=[l.rstrip('\n').replace('\\n','\n') for l in open('fr.txt')];ap=lambda x:re.sub(r"(?<=\w)'(?=\w)",'’',x);fr=[re.sub(r' ([?!:;»€%])','\u00a0\\1',ap(x)).replace('« ','«\u00a0') for x in fr];T=dict(zip(es,fr));usados=set()
IDS={'id','tipo','ico','cor','t_','img','layout','visual','bump','so','perfil','logo','passo','resposta'}
def tr(o,k=''):
    if isinstance(o,dict): return {a:(b if a in IDS and isinstance(b,str) and b not in('Pago único','pago único') else tr(b,a)) for a,b in o.items() if a!='curto'}
    if isinstance(o,list): return [tr(b,k) for b in o]
    if isinstance(o,str) and o.lower()=='pago único': return 'paiement unique'
    if isinstance(o,str) and re.fullmatch(r'\d\d a \d\d',o): return o.replace(' a ',' à ')
    if isinstance(o,str) and o in T: usados.add(o);return T[o]
    return o
Q=tr(C['quiz']);print('sin usar',[x for x in es if x not in usados])
b64=lambda b,m:f'data:{m};base64,'+base64.b64encode(b).decode()
def im(f,w,q=72):
    i=Image.open(S+f).convert('RGB')
    if i.width>w: i=i.resize((w,round(w*i.height/i.width)),Image.LANCZOS)
    b=io.BytesIO();i.save(b,'WEBP',quality=q,method=6);return b64(b.getvalue(),'image/webp')
rd=lambda f,m:b64(open(f,'rb').read(),m)
Q['img']={k:im(v,820 if k=='hero' else 640 if k in('factura','ejercicio') else 300) for k,v in Q['img'].items() if k!='calma'}
Q['loops']={'ejercicio':rd('m/ejercicio.mp4','video/mp4'),'nervio':rd('m/nervio.mp4','video/mp4'),'nervio_poster':im('img/nervio-poster.jpg',400,60)}
Q['sinais'].pop('calma',None);Q.pop('data');Q.pop('proxima_pagina')
Q['titulo_aba']="Test d’1 minute · À quel niveau est ton alarme ? · Reset Vagal 28";Q['descricao']="Réponds à quelques questions rapides et reçois un plan de 28 jours pour sortir ton corps du mode alerte."
for p in Q['passos']:
    if p.get('estudo'): e=p['estudo'];e.pop('logo',None);e.pop('logoAlt',None);e.pop('selo',None);e['fonte']='Étude de Stanford · Cell Reports Medicine, 2023'
CAPA={'pescoco':("Si la douleur revient au bout de 3 jours, **ce n'est pas le muscle.**","Ta nuque et ta mâchoire se bloquent à nouveau après le massage parce que ton corps reste en alerte. Fais ce test d'1 minute et découvre ce qui garde ton alarme allumée, et comment l'éteindre en 7 minutes par jour."),
'3am':("Ce qui te réveille à 3 h, **ce n'est pas l'insomnie.**","C'est ton corps en alerte : il ne sait pas que le danger est passé. Fais ce test d'1 minute et découvre ce qui garde ton alarme allumée la nuit, et comment l'éteindre en 7 minutes par jour."),
'exames':("Des analyses normales, et tu te sens au plus mal ? **Ce n'est pas dans ta tête.**","Les analyses regardent les pièces, pas le système qui leur dit quand freiner. Fais ce test d'1 minute et découvre ce qui garde ton alarme allumée, et comment l'éteindre en 7 minutes par jour.")}
L=json.load(open('../linea.json'));p=[x for x in L['c']['P'] if x['v']=='prix'][0];mid=(p['f0']+p['f1'])/2
SEG={k:round((L[o]['n']+mid)/30) for k,o in(('pescoco','o1'),('3am','o2'),('exames','o3'))};print('boton en',SEG)
V=tr(C['videos']['vsl']);V.pop('src');V.update(embed='',poster='',previaLegendas=["Si tu es arrivée jusqu’ici, ton test indique un niveau d’alerte {nivel}.","Tes analyses sont bonnes.","Et pourtant, ton corps reste en alerte."])
def r(s,a,b,n=None):
    c=s.count(a);assert c==n if n else c,(a,c);return s.replace(a,b)
q=open(S+'js/quiz.js').read()
q=r(q,"try { return JSON.parse(localStorage.getItem(KEY)); } catch (e) { return null; }","return null; /* siempre arranca en la portada */",1)
q=r(q,"function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }","function save() {}",1)
q=r(q,"S.ans.minutos || '10'","S.ans.minutos || '7'",2);q=r(q,"es-AR","fr-FR",1)
q=r(q,"return d.toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' });","return d.toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' }).replace(/^1 /, '1er ');",1)
for a,b in [('Tus síntomas','Tes symptômes'),('Tu cuerpo','Ton corps'),('Tu historia','Ton histoire'),("['Tu plan'","['Ton plan'"),('"Volver"','"Retour"'),('<small>Tengo</small>',"<small>J’ai</small>"),("'1 minuto</li>","'1 minute</li>"),('Respuestas confidenciales','Réponses confidentielles'),('Sin pastillas','Sans cachets'),(" Ruta ' +"," Parcours ' +"),('Cabeza','Tête'),('Mandíbula','Mâchoire'),("'Cuello'","'Nuque'"),('Corazón','Cœur'),("'Panza'","'Ventre'"),('Silueta con el nervio vago','Silhouette avec le nerf vague'),('En alerta','En alerte'),('Nervio vago','Nerf vague'),("['Bajo', 'Normal', 'Medio', 'Alto']","['Bas', 'Normal', 'Moyen', 'Élevé']"),('<small>Tú</small>','<small>Toi</small>'),('Señales de alerta',"Signaux d’alerte"),('Tiempo así','Depuis'),("'Tu ruta'","'Ton parcours'"),("'Enfoque'","'Priorité'"),('TU RESULTADO','TON RÉSULTAT'),("'Ver mi plan'","'Voir mon plan'"),('Tus datos quedan solo en tu celular.','Tes données restent sur ton téléphone.')]: q=r(q,a,b)
q=re.sub(r"\n  /\* -+ data prometida -+ \*/.*?(?=\n  /\* -+ navegação)","",q,flags=re.S);q=r(q,"    return renderData();\n","",1)
q=re.sub(r"var legal = esc\(st\.legal \|\| ''\).*?;\n","var legal = esc(st.legal || '');\n",q,flags=re.S)
i=q.index("      try { localStorage.setItem('reset_resultado'");j=q.index("location.href = dest + qs;")+len("location.href = dest + qs;")
q=q[:i]+"track('PlanClick', { perfil: S.res.perfil, ruta: S.res.ruta });\n      clearTimers(); if (S._raf) cancelAnimationFrame(S._raf);\n      window.mostrarPlan(S.res);"+q[j:]
q=r(q,"function (e) {\n    var i = e.state &&","function (e) {\n    if (window.EN_PLAN) { location.reload(); return; }\n    var i = e.state &&",1)
q=q[:q.index("  /* início: quem recarrega")]+"  try { history.replaceState({ i: -1 }, '', location.pathname + location.search); } catch (e) {}\n  render();\n})();\n"
pl=open(S+'js/plan.js').read()
pl=r(pl,"(function () {\n  'use strict';","window.mostrarPlan = function (R) {\n  'use strict';\n  window.EN_PLAN = true;\n  document.getElementById('css-plan').media = 'all'; document.getElementById('css-quiz-root').media = 'not all';\n  try { history.pushState({ plan: 1 }, '', '#plan'); } catch (e) {}\n  document.body.className = 'page-plan'; window.scrollTo(0, 0);",1)
pl=r(pl,"  var R = {};\n  try { R = JSON.parse(localStorage.getItem('reset_resultado')) || {}; } catch (e) {}\n","  var app0 = app; app = app0.cloneNode(false); app0.replaceWith(app); app.classList.remove('enter');\n",1)
pl=r(pl,"R.min || '10'","R.min || '7'",1);pl=r(pl,"'personalizada'","'personnalisé'",1);pl=r(pl,'lo que más te molesta','ce qui te gêne le plus',1);pl=r(pl,'>días<','>jours<',1);pl=r(pl,'Mujeres como tú, en el día 28','Des femmes comme toi, au jour 28',1)
pl=r(pl,"  try { liberado = sessionStorage.getItem('reset_vsl_liberado') === '1'; } catch (e) {}\n","",1);pl=r(pl,"    try { sessionStorage.setItem('reset_vsl_liberado', '1'); } catch (e) {}\n","",1)
pl=r(pl,"document.title = P.titulo_aba || document.title;","document.title = 'Ton plan Reset Vagal 28';",1)
pl=pl.replace('<button class="cta cta--gold" data-act="checkout"','<a class="cta cta--gold" href="\' + F.checkoutUrl() + \'" data-act="checkout"').replace("I.arrow + '</button>'","I.arrow + '</a>'").replace("I.arrow + '</button></div></div>'","I.arrow + '</a></div></div>'")
assert '<button' not in pl
a=pl.index("  var V = Object.assign({}, (C.videos");b=pl.index("  if (window.FunilPlayer)")
pl=pl[:a]+"""  /* un VSL por dolencia: nuca, madrugada y analisis (energia, mareos y panza) */
  var dor = window.RESET_ROTA[R.ruta] || window.RESET_DOR;
  var V = Object.assign({}, (C.videos || {}).vsl || {});
  V.embed = document.getElementById('vsl-' + dor).innerHTML.trim();
  V.liberarEm = V.embed ? window.RESET_SEG[dor] : 0;
  V.previaLegendas = (V.previaLegendas || []).map(function (t) { return fill(t); });
"""+pl[b:]
pl=r(pl,"document.addEventListener('click'","app.addEventListener('click'",1)
pl=r(pl,"    F.goCheckout('FRONT', { bloco: b.getAttribute('data-bloco'), perfil: R.perfil || '', ruta: R.ruta || '', bumps: (R.bumps || []).join(',') });","    b.href = F.checkoutUrl();",1)
pl=pl.rstrip();assert pl.endswith("})();");pl=pl[:-5]+"};\n"
y=open(S+'js/player.js').read()
a=y.index("    var LOCK" ) if "    var LOCK" in y else 0
for x,z in [('Liberando o acesso:','Ton accès se débloque :'),('👆 Toque no vídeo para ativar o som','👆 Touche la vidéo pour activer le son'),('🎧 Assistindo… o acesso está sendo liberado','🎧 Regarde jusqu\u2019au bout pour débloquer ton plan'),('🔥 Quase lá…','🔥 On y est presque…'),('🎉 Liberado! Toque no botão abaixo','✅ Ton plan est débloqué : regarde en bas'),('▶ Vídeo','▶ Ta vidéo'),('✅ Liberado','✅ Plan débloqué'),('Toque para ativar o som','Touche pour activer le son'),('Prévia: o vídeo entra aqui (js/config.js → video)','Aperçu : la vidéo arrive ici'),('Ligar ou desligar o som','Activer ou couper le son')]: y=r(y,x,z)
# el embed (Panda) avisa el segundo real; el reloj queda de respaldo si el player no avisa
a=y.index("      var at = +V.liberarEm > 0 ? +V.liberarEm : 60, t0e");b=y.index("      api.start = api.toggle = api.sound = function () {};")
y=y[:a]+"""      var at = +V.liberarEm > 0 ? +V.liberarEm : 60, t0e = performance.now(), visto = 0, avisa = false;
      started = true;
      window.addEventListener('message', function (e) {
        var d = e.data; if (typeof d === 'string') { try { d = JSON.parse(d); } catch (x) { return; } }
        if (!d || !/^panda_/.test(d.message || '') || !/pandavideo/.test(e.origin)) return;
        if (!avisa) { avisa = true; started = false; uBar.style.width = '0%'; uPct.textContent = '0%'; uHint.textContent = T.dicas.inicio; }
        if (d.message !== 'panda_timeupdate') return;
        if (+d.currentTime > 0) started = true;
        visto = Math.max(visto, +d.currentTime || 0); tick(Math.min(visto, at), at);
      });
      var iv = setInterval(function () {
        if (avisa) { clearInterval(iv); return; }
        var e = (performance.now() - t0e) / 1000;
        if (e < at + 45) { tick(Math.min(e, at * .97), at); return; }
        tick(at, at); clearInterval(iv);
      }, 250);
"""+y[b:]
stub="""(function () {
  'use strict';
  var KEEP = /^(utm_\\w+|fbclid|gclid|ttclid|src|sck|xcod)$/;
  function url() { var o = []; try { new URLSearchParams(location.search).forEach(function (v, k) { if (KEEP.test(k)) o.push(encodeURIComponent(k) + '=' + encodeURIComponent(v)); }); } catch (e) {} return '/checkout' + (o.length ? '?' + o.join('&amp;') : ''); }
  window.Funil = {
    track: function (n, p) { try { if (window.fbq) window.fbq('trackCustom', n, p || {}); } catch (e) {} },
    checkoutUrl: url, initPixel: function () {}, scrollDepth: function () {}
  };
  /* portada segun ?d=pescoco | 3am | exames */
  var X = @@CAPA@@, AL = { pescoco: 'pescoco', cuello: 'pescoco', nuque: 'pescoco', '3am': '3am', nuit: '3am', exames: 'exames', analyses: 'exames' };
  var d = ''; try { d = (new URLSearchParams(location.search).get('d') || '').toLowerCase(); } catch (e) {}
  window.RESET_DOR = AL[d] || 'pescoco';
  window.RESET_ROTA = { cuello: 'pescoco', madrugada: '3am', energia: 'exames', mareos: 'exames', panza: 'exames' };
  window.RESET_SEG = @@SEG@@;
  var p = window.FUNIL_CONFIG.quiz.passos[0]; p.titulo = X[window.RESET_DOR][0]; p.sub = X[window.RESET_DOR][1];
})();
""".replace('@@CAPA@@',re.sub(r' ([?!:;])','\u00a0\\1',ap(json.dumps(CAPA,ensure_ascii=False)).replace('": ','":'))).replace('@@SEG@@',json.dumps(SEG))
stub=stub.replace("&amp;');","&');")
pl=pl.replace("b.href = F.checkoutUrl();","b.setAttribute('href', F.checkoutUrl());")
nc=lambda s:re.sub(r'/\*.*?\*/','',s,flags=re.S)
css=lambda f:re.sub(r'\n\s*\n+','\n',nc(re.sub(r"@import[^\n]*\n",'',open(S+'css/'+f).read())))
CSP='.cta{text-decoration:none}.gauge .glab{font-size:9px;letter-spacing:0}.loading{overflow-x:clip}\n'
js=lambda s:re.sub(r'(?m)\s+/\*(?:(?!\*/).)*\*/\s*$','',jsa(s))
jsa=lambda s:re.sub(r'\n\s*\n+','\n',re.sub(r'(?m)^\s*//.*$','',re.sub(r'(?m)^\s*/\*.*?\*/\s*$','',s,flags=re.S)))
emb=lambda k:open(f'embed-{k}.txt').read().strip() if os.path.exists(f'embed-{k}.txt') else ''
cfg=json.dumps({'quiz':Q,'videos':{'vsl':V}},ensure_ascii=False).replace('</','<\\/')
h=f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0F2A3D">
<title>{Q['titulo_aba']}</title>
<meta name="description" content="{Q['descricao']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500;1,9..144,600&family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
<style>{css('quiz.css')}{css('player.css')}{CSP}</style>
<style id="css-quiz-root">:root{{--violet:#C8A24A;--violet-2:#0F2A3D;--coral:#C8A24A;--coral-dark:#0F2A3D}}</style>
<style id="css-plan" media="not all">{css('plan.css')}</style>
</head>
<body>
<main class="app" id="app"></main>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<noscript><p style="text-align:center;padding:24px;font-family:sans-serif">Active JavaScript pour continuer.</p></noscript>
<!-- ACÁ VA SOLO EL IFRAME DE PANDA: uno por versión del VSL -->
<template id="vsl-pescoco">{emb('nuque')}</template>
<template id="vsl-3am">{emb('nuit')}</template>
<template id="vsl-exames">{emb('analyses')}</template>
<script>window.FUNIL_CONFIG={cfg};</script>
<script>{js(stub)}</script>
<script>{js(y)}</script>
<script>{js(pl)}</script>
<script>{js(q)}</script>
</body>
</html>'''
open('../../landing/index.html','w').write(h);print(len(h.encode())//1024,'KB')
t=re.sub(r'data:[a-z/0-9]+;base64,[A-Za-z0-9+/=]+','',h);open('sin-img.html','w').write(t)
# resto de español/portugues en textos visibles
print('restos',sorted(set(re.findall(r'[^\s"\'<>]*[ñ¿¡ãõíóáú][^\s"\'<>]*',t))))
print('datos del socio',[w for w in('hotmart','1004678332161809','luciamedina','t.php','US$','EMAIL') if w in t])
