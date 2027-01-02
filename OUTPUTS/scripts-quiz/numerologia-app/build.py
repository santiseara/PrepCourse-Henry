# build.py L : txt/L.json + app.js + app.css -> out/L.html (para la landing del área). es = demo en español con las tapas francesas.
import json,sys,base64,io,os
from PIL import Image
L=sys.argv[1];os.chdir(os.path.dirname(os.path.abspath(__file__)));D=json.load(open(f'txt/{L}.json'));T=json.load(open('tiendas.json'));t=T.get(L,T['fr'])
im=Image.open(os.path.expanduser('~/Desktop/numerologia/numerologia-he/.taller/orig/1797605928786_anaya-retrato-bb9ddda6.webp')).convert('RGB');im.thumbnail((300,300));b=io.BytesIO();im.save(b,'WEBP',quality=80)
M=json.load(open('media.json')).get(L,{}) if os.path.exists('media.json') else {}
if L=='hr': D['ui']['mesesG']='siječnja veljače ožujka travnja svibnja lipnja srpnja kolovoza rujna listopada studenoga prosinca'.split()
if L=='pl': D['ui']['mesesG']='stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia'.split()
D.update(id='ni-'+L,lang=L,loc=t['loc'] if L!='es' else 'es-AR',cur='USD',img=dict(anaya='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()),media=M)
for u,(i,k),p in zip(D['ups'],t['ups'],(59.9,39.9,20.9,59.9)): u.update(p=p,url=f'https://{t["tienda"]}.impultienda.ar/checkout?p={i}',img=f'https://cdn.impultienda.ar/ebook-images/{t["cdn"]}/{i}-mockup-{k}.webp')
j=json.dumps(D,ensure_ascii=False).replace('</','<\\/');assert '{{' not in j
h=('<!-- App de entrega Numerología India '+L+' -->\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;900&family=Noto+Sans:wght@400;600;700;800&family=Noto+Sans+Hebrew:wght@400;600;700;800&display=swap" rel="stylesheet"><style>'+open('app.css').read()+'</style><div id="ni"></div><div id="ni-pr"></div><script>window.NI_D='+j+';</script><script>'+open('app.js').read()+'</script>')
assert '{{' not in h;os.makedirs('out',exist_ok=True);open(f'out/{L}.html','w').write(h);open(f'out/{L}-local.html','w').write('<!doctype html><meta charset=utf8><body>'+h);print(L,len(h.encode()))
