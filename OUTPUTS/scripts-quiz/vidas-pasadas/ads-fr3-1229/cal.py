# Video 1: la calculadora. Todo en capas, 30 fps
import cv2,numpy as np,json,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=720,1280,30; J=json.load(open('wav/01.json')); w,t0=J['w'],J['t0']; T=J['d']+.35
def at(x,n=0):
    I=[i for i,a in enumerate(w) if a.lower().startswith(x)]; return t0[I[n]]
BK='/System/Library/Fonts/Supplemental/Baskerville.ttc'; HT='/System/Library/Fonts/Supplemental/Hoefler Text.ttc'; SN='/System/Library/Fonts/Supplemental/SnellRoundhand.ttc'; MO='/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts/Montserrat-ExtraBold.ttf'
_f={}
def F(p,s,i=0):
    if (p,s,i) not in _f: _f[(p,s,i)]=ImageFont.truetype(p,s,index=i)
    return _f[(p,s,i)]
INK=(44,28,18,255); CRE=(243,226,192,255)
ez=lambda x:(lambda x:1-(1-x)**3)(min(1,max(0,x))); io=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def layer(w_,h_): im=Image.new('RGBA',(w_,h_),(0,0,0,0)); return im,ImageDraw.Draw(im)
def arr(im): a=np.asarray(im).astype(np.float32); return a[...,[2,1,0]],a[...,3:]/255
def put(fr,L,cx,cy,sc=1.,al=1.,rot=0.):
    if al<=.003: return
    c,a=L; h,w_=a.shape[:2]; M=cv2.getRotationMatrix2D((w_/2,h/2),rot,sc); M[0,2]+=cx-w_/2; M[1,2]+=cy-h/2
    R=int(np.hypot(w_,h)*sc/2)+3; x0,x1=max(0,int(cx-min(R,w_*sc/2+abs(rot)*h/90+4))),min(W,int(cx+min(R,w_*sc/2+abs(rot)*h/90+4))); y0,y1=max(0,int(cy-min(R,h*sc/2+abs(rot)*w_/90+4))),min(H,int(cy+min(R,h*sc/2+abs(rot)*w_/90+4)))
    if x1<=x0 or y1<=y0: return
    M[0,2]-=x0; M[1,2]-=y0; s=(x1-x0,y1-y0); aa=cv2.warpAffine(a,M,s,flags=cv2.INTER_LINEAR); 
    pc=cv2.warpAffine(c*a,M,s,flags=cv2.INTER_LINEAR); aa=aa[...,None]*al
    fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-aa)+pc*al
def txt(s,f,col=INK,sp=0):
    b=f.getbbox(s); im,d=layer(b[2]-b[0]+24,b[3]-b[1]+24); d.text((12-b[0],12-b[1]),s,font=f,fill=col); return arr(im)
