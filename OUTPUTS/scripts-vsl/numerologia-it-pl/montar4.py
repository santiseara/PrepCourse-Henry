import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
# montar.py i n : arma la parte i de n (720x1280, 30 fps)
import json,sys,subprocess,re,os,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
get_display=lambda x:x
from fondo import fondo
i,n=int(sys.argv[1]),int(sys.argv[2]);W,H=720,1280
L=json.load(open('linea.json'));P=L['P'];M={int(k):v for k,v in json.load(open('mapa.json')).items()};DES=json.load(open('desfase.json'))
FONT=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Heebo.ttf'),50)
try: FONT.set_variation_by_axes([900])
except Exception as e: print('fuente',e)
FP=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Heebo.ttf'),25)
FP.set_variation_by_axes([600])
REEMP={85:51,136:149,94:137,142:68,66:127}
CARD={65:[('65',0)],88:[('88',0)],133:[('133',0)],139:[('139',0)],140:[('140',0)],173:[('173',0)],181:[('181',0)],182:[('182a',-.0)],189:[('189',0)],190:[('190',0)],191:[('191',0)]}
def tw(p,pal,k=0):
    c=[w[2] for w in L['W'] if w[0]==p and pal in w[1]];return c[k]
CARD[56]=[('56a',0),('56b',None)]
K={'it':('tre','maestro','rituale','revisione','Date','sedici','otto','Storia illustrativa'),'pl':('trzy','mistrzow','rytuał','analizę','Tajne','siedemdziesiąt','osiem','Historia ilustracyjna')}[IDI]
CARD[182]=[('182t',0),('182a',tw(182,K[0])-.1)]
CARD[183]=[('182a',0)]+[('183'+x,tw(183,K[q])-.1) for q,x in enumerate('abcd',1)]
CARD[192]=[('192a',0),('192b',tw(192,K[5])-.1)];CARD[193]=[('193a',0),('193b',tw(193,K[6])-.15)]
MUES=set(range(104,121))|set(range(165,170))
# ---- subtitulos
num={}
def limpio(t): return re.sub(r'[.,:;?!"…]+$','',t)
G=[];cur=[]
W0=[w for w in L['W']]
for k,w in enumerate(W0):
    cur.append(w);nx=W0[k+1] if k+1<len(W0) else None
    if nx is None or nx[0]!=w[0] and P[nx[0]]['t']!=P[w[0]]['t'] or re.search(r'[.?!,:]$',w[1]) or len(cur)>=3 or sum(len(x[1])+1 for x in cur)>=17 or nx[2]-w[3]>.3: G.append(cur);cur=[]
DEB=set("il lo la i gli le l' un una uno di a da in con su per tra fra e o che non si ti mi ci ne del della dei delle nel nella al alla dal dalla sul sulla è ho hai ha se ma come più i a w z na do od o u po za że nie się to co jak ale bo by czy lub albo jest są ze we przy dla przez ci mi cię mnie twój twoja twoje mój moja który która które którzy których".split())
for k in range(len(G)-1):   # no cerrar un renglon con una particula suelta
    while len(G[k])>1 and G[k][-1][1] in DEB and G[k+1][0][2]-G[k][-1][3]<.3 and sum(len(x[1])+1 for x in G[k+1])<20 and P[G[k][-1][0]]['t']==P[G[k+1][0][0]]['t']: G[k+1].insert(0,G[k].pop())
SUB={}
for k,g in enumerate(G):
    if P[g[0][0]]['t']=='P': continue
    a=g[0][2];b=g[-1][3]+.15;nx=G[k+1][0][2] if k+1<len(G) else 1e9;b=nx if nx-g[-1][3]<.45 else min(b,nx)
    for f in range(round(a*30),max(round(b*30),round(a*30)+5)): SUB[f]=k
