# Placas FR: fondo limpio del mismo color + texto como el original (Montserrat ExtraBold, crema, sombra dura negra)
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
FONT=os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')
COL=json.load(open('placas_color.json',encoding='utf-8'))
def placa(texto, color, out, maxw=590, cap=128):
    lines=texto.replace('\u202f',' ').replace('\u00a0',' ').upper().split('\n')
    bg=Image.open(f'placas_fondo/{color}.png').convert('RGB')
    size=cap
    while size>30:
        f=ImageFont.truetype(FONT,size)
        if max(f.getbbox(l)[2]-f.getbbox(l)[0] for l in lines)<=maxw: break
        size-=2
    f=ImageFont.truetype(FONT,size); d=ImageDraw.Draw(bg)
    pitch=int(size*1.4); total=pitch*(len(lines)-1)+size*0.72
    y0=640-total/2-size*0.28
    for i,l in enumerate(lines):
        w=f.getbbox(l)[2]-f.getbbox(l)[0]; x=(720-w)/2-f.getbbox(l)[0]; y=y0+i*pitch
        sh=max(3,round(size*0.06))
        d.text((x+sh,y+sh),l,font=f,fill=(8,4,10))
        d.text((x,y),l,font=f,fill=(255,252,245))
    bg.save(out)
if __name__=='__main__':
    T=json.load(open(sys.argv[1],encoding='utf-8')); os.makedirs('placas',exist_ok=True)
    for k,t in T.items(): placa(t,COL[k],f'placas/{k}.png')
    print('placas',len(T))
