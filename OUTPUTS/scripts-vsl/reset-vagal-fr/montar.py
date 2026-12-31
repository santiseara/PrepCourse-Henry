# montar.py g i n : arma la parte i de n del grupo g (o1,o2,o3,c) 720x1280 30 fps -> partes/g-i.mp4
import json,sys,subprocess,re,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
G_,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);W,H=720,1280
L=json.load(open('linea.json'))[G_];P=L['P'];WS=L['W'];M=json.load(open('mapa.json'));DES=json.load(open('desfase.json'))
FT=ImageFont.truetype('fonts/pxiByp8kv8JHgFVrLCz7V1s.ttf',50);FD=ImageFont.truetype([f for f in __import__('glob').glob('fonts/_Xm*')][0],62)
P0={p['i']:p for p in P}
def png(f): a=cv2.imread(f+'.png',-1).astype(np.float32);return a[...,:3],a[...,3:]/255
def opa(f): return cv2.imread(f+'.png')[:,:W]
# ---- subtitulos: hasta 3 palabras, la activa en verde agua
lim=lambda t:re.sub(r'[\s\u00a0]*[.,:;?!…]+$','',t);DEB=set("le la les un une des du de et à en que qui ne se te ta ton tes ma mes ce ces dans pour sur par je tu il elle on ou si au aux est a sans plus mais d'un d'une n'est c'est".split())
S=[];cur=[]
for k,w in enumerate(WS):
    cur.append(w);nx=WS[k+1] if k+1<len(WS) else None
    if nx is None or re.search(r'[.?!,:]$',w[1]) or len(cur)>=3 or sum(len(x[1])+1 for x in cur)>=17 or nx[2]-w[3]>.3: S.append(cur);cur=[]
for k in range(len(S)-1):
    while len(S[k])>1 and S[k][-1][1].lower() in DEB and S[k+1][0][2]-S[k][-1][3]<.3 and sum(len(x[1])+1 for x in S[k+1])<18: S[k+1].insert(0,S[k].pop())
SUB={}
for k,g in enumerate(S):
    a=g[0][2];b=g[-1][3]+.15;nx=S[k+1][0][2] if k+1<len(S) else 1e9;b=nx if nx-g[-1][3]<.45 else min(b,nx)
    for f in range(round(a*30),max(round(b*30),round(a*30)+5)): SUB[f]=(k,max(q for q in range(len(g)) if q==0 or g[q][2]*30<=f+1))
C={}
def sub(k,act):
    if (k,act) not in C:
        C.clear();ws=[lim(w[1]) for w in S[k]];ln=[FT.getlength(w) for w in ws];sp=13;tot=sum(ln)+sp*(len(ws)-1);im=Image.new('RGBA',(W,110),(0,0,0,0));d=ImageDraw.Draw(im)
        for pas in(0,1):
            x=W/2-tot/2
            for q,(w,l) in enumerate(zip(ws,ln)): d.text((x,55),w,font=FT,fill=(0,0,0) if not pas else (127,240,196) if q==act else (255,255,255),anchor='lm',stroke_width=0 if pas else 7,stroke_fill=(16,26,32));x+=l+sp
        if tot>660: e=660/tot;z=im.resize((round(W*e),round(110*e)),Image.LANCZOS);im=Image.new('RGBA',(W,110),(0,0,0,0));im.paste(z,((W-z.width)//2,(110-z.height)//2))
        a=np.asarray(im).astype(np.float32);C[(k,act)]=(a[...,2::-1],a[...,3:]/255)
    return C[(k,act)]
def pega(I,c,a,y,x=0,op=1):
    h,w=c.shape[:2];y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+h),min(W,x+w)
    if y1<=y0 or x1<=x0: return
    c=c[y0-y:y1-y,x0-x:x1-x];a=a[y0-y:y1-y,x0-x:x1-x]*op;r=I[y0:y1,x0:x1];r[:]=np.clip(r*(1-a)+c*a,0,255).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W];R=np.sqrt(((xx-360)/520)**2+((yy-600)/820)**2)[...,None].clip(0,1)
BG={'cr':((1-R)*np.float32([254,254,254])+R*np.float32([228,238,244])).astype(np.uint8),'az':((1-R)*np.float32([84,58,27])+R*np.float32([62,42,16])).astype(np.uint8)}
A={k:opa('ap/'+k) for k in('home','plan','dor','res')};B={k:png('ap/'+k) for k in('bar0','bar1','bar9','sos','tdor','tres','orb')};PL={k:png('placas/'+k) for k in('faiblesse','frein','lentement','prix','corps')};ET={k:png('placas/'+k) for k in'MG'}
s2=720/390;eas=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def scr(k,y):
    a=A[k];y=int(max(0,min(y,len(a)-H)));I=a[y:y+H].copy();return I if len(I)==H else np.vstack([I,np.zeros((H-len(I),W,3),np.uint8)])
