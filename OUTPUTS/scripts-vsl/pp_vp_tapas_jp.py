# Covers for the 4 Past Lives upsells (japones): same mold as the EN ebook covers (b.tapa from build_de.py),
# with the cover photo of each AR upsell PDF. Run: python3 pp_vp_tapas_jp.py  (any cwd)
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
PROD=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt')
os.chdir(PROD); sys.path.insert(0, PROD)
spec=importlib.util.spec_from_file_location('b',os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt/build_pt.py')); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
b.SALIDA=os.path.expanduser('~/Desktop/Vidas Pasadas/japones/producto')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{b.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">数秘術師 瀬川宗一</div></div></section>')
b.tapa=tapa
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{b.e(titulo)}</title><style>{b.CSS}</style></head><body>{"".join(paginas)}</body></html>'
b.documento=documento
os.environ.setdefault('TMPDIR','/tmp'); sys.argv=[sys.argv[0],'tapas_pp']; sys.path.insert(0,os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-jp'))
import build_jp as J; b.CSS=J.B.CSS; b.a_pdf=lambda h,p,d,c=None: J._pdf(h,p,d,c or b.SALIDA)
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1','サリム老師の手帳','サリム老師の<br><i>手帳</i>','もう台所にあるものでできる、<br>二十一の行い'),
   ('up2','大切な人たちの借り','大切な人たちの<br><i>借り</i>','あなたが選ぶ人のためだけの、<br>特別な仕事'),
   ('up3','家系の借りを断つ','家系の借りを<br><i>断つ</i>','血とともに受け継がれたものを、<br>どこで断つか'),
   ('up4','瀬川宗一と、毎日','瀬川宗一と、<br><i>毎日</i>','私が隣を歩く、九十日間')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','特別付録',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc,b.SALIDA)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
