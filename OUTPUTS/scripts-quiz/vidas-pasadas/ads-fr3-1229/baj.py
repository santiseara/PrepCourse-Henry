import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw
H,L,I=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3:]]; A=json.load(open('tk/idx.json')); K=json.load(open(f'tk/{H}.jpg.json'))
def d(i):
    o=f'tk/v/{L}{i}.mp4'
    if not os.path.exists(o): subprocess.run(['curl','-sL','-m','45','-A','Mozilla/5.0','-o',o,A[K[i]]['play']])
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o],capture_output=True,text=True).stdout or 1)
    subprocess.run(['ffmpeg','-v','error','-y','-threads','1','-i',o,'-vf',f'fps=8/{D},scale=150:266:force_original_aspect_ratio=decrease,pad=150:266:(ow-iw)/2:(oh-ih)/2,tile=8x1','-frames:v','1',o+'.png']); return i,round(D,1)
with P(7) as p: R=list(p.map(d,I))
im=Image.new('RGB',(2400,266*((len(I)+1)//2))); dr=ImageDraw.Draw(im)
for k,(i,D) in enumerate(R):
    try: im.paste(Image.open(f'tk/v/{L}{i}.mp4.png').convert('RGB'),(k%2*1200,k//2*266))
    except Exception as e: print(i,e)
    dr.text((k%2*1200+4,k//2*266+4),f'{L}{i} {D}s',fill='red')
im.resize((1700,int(im.height*1700/2400))).save(f'tk/s{L}.jpg')
