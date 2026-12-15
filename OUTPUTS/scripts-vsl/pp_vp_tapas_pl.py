# Covers for the 4 Past Lives upsells (polaco): same mold as the EN ebook covers (b.tapa from build_pl.py),
# with the cover photo of each AR upsell PDF. Run: python3 pp_vp_tapas_pl.py  (any cwd)
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
PROD=os.path.expanduser('~/Desktop/Vidas Pasadas/polaco/.taller/producto')
os.chdir(PROD); sys.path.insert(0, PROD)
spec=importlib.util.spec_from_file_location('b',PROD+'/build_pl.py'); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1','Zeszyt mistrza Salima','Zeszyt<br><i>mistrza Salima</i>','Dwadzieścia jeden rytuałów z tego, co masz w kuchni'),
   ('up2','Dług Twoich Bliskich','Dług Twoich<br><i>Bliskich</i>','Osobna praca dla osoby, którą wybierzesz'),
   ('up3','Odcięcie Długu Rodowego','Odcięcie Długu<br><i>Rodowego</i>','Co przeszło z krwią i gdzie to odciąć'),
   ('up4','Elias, Każdego Dnia','Elias,<br><i>Każdego Dnia</i>','Dziewięćdziesiąt dni ze mną pod ręką')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','Materiał dodatkowy',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