C={}
STOP=set("oggi adesso sempre tutto quando perché qualcosa semplicemente soltanto forse come dzisiaj teraz zawsze wszystko kiedy dlaczego ponieważ może dlatego".split())
def ajusta(im,tot):   # renglon largo: achica para que no se salga
    if tot<=650: return im
    e=650/tot;z=im.resize((round(W*e),round(110*e)),Image.LANCZOS);o=Image.new('RGBA',im.size,(0,0,0,0));o.paste(z,((W-z.width)//2,(110-z.height)//2));return o
def sub(k):
    if k in C: return C[k]
    C.clear();ws=[limpio(w[1]) for w in G[k]];key=max(range(len(ws)),key=lambda q:len(ws[q])-(6 if ws[q] in STOP else 0));sp=13
    ln=[FONT.getlength(get_display(w)) for w in ws];tot=sum(ln)+sp*(len(ws)-1);W_=W;im=Image.new('RGBA',(W,110),(0,0,0,0));d=ImageDraw.Draw(im);x=W/2-tot/2
    for q,(w,l) in enumerate(zip(ws,ln)): d.text((x,55),w,font=FONT,fill=(0,0,0),anchor='lm',stroke_width=9,stroke_fill=(0,0,0)) ;x+=l+sp
    x=W/2-tot/2
    for q,(w,l) in enumerate(zip(ws,ln)): d.text((x,55),w,font=FONT,fill=(255,226,0) if q==key else (255,255,255),anchor='lm');x+=l+sp
    im=ajusta(im,tot);a=np.asarray(im).astype(np.float32);C[k]=(a[...,2::-1],a[...,3:]/255);return C[k]
def pega(I,c,a,y):
    h=c.shape[0];r=I[y:y+h];r[:]=np.clip(r*(1-a)+c*a,0,255).astype(np.uint8)
def png(f): a=cv2.imread(f'placas/{f}.png',-1).astype(np.float32);return a[...,:3],a[...,3:]/255
TIT=png('titulo')
im=Image.new('RGBA',(W,50),(0,0,0,0));d=ImageDraw.Draw(im);t=get_display(K[7]);l=FP.getlength(t);d.rounded_rectangle((W/2-l/2-18,2,W/2+l/2+18,46),14,fill=(20,12,10,170));d.text((W/2,24),t,font=FP,fill=(255,255,255),anchor='mm');a=np.asarray(im).astype(np.float32);MU=(a[...,2::-1],a[...,3:]/255)
im=Image.new('RGBA',(W*2,120*2),(0,0,0,0));d=ImageDraw.Draw(im)
for cx in(115,360,604):
    q=[(-15,-46),(15,-46),(15,0),(42,0),(0,46),(-42,0),(-15,0)];q=[((cx+u)*2,(60+v)*2) for u,v in q];d.polygon(q,fill=(255,255,255));d.line(q+[q[0],q[1]],fill=(255,255,255),width=13,joint='curve');d.polygon(q,fill=(238,32,28))
im=im.resize((W,120),Image.LANCZOS);a=np.asarray(im).astype(np.float32);FL=(a[...,2::-1],a[...,3:]/255)
class Vid:
    def __init__(s,f,t,w=W,h=H,vf=''): s.w,s.h=w,h;s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{t:.4f}','-i',f,'-vf',f'{vf}fps=30,scale={w}:{h}:flags=lanczos','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=1<<23);s.u=None
    def lee(s):
        b=s.p.stdout.read(s.w*s.h*3)
        if len(b)==s.w*s.h*3: s.u=np.frombuffer(b,np.uint8).reshape(s.h,s.w,3)
        return s.u
    def fin(s): s.p.kill();s.p.wait()
T=P[-1]['f1'];lim=[0]+[min((p['f0'] for p in P),key=lambda f:abs(f-T*q/n)) for q in range(1,n)]+[T];f0,f1=lim[i],lim[i+1]
o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',f'partes/p{i:02d}.mp4'],stdin=subprocess.PIPE)
for p in P:
    if p['f0']<f0 or p['f0']>=f1: continue
    k=p['i'];D=p['f1']-p['f0']
    if p['t']=='A': g,t=M[k];v=Vid(f'heygen/av{g}.mp4',t+DES[str(g)])
    elif p['t']=='B':
        src=REEMP.get(k,k);S=[];v=Vid(f'limpio/{src:03d}.mp4',0);ns=P[src]['b']-P[src]['a'];r=min(1,ns/D);S=[None,None];pos=-1
    for q in range(D):
        fr=p['f0']+q
        if p['t']=='A': I=v.lee().copy()
        elif p['t']=='B':
            z=q*r;a=int(z)
            while pos<min(a+1,ns-1): S=[S[1],v.lee()];pos+=1
            fz=z-a
            if r==1 or a+1>=ns: I=(S[0] if pos==a+1 else S[1]).copy()
            else: I=cv2.addWeighted(S[0],1-fz,S[1],fz,0) if .15<fz<.85 else (S[0] if fz<=.15 else S[1]).copy()
        else:
            I=fondo(fr/30);st=[(s,(p['f0']/30+D/30*.42 if u is None else u)) for s,u in CARD[k]];on=[s for s in st if fr/30>=s[1]]
            if on:
                s,u=on[-1];e=min(1,(fr/30-max(u,p['f0']/30))/.28+.08);e=1-(1-e)**2;c,a=png(s)
                prev=on[-2][0] if len(on)>1 else (None if k!=183 else None)
                if prev and e<1: c0,a0=png(prev);I=I*(1-a0)+c0*a0
                if not prev and k!=183:
                    zz=.94+.06*e;Mx=np.float32([[zz,0,360*(1-zz)],[0,zz,575*(1-zz)]]);c=cv2.warpAffine(c,Mx,(W,H));a=cv2.warpAffine(a,Mx,(W,H))[...,None]
                if k==183 and not prev: e=1
                I=I*(1-a*e)+c*a*e
            I=np.clip(I,0,255).astype(np.uint8)
        if fr<9.3*30: g_=min(1,(9.3*30-fr)/8);pega(I,TIT[0],TIT[1]*g_,0)
        if k in MUES: pega(I,*MU,56)
        if k>=193 and p['t']!='B': pega(I,*FL,round(940+13*np.sin(fr*2*np.pi/30)))
        if fr in SUB and p['t']!='P': pega(I,*sub(SUB[fr]),740)
        o.stdin.write(I.tobytes())
    if p['t']!='P': v.fin()
o.stdin.close();o.wait();print(i,'ok',f1-f0)
