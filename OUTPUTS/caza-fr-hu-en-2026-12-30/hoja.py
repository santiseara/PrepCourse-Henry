# hoja de miniaturas de los videos por pagina
import json,sys,os,subprocess,concurrent.futures as cf
from PIL import Image
import io
def g(u):
    try: return Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','15',u],capture_output=True).stdout)).convert('RGB')
    except Exception: return None
for n in sys.argv[1:]:
    A=json.load(open(f'raw/{n}.json')); U=[];S=set()
    for a in A:
        for v in (a.get('videos') or [])[:1]:
            if v.get('img') and v['img'].split('?')[0] not in S: S.add(v['img'].split('?')[0]);U.append(v['img'])
    U=U[::max(1,len(U)//18)][:18]
    with cf.ThreadPoolExecutor(9) as ex: I=[i for i in ex.map(g,U) if i]
    W=Image.new('RGB',(9*170,2*300),'white')
    for k,i in enumerate(I): i.thumbnail((168,298)); W.paste(i,(k%9*170,k//9*300))
    os.makedirs('hojas',exist_ok=True); W.save(f'hojas/{n}.jpg'); print(n,len(S),len(I))
