from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,os
# --- logo
im=Image.open('i2.webp').convert('RGBA');a=np.array(im).astype(float)
A0=np.array(im).astype(float);yy,xx=np.mgrid[0:268,0:480]
e=((xx-240)/206.)**2+((yy-131)/83.)**2
mk=np.clip((1-e)/.16,0,1)[:,:,None]
t=np.clip((yy-52)/150.,0,1)[:,:,None]
c0,c1,c2=np.array([255,240,196.]),np.array([255,190,62.]),np.array([240,120,8.])
P=np.where(t<.42,c0+(c1-c0)*(t/.42),c1+(c2-c1)*((t-.42)/.58))
O=A0.copy();O[:,:,:3]=A0[:,:,:3]*(1-mk)+P*mk;O[:,:,3]=np.maximum(A0[:,:,3],255*mk[:,:,0])
b=Image.fromarray(O.clip(0,255).astype('uint8'))
S=4;L=Image.new('RGBA',(480*S,268*S))
def linea(txt,h,ancho,base,curva,col,sombra):
    f=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf') if os.path.exists(os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')) else '/Library/Fonts/Montserrat-ExtraBold.ttf',100)
    H=f.getbbox('H');f=f.font_variant(size=int(100*h*S/(H[3]-H[1])))
    W=[f.getlength(c) for c in txt];k=ancho*S/sum(W);x=240*S-ancho*S/2
    for c,w in zip(txt,W):
        cx=x+w*k/2;d=(cx-240*S)/(ancho*S/2);y=(base+curva*d*d)*S
        ang=np.degrees(np.arctan(2*curva*d/(ancho/2)))
        for col_,off in ((sombra,5),(col,0)):
            T=Image.new('RGBA',(int(w)+80,int(h*S*2.2)),col_[:3]+(0,));ImageDraw.Draw(T).text((40,int(h*S*1.6)),c,font=f,fill=col_,anchor='ls')
            T=T.resize((int(T.width*k),T.height)).rotate(-ang,resample=Image.BICUBIC)
            L.alpha_composite(T,(int(cx-T.width/2),int(y-h*S*1.6+off)))
        x+=w*k
b.save('fondo.png')
linea("SECRET DE L’",25,232,92,7,(238,112,8,255),(255,226,150,190))
linea("INSULINE",47,322,156,8,(255,255,255,255),(196,88,0,150))
b.alpha_composite(L.resize((480,268),Image.LANCZOS));b.save('logo.webp',quality=90)
p=Image.open('i7.webp').convert('RGBA').crop((0,0,700,583))
S=3;B=Image.new('RGBA',(700*S,583*S));d=ImageDraw.Draw(B)
sh=Image.new('RGBA',B.size);ImageDraw.Draw(sh).rounded_rectangle([18*S,496*S,274*S,590*S],46*S,fill=(90,50,10,90));B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
d=ImageDraw.Draw(B);d.rounded_rectangle([14*S,490*S,270*S,582*S],46*S,fill=(255,255,255,255))
f=lambda n,z:ImageFont.truetype(next(q for q in (os.path.expanduser('~/Library/Fonts/')+n,'/Library/Fonts/'+n) if os.path.exists(q)),z*S)
d.text((142*S,524*S),'Recette maison',font=f('Montserrat-ExtraBold.ttf',25),fill=(51,40,34),anchor='mm')
d.text((142*S,554*S),'3 INGRÉDIENTS',font=f('Montserrat-SemiBold.ttf',18),fill=(232,110,20),anchor='mm')
p.alpha_composite(B.resize((700,583),Image.LANCZOS));p.save('hero.webp',quality=86)
M=Image.new('RGB',(1300,720),'#FFF5EB');h=Image.open('hero.webp');M.paste(h,(0,0),h);l=Image.open('logo.webp');M.paste(l,(760,60),l);z=l.resize((197,110));M.paste(z,(860,420),z);q=Image.open('fondo.png');M.paste(q,(760,560-90),q);M.save('chk.jpg')
