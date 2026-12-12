# Tapas de los 4 upsells HU (Előző Életek): clon de pp_vp_tapas_fr.py con build_hu.py (b.tapa), foto de tapa del PDF AR de cada upsell.
# Uso: python3 pp_vp_tapas_hu.py  ->  ~/Desktop/Vidas Pasadas/hungaro/producto/pospagos/tapa - <Nombre>.jpg
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
BUILD=os.path.expanduser('~/Desktop/Vidas Pasadas/hungaro/.taller/producto/build_hu.py')
sys.path.insert(0, os.path.dirname(BUILD))
spec=importlib.util.spec_from_file_location('b',BUILD); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1','Salim mester füzete','Salim mester<br><i>füzete</i>','Huszonegy szertartás abból, ami már ott van a konyhádban'),
   ('up2','A Tieid Számlája','A Tieid<br><i>Számlája</i>','Ugyanaz a huszonnégy órás munka, annak, akit te választasz'),
   ('up3','A Vérvonal Elvágása','A Vérvonal<br><i>Elvágása</i>','Ami a vérrel szállt le, és ahol elvágható'),
   ('up4','Gábor, Minden Nap','Gábor,<br><i>Minden Nap</i>','Kilencven nap, velem kéznél')]
for k,nom,tit,sub in T:
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    foto=sorted(f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_'))[0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','Kiegészítő tartalom',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
