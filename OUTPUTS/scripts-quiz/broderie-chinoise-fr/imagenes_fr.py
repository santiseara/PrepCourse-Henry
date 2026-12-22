"""Pasa al francés las 4 imágenes con texto quemado. Uso: python3 imagenes_fr.py <carpeta original> <carpeta fuentes> <salida>"""
import sys,glob,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
O,F,S=sys.argv[1:4]; os.makedirs(S,exist_ok=True)
src=lambda n:Image.open(glob.glob(f'{O}/**/{n}*',recursive=True)[0])
def var(f,size,**ax):
    t=ImageFont.truetype(f'{F}/{f}.ttf',size); vals=[]
    for a in t.get_variation_axes():
        n=a['name'].decode() if isinstance(a['name'],bytes) else a['name']; vals.append(ax.get(n,a['default']))
    t.set_variation_by_axes(vals); return t
def sf(size,w=400):
    t=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',size,index=1 if w>500 else 0); return t
# ---- portada
im=src('luana-bordado-retrato').convert('RGB'); a=np.asarray(im).astype(float)
x0,y0,x1,y1=30,40,810,245
reg=a[y0:y1,x0:x1]; k=np.linspace(0,1,y1-y0)[:,None,None]
top=a[y0-12:y0,x0:x1].mean(0); bot=a[y1:y1+10,x0:x1].mean(0)
ker=np.ones(25)/25
sm=lambda r:np.stack([np.convolve(np.pad(r[:,c],12,'edge'),ker,'valid') for c in range(3)],1)
fill=sm(top)[None]*(1-k)+sm(bot)[None]*k
mask=Image.fromarray(((reg.mean(2)<fill.mean(2)-14)*255).astype('uint8')).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2))
m=np.asarray(mask)[:,:,None]/255
fill+=np.random.default_rng(1).normal(0,1.2,fill.shape[:2])[:,:,None]
a[y0:y1,x0:x1]=reg*(1-m)+fill*m
im=Image.fromarray(a.clip(0,255).astype('uint8')); d=ImageDraw.Draw(im); INK=(46,10,6)
s=130
while True:
    f=var('Fraunces',s,Weight=700,**{'Optical Size':100})
    if d.textlength('Broderie Chinoise',f)<=790: break
    s-=1
d.text((50,160),'Broderie Chinoise',INK,f,anchor='ls'); d.text((52,230),'avec Luana Moretti',INK,var('Jakarta',50,Weight=700),anchor='ls')
im.save(f'{S}/hero.png')
# ---- chats (a 2x)
c=src('relatos-alunas').convert('RGB'); c=c.resize((c.width*2,c.height*2),Image.LANCZOS); d=ImageDraw.Draw(c)
EM=ImageFont.truetype('/System/Library/Fonts/Apple Color Emoji.ttc',160)
def emo(ch,x,y,px):
    t=Image.new('RGBA',(200,200),(0,0,0,0)); ImageDraw.Draw(t).text((0,0),ch,font=EM,embedded_color=True); t=t.crop(t.getbbox()).resize((px,px),Image.LANCZOS); c.paste(t,(int(x),int(y)),t)
W,G,TX,GR=(255,255,255),(217,253,211),(17,27,33),(125,133,138)
def bub(x0,y0,x1,y1,lines,time,col=W,em=None,tick=False,fs=17):
    x0,y0,x1,y1=[v*2 for v in(x0,y0,x1,y1)]
    d.rounded_rectangle((x0,y0+2,x1,y1+2),20,fill=(214,208,198)); d.rounded_rectangle((x0,y0,x1,y1),20,fill=col)
    f=sf(fs*2); y=y0+12
    for l in lines: d.text((x0+17,y+30),l,TX,f,anchor='ls'); w=d.textlength(l,f); y+=41
    if em:
        for i,ch in enumerate(em): emo(ch,x0+22+w+i*38,y-39,35)
    t=sf(24); tx=x1-(56 if tick else 14); d.text((tx,y1-11),time,GR,t,anchor='rs')
    assert x0+17+max(d.textlength(l,f) for l in lines)<=x1-8,lines
    if tick:
        for o in(0,10): d.line([(tx+8+o,y1-20),(tx+14+o,y1-13),(tx+27+o,y1-29)],fill=(80,170,150),width=3)
def name(x,xe,t):
    d.rectangle((x*2,104,xe*2,152),fill=c.getpixel((x*2-3,96))); d.text((x*2,142),t,(10,10,10),sf(34,700),anchor='ls')
