# Covers for the 4 Past Lives upsells (noruego): same mold as the EN ebook covers (b.tapa from build_de.py),
# with the cover photo of each AR upsell PDF. Run: python3 pp_vp_tapas_no.py  (any cwd)
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
PROD=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt')
os.chdir(PROD); sys.path.insert(0, PROD)
spec=importlib.util.spec_from_file_location('b',os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt/build_pt.py')); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
b.SALIDA=os.path.expanduser('~/Desktop/Vidas Pasadas/noruego/producto')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{b.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">Elias Vardal · Numerolog</div></div></section>')
b.tapa=tapa
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>{b.e(titulo)}</title><style>{b.CSS}</style></head><body>{"".join(paginas)}</body></html>'
b.documento=documento
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1','Mester Salims notatbok','Mester Salims<br><i>notatbok</i>','Tjueén ritualer med det du har på kjøkkenet'),
   ('up2','Gjelden til dem du er glad i','Gjelden<br><i>til dem du<br>er glad i</i>','Et eget arbeid for den du velger'),
   ('up3','Bruddet med slektens gjeld','Bruddet<br><i>med slektens<br>gjeld</i>','Hva som fulgte med blodet, og hvor det brytes'),
   ('up4','Elias, hver dag','Elias,<br><i>hver dag</i>','Nitti dager med meg ved din side')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','Bonusmateriale',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc,b.SALIDA)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
