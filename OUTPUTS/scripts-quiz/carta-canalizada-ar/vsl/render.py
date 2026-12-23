import cv2,numpy as np,json,sys,subprocess,os,math
from PIL import Image,ImageDraw,ImageFont
from guion import G
J=json.load(open('t.json')); seg=J['seg']; subs=J['subs']; FPS=30000/1001; DUR=float(open('dur.txt').read()); NF=int(DUR*FPS)
W,H=720,1280; OUT='partes'; os.makedirs(OUT,exist_ok=True)
# metraje limpio por tramo (segundos del original). Sin placas en portugués, sin personas a cámara, sin WhatsApp.
SRC={0:[(2.25,8.3)],1:[(8.6,17.1)],2:[(17.1,19.6)],3:[(20.5,21.8),(23.4,24.5),(25.0,27.8)],4:[(26.3,27.8),(31.0,33.9),(34.1,36.4)],5:[(36.4,37.8),(38.0,41.8),(42.0,44.7)],6:[(49.9,50.85)],7:[(51.1,53.8)],8:[(54.0,57.8)],
9:[(58.1,63.3)],10:[(64.6,68.6)],11:[(68.6,70.8)],12:[(71.1,74.8),(75.4,77.0)],13:[(77.0,79.6),(80.0,83.0),(84.0,86.6)],14:[(87.4,92.3)],15:[(93.5,95.3)],16:[(95.3,98.6),(99.0,99.7)],17:[(104.0,104.7),(105.0,108.6)],18:[(110.0,112.8)],19:[(113.0,113.7),(116.7,117.8)],
20:[(118.0,121.6)],21:[(122.0,126.0)],22:[(126.0,127.7)],23:[(128.0,133.6)],24:[(202.15,205.8)],25:[(140.1,143.7)],26:[(144.1,147.7)],27:[(151.9,153.8)],28:[(154.1,156.7),(157.1,157.8)],29:[(160.35,161.7)],30:[(162.1,164.0)],31:[(164.0,166.7)],32:[(167.1,169.3)],33:[(167.1,169.3)],34:[(167.1,169.3)],35:[(186.55,187.8)],
36:[(84.0,86.6)],37:[(122.7,127.7)],38:[(128.0,133.6)],39:[(224.7,230.7)],40:[(160.35,161.7)],41:[(154.1,156.7)],42:[(151.9,153.8)],43:[('sello',238.95,243.7)],44:[(244.6,246.7)],45:[(246.0,246.8)],46:[(247.1,250.8)],47:[(251.1,255.2)],48:[(256.6,257.6)],49:[(257.6,259.8)],50:[(261.0,262.8)],51:[(265.6,266.8)],52:[(273.6,274.7)],53:[(265.6,266.8)],54:[(265.6,266.8)],
55:[(280.0,283.8),(284.0,286.6)],56:[(289.7,291.8)],57:[(292.0,293.7)],58:[(298.25,300.7)],59:[(301.1,306.8)],60:[(309.0,312.6)],61:[(307.4,308.8)],62:[(314.0,315.0)],63:[(315.0,316.7)],64:[(319.5,320.5)],65:[(319.5,322.1)]}
# placas: tramo -> [(palabra disparadora, renglones[(texto,color,tamaño)], y)]
B='#ffffff'; V='#19e02a'; C='#45c8f5'; A='#ffd84a'
PL={0:[(None,[('TODAVÍA PENSÁS',B,58),('EN ÉL',C,66),('ANTES DE DORMIRTE…',B,54)],.42)],3:[('día',[('DÍA',B,80),('Y NOCHE',B,80)],.30)],4:[('nunca',[('«NUNCA MÁS»',B,72)],.28)],
6:[('¿Me',[('¿ME EXTRAÑARÁ?',B,56)],.26),('¿Tendrá',[('¿TENDRÁ A OTRA?',B,56)],.36),('¿Habré',[('¿HABRÉ SIDO',B,56),('UNA MÁS?',B,64)],.47)],7:[('Te',[('TE ENTIENDO.',B,84)],.45)],16:[('Carta',[('CARTA',B,88),('CANALIZADA',B,88)],.42)],
19:[('mirar',[('MIRÁ TU HISTORIA',B,56),('DE FRENTE',B,66)],.28)],24:[('lectura',[('UNA LECTURA DE',B,50),('TAROT',"#ff4a4a",92),('SOBRE TU CASO',B,54)],.42)],26:[('Sin',[('SIN FILTROS',B,56)],.20),('máscaras.',[('SIN MÁSCARAS',B,56)],.29),('orgullo.',[('SIN ORGULLO',B,56)],.38)],
28:[('Claridad.',[('CLARIDAD',B,76)],.48)],37:[('Cómo',[('TU NOMBRE',B,52)],.18),('llama',[('EL NOMBRE DE ÉL',B,52)],.255),('están',[('CÓMO ESTÁN HOY',B,52)],.33),('cuál',[('TU PREGUNTA',A,60)],.41)],38:[('muestra,',[('LO QUE MUESTRA',B,56)],.24),('esconde,',[('LO QUE ESCONDE',B,56)],.33),('viene',[('LO QUE VIENE',A,60)],.42)],41:[('instante,',[('AL INSTANTE',V,78)],.42)],
50:[('accesible,',[('UN VALOR',B,60),('ACCESIBLE',V,82)],.42)],51:[('diecisiete',[('$17.990',V,124)],.44)],52:[('momento,',[('ACCESO',B,70),('INMEDIATO',V,82)],.42)],53:[(None,[('$17.990',V,124)],.44)],54:[(None,[('$17.990',V,124)],.44)],56:[('Eso',[('PRECIO DE',B,58),('LANZAMIENTO',A,78)],.42)],57:[('dejes',[('NO LO DEJES',B,58),('PARA DESPUÉS',B,58)],.44)],62:[(None,[('HACELO',B,92),('AHORA',A,92)],.42)],65:[('botón',[('TOCÁ EL BOTÓN',B,66),('DE ACÁ ABAJO',V,74)],.44)]}
def font(sz,w=700):
    f=ImageFont.truetype('../cormorant.ttf',sz); f.set_variation_by_axes([w]); return f
