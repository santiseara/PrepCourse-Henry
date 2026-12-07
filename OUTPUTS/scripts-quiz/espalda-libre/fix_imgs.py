import sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
IMG=sys.argv[1]; OUT=sys.argv[2]
AB='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def fit(txt,maxw,size):
    while True:
        f=ImageFont.truetype(AB,size)
        if f.getbbox(txt)[2]<=maxw or size<10: return f
        size-=1
# 1) chapitas BEFORE/AFTER
for g in ['female','male']:
    im=Image.open(f'{IMG}/before_and_after_{g}_smiling.webp').convert('RGB'); d=ImageDraw.Draw(im)
    for (x0,x1,txt) in [(125,364,'ANTES'),(626,865,'DESPUÉS')]:
        y0,y1=706,770
        col=im.getpixel((x0+12,(y0+y1)//2))
        d.rectangle((x0+26,y0+5,x1-26,y1-5),fill=col)
        f=fit(txt,x1-x0-50,30)
        bb=d.textbbox((0,0),txt,font=f)
        cx=(x0+x1)/2-(bb[0]+bb[2])/2; cy=(y0+y1)/2-(bb[1]+bb[3])/2
        d.text((cx,cy),txt,font=f,fill='white')
    im.save(f'{OUT}/antes_despues_{g}.png')
# 2) análisis de postura
_o=Image.open(f'{IMG}/onboarding_ai_posture_check.png').convert('RGBA'); im=Image.new('RGBA',_o.size,(255,255,255,255)); im.alpha_composite(_o); im=im.convert('RGB')
a=np.array(im).astype(int); dark=(a.sum(2)<200)
labels=['Hombros desparejos','Cuerpo inclinado','Cadera desnivelada','Rotación de cadera']
# filas con texto oscuro a la derecha del teléfono
cols=dark[:,345:640]; rows=np.where(cols.sum(1)>0)[0]
groups=[];start=rows[0];prev=rows[0]
for r in rows[1:]:
    if r-prev>3: groups.append((start,prev)); start=r
    prev=r
groups.append((start,prev))
groups=[g for g in groups if g[1]-g[0]>=10]
print('grupos',groups)
d=ImageDraw.Draw(im)
for (y0,y1),txt in zip(groups,labels):
    xs=np.where(dark[y0:y1+1,345:640].any(0))[0]+345
    d.rectangle((xs.min()-2,y0-2,xs.max()+2,y1+2),fill='white')
    f=ImageFont.truetype(AB,21)
    bb=d.textbbox((0,0),'H',font=f); w=d.textbbox((0,0),txt,font=f)[2]
    d.text((615-w, y0+ (17-(bb[3]-bb[1]))/2 - bb[1]),txt,font=f,fill=(10,10,10))
im.save(f'{OUT}/analisis_postura.png')