def barra(I,b,t,puls=False):
    sh=np.linspace(0,1,170)[:,None,None];I[H-170:]=(I[H-170:]*(1-sh*.85)).astype(np.uint8);pega(I,*B[b],H-160)
    c,a=B['sos'];z=1+(.09*np.sin(t*2*np.pi*1.4) if puls else 0);h=c.shape[0]
    if puls:
        for q in(0,.5):
            f=((t*1.1+q)%1);o=I.copy();cv2.circle(o,(360,H-120),int(62+90*f),(60,75,255),5,cv2.LINE_AA);cv2.addWeighted(o,.8*(1-f),I,1-.8*(1-f),0,I)
        N=int(h*z);c=cv2.resize(c,(N,N));a=cv2.resize(a,(N,N))[...,None];h=N
    pega(I,c,a,H-120-h//2,360-h//2)
tw=lambda i,p,k=0:[w[2] for w in WS if w[0]==i and p in w[1].lower()][k]
def dig(I,t,cy): 
    im=Image.new('L',(300,100),0);ImageDraw.Draw(im).text((150,50),t,font=FD,fill=255,anchor='mm');a=np.asarray(im)[...,None]/255.;pega(I,np.full((100,300,3),255.),a,cy-50,210)
def app(p,t):   # t segundos absolutos dentro del grupo
    v=p['v'];q=t-p['f0']/30;D=(p['f1']-p['f0'])/30
    if v in('accueil','accueil2','sos','sos2'):
        I=scr('home',(130*s2*eas((q-.8)/1.6)*(1 if v=='accueil' else 0)));barra(I,'bar0',t,v!='accueil');return I
    if v in('sem1','sem2','sem4'):
        w=[w for w in WS if w[0]==p['i']]
        if v=='sem1': y=30*eas(q/D)
        elif v=='sem2': y=30+(610-30)*eas(q/.7)+(1175-610)*eas((t-tw(p['i'],'troisième')+.1)/.7)
        else: y=1175+(1790-1175)*eas(q/.7)
        I=scr('plan',y*s2);barra(I,'bar1',t);return I
    if v in('dormir','dormir2'):
        I=scr('dor',0 if v=='dormir' else 400*s2*eas(q/.9));pega(I,*B['tdor'],0);barra(I,'bar9',t);return I
    # respiracion: crece al inspirar, baja al espirar; dos ciclos
    I=scr('res',0);pega(I,*B['tres'],0);i1,e1=tw(p['i'],'inspire'),tw(p['i'],'expire');i2=tw(p['i'],'encore');fin=p['f1']/30
    K=[(p['f0']/30,.72),(i1,.72),(e1-.1,1.38),(i2-.15,.72),(min(fin,i2+1.6),1.2),(fin+.1,1.1)]
    z=np.interp(t,[a for a,_ in K],[b for _,b in K]);c,a=B['orb'];N=int(c.shape[0]*z);cy=int((66+20+43+12+165)*s2)
    pega(I,cv2.resize(c,(N,N)),cv2.resize(a,(N,N))[...,None],cy-N//2,360-N//2)
    dig(I,'Inspire' if i1<=t<e1-.1 or t>=i2-.15 else 'Expire' if t>=e1-.1 else '4 · 8',cy)
    im=Image.new('RGBA',(W,70),(0,0,0,0));return I
class Vid:
    def __init__(s,f,t): s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{t:.4f}','-i',f,'-vf',f'fps=30,scale={W}:{H}:flags=lanczos','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=1<<23);s.u=np.full((H,W,3),60,np.uint8)
    def lee(s):
        b=s.p.stdout.read(W*H*3)
        if len(b)==W*H*3: s.u=np.frombuffer(b,np.uint8).reshape(H,W,3)
        return s.u
    def fin(s): s.p.kill();s.p.wait()
T=P[-1]['f1'];lm=[0]+[min((p['f0'] for p in P),key=lambda f:abs(f-T*q/n)) for q in range(1,n)]+[T];f0,f1=lm[i],lm[i+1]
o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-g','60',f'partes/{G_}-{i}.mp4'],stdin=subprocess.PIPE)
prevA=None
for p in P:
    if p['f0']<f0 or p['f0']>=f1: continue
    D=p['f1']-p['f0'];tp,et=p['t'][0],p['t'][2:]
    if tp=='A': g,f=M[f"{G_}-{p['i']}"];v=Vid(f'heygen/av{g}.mp4',f/30+DES[str(g)])
    elif tp=='B':
        a_,b_=map(float,p['v'].split('-'));v=Vid(f"limpio/{p['v']}.mp4",0);ns=round((b_-a_)*30);r=min(1,(ns-1)/D);sv=[None,None];pos=-1
    zoom=1.0 if tp!='A' else (1.0 if p['i']%2 else 1.09)
    for q in range(D):
        fr=p['f0']+q;t=fr/30
        if tp=='A':
            I=v.lee()
            if zoom!=1: w,h=int(W/zoom),int(H/zoom);x,y=(W-w)//2,int((H-h)*.32);I=cv2.resize(I[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_CUBIC)
            else: I=I.copy()
        elif tp=='B':
            z=q*r;a=int(z)
            while pos<min(a+1,ns-1): sv=[sv[1],v.lee()];pos+=1
            fz=z-a;I=(sv[1] if a+1>=ns or fz>.85 or sv[0] is None else sv[0] if fz<.15 else cv2.addWeighted(sv[0],1-fz,sv[1],fz,0)).copy()
        elif tp=='P':
            I=BG['cr' if p['v'] in('faiblesse','lentement') else 'az'].copy();e=min(1,(q+1)/8);e=1-(1-e)**3;z=.86+.14*e+.03*q/D;c,a=PL[p['v']];Mx=np.float32([[z,0,360*(1-z)],[0,z,560*(1-z)]]);pega(I,cv2.warpAffine(c,Mx,(W,H)),cv2.warpAffine(a,Mx,(W,H))[...,None],0,0,e)
        else: I=app(p,t)
        if et: c,a=ET[et];pega(I,c,a,213-c.shape[0]//2,360-c.shape[1]//2)
        if fr in SUB: pega(I,*sub(*SUB[fr]),916)
        o.stdin.write(I.tobytes())
    if tp in'AB': v.fin()
o.stdin.close();o.wait();print(G_,i,'ok',f1-f0)
