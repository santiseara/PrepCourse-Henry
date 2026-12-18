# -*- coding: utf-8 -*-
# Tapas de los 4 pospagos de Vidas Pasadas en ucraniano (clon de pp_vp_tapas_cs.py, 18/12/2026).
# Mismo molde (b.tapa de build_pt.py) con la foto de tapa de cada PDF AR. Fraunces no tiene cirílico → Literata
# (la misma que usa build_uk.py del producto principal). Uso: python3 pp_vp_tapas_uk.py
import sys, os, io, base64, subprocess, importlib.util
sys.argv=[sys.argv[0]]
from PIL import Image
PROD=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt')
os.chdir(PROD); sys.path.insert(0, PROD)
spec=importlib.util.spec_from_file_location('b',PROD+'/build_pt.py'); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
b.SALIDA=os.path.expanduser('~/Desktop/Vidas Pasadas/ucraniano/producto')
b.TMP='/private/tmp/claude-501/s/817963289701/scratchpad/tapas_uk'; os.makedirs(b.TMP,exist_ok=True)
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
FR="family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,800;1,9..144,500"
assert FR in b.CSS
b.CSS=b.CSS.replace(FR,"family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;0,7..72,800;1,7..72,500").replace('Fraunces','Literata')
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{b.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">Ілля Варченко · Нумеролог</div></div></section>')
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><title>{b.e(titulo)}</title><style>{b.CSS}</style></head><body>{"".join(paginas)}</body></html>'
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
def a_pdf(nombre_html, pdf, doc):  # como b.a_pdf, pero Chrome a veces sale con 2 al cerrar aunque el PDF quedó escrito
    h=f'{b.TMP}/{nombre_html}'; open(h,'w',encoding='utf-8').write(doc)
    if os.path.exists(pdf): os.remove(pdf)
    subprocess.run([b.CHROME,'--headless=new','--disable-gpu','--no-pdf-header-footer','--virtual-time-budget=8000',
                    f'--user-data-dir={b.TMP}/chrome',f'--print-to-pdf={pdf}',f'file://{h}'],capture_output=True)
    assert os.path.getsize(pdf)>10000, pdf
T=[('up1','Зошит Майстра Саліма','Зошит<br><i>Майстра Саліма</i>','Двадцять один ритуал із тим, що є у тебе на кухні'),
   ('up2','Борг твоїх рідних','Борг<br><i>твоїх рідних</i>','Окрема робота для людини, яку ти обереш'),
   ('up3','Розрив родового боргу','Розрив<br><i>родового боргу</i>','Що перейшло з кров’ю і де це розірвати'),
   ('up4','Ілля щодня','Ілля<br><i>щодня</i>','Дев’яносто днів, коли я поруч із тобою')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=documento(nom,[tapa(f'{IMG}/{k}/{foto}','Бонусний матеріал',tit,sub)])
    pdf=f'{b.TMP}/_tapa_{k}.pdf'; a_pdf(f'tapa_{k}.html',pdf,doc)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',pdf,'--out',jpg],capture_output=True,check=True)
    print(jpg)
