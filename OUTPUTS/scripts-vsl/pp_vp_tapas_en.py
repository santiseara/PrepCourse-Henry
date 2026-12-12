# Covers for the 4 Past Lives upsells (US English): same mold as the EN ebook covers (b.tapa from build_en.py),
# with the cover photo of each AR upsell PDF. Run: python3 pp_vp_tapas_en.py  (any cwd)
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
PROD=os.path.expanduser('~/Desktop/Vidas Pasadas/ingles/.taller/producto')
os.chdir(PROD); sys.path.insert(0, PROD)
spec=importlib.util.spec_from_file_location('b',PROD+'/build_en.py'); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1',"Master Salim's Notebook","Master Salim’s<br><i>Notebook</i>",'Twenty-one rituals with what you already have in your kitchen'),
   ('up2',"Your Family's Account","Your Family’s<br><i>Account</i>",'The same twenty-four-hour work, for the person you choose'),
   ('up3','The Lineage Cut','The Lineage<br><i>Cut</i>','What came down through the blood, and where it gets cut'),
   ('up4','Elías, Every Day','Elías,<br><i>Every Day</i>','Ninety days with me close at hand')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','Bonus content',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