def pill(s,f,bg,fg,px=26,py=13,r=None,brd=None):
    b=f.getbbox(s); w_,h=b[2]-b[0]+2*px,b[3]-b[1]+2*py; im,d=layer((w_+8)*2,(h+8)*2); im2=im
    d.rounded_rectangle((8,8,2*w_+8,2*h+8),(r or h//2)*2,fill=bg,outline=brd,width=4 if brd else 0); im=im.resize((w_+8,h+8),Image.LANCZOS); ImageDraw.Draw(im).text((4+px-b[0],4+py-b[1]),s,font=f,fill=fg); return arr(im)
# retratos ovalados con marco
def oval(p,blur=0,w_=430,h=540):
    im=cv2.imread(p); im=cv2.resize(im,(w_,int(w_*im.shape[0]/im.shape[1]))); im=im[:h] if im.shape[0]>=h else cv2.resize(im,(w_,h)); h=im.shape[0]
    if blur: im=cv2.GaussianBlur(im,(0,0),blur)
    S=2; m=np.zeros((h*S+80*S,w_*S+80*S),np.uint8); c=((w_//2+40)*S,(h//2+40)*S); cv2.ellipse(m,c,(w_*S//2-4,h*S//2-4),0,0,360,255,-1,cv2.LINE_AA); m=cv2.resize(m,(w_+80,h+80),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    col=np.zeros((h+80,w_+80,3),np.float32); col[40:-40,40:-40]=im
    # viñeta interior
    y,x=np.mgrid[0:h+80,0:w_+80]; r=np.hypot((x-w_/2-40)/(w_/2),(y-h/2-40)/(h/2)); col*=np.clip(1.25-r**4*.62,.35,1)[...,None]
    ring=np.clip(1-abs(r-1.018)*(w_/2)/6.5,0,1)**.6; ring2=np.clip(1-abs(r-1.062)*(w_/2)/1.8,0,1); sh=np.exp(-((r-1.02)/.055)**2)*.42*(r>1)
    a=np.maximum(m,np.maximum(ring,ring2*.75)); shade=(.62+.38*np.sin(np.arctan2(y-h/2,x-w_/2)*2+1))[...,None]; R=np.maximum(ring,ring2)[...,None]
    col=col*(1-R)+np.array([72,128,176],np.float32)*(.55+.75*shade)*R; A=np.maximum(a,sh)[...,None].astype(np.float32); col=np.where(a[...,None]>.01,col*1.,np.array([14,20,28],np.float32)*np.ones_like(col)); return np.clip(col,0,255),A
print('capas',flush=True)
BL=[0,3,7,14,24]; P={k:[oval(f'v1/p_{k}.png',b) for b in BL] for k in('camille','michel','toi')}
def ret(fr,k,b,cx,cy,sc,al=1,rot=0):
    b=min(max(b,0),24); i=max(j for j in range(5) if BL[j]<=b); L=P[k]
    if i==4: put(fr,L[4],cx,cy,sc,al,rot); return
    u=(b-BL[i])/(BL[i+1]-BL[i]); q=(L[i][0]*(1-u)+L[i+1][0]*u,L[i][1]); put(fr,q,cx,cy,sc,al,rot)
bg0=cv2.imread('v1/perg.png').astype(np.float32); bg0=255*(np.clip(bg0*1.22/255,0,1)**.86)*np.array([.93,1,1.03],np.float32); bh,bw=bg0.shape[:2]
def fondo(t):
    s=1.02+.045*t/T; M=np.float32([[s,0,W/2-bw/2*s+6*math.sin(t*.35)],[0,s,H/2-bh/2*s+8*math.cos(t*.27)]]); return cv2.warpAffine(bg0,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*(1+.018*math.sin(t*7.3)+.014*math.sin(t*11.9))
TI=[txt('Qui étais-tu',F(BK,84,1) ),txt('dans une vie passée ?',F(BK,58,1))]
def campo(lbl,val,act,car):
    w_,h=560,104; S=2; im,d=layer(w_*S,h*S); d.rounded_rectangle((3,3,w_*S-4,h*S-4),36,fill=(252,241,217,235),outline=(120,72,34,255) if act else (120,90,60,150),width=7 if act else 3); im=im.resize((w_,h),Image.LANCZOS); d=ImageDraw.Draw(im); d.text((28,12),lbl,font=F(BK,24,0),fill=(120,88,58,255)); f=F(BK,44,1); d.text((28,40),val,font=f,fill=INK)
    if act and car: x=30+f.getlength(val); d.rectangle((x+3,46,x+6,90),fill=(120,72,34,255))
    return arr(im)
_c={}
def C(*a):
    if a not in _c: _c[a]=campo(*a)
    return _c[a]
EX=pill('EXEMPLE',F(MO,22),(120,52,30,255),CRE,20,11); BT=pill('FAIRE LE TEST',F(MO,44),(46,26,16,255),CRE,62,34,26,(176,128,72,255)); SUB=txt('Gratuit, moins de 2 minutes',F(BK,36,1)); TOI=pill('TOI',F(MO,24),(46,26,16,255),CRE,24,11); Q=txt('?',F(BK,230,1),(250,236,206,255))
IDC=txt('Camille, née le 14 mars',F(BK,40,0)); RC=txt('Guérisseuse',F(SN,104,1)); LC=txt('Bretagne',F(BK,42,1))
IDM=txt('Michel, né le 9 octobre',F(BK,40,0)); RM=txt('Horloger',F(SN,104,1)); LM=txt('Besançon',F(BK,42,1)); TT=txt('Ton portrait est prêt à 0 %',F(BK,1,0)) if 0 else None
# mano/toque
def anillo(fr,cx,cy,u):
    if 0<u<1: ov=fr.copy(); cv2.circle(ov,(int(cx),int(cy)),int(20+90*ez(u)),(200,232,250),6,cv2.LINE_AA); fr[:]=fr*(1-.8*(1-u))+ov*.8*(1-u)
rng=np.random.default_rng(1); DU=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(6,26),rng.uniform(.8,2.4),rng.uniform(0,6)) for _ in range(46)]
def polvo(fr,t):
    o=np.zeros((H//2,W//2),np.float32)
    for x,y,v,r,p in DU: X=(x+14*math.sin(t*.7+p))%W; Y=(y-v*t)%H; cv2.circle(o,(int(X*8),int(Y*8)),int(r*8),float(.35+.3*math.sin(t*2+p)),-1,cv2.LINE_AA,4)
    o=cv2.resize(cv2.GaussianBlur(o,(0,0),.9),(W,H)); fr+=o[...,None]*np.array([90,130,160],np.float32)
tq=at('regarde')-.05; tc=at('camille')-.12; tm=at('michel')-.12; te=at('et',2 if [a.lower() for a in w].count('et')>2 else 1); te=at('toi')-.55; tb=at('clique')-.1
tg=at('guérisseuse')-.15; tb1=at('bretagne')-.1; th=at('horloger')-.15; tz=at('besan')-.1; tf=at('flou')
print(dict(tq=tq,tc=tc,tg=tg,tm=tm,th=th,te=te,tf=tf,tb=tb,T=T))
NM,FE='Camille','14 / 03 / 1984'
def esc_form(fr,t,dy=0,al=1,t_ini=0):
    put(fr,TI[0],W/2,150+dy,1,al); put(fr,TI[1],W/2,235+dy,1,al)
def cuadro(t):
    fr=fondo(t); polvo(fr,t)
    if t<tc+.3:
        o=io((t-tc)/.28); al=1-o; ret(fr,'toi',24 if t<tq else 24-11*io((t-tq)/1.0),W/2,560-20*o,.98+.05*t/tc+.12*ez((t-tq)/1.2),al)
        esc_form(fr,t,0,al)
        n=int(max(0,(t-.12)/.085)); v=NM[:n]; m=int(max(0,(t-.98)/.062)); f=FE[:m]; a1=t<.9; car=int(t*4)%2==0
        put(fr,C('Prénom',v,a1,car),W/2,940,1,al); put(fr,C('Date de naissance',f,not a1 and t<2.3,car),W/2,1058,1,al)
        if t>tq+.35:
            for k in(1,): put(fr,Q,W/2,560,1+.05*math.sin(t*5),al*.9*io((t-tq-.35)/.3))
    for k,a,b,L,ts,tl in(('camille',tc,tm,(IDC,RC,LC),tg,tb1),('michel',tm,te,(IDM,RM,LM),th,tz)):
        if a<=t<b+.3:
            i=ez((t-a)/.45); o=io((t-b)/.28); al=min(1,(t-a)/.2)*(1-o); s=1 if k=='camille' else -1; x=W/2+s*(1-i)*260-s*o*160
            ret(fr,k,24*(1-io((t-a-.35)/(ts-a+.15))),x,490,1.12+.035*(t-a),al,s*(1-i)*4-s*.6); put(fr,EX,x,150,1,al); put(fr,L[0],x,866,1,al)
            u=ez((t-ts)/.35); put(fr,L[1],W/2-s*o*160,965,1.25-.25*u,al*min(1,max(0,(t-ts)/.15))); u=ez((t-tl)/.3); put(fr,L[2],W/2-s*o*160,1056+14*(1-u),1,al*u)
    if t>=te:
        i=ez((t-te)/.45); d=io((t-tb)/.5); y=500-60*d; sc=(1.2+.02*(t-te))*(.9+.1*i)*(1-.12*d)
        ret(fr,'toi',24-5*abs(math.sin((t-te)*1.9))*(1-d),W/2,y,sc,min(1,(t-te)/.2)); put(fr,Q,W/2,y-6,(1+.05*math.sin(t*4.2))*(1.5-.5*i),i*.95); put(fr,TOI,W/2,150-20*d,1,i)
        if t>tb:
            p=t-tb; put(fr,BT,W/2,1010+60*(1-ez(p/.4)),(1+.022*math.sin(p*5.6))*(1-.05*math.exp(-((p-1.15)/.09)**2)),ez(p/.3)); anillo(fr,W/2+70,1016,(p-1.15)/.5); anillo(fr,W/2+70,1016,(p-3.1)/.5); put(fr,SUB,W/2,1112,1,ez((p-.5)/.4))
    return np.clip(fr,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]!='R':
        q=[cv2.resize(cuadro(float(x)),(300,533)) for x in sys.argv[1:]]; cv2.imwrite('v1/chk.jpg',np.vstack([np.hstack(q[i:i+6]+[np.zeros_like(q[0])]*(6-len(q[i:i+6]))) for i in range(0,len(q),6)]))
    else:
        k=int(sys.argv[2]); n=round(T*FPS); a,b=n*k//5,n*(k+1)//5; cv2.setNumThreads(1)
        p=subprocess.Popen(['/Users/santiagoseara/bin/ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-threads','2','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-video_track_timescale','30000',f'v1/s{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print('seg',k,b-a)
