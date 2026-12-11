# Tapas de los 4 upsells FR: mismo molde que las tapas FR (b.tapa), con la foto de tapa del PDF AR de cada upsell.
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
spec=importlib.util.spec_from_file_location('b','build_fr.py'); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1','Le Cahier de maître Salim','Le Cahier de<br><i>maître Salim</i>','Vingt et un rituels avec ce que tu as déjà dans ta cuisine'),
   ('up2','Le Compte des Tiens','Le Compte<br><i>des Tiens</i>','Le même travail de vingt-quatre heures, pour la personne que tu choisis'),
   ('up3','La Coupure de Lignée','La Coupure<br><i>de Lignée</i>','Ce qui est descendu par le sang, et où ça se coupe'),
   ('up4','Élias, Chaque Jour','Élias,<br><i>Chaque Jour</i>','Quatre-vingt-dix jours avec moi sous la main')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','Contenu complémentaire',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
