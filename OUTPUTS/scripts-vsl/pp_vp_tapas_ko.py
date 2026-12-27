# Covers for the 4 Past Lives upsells (coreano): same mold as the EN ebook covers (b.tapa from build_de.py),
# with the cover photo of each AR upsell PDF. Run: python3 pp_vp_tapas_ko.py  (any cwd)
import sys, os, io, base64, subprocess
sys.argv=[sys.argv[0]]; import importlib.util
from PIL import Image
PROD=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt')
os.chdir(PROD); sys.path.insert(0, PROD)
spec=importlib.util.spec_from_file_location('b',os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pt/build_pt.py')); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
IMG=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar/pdf/img')
b.SALIDA=os.path.expanduser('~/Desktop/Vidas Pasadas/coreano/producto')
OUT=b.SALIDA+'/pospagos'; os.makedirs(OUT,exist_ok=True)
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{b.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">수비학자 서정훈</div></div></section>')
b.tapa=tapa
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{b.e(titulo)}</title><style>{b.CSS}</style></head><body>{"".join(paginas)}</body></html>'
b.documento=documento
os.environ.setdefault('TMPDIR','/tmp'); sys.argv=[sys.argv[0],'tapas_pp']; sys.path.insert(0,os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-ko'))
import build_ko as J; b.CSS=J.B.CSS; b.a_pdf=lambda h,p,d,c=None: J._pdf(h,p,d,c or b.SALIDA)
_img=b.img
def img(nombre, ancho=900):
    if not nombre.startswith('/'): return _img(nombre, ancho)
    im=Image.open(nombre).convert('RGB'); im.thumbnail((ancho, ancho*2)); bb=io.BytesIO(); im.save(bb,'JPEG',quality=86)
    return 'data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
b.img=img
T=[('up1','셀림 스승의 수첩','셀림 스승의<br><i>수첩</i>','이미 부엌에 있는 것들로 하는<br>스물한 가지 실천'),
   ('up2','소중한 사람들의 빚','소중한 사람들의<br><i>빚</i>','당신이 고른 한 사람만을 위한<br>특별한 작업'),
   ('up3','가문의 빚 끊기','가문의 빚<br><i>끊기</i>','핏줄을 타고 내려온 것을<br>어디에서 끊을 것인가'),
   ('up4','서정훈과 함께하는 매일','서정훈과 함께하는<br><i>매일</i>','제가 곁에서 함께 걷는 구십 일')]
for k,nom,tit,sub in T:
    foto=[f for f in os.listdir(f'{IMG}/{k}') if f.startswith('01_')][0]
    doc=b.documento(nom,[b.tapa(f'{IMG}/{k}/{foto}','특별 부록',tit,sub)])
    pdf=f'_tapa_{k}.pdf'; b.a_pdf(f'tapa_{k}.html',pdf,doc,b.SALIDA)
    jpg=f'{OUT}/tapa - {nom}.jpg'
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','90','-Z','1191',f'{b.SALIDA}/{pdf}','--out',jpg],capture_output=True,check=True); os.remove(f'{b.SALIDA}/{pdf}')
    print(jpg)