name(110,300,'Monica Nogueira - Groupe 18'.replace('Groupe','Gr.')); name(482,672,'Silmara Menezes - Gr. 18')
bub(15,91,192,122,['Coucou Luana !'],'15:25')
bub(15,124,274,194,['J’adoooore l’application, cette','méthode avec les modèles rend','tout bien plus facile !!'],'15:28')
bub(15,483,338,514,['J’ai fait ceux-là, déjà tous vendus !'],'15:28')
bub(15,517,320,578,['Sérieux, je n’en reviens pas d’avoir','tout vendu d’un coup !!!!!!'],'15:29',em='🙏🙏')
bub(89,588,355,658,['Ça fait tellement plaisir, Monica,','si tu as besoin d’aide, je suis','là'],'15:30',G,em=['❤️','❤️'],tick=True)
bub(387,95,622,126,['Coucou Luana, ça va ?'],'18:10')
bub(387,129,662,197,['Je voulais te dire MERCIIIIIII, j’ai','fait ma première pièce, elle est trop','belle ! J’en fais d’autres !!'],'18:11',fs=16)
bub(387,481,668,582,['J’ai suivi ton pas à pas avec les','modèles, super facile, je l’ai postée','sur Instagram et devine ?? on me','passe déjà commande !!'],'18:14',fs=16)
d.rectangle((796,1292,940,1326),fill=W); d.text((800,1318),'Transcrire',(27,140,100),sf(24),anchor='ls')
bub(475,680,732,731,['Merveilleuuux Silmaraaaaa, si','besoin, compte sur moi'],'18:18',G,em='💖',tick=True,fs=16)
c.save(f'{S}/chats.png')
# ---- garantía (2x)
g=src('garantia-oferta').convert('RGBA'); g=g.resize((1000,300),Image.LANCZOS); b=Image.new('RGBA',g.size,'white'); b.alpha_composite(g); g=b.convert('RGB'); d=ImageDraw.Draw(g)
d.rectangle((306,0,1000,300),fill='white')
def fit(t,x,y,wmax,size,w,col,dr=None):
    dr=dr or d
    while dr.textlength(t,var('Montserrat',size,Weight=w))>wmax: size-=1
    dr.text((x,y),t,col,var('Montserrat',size,Weight=w),anchor='ls')
fit('GARANTIE 7 JOURS',316,84,650,68,900,(214,0,0)); fit('ESSAIE SANS ENGAGEMENT !',316,134,650,48,800,(10,10,10))
fit('ON TE REMBOURSE LA TOTALITÉ',316,218,540,32,800,(10,10,10)); fit('DIRECTEMENT SUR TA CARTE !',316,250,540,32,800,(10,10,10))
card=src('garantia-oferta').convert('RGBA').crop((448,96,494,124)).resize((92,56),Image.LANCZOS); g.paste(card,(884,194),card)
# medalla
z=np.asarray(g).astype(float).copy(); L,R=114,186
z[153:176,L:R]=z[153:176,L-6:L-1].mean(1)[:,None]*(1-np.linspace(0,1,R-L)[None,:,None])+z[153:176,R+1:R+6].mean(1)[:,None]*np.linspace(0,1,R-L)[None,:,None]
g=Image.fromarray(z.astype('uint8')); d=ImageDraw.Draw(g)
d.text((150,165),'JOURS',(20,14,6),ImageFont.truetype('/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf',26),anchor='mm')
e=Image.new('L',(120,120),0); ImageDraw.Draw(e).text((60,60),'E',255,sf(80,700),anchor='mm'); e=e.rotate(-72,resample=Image.BICUBIC).resize((30,30),Image.LANCZOS)
d.ellipse((220,121,240,142),fill=(30,23,17)); g.paste((214,168,84),(214,116),e)
g.save(f'{S}/garantia.png')
# ---- seguridad (2x)
s0=src('seguranca-oferta').convert('RGBA'); b=Image.new('RGBA',s0.size,'white'); b.alpha_composite(s0); s0=b.convert('RGB').resize((1400,200),Image.LANCZOS)
q=Image.new('RGB',(1400,200),'white'); q.paste(s0.crop((0,0,238,200)),(0,0)); q.paste(s0.crop((612,0,836,200)),(672,0))
d=ImageDraw.Draw(q); d.text((250,82),'ACHAT 100 %',(60,60,60),var('Montserrat',46,Weight=500),anchor='ls'); fit('SÉCURISÉ',248,164,410,82,800,(40,40,40),d)
for box,x in(((836,6,990,96),910),((1026,6,1166,96),1078),((1050,100,1144,186),1242)):
    p=s0.crop(box); q.paste(p,(x,100-p.height//2))
q.save(f'{S}/seguridad.png')
