"""Abre los checkouts en vivo sin tocar nada y dice qué cabecera muestra cada uno. Carga la página, no completa ni paga."""
import subprocess,re,sys,html
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1]; U='https://preguntale-a-las-cartas.impultienda.ar/checkout'
I={'front':'','tercera':'f397f4d5-3e3a-4f94-bc02-afadf3ad9cc6','cuarta':'93111bc8-2ef6-43ab-a0d0-c220258c8d77','quinta':'c0949244-cd8c-4f73-b0dc-6099ed64168b','fondo':'1b99c3d6-1c63-406a-bb09-09d3fc6066e1'}
def f(a):
    n,i=a
    c=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--mute-audio',f'--user-data-dir={W}/ck_{n}','--window-size=500,1100','--virtual-time-budget=15000','--dump-dom',U+('?p='+i if i else '')]
    d=subprocess.run(c,capture_output=True,text=True,timeout=80).stdout
    m=re.search(r'<div id="ra-up"([^>]*)>(.*?)</small>',d,re.S)
    return n,len(d),(html.unescape(re.sub(r'<[^>]+>',' ',m[2]))[:230] if m and 'block' in m[1] else 'sin cabecera'),'MercadoPago' in d or 'Mercado Pago' in d
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(f,I.items()): print(r)
