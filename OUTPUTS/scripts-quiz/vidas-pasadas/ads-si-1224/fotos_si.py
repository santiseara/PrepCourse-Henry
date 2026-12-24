import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
BC=[p for p in [os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts/BarlowCondensed-ExtraBold.ttf')]][0]
PT='/System/Library/Fonts/Supplemental/PTSerif.ttc'
def serif(s):
    for i in range(6):
        f=ImageFont.truetype(PT,s,index=i)
        if f.getname()==('PT Serif','Bold'): return f
    raise SystemExit('sin PT Serif Bold')
def borrar(g,box,claro,umb,dil=9,r=5):
    x0,y0,x1,y1=[int(v) for v in box]; z=g[y0:y1,x0:x1]; L=cv2.cvtColor(z,cv2.COLOR_BGR2GRAY)
    m=((L>umb) if claro else (L<umb)).astype(np.uint8); m=cv2.dilate(m,np.ones((dil,dil),np.uint8))
    M=np.zeros(g.shape[:2],np.uint8); M[y0:y1,x0:x1]=m; g[:]=cv2.inpaint(g,M,r,cv2.INPAINT_TELEA)
def texto(im,t,cx,cy,h,fnt,col,maxw,sx=1.0,izq=False):
    """cy = centro de la mayuscula; h = alto de mayuscula final"""
    f=fnt(200); b=f.getbbox('H'); cap=b[3]-b[1]; W=int(f.getlength(t))+80; c=Image.new('L',(W,420),0); ImageDraw.Draw(c).text((40,60),t,font=f,fill=255)
    k=h/cap; kx=k*sx; w=(W-80)*kx
    if w>maxw: kx*=maxw/w; 
    c=c.resize((max(1,int(W*kx)),int(420*k)),Image.LANCZOS); ym=(60+b[1]+cap/2)*k
    x=cx-40*kx if izq else cx-c.width/2
    im.paste(Image.new('RGB',c.size,col),(int(x),int(cy-ym)),c)
bar=lambda s:ImageFont.truetype(BC,s)
OUT='../../anuncios/'; D=os.path.expanduser('~/Desktop/Vidas Pasadas/')
# 1 diario
k=1024/757; g=cv2.imread(D+'checo/.taller/ads/fr/Foto 1.jpeg')
borrar(g,(30*k,15*k,728*k,182*k),False,140); borrar(g,(30*k,194*k,728*k,237*k),False,140,7); 
y0,y1,x0,x1=int(668*k),int(738*k),int(190*k),int(566*k); borrar(g,(x0,y0,x1,y1),True,120,9)
im=Image.fromarray(g[...,::-1]); C=(22,22,20)
texto(im,'Kdo si bila',36*k,62*k,62*k,bar,C,680*k,1,True); texto(im,'v preteklem življenju?',36*k,143*k,50*k,bar,C,680*k,1,True)
texto(im,'Izvedi, kdo si bila v drugem življenju',36*k,214*k,23*k,bar,C,680*k,1,True); texto(im,'NAREDI TEST',379*k,704*k,50*k,bar,(243,232,208),400*k)
im.save(OUT+'VP-SI-07 - Kdo si bila v preteklem življenju - dnevnik.jpg',quality=95)
# 2 meses
k=1113/757; o=757; X=lambda x:(x-o)*k
g=cv2.imread(D+'checo/.taller/ads/fr/Foto 2.jpeg'); borrar(g,(X(780),18*k,X(1345),72*k),False,150); borrar(g,(X(870),74*k,X(1255),154*k),False,150)
xs=[854,990,1129,1265]; ys=[182,356,520]
for y in ys:
    for x in xs: borrar(g,(X(x-36),(y-17)*k,X(x+36),(y+16)*k),False,88,7)
borrar(g,(X(905),680*k,X(1215),730*k),True,110); borrar(g,(X(1250),671*k,X(1318),712*k),False,150,7)
im=Image.fromarray(g[...,::-1]); C=(40,26,16)
texto(im,'V katerem mesecu si rojena?',X(1062),46*k,32*k,serif,C,540*k,.84); texto(im,'Izvedi, kdo si bila',X(1063),94*k,25*k,serif,C,360*k,.84); texto(im,'v preteklem življenju',X(1063),130*k,25*k,serif,C,360*k,.84)
for m,(x,y) in zip('JAN FEB MAR APR MAJ JUN JUL AVG SEP OKT NOV DEC'.split(),[(x,y) for y in ys for x in xs]): texto(im,m,X(x),y*k,20*k,serif,C,60*k,.84)
texto(im,'NAREDI TEST',X(1061),704*k,35*k,bar,(243,228,200),300*k); texto(im,'100 %',X(1284),681*k,13*k,serif,C,60*k,.9); texto(im,'BREZPLAČNO',X(1284),702*k,13*k,serif,C,64*k,.8)
im.save(OUT+'VP-SI-08 - V katerem mesecu si rojena - meseci.jpg',quality=95)
# 3 sepia
k=1120/757; o=1366; g=cv2.imread(D+'checo/.taller/ads/fr/Foto3.jpeg')
borrar(g,(X(1415),55*k,X(1940),194*k),False,105,11); borrar(g,(X(1490),196*k,X(1860),277*k),False,105,9); borrar(g,(X(1495),632*k,X(1850),690*k),True,110)
im=Image.fromarray(g[...,::-1]); C=(48,28,16)
texto(im,'Kdo si bila',X(1670),92*k,42*k,serif,C,500*k,.84); texto(im,'v preteklem življenju?',X(1673),157*k,38*k,serif,C,500*k,.84)
texto(im,'Izvedi, kdo si bila',X(1672),217*k,26*k,serif,C,370*k,.84); texto(im,'v drugem življenju',X(1672),256*k,26*k,serif,C,370*k,.84); texto(im,'NAREDI TEST',X(1671),658*k,41*k,bar,(240,220,185),350*k)
im.save(OUT+'VP-SI-09 - Kdo si bila v preteklem življenju - plakat.jpg',quality=95)
# 4 rueda
o=1971; g=cv2.imread(D+'checo/.taller/ads/fr/Foto 4.jpeg'); P=[(2273,205),(2372,232),(2444,300),(2483,415),(2465,519),(2380,624),(2273,653),(2169,621),(2082,519),(2062,415),(2100,300),(2174,232)]
borrar(g,(X(2015),50*k,X(2545),172*k),True,60,9)
for x,y in P: borrar(g,(X(x-36),(y-16)*k,X(x+36),(y+16)*k),True,150,7)
for x,y in [(2173,217),(2362,217),(2178,608)]: borrar(g,(X(x-13),(y-7)*k,X(x+13),(y+6)*k),True,75,5)
im=Image.fromarray(g[...,::-1]); C=(236,212,184)
texto(im,'Po mesecu rojstva:',X(2281),75*k,31*k,serif,C,515*k,.84); texto(im,'Kdo si bila?',X(2279),130*k,41*k,serif,C,400*k,.84)
for m,(x,y) in zip('JAN FEB MAR APR MAJ JUN JUL AVG SEP OKT NOV DEC'.split(),P): texto(im,m,X(x),y*k,21*k,serif,C,62*k,.84)
im.save(OUT+'VP-SI-10 - Po mesecu rojstva, kdo si bila - kolo.jpg',quality=95)
