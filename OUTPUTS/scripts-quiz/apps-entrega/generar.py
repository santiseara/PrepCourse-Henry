# generar.py pack.json salida.html : arma la app (una sola página) para la landing de un área de Impul.
import json,sys,re
P=json.load(open(sys.argv[1]))
css=open('app.css').read()+open('ra.css').read()+'\n#ra-app .pg{display:block;width:100%;height:auto;margin:0 0 10px;border-radius:6px;box-shadow:0 2px 10px rgba(0,0,0,.12)}\n'
RTL=P.get('lang') in ('he','ar')
if RTL: css+=open('rtl.css').read()
if P.get('lang')=='ar': css=css.replace('Heebo','Tajawal')+'\n#ra-app *,.sh *,#ra-pr *{letter-spacing:0!important}.ra h3,.h2,.hero b,.hd b{line-height:1.4}'
if P.get('lang')=='ko': css=css.replace('Playfair Display','Noto Serif KR')+'\n#ra-app *,.sh *,#ra-pr *{word-break:keep-all;overflow-wrap:anywhere;letter-spacing:0!important}'
T={'ret':{},'em':{'#9b2c4a':'#1f6f8b','#5a1229':'#0f2f44','#f3e1e5':'#e3eff4','#faf4ee':'#f4f7f9','#7a1f39':'#1a5470','#4a0d20':'#0c2536','#f9eef1':'#eaf3f7','#ecdcd5':'#d6e3ea','#efe2db':'#dce7ed','#e3cfd5':'#c8dbe4','#c9a8b1':'#9fbccb','#2a1a1d':'#14232d','#a56a0a':'#1f6f8b','#f0c987':'#bfe3ef'},'vp':{'#9b2c4a':'#9a6417','#5a1229':'#3d2a12','#f3e1e5':'#f4e7cf','#faf4ee':'#faf6ee','#7a1f39':'#5a3a10','#4a0d20':'#2a1a08','#f9eef1':'#f7eedd','#ecdcd5':'#e9dcc4','#efe2db':'#ece0c8','#e3cfd5':'#e1cfa9','#c9a8b1':'#cdb48a','#2a1a1d':'#231a12'}}[P.get('theme','ret')]
for a,b in T.items(): css=css.replace(a,b)
D=json.dumps(P,ensure_ascii=False).replace('</','<\\/')
assert '{{' not in D, 'llaves dobles: Impul las toma como tokens'
html=('<!-- App de entrega '+P['id']+' (motor apps-entrega) -->\n'
 '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">'
 '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">'
 +('<link href="https://fonts.googleapis.com/css2?family='+('Tajawal:wght@400;500;700;800' if P.get('lang')=='ar' else 'Heebo:wght@400;600;700;800')+'&display=swap" rel="stylesheet">' if RTL else '')+'<style>'+css+'</style><div id="ra-app"></div><div id="ra-pr"></div>'
 '<script>window.RA_D='+D+';</script><script>'+(open('app.js').read().replace('&#8592;','&#8594;').replace('&#8594;</span></a>','&#8592;</span></a>').replace("+L.buy+' &#8594;","+L.buy+' &#8592;").replace('&#8250;','&#8249;') if RTL else open('app.js').read())+'</script>')
if P.get('lang')=='ko': html=html.replace('family=Playfair+Display:wght@600;700','family=Noto+Serif+KR:wght@600;700')
open(sys.argv[2],'w').write(html); print(sys.argv[2],len(html))
