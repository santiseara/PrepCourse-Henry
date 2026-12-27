import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
V='../vsl/jericho-protocol-vsl-EN.mp4'
J=[json.load(open(f'voz2/v{i:02d}.json')) for i in range(18)];O=[sum(j['dur'] for j in J[:i]) for i in range(19)]
R=1.10
t=lambda b,s:O[b]+s/R
# (nombre, bloque, desde, hasta) en segundos de la voz original
L=[('v1-basin',None,None,None),('v2-jericho',6,34.4,141.0),('v3-refuge',7,0,167.8),('v4-gesture',8,0,76.6),('v5-ritual',9,0,119.4),('v6-laps',10,0,91.0),('v7-look',12,48.3,112.6),('v8-slide',15,0,64),('v9-week3',12,31.8,48.3)]
def seg(n,b,a,z):
    if b is None:
        w=J[4]['w'];i=next(k for k,x in enumerate(w) if x[0].lower().startswith('john'));a=O[4]+w[i][1];z=O[4]+J[4]['dur']-.2
    else: a,z=t(b,a),min(t(b,z),O[b]+J[b]['dur'])-.12
    return n,max(0,a-.05),z
def cut(x):
    n,a,z=x;d=z-a;kb=min(300,int(3.55*8192/d)-42)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-i',V,'-t',f'{d:.3f}','-vf','fps=24,scale=640:360','-c:v','libx264','-preset','fast','-b:v',f'{kb}k','-maxrate',f'{kb}k','-bufsize',f'{kb*4}k','-pix_fmt','yuv420p','-af',f'afade=t=out:st={d-.25:.2f}:d=0.25','-c:a','aac','-b:a','40k','-ar','32000','-ac','1','-movflags','+faststart',f'app2/media/{n}.mp4'],check=True)
    return n,round(a,1),round(z,1),round(d),kb
S=dict(basin='8:42',powder='15:02',dry='16:42',dryer='16:47',file='16:57',files='17:02',drop='16:07',swab='11:32',oil='11:42',shelf='15:27',mixing='15:37',kit='16:22',tea='17:22',tea2='17:27',dressing='17:32',shoes='17:37',washer='17:42',clipper='17:52',sun='17:57',clear='18:57',walk='19:17',foot='19:22',quiz='19:32',doctor='19:57',armtest='20:17',lens='22:02',trim='22:17',grass='22:42',dance='22:52',pool='25:47',sandals='25:52',beach='24:27',wall='11:52',trumpets='11:47',joshua='11:57',ruins='12:12',oregano='13:17',basil='12:52',lemongrass='13:47',garlic='14:17',olive='14:32',bible='4:32',supper='7:57',stone='25:07',family='21:52',evening='18:37',bed='16:12',porch='26:57',greentea='6:12',couple='18:02',walter='5:17',thick='14:42',chamomile='7:27')
def still(x):
    n,m=x;a,b=m.split(':');subprocess.run(['ffmpeg','-v','error','-y','-ss',str(int(a)*60+int(b)-.3),'-i',V,'-frames:v','1','-vf','crop=956:597:162:0,scale=800:500:flags=lanczos','-q:v','3',f'app2/media/{n}.jpg'],check=True)
if sys.argv[1]=='v':
    with ThreadPoolExecutor(4) as e: print(*e.map(cut,[seg(*x) for x in L]),sep='\n')
else:
    with ThreadPoolExecutor(6) as e: list(e.map(still,S.items()))
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(9*200,-(-len(S)//9)*140));d=ImageDraw.Draw(im)
    for i,n in enumerate(S):
        a=Image.open(f'app2/media/{n}.jpg');a.thumbnail((198,124));im.paste(a,(i%9*200,i//9*140+13));d.text((i%9*200+3,i//9*140),n,fill='white')
    im.save(sys.argv[2],quality=85)
