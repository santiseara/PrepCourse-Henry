# Mockups del producto (páginas reales del PDF, recortadas de v8.png / v1.png)
import os
from PIL import Image,ImageDraw,ImageFilter
P=os.path.dirname(os.path.abspath(__file__)); V=os.path.dirname(P); H=Image.open(f'{V}/producto/v8.png').convert('RGB'); pw,ph=560,798
def pag(n): n-=1; x,y=n%8*pw,n//8*ph; return H.crop((x+2,y+2,x+pw-3,y+ph-5))
def fondo():
    W,A=1440,2560; b=Image.new('RGB',(W,A)); d=ImageDraw.Draw(b)
    for y in range(A): t=y/A; d.line((0,y,W,y),fill=(int(250-22*t),int(244-30*t),int(232-44*t)))
    return b
def pon(b,im,cx,cy,w,ang=0,r=14):
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).convert('RGBA'); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=255); im.putalpha(m)
    im=im.rotate(ang,expand=True,resample=Image.BICUBIC); s=Image.new('RGBA',(im.width+160,im.height+160),(0,0,0,0)); s.paste((30,25,15,120),(80,80),im.split()[3]); s=s.filter(ImageFilter.GaussianBlur(28))
    b.paste(s,(cx-s.width//2+14,cy-s.height//2+34),s); b.paste(im,(cx-im.width//2,cy-im.height//2),im)
b=fondo(); pon(b,pag(9),420,960,640,11); pon(b,pag(16),1030,960,640,-11); pon(b,pag(1),720,1010,800,0); b.save(f'{P}/guia1.png')
b=fondo(); tel=Image.new('RGB',(900,1740),(18,20,24)); p=pag(8); w=844; q=p.resize((w,round(p.height*w/p.width)),Image.LANCZOS); s=Image.new('RGB',(w,1684),'white'); s.paste(q,(0,110)); tel.paste(s,(28,28)); d=ImageDraw.Draw(tel); d.rounded_rectangle((340,50,560,92),21,fill=(18,20,24)); pon(b,tel,720,960,900,0,90); b.save(f'{P}/guia2.png')
b=fondo(); pon(b,Image.open(f'{V}/producto/v1.png').convert('RGB'),720,960,1120,-3); b.save(f'{P}/hoja.png')
W=Image.new('RGB',(1080,640))
for i,n in enumerate(('guia1','guia2','hoja')): W.paste(Image.open(f'{P}/{n}.png').resize((360,640)),(i*360,0))
W.save(f'{P}/mock_hoja.jpg')
