# ck.py : bloque «HTML personalizado» de «Arriba del checkout» (principal y cabecera por pospago)
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
U=json.load(open('../app/ups.json'));CI='https://cdn.impultienda.ar/ebook-images/2719f59d-b3b0-4890-9a03-a8949a5a2012/'
M='b1c09fc5-9dc6-41d9-8c7b-7ebfd1a5903f-mockup.png'
s=open(os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/secret-insuline-fr/checkout-arriba.html')).read()
css=re.search(r'<style>.*?</style>',s,re.S)[0]
for a,b in {'#FFF7EF':'#FBF6EE','#B4500F':'#12293f','#E8761A':'#1f4260','#3FA34D':'#c8a24a','#FCD34D':'#e3c46f','#2E1E12':'#1c2f40','#F3DFCB':'#EADFCB','#5A2E12':'#12293f','#D9620F':'#8a6414','rgba(180,80,15':'rgba(18,41,63','#16A34A':'#2F6B62','#14733a':'#1f554d','#e8f8ee':'#e6f1ee'}.items(): css=css.replace(a,b)
css=css.replace('width:92px;height:92px;object-fit:cover','width:84px;height:119px;object-fit:cover').replace('</style>','#sic ul{list-style:none!important;margin:8px 0 0;padding:0}#sic li{font-size:13.5px;padding:0 0 4px 20px;position:relative}#sic li:before{content:"\\2713";position:absolute;left:0;color:#2F6B62;font-weight:800}#sic .pr{margin:8px 0 0;font-size:20px;font-weight:800;color:#12293f}#sic .pr small{font-size:12.5px;font-weight:500;color:#4b5563;margin-left:6px}</style>')
sv='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#8a6414" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
sell='<div class="s"><div>'+sv%'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'+'<b>Paiement sécurisé</b>Connexion chiffrée</div><div>'+sv%'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>'+'<b>30 jours</b>satisfait ou remboursé</div><div>'+sv%'<path d="M4 6h16v12H4z"/><path d="M4 7l8 6 8-6"/>'+'<b>Par e-mail</b>juste après l’achat</div></div>'
P={u['id']:dict(t=u['t'],s=u['s'],b=u['b'][:3],p=float(u['p'].replace(',','.')),i=CI+u['img']) for u in U}
h=css+'<div id="sic" style="display:none"><div id="siv"><div class="t"><img src="'+CI+M+'" alt=""><div><p class="n">Reset Vagal 28</p><p class="q">Ton programme de 28 jours, dans l’appli, avec les 3 bonus.</p><i>✓ Ton plan est prêt</i></div></div></div>'+sell+'</div>\n<script>(function(){var P='+json.dumps(P,ensure_ascii=False).replace('</','<\\/')+''',u=P[new URLSearchParams(location.search).get('p')],n=0;
function m(x){try{return new Intl.NumberFormat('fr-FR',{style:'currency',currency:'USD'}).format(x)}catch(e){return x+' US$'}}
function put(){var e=document.getElementById('sic'),v=document.getElementById('siv');if(!e||!v)return false;if(u)v.innerHTML='<div class="t"><img src="'+u.i+'" alt=""><div><p class="n">'+u.t+'</p><p class="q">'+u.s+'</p><ul>'+u.b.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul><p class="pr">'+m(u.p)+'<small>paiement unique</small></p></div></div>';e.style.display='block';return true}
if(!put()){var t=setInterval(function(){if(put()||++n>50)clearInterval(t)},100)}})();</script>'''
assert '{{' not in h;open('ck.html','w').write(h);print(len(h),'insuline' in h.lower(),'data:image' in h)
