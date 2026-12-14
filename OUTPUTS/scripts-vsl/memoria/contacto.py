# Hoja: 6 cuadros por clip (para elegir el tramo limpio). Uso: contacto.py sel.json salida.jpg
import json,sys,subprocess,re,io
from PIL import Image,ImageDraw,ImageFont
S=json.load(open(sys.argv[1])); f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',15); K=list(S.items()); n=0
for h in range(0,len(K),15):
    g=K[h:h+15]; W=Image.new('RGB',(3*6*104,5*200),(90,0,0)); d=ImageDraw.Draw(W)
    for i,(k,v) in enumerate(g):
        p=f'clips/{v}.mp4'; e=subprocess.run(['ffmpeg','-i',p],capture_output=True,text=True).stderr; m=re.search(r'Duration: (\d+):(\d+):([\d.]+)',e)
        if not m: print('FALTA',k); continue
        D=int(m[2])*60+float(m[3]); r=re.search(r' (\d{3,4})x(\d{3,4})',e); x0,y0=i%3*624,i//3*200
        for j in range(6):
            t=D*(j+.5)/6; b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',p,'-frames:v','1','-vf','scale=102:181:force_original_aspect_ratio=increase,crop=102:181','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
            if b: W.paste(Image.open(io.BytesIO(b)),(x0+j*104,y0+18)); d.text((x0+j*104+2,y0+184-16),f'{t:.0f}',font=f,fill=(255,230,0))
        d.text((x0+2,y0),f'{k} {D:.0f}s {r[0].strip() if r else ""}',font=f,fill='white')
    n+=1; W.save(sys.argv[2].replace('.jpg',f'{n}.jpg'),quality=85)
print(n,'hojas')
