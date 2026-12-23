"""Tapa del producto y banner del checkout (2172x724)."""
import os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B=os.path.expanduser('~/Desktop/carta-canalizada-ar/'); O=os.path.expanduser('~/PrepCourse-Henry/.subida/cc/')
def F(s,w=700):
    f=ImageFont.truetype(B+'.taller/cormorant.ttf',s); f.set_variation_by_axes([w]); return f
M=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Montserrat-SemiBold.ttf'),46); M2=M.font_variant(size=34)
G='#f0cd86'
def cover(im,w,h,cx=.5,cy=.5):
    k=max(w/im.width,h/im.height); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
P=Image.open(B+'.taller/yeda/assets/produto-scroll.jpg').convert('RGB'); L=Image.open(os.path.expanduser('~/Desktop/retrato-del-amor/.taller/looks/L8_bordo.jpg')).convert('RGB')
def grad(w,h,f):
    g=Image.new('L',(w//4,h//4)); g.putdata([max(0,min(255,int(f(x/(w//4),y/(h//4))*255))) for y in range(h//4) for x in range(w//4)]); return g.resize((w,h))
# tapa 1000x1414
c=Image.new('RGB',(1000,1414),(15,10,34)); p=cover(P,1000,900,.5,.5); c.paste(p,(0,514),grad(1000,900,lambda x,y:min(1,y*3.2)))
c.paste((10,8,25),(0,0),grad(1000,1414,lambda x,y:max(0,(y-.86)/.14)*.9)); d=ImageDraw.Draw(c)
d.rectangle([28,28,971,1385],outline=G,width=3); d.text((500,120),'MARTA RÍOS',font=F(48),fill=G,anchor='mm')
d.text((500,270),'Tu Carta',font=F(150),fill='white',anchor='mm'); d.text((500,405),'Canalizada',font=F(150),fill=G,anchor='mm'); d.text((500,520),'Lo que él siente y nunca te dijo',font=M2,fill='#e9e0f5',anchor='mm')
c.save(O+'tapa-carta-canalizada.jpg',quality=88)
# banner
W,H=2172,724; b=Image.new('RGB',(W,H),(17,12,40)); m=L.crop((60,250,1476,1350)); m=m.resize((round(m.width*H/m.height),H),Image.LANCZOS); b.paste(m,(0,0),grad(m.width,H,lambda x,y:min(1,(1-x)*4)))
r=cover(P,620,H,.5,.6); b.paste(r,(W-620,0),grad(620,H,lambda x,y:min(1,x*2.6))); d=ImageDraw.Draw(b); X=840
s=Image.new('L',(W,H),0); sd=ImageDraw.Draw(s); sd.rectangle([X-60,90,X+880,640],fill=190); b.paste((12,8,30),(0,0),s.filter(ImageFilter.GaussianBlur(60))); d=ImageDraw.Draw(b)
d.text((X,150),'CON MARTA RÍOS',font=M,fill='#e39ab4',anchor='lm'); d.text((X,275),'Tu Carta',font=F(150),fill='white',anchor='lm'); d.text((X,405),'Canalizada',font=F(150),fill=G,anchor='lm')
for i,t in enumerate(('Con tu nombre, el de él y tu pregunta','Te llega al instante, a tu mail')): d.text((X,525+i*66),'✦' if 0 else '•  '+t,font=M.font_variant(size=40),fill='#f5f0fb',anchor='lm')
b.save(O+'banner-carta-canalizada.webp',quality=86); b.resize((1086,362)).save('/private/tmp/claude-501/s/780303602677/scratchpad/b.png'); c.resize((256,362)).save('/private/tmp/claude-501/s/780303602677/scratchpad/c.png')