SF=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Montserrat-SemiBold.ttf'),36)
def lay(dr):  # capa RGBA premultiplicada
    im=Image.new('RGBA',(W,H),(0,0,0,0)); dr(im); a=np.asarray(im).astype(np.float32); al=a[...,3:]/255; ys=np.where(al.max(axis=(1,2))>0)[0]; y0,y1=ys[0],ys[-1]+1; return y0,y1,a[y0:y1,:,2::-1]*al[y0:y1],al[y0:y1]
def sombra(im,fn,r=9,k=2):
    m=Image.new('L',(W,H),0); fn(ImageDraw.Draw(m),255); from PIL import ImageFilter
    m=m.filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,int(v*k))); im.paste((0,0,0,255),(0,0),m); 
def placa(L,y):
    def dr(im):
        hs=[int(s*1.02) for *_,s in L]; y0=int(H*y-sum(hs)/2); P=[]
        for (t,c,s),h in zip(L,hs): P.append((t,c,font(s),y0+h//2)); y0+=h
        def f(d,fill): [d.text((W/2,yy),t,font=ft,anchor='mm',fill=fill or c) for t,c,ft,yy in P]
        sombra(im,f,10,2.2); f(ImageDraw.Draw(im),None)
    return lay(dr)
def parte(t):
    if SF.getlength(t)<=600: return [t]
    w=t.split(); return min(([' '.join(w[:k]),' '.join(w[k:])] for k in range(1,len(w))),key=lambda x:abs(SF.getlength(x[0])-SF.getlength(x[1])))
def sub(t):
    L=parte(t)
    def dr(im):
        y=int(H*.735)-22*(len(L)-1)
        f=lambda d,fill:[d.text((W/2,y+44*i),x,font=SF,anchor='mm',fill=fill,stroke_width=2,stroke_fill=(0,0,0) if fill==(255,255,255) else fill) for i,x in enumerate(L)]
        sombra(im,f,7,1.8); f(ImageDraw.Draw(im),(255,255,255))
    return lay(dr)
def lista(k):
    I=[('1. TU CARTA CANALIZADA,','CON UN MENSAJE PROFUNDO'),('2. LA RESPUESTA DIRECTA','A TU PREGUNTA'),('3. UN CONSEJO EXTRA','PARA TUS PRÓXIMOS PASOS')]
    def dr(im):
        def f(d,fill):
            d.text((W/2,250),'VAS A RECIBIR:',font=font(64),anchor='mm',fill=fill or V)
            for i in range(k):
                for j in (0,1): d.text((W/2,390+i*150+j*52),I[i][j],font=font(46),anchor='mm',fill=fill or (A if i==k-1 else B))
        sombra(im,f,10,2.2); f(ImageDraw.Draw(im),None)
    return lay(dr)
def sello():
    def dr(im):
        S=3; q=Image.new('RGBA',(520*S,520*S),(0,0,0,0)); d=ImageDraw.Draw(q); c=260*S
        pts=[(c+(250 if i%2 else 232)*S*math.cos(i*math.pi/36),c+(250 if i%2 else 232)*S*math.sin(i*math.pi/36)) for i in range(72)]; d.polygon(pts,fill='#d79a2b')
        for r,col in ((222,'#5a3408'),(214,'#f0c45c'),(186,'#5a3408'),(180,'#e2ac3e')): d.ellipse([c-r*S,c-r*S,c+r*S,c+r*S],fill=col)
        for t,s,y in (('100 %',86,-88),('GARANTÍA',74,0),('DE DEVOLUCIÓN',38,66),('30 DÍAS',52,120)): d.text((c,c+y*S),t,font=font(s*S),anchor='mm',fill='#2a1602')
        q=q.resize((520,520),Image.LANCZOS); im.alpha_composite(q,(100,330))
    return lay(dr)
CLARO=((25,27.9),(75,79.7),(140,143.8),(154,156.9),(162,166.8),(261,263),(251,255.3),(247,250.9))
MK=np.zeros((150,404,1),np.float32); cv2.rectangle(MK,(50,10),(354,120),1,-1); MK=cv2.GaussianBlur(MK,(0,0),9)[...,None]
MW=np.zeros((150,404,1),np.float32); cv2.rectangle(MW,(0,10),(404,120),1,-1); MW=cv2.GaussianBlur(MW,(0,0),9)[...,None]
def limpiar(f,s=0):
    if any(a<=s<=b for a,b in CLARO):      # fondo claro: el trazo no se distingue, se desenfoca la franja
        b=f[462:612]; z=cv2.GaussianBlur(cv2.medianBlur(b,45),(0,0),9); f=f.copy(); M=MW if 140<=s<=143.8 else MK; f[462:612]=(b*(1-M)+z*M).astype(np.uint8); return f
    """borra el subtítulo portugués: trazos blancos en la franja; el resto lo toma por fila de texto"""
    Y0,Y1=462,612; b=f[Y0:Y1]; g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
    sat=b.max(2).astype(int)-b.min(2); m=((g>150)&(th>28)&(sat<75)).astype(np.uint8)*255; m[:,:22]=0; m[:,-22:]=0
    n,l,s,c=cv2.connectedComponentsWithStats(m,connectivity=8); ok=[i for i in range(1,n) if s[i][3]<=30 and s[i][2]<=70 and 3<=s[i][4]<=450]
    if sum(s[i][4] for i in ok)<50: return f
    k=np.isin(l,ok).astype(np.uint8)*255; k=cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); r=cv2.inpaint(b,k,5,cv2.INPAINT_TELEA); bl=cv2.GaussianBlur(r,(0,0),3)
    a=cv2.GaussianBlur(k.astype(np.float32)/255,(0,0),1.5)[...,None]; a=np.minimum(1,a*1.4); f=f.copy(); f[Y0:Y1]=(b*(1-a)+bl*a).astype(np.uint8); return f
def plan():
    st=[0]+[s[0]-.12 for s in seg[1:]]+[DUR]; P=[]
    for i in range(len(G)):
        a,b=round(st[i]*FPS),round(st[i+1]*FPS); R=SRC[i]; tot=sum(r[-1]-r[-2] for r in R); d=(b-a)/FPS
        for n in range(a,b):
            u=(n-a)/FPS
            k=d/tot
            if k<=1.7 or len(R)>1: x=u/max(k,1) if k<=1.7 else u/k
            else:                          # poco metraje: ida y vuelta suave a 0,75x
                x=(u*.75)%(2*tot); x=x if x<tot else 2*tot-x
            for r in R:
                L=r[-1]-r[-2]
                if x<=L or r is R[-1]: s=r[-2]+min(x,L-.04); break
                x-=L
            P.append((i,s))
    return P[:NF]+[P[-1]]*max(0,NF-len(P))
def main(k,n):
    P=plan(); a,b=NF*k//n,NF*(k+1)//n; cap=cv2.VideoCapture('orig.mp4'); pos=-1; fr=None; cache={}
    def lee(s):
        nonlocal pos,fr
        t=round(s*FPS)
        if t in cache: return cache[t]
        if t<=pos or t-pos>90: cap.set(cv2.CAP_PROP_POS_FRAMES,t); ok,fr=cap.read(); pos=t
        while pos<t: ok,q=cap.read(); fr=q if ok else fr; pos+=1
        z=cv2.resize(limpiar(fr,s),(W,1283),interpolation=cv2.INTER_CUBIC)[1:1281]
        if len(cache)>150: cache.pop(next(iter(cache)))
        cache[t]=z; return z
    w=json.load(open('w.json')); ev=[]
    from tiempos import S,T
    for i,L in PL.items():
        e=seg[i+1][0]-.15 if i+1<len(seg) else DUR
        if i==0: e=2.6
        for key,l,y in L:
            s=seg[i][0]
            if key: s=[T[j][0] for j in range(len(S)) if S[j][0]==i and S[j][1]==key]; assert s,(i,key); s=s[0]
            ev.append((s-.05,e if i in (0,6,26,37,38,51,53,54,65) else min(e,s+(3.6 if i==24 else 2.5)),placa(l,y)))
    for j,i in enumerate((33,34,35)): ev.append((seg[i][0]-.05,seg[i+1][0]-.12,lista(j+1)))
    ev.append((seg[43][0]-.1,seg[44][0]-.12,sello())); sb=[(s,e,sub(t)) for s,e,t in subs]
    p=subprocess.Popen([os.path.expanduser('~/bin/ffmpeg'),'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30000/1001','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'{OUT}/{k}.mp4'],stdin=subprocess.PIPE)
    for n_ in range(a,b):
        t=n_/FPS; i,s=P[n_]; f=lee(s)
        if i==43: f=cv2.GaussianBlur(f,(0,0),38)      # tapa el sello en portugués
        f=f.astype(np.float32)
        for (s0,e0,(y0,y1,c,al)) in ev+sb:
            if s0<=t<e0: q=1 if (s0,e0) in SBK else min(1,(t-s0)/.2,(e0-t)/.12+.05); f[y0:y1]=f[y0:y1]*(1-al*q)+c*q
        p.stdin.write(f.clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print(k,'listo',b-a)
SBK={(s,e) for s,e,_ in subs}
if __name__=='__main__': cv2.setNumThreads(1); main(int(sys.argv[1]),int(sys.argv[2]))
