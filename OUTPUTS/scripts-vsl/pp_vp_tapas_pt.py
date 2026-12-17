# Covers for the 4 Past Lives upsells (portugues): same mold as the EN ebook covers (b.tapa from build_de.py),
# with the cover photo of each AR upsell PDF. Run: python3 pp_vp_tapas_pt.py  (any cwd)
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
PROD=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt')
os.chdir(PROD); sys.path.insert(0, PROD)
spec=importlib.util.spec_from_file_location('b',os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt/build_pt.py')); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1','O Caderno do Mestre Salim','O Caderno do<br><i>Mestre Salim</i>','Vinte e um rituais com o que tens na cozinha'),
   ('up2','A Dívida dos Teus','A Dívida<br><i>dos Teus</i>','Um trabalho próprio para a pessoa que escolheres'),
   ('up3','O Corte da Dívida Ancestral','O Corte da<br><i>Dívida Ancestral</i>','O que passou com o sangue e onde se corta'),
   ('up4','Elias, Todos os Dias','Elias,<br><i>Todos os Dias</i>','Noventa dias comigo ao teu lado')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','Material extra',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
