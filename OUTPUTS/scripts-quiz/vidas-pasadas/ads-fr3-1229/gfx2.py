# gráficas de la segunda mitad: dia, g1..g3, n1..n3, carta1/carta2, vis (imagen doble)
import sys; A_=sys.argv[1]; sys.argv=['gfx.py','nada']; exec(open('gfx.py').read())
def JJ(v): return json.load(open(f'wav/{v}.json'))
def T_(v,x,n=0): j=JJ(v); return [z for q,z in zip(j['w'],j['t0']) if q.lower().startswith(x)][n]
def dia(t):
    fr=fondo(t); polvo(fr,t); s=T_('08','additionne'); f=ez((t-s)/.45); r=T_('08',"qu'un")-.12; e=ez((t-r)/.3)
    put(fr,Tit,W/2,235,1,ez(t/.3)); put(fr,med('2',0) if 0 else D2,W/2-(92+53*f),520,1.05-.32*f,1-.55*e); put(fr,D3,W/2+(92+53*f),520,1.05-.32*f,1-.55*e); put(fr,Pl,W/2,525,.9,f*(1-.55*e))
    put(fr,Fl,W/2,675,1,e); put(fr,M5,W/2,850,(1.55-.35*e)*(1+.02*math.sin(t*5)),e); return np.clip(fr,0,255).astype(np.uint8)
if A_=='dia': Tit=txt('Ton jour de naissance',F(BK,54,1)); D2,D3=(txt(c,F(BO,330,2)) for c in '23'); Pl=txt('+',F(BO,130,2)); Fl=txt('=',F(BO,110,2)); M5=med('5',1); rend(dia,6.5,'gfx/dia.mp4')
if A_ in('g1','g2','g3'):
    k=int(A_[1])-1; ns=('148','269','357')[k]; w0=(('un',),('deux',),('trois',))[k][0]; t0_=T_('08',w0); pal=('Bâtir','Prendre soin','Chercher')[k]; tp=T_('08',('bâtir','prendre','chercher')[k])-t0_; ts=[T_('08',x)-t0_ for x in (('un','quatre','huit'),('deux','six','neuf'),('trois','cinq','sept'))[k]]
    M_=[med(c,1) for c in ns]; B_=pill(pal,F(SN,84,1),(46,26,16,225),CRE,40,20,30,(190,140,80,255))
    rend(rgba(lambda fr,t:([put(fr,M_[i],W/2+(i-1)*172,120,.76+.35*(1-ez((t-ts[i]+.05)/.3)),ez((t-ts[i]+.05)/.15)) for i in range(3)],put(fr,B_,W/2,985,1.2-.2*ez((t-tp+.05)/.3),ez((t-tp+.05)/.2)))),3.2,f'gfx/{A_}.mov',True)
if A_ in('n1','n2','n3'):
    M_=med(A_[1],1); rend(rgba(lambda fr,t:put(fr,M_,125,165,.95+.5*(1-ez(t/.3)),ez(t/.12))),3,f'gfx/{A_}.mov',True)
if A_ in('carta1','carta2'):
    def tb_(q,f):
        im,d=layer(int(f.getlength(q))+60,260); d.text((30,170),q,font=f,fill=INK,anchor='ls'); return arr(im)
    j=JJ('10'); i0=j['w'].index('Si' if A_=='carta1' else "J'ai"); LI=([['Si','tu','lis'],['ces','mots,'],["c'est",'que'],['tu','es'],['revenue.']] if A_=='carta1' else [["J'ai",'laissé'],['une','chose'],['sans','la','finir.'],['Ne','la','porte'],['pas','à','ma'],['place.'],['Cherche'],['mon','nom.']]); f=F(SN,104 if A_=='carta1' else 88,1); dy=150 if A_=='carta1' else 112; y0=330 if A_=='carta1' else 190; b=j['t0'][i0]; k=i0; P_=[]
    for r,l in enumerate(LI):
        x=88+(r%2)*22
        for w_ in l: assert j['w'][k]==w_,(j['w'][k],w_); a=tb_(w_,f); P_.append((a,x,y0+r*dy,j['t0'][k]-b,max(.22,j['t1'][k]-j['t0'][k]))); x+=f.getlength(w_)+26; k+=1
    print(max(x_+a[0].shape[1] for a,x_,*_ in P_)); fin=j['t0'][k]-b
    def carta(t):
        fr=fondo(t+(0 if A_=='carta1' else 6))*np.array([.93,.97,1]); 
        for a,x,y,s,d in P_:
            u=min(1,max(0,(t-s+.06)/d)); 
            if u<=0: continue
            c,al=a; ww=c.shape[1]; m=np.clip((u*(ww+40)-np.arange(ww))/40,0,1)[None,:,None]; put(fr,(c,(al*m).astype(np.float32)),x-30+ww/2,y,1,.94)
        z=1.0+.035*t; M=cv2.getRotationMatrix2D((W/2,H*.45),-1.2+.25*t,z+.03); fr=cv2.warpAffine(fr.astype(np.float32),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        g=1+.03*math.sin(t*9)+.02*math.sin(t*15+1); yy,xx=np.mgrid[0:H,0:W]; V=np.clip(1.12-((xx-W*.6)**2/(W*.95)**2+(yy-H*.42)**2/(H*.72)**2),.25,1.1)[...,None]; fr=fr*V*g; polvo(fr,t); return np.clip(fr,0,255).astype(np.uint8)
    rend(carta,fin+.2,f'gfx/{A_}.mp4')
if A_=='vis':
    I=cv2.imread('par/15.png').astype(np.float32)[8:-8,8:-8]; h,w=I.shape[:2]; I=cv2.resize(I,(w*2,h*2),interpolation=cv2.INTER_LANCZOS4); h*=2;w*=2; a=lambda x,n=0:T_('09',x,n); K=[(0,.5,.5,1.0),(a('le')-.1,.47,.47,1.05),(a('le')+.35,.66,.36,1.5),(a('tu',1),.66,.36,1.56),(a('la')-.05,.62,.36,1.5),(a('la')+.45,.30,.31,1.85),(a('tu',3)+.1,.30,.31,1.92),(a('les')-.05,.4,.4,1.5),(a('les')+.5,.5,.48,1.04),(15,.5,.47,1.16)]; print(K)
    cam=lambda t:next(tuple(p[i]+(q[i]-p[i])*io((t-p[0])/(q[0]-p[0])) for i in(1,2,3)) for p,q in zip(K,K[1:]) if p[0]<=t<=q[0])
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    def vis(t):
        cx,cy,z=cam(t); s=max(W/w,H/h)*z*1.01; tx=min(0,max(W-w*s,W/2-cx*w*s)); ty=min(0,max(H-h*s,H*.42-cy*h*s)); fr=cv2.warpAffine(I,np.float32([[s,0,tx],[0,s,ty]]),(W,H),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR); u=np.clip((z-1.1)/.4,0,1); X,Y=cx*w*s+tx,cy*h*s+ty
        fr*=(1-u*.72*np.clip(np.hypot((xx-X)/330,(yy-Y)/430)-.75,0,1))[...,None]*(1+.02*math.sin(t*9)+.015*math.sin(t*14.7)); polvo(fr,t); return np.clip(fr,0,255).astype(np.uint8)
    rend(vis,14.7,'gfx/vis.mp4')
