# VSL Pilates con Maria AR. uso: python3 vsl.py [desde hasta] | LISTA=1
import os,sys,re,json,subprocess
DE=float(sys.argv[1]) if len(sys.argv)>1 else 0;HA=float(sys.argv[2]) if len(sys.argv)>2 else 1e9
src=open('ad.py').read();sys.argv=['ad.py','PM01']
exec(src[:src.index("# ---------- historia actuada")])
def tomar(n):
    i=src.index('def '+n+'(');m=re.search(r'\n(?=\S)',src[i:]);return src[i:i+m.start()+1]
for n in('caja','contorno','leer','llena','zoom','fit'): exec(tomar(n))
FT={'A':os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf'),'B':os.path.expanduser('~/Library/Fonts/Montserrat-SemiBold.ttf')};ft=lambda n,s:ImageFont.truetype(FT[n],s)
WH,YE,BK,GR_=(255,255,255),(255,184,28),(0,0,0),(46,204,113);AZ=(20,41,94)
VR=1.06;PV=json.load(open('pl/vsl.json'));L=B['VSL']['L']
LT=[];t=.25;au=[np.zeros(int(.25*48000),np.float32)];SUB=[]
for i,l in enumerate(L):
    k,q=IX[('VSL',i)];s0,s1,pal=linea(k,q);y=borde(tempo(VA[k][int(s0*24000):int(s1*24000)].copy(),VR));g=np.zeros(int((.18 if i in(12,22,38,42,55,62,67) else .05)*48000),np.float32);au+=[y,g]
    LT.append([t,t+(len(y)+len(g))/48000,k,s0]);SUB+=[(t+(a-s0)/VR,t+(z-s0)/VR,w,i) for w,a,z in pal];t+=(len(y)+len(g))/48000
TOT=t+1.2;aud=np.concatenate(au+[np.zeros(int(1.2*48000),np.float32)])
# plan por frase: X = Maestra Caro; numero = toma del original; nombre = pantalla propia
PLAN={2:['X','X',3],3:['X',5,6],4:['X',8,'X'],6:['X',12,13],7:['X',15],8:['X',20,'X'],11:['X',26],12:[28,'X'],14:['X',32],15:[32,'X',34],19:[39,40,41,42],23:['X',48],24:[50],25:['X',52,'X'],28:[57,'X'],29:[5,60],30:['X',3],33:['X','acc'],36:['home','X',8],37:['play','orac'],38:['orac','comi','graf','X'],39:[12,'X','X',13],40:[91,'X'],41:['X','X',95],42:[94,146],45:['X','home'],46:['X',8,3],47:['play'],48:['listo','X'],49:['lista'],50:['comi','graf','X'],51:['X','reg0','reg1','reg2'],53:['X',140,142],54:['X',146,147],55:['X',152,'X'],57:[156],67:[174],73:['cal','X']}
SEG=[]
for i,(a,b,k,s) in enumerate(LT):
    p=PLAN.get(i,['X']);d=(b-a)/len(p)
    for q,z in enumerate(p):
        if SEG and SEG[-1][2]==z and z!='X' and not isinstance(z,int): SEG[-1][1]=a+(q+1)*d;continue
        SEG.append([a+q*d,a+(q+1)*d,z,i])
SEG[-1][1]=TOT
inicio=lambda i:LT[i][0]
OF=next(s[0] for s in SUB if s[3]==65 and N(s[2])[:1]==['diecisiete'])
if os.environ.get('LISTA'):
    print('dura',round(TOT,1),'precio en',round(OF,1),'tomas',len(SEG));print([(i,round(inicio(i),1)) for i in(33,45,53,56,65,74)]);sys.exit()
os.makedirs('out/v',exist_ok=True);NOM=f'out/v/VSL_{int(DE)}' if HA<1e8 else 'out/v/VSL'
if DE==0 and not os.environ.get("MITAD"):
    (aud*.9).astype(np.float32).tofile('out/v/a.f32');subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i','out/v/a.f32','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','out/v/voz.wav'],check=True);os.remove('out/v/a.f32')
def leerv(i,n,D):
    a,b=PV[i][0]+.07,PV[i][1]-.07
    if i==156: b=PV[162][1]-.1
    sp=min(1.3,max(.55,(b-a)/D));v=leer('vsl_orig.mp4',a,min(n,max(2,int((b-a)/sp*F))),sp,ex=',crop=iw*0.94:ih*0.94:iw*0.05:0');v=llena(v,n).copy()
    if i==156:   # el corte del tachado entra al final: no se usa
        pass
    y0,y1=(690,985);CH=i in(140,142,146,147,152)
    for k in range(len(v)):
        z=v[k,y0:y1];a_=z.astype(np.int16);mx,mi=a_.max(2),a_.min(2);osc=(mx<75).astype(np.uint8)
        bl=((mi>205)|((a_[...,0]>190)&(a_[...,1]>120)&(a_[...,1]<215)&(a_[...,2]<100))|(CH&(a_[...,1]>140)&(a_[...,0]<100)&(a_[...,2]<160)))
        m=(bl&(cv2.dilate(osc,np.ones((11,11),np.uint8))>0)).astype(np.uint8)
        if not CH: m[:180]=0
        m[105:180]=0;q,la,st,_=cv2.connectedComponentsWithStats(m);ok=np.zeros_like(m)
        for j in range(1,q):
            x,y,w,h,ar=st[j]
            if 5<=w<=70 and 9<=h<=62 and ar>30: ok[la==j]=1
        ok=cv2.dilate(ok,np.ones((29,23),np.uint8))
        if ok.any():
            e=cv2.resize(z,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);r=cv2.resize(cv2.inpaint(e,cv2.resize(ok,(e.shape[1],e.shape[0]),interpolation=cv2.INTER_NEAREST),4,cv2.INPAINT_TELEA),(z.shape[1],z.shape[0]));s=cv2.GaussianBlur(ok.astype(np.float32),(11,11),0)[...,None];v[k,y0:y1]=(z*(1-s)+r*s).astype(np.uint8)
    return v
IM={n:np.asarray(Image.open(f'app/{n}.png').convert('RGB')) for n in('home','orac','comi','listo','graf','cal','acc','play','lista')};NAV=np.asarray(Image.open('app/nav.png').convert('RGB'))
_r=Image.open('img/regalos.png').convert('RGB');_e=_r.size[0]/400
for n,(x0,x1) in enumerate(((4,140),(134,266),(258,396))):
    c=_r.crop((int(x0*_e),int(92*_e),int(x1*_e),int(322*_e)));f=_r.resize((1280,1280)).crop((280,0,1000,1280)).filter(ImageFilter.GaussianBlur(34));w=600;h=int(c.size[1]*w/c.size[0]);f.paste(c.resize((w,h),Image.LANCZOS),(60,max(20,(1060-h)//2)));IM[f'reg{n}']=np.asarray(f)
def pant(z,n,D):
    im=IM[z];o=[]
    for k in range(n):
        if im.shape[0]>1290: u=min(1,max(0,(k/F-.5)/max(.6,D-.7)));u=u*u*(3-2*u);y=int(u*min(im.shape[0]-1280,D*330));q=im[y:y+H].copy();q[-124:]=NAV
        else:
            q=im.copy()
            if z[:3] in('reg','acc'): e=1+.035*k/max(1,n);w_,h_=int(W/e),int(H/e);q=cv2.resize(im[(H-h_)//2:(H-h_)//2+h_,(W-w_)//2:(W-w_)//2+w_],(W,H))
        o.append(q)
    return np.stack(o)
def av(t,n):
    o=[];k=0
    while k<n:
        tt=t+k/F;q=max([j for j,l in enumerate(LT) if l[0]<=tt+1e-6] or [0]);l=LT[q];m=min(n-k,max(1,int(np.ceil((l[1]-tt)*F-1e-6)))) if q<len(LT)-1 else n-k
        o.append(llena(leer(f'av/{l[2]}.mp4',l[3]/VR+(tt-l[0])+.8,m),m));k+=m
    return np.concatenate(o)
# ---------- textos
GR=[];c=[]
for i,s in enumerate(SUB):
    c.append(s);nx=SUB[i+1] if i+1<len(SUB) else None
    if not nx or nx[3]!=s[3] or re.search(r'[.?!:;,]»?$',s[2]) or len(c)>=4 or sum(len(z[2])+1 for z in c)+len(nx[2])>22: GR.append((c[0][0],c[-1][1],[z[2] for z in c],[z[0] for z in c]));c=[]
def subt(im,g,t,Y=922,cj=False):
    d=ImageDraw.Draw(im);tx=' '.join(g[2]);f=fit('A',tx,660,46);w=f.getlength(tx);x=360-w/2;ac=max(j for j,s in enumerate(g[3]) if s<=t+.06) if g[3][0]<=t+.06 else 0
    if cj: w=f.getlength(' '.join(g[2]));q=Image.new('RGBA',(int(w)+56,84),(0,0,0,0));ImageDraw.Draw(q).rounded_rectangle((0,0,int(w)+55,83),20,fill=(12,28,72,236));im.paste(q,(int(360-w/2)-28,Y-42),q);d=ImageDraw.Draw(im)
    for j,p in enumerate(g[2]): contorno(d,x,Y,p,f,YE if j==ac else WH,6);x+=f.getlength(p+' ')
ITEM=[(57,'33 clases de pilates','$235.000'),(58,'Rosario guiado + 33 oraciones','$93.000'),(59,'Plan de alimentación','$69.000'),(60,'Ayuda por chat','$46.000'),(61,'3 regalos','$28.000'),(62,'TOTAL','$471.000')]
TI=[inicio(k) for k,_,_ in ITEM]
def pal(i,w): return next((s[0] for s in SUB if s[3]==i and N(s[2]) and N(s[2])[0].startswith(w)),inicio(i))
T1=[inicio(63),pal(64,'doscientos'),pal(64,'ciento'),pal(64,'cuarenta')]
def rot(im,t,z,i):
    d=ImageDraw.Draw(im)
    def chip(tx,y,c): f=fit('A',tx,620,50);contorno(d,360-f.getlength(tx)/2,y,tx,f,c,7)
    if i==51 and z=='X': chip('3 REGALOS',745,GR_)
    if i==53: chip('SEMANA 1',745,GR_)
    if i==54: chip('SEMANA 2',745,GR_)
    if i==55 and t>pal(55,'treinta'): chip('DÍA 33',745,YE)
    if i==65 and 0: pass
    if 57<=i<=62 and z=='X':
        n=sum(x<=t+.05 for x in TI);n=max(1,n);h=92+n*58;y=790-0*n;d.rounded_rectangle((40,y,680,y+h-14),22,fill=WH,outline=(217,169,62),width=3);d.text((68,y+38),'QUÉ RECIBÍS',font=ft('A',28),fill=AZ,anchor='lm')
        for j,(_,a,b) in enumerate(ITEM[:n]):
            u=j==5;yy=y+90+j*56;c_=(190,30,30) if u else (30,40,70);d.text((68,yy),a,font=ft('A' if u else 'B',26),fill=c_,anchor='lm');d.text((652,yy),b,font=ft('A',28),fill=c_,anchor='rm')
    if i in(63,64):
        q=Image.new('RGBA',(W,370),(10,30,80,240));im.paste(q,(0,910),q);d=ImageDraw.Draw(im);n=sum(x<=t+.05 for x in T1);V=['$471.000','$235.000','$140.000','$46.000']
        for j in range(max(1,n)):
            f=ft('A',50);y=960+j*68;d.text((360,y),V[j],font=f,fill=WH,anchor='mm')
            if j<n-1 or (j==0 and i==63 and t>pal(63,'cobrar')) or (j==3 and t>T1[3]+.7): w=f.getlength(V[j])/2+14;d.line((360-w,y+10,360+w,y-10),fill=(230,40,40),width=8)
    if i in(65,66) and t>=OF-.1:
        q=Image.new('RGBA',(W,330),(10,30,80,240));im.paste(q,(0,930),q);d=ImageDraw.Draw(im);d.text((360,985),'ACCESO COMPLETO POR SÓLO',font=ft('A',32),fill=WH,anchor='mm');d.text((360,1080),'$17.990',font=ft('A',112),fill=YE,anchor='mm');d.text((360,1178),'Un solo pago · Tuyo para siempre',font=ft('B',30),fill=WH,anchor='mm')
    if i in(69,70):
        d.rounded_rectangle((110,945,610,1065),24,fill=AZ,outline=(217,169,62),width=5);d.text((360,985),'GARANTÍA DE 30 DÍAS',font=fit('A','GARANTÍA DE 30 DÍAS',450,36),fill=YE,anchor='mm');d.text((360,1032),'Te devuelvo hasta el último peso' if i==70 else 'Probalo tranquila',font=ft('B',26),fill=WH,anchor='mm')
    if i>=74:
        o=int(10*np.sin(t*7));d.rounded_rectangle((60,960,660,1050),45,fill=YE,outline=BK,width=5);d.text((360,1005),'TOCÁ EL BOTÓN DE ABAJO',font=fit('A','TOCÁ EL BOTÓN DE ABAJO',540,40),fill=BK,anchor='mm');d.polygon([(320,1090+o),(400,1090+o),(360,1160+o)],fill=WH,outline=BK)
if os.environ.get('MITAD'):
    q_=SEG[len(SEG)*int(os.environ['MITAD'])//3][0] if os.environ['MITAD']!='0' else 0;j_=int(os.environ['MITAD'])+1;DE=q_;HA=SEG[len(SEG)*j_//3][0] if j_<3 else 1e9;NOM=f'out/v/P{j_}';print(DE,HA,flush=True)
wr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','h264_videotoolbox','-allow_sw','1','-b:v','3500k','-pix_fmt','yuv420p',NOM+'.mp4'],stdin=subprocess.PIPE)
na=0;TR=[]
for a,b,z,i in SEG:
    if z=='X': na+=1
    if b<=DE or a>=HA: continue
    f0,f1=round(a*F),round(b*F);n=f1-f0;p=0
    while p<n:
        m=min(n-p,240);t0=(f0+p)/F
        if z=='X': V=zoom(av(t0,m),[1,1.12,1.05,1.18][na%4],.2)
        elif isinstance(z,int): V=leerv(z,n,n/F)[p:p+m] if p==0 or n<=240 else V2[p:p+m]
        else: V=pant(z,n,n/F)[p:p+m]
        if isinstance(z,int) and p==0 and n>240: V2=leerv(z,n,n/F)
        for k in range(m):
            t=(f0+p+k)/F;im=Image.fromarray(V[k].copy());ii=max([j for j,l in enumerate(LT) if l[0]<=t+1e-6] or [0]);rot(im,t,z,ii);g=next((g for g in reversed(GR) if g[0]-.04<=t),None)
            if g and t<=g[1]+.35: subt(im,g,t,725 if 57<=ii<=62 and z=='X' else 858 if ii in(63,64) else 922,isinstance(z,str) and z!='X')
            wr.stdin.write(im.tobytes())
        p+=m
wr.stdin.close();wr.wait();print('listo',NOM,flush=True)
