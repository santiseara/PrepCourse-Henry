# generar.py pack.json salida.html : arma la app (una sola página) para la landing de un área de Impul.
import json,sys,re
P=json.load(open(sys.argv[1]))
css=open('app.css').read()+open('ra.css').read()+'\n#ra-app .pg{display:block;width:100%;height:auto;margin:0 0 10px;border-radius:6px;box-shadow:0 2px 10px rgba(0,0,0,.12)}\n'
T={'ret':{},'vp':{'#9b2c4a':'#9a6417','#5a1229':'#3d2a12','#f3e1e5':'#f4e7cf','#faf4ee':'#faf6ee','#7a1f39':'#5a3a10','#4a0d20':'#2a1a08','#f9eef1':'#f7eedd','#ecdcd5':'#e9dcc4','#efe2db':'#ece0c8','#e3cfd5':'#e1cfa9','#c9a8b1':'#cdb48a','#2a1a1d':'#231a12'}}[P.get('theme','ret')]
for a,b in T.items(): css=css.replace(a,b)
D=json.dumps(P,ensure_ascii=False).replace('</','<\\/')
assert '{{' not in D, 'llaves dobles: Impul las toma como tokens'
html=('<!-- App de entrega '+P['id']+' (motor apps-entrega) -->\n'
 '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">'
 '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">'
 '<style>'+css+'</style><div id="ra-app"></div><div id="ra-pr"></div>'
 '<script>window.RA_D='+D+';</script><script>'+open('app.js').read()+'</script>')
open(sys.argv[2],'w').write(html); print(sys.argv[2],len(html))
