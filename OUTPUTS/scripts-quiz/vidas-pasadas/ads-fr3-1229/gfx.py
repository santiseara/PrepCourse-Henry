# gráficas propias: fecha tipeada (form), tres nombres, 2027/1967, 2+0+2+7=11, tarjeta final. uso: gfx.py cual
import sys; ARG=sys.argv[1]; sys.argv=['cal.py','R','0']
src=open('v1/cal.py').read().split("if __name__=='__main__'")[0]; exec(src); cv2.setNumThreads(2)
FF='/Users/santiagoseara/bin/ffmpeg'
def rend(fn,dur,out,alpha=False):
    p=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra' if alpha else 'bgr24','-s','720x1280','-r','30','-i','-','-threads','3']+(['-c:v','qtrle'] if alpha else ['-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p'])+[out],stdin=subprocess.PIPE)
    for i in range(round(dur*30)): p.stdin.write(fn(i/30).tobytes())
    p.stdin.close(); p.wait(); print(out)
BO='/System/Library/Fonts/Supplemental/Bodoni 72.ttc'
def form(t):  # sólo la fecha
    fr=fondo(t); polvo(fr,t); ret(fr,'toi',24-4*io(t/2),W/2,470,1.12+.03*t); put(fr,Q,W/2,470,1+.05*math.sin(t*5),.95)
    f=FE[:int(max(0,(t-.2)/.075))]; put(fr,C('Date de naissance',f,True,int(t*4)%2==0),W/2,975,1.06); return np.clip(fr,0,255).astype(np.uint8)
def med(s,on):
    S=2; im,d=layer(210*S,210*S); d.ellipse((6*S,6*S,204*S,204*S),fill=(46,26,16,255) if on else (120,52,30,255),outline=(190,140,80,255),width=6*S); d.ellipse((17*S,17*S,193*S,193*S),outline=(190,140,80,170),width=2*S); im=im.resize((210,210),Image.LANCZOS); d=ImageDraw.Draw(im); f=F(BK,112,1); b=f.getbbox(s); d.text((105-(b[0]+b[2])/2,105-(b[1]+b[3])/2),s,font=f,fill=CRE); return arr(im)
J2=json.load(open('wav/02.json')); a2=lambda x,n=0:[z for q,z in zip(J2['w'],J2['t0']) if q.lower().startswith(x)][n]
t02=a2('dans'); M1,M2,M3=med('5',1),med('3',1),med('?',0); FD=txt('14 / 03 / 1984',F(BK,78,1)); LN=txt('Ta date de naissance',F(BK,40,0)); NK=txt('Nombre karmique',F(SN,80,1))
def tres(t):
    fr=fondo(t); polvo(fr,t); tt=t+t02; put(fr,LN,W/2,250,1,ez(t/.3)); put(fr,FD,W/2,335,1.12-.12*ez(t/.4),ez(t/.3)); k=a2('trois')-.05; d=a2('deux')-.05; k3=a2('troisième')-.1; kn=a2('nombre',1)-.05
    f=ez((tt-k3)/.45)
    for i,(M,x) in enumerate(((M1,145),(M2,360),(M3,575))):
        u=ez((tt-k-.1*i)/.35); hit=0
        if i<2: hit=math.exp(-((tt-d-.12*i-.12)/.12)**2)*.16; put(fr,M,x-90*f*(1-i*.4),600-40*f,(.6+.4*u+hit)*(1-.35*f),u*(1-f))
        else: put(fr,M,x+(W/2-x)*f,600+10*f,(.6+.4*u)*(1+.75*f)*(1+.03*math.sin(tt*5)*f),u)
    put(fr,NK,W/2,865,1.2-.2*ez((tt-kn)/.35),ez((tt-kn)/.25)); return np.clip(fr,0,255).astype(np.uint8)
def rgba(fn):
    def g(t):  # se compone sobre negro y sobre blanco para sacar alfa
        a=np.zeros((H,W,3),np.float32); b=np.full((H,W,3),255,np.float32); fn(a,t); fn(b,t); al=np.clip(255-(b-a).mean(2),0,255); c=np.where(al[...,None]>1,a*255/np.maximum(al[...,None],1),0); return np.dstack([np.clip(c,0,255),al]).astype(np.uint8)
    return g
def num(s,sz,col=(255,240,208,255)):
    f=F(BO,sz,2); b=f.getbbox(s); im,d=layer(b[2]-b[0]+120,b[3]-b[1]+120); d.text((60-b[0],60-b[1]),s,font=f,fill=(20,8,0,230)); from PIL import ImageFilter; im=im.filter(ImageFilter.GaussianBlur(14)); d=ImageDraw.Draw(im); d.text((60-b[0],60-b[1]),s,font=f,fill=col); return arr(im)
if ARG=='form': rend(form,3.6,'gfx/form.mp4')
if ARG=='tres': rend(tres,a2('il',1)-t02+.3,'gfx/tres.mp4')
if ARG=='anios':
    A27,A67=num('2027',270),num('1967',270)
    rend(rgba(lambda fr,t:put(fr,A27,W/2,330,1.14-.14*ez(t/.5)+.015*t,min(1,.35+t/.15))),2.6,'gfx/a27.mov',True)
    rend(rgba(lambda fr,t:put(fr,A67,W/2,330,1.14-.14*ez((t-.35)/.4)+.015*t,ez((t-.35)/.2))),2.3,'gfx/a67.mov',True)
    N=[num(str(y),270) for y in range(1967,2028)]
    rend(rgba(lambda fr,t:put(fr,N[int(round(60*io(t/1.35)))],W/2,330,1+.05*math.exp(-((t-1.4)/.12)**2),1)),2.3,'gfx/roll.mov',True)
if ARG=='once':
    J5=json.load(open('wav/05.json')); a5=lambda x,n=0:[z for q,z in zip(J5['w'],J5['t0']) if q.lower().startswith(x)][n]; b=a5('et'); ch=a5('chiffres')-b; on=a5('onze')-b-.08; L=[num(c,190) for c in '2027']; P_=num('+',110); E_=num('=',110); O=num('11',470,(255,214,130,255)); print(ch,on)
    def f(fr,t):
        u=ez((t-on)/.35); y=400-120*u; s=1-.25*u
        for i in range(4):
            x=W/2+(i-1.5)*165*s; put(fr,L[i],x,y,s*(1.25-.25*ez((t-ch-.17*i)/.3)),ez((t-ch-.17*i)/.2))
            if i<3: put(fr,P_,x+82*s,y+4,s*.62,ez((t-ch-.17*i-.12)/.2))
        put(fr,O,W/2,540,1.5-.5*u+.02*(t-on),ez((t-on)/.2))
    rend(rgba(f),a5('alors')-b+.2,'gfx/once.mov',True)
if ARG=='fin':
    def f(fr,p): put(fr,BT,W/2,1000+50*(1-ez(p/.4)),(1+.022*math.sin(p*5.6))*(1-.05*math.exp(-((p-1.15)/.09)**2))*1.04,ez(p/.3))
    rend(rgba(f),5,'gfx/bt.mov',True)
