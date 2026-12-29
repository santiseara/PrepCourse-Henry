# baja portadas y arma hojas rotuladas por tag
import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw
A=json.load(open('tk/idx.json')); T=sys.argv[2:]; K=[k for k,v in A.items() if v['tag'] in T]
def d(k):
    o=f'tk/c/{k}.jpg'
    if not os.path.exists(o) and A[k]['cover']: subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0','-o',o,A[k]['cover']])
with P(12) as p: list(p.map(d,K))
W=[];n=0
im=Image.new('RGB',(12*120,((len(K)+11)//12)*225)); dr=ImageDraw.Draw(im)
for i,k in enumerate(K):
    try: x=Image.open(f'tk/c/{k}.jpg').convert('RGB'); x.thumbnail((120,213)); im.paste(x,(i%12*120,i//12*225))
    except Exception: pass
    dr.text((i%12*120+2,i//12*225+213),f"{i} {A[k]['tag'][:9]} {A[k]['d']}s",fill='yellow')
im.save(sys.argv[1]); json.dump(K,open(sys.argv[1]+'.json','w'))
