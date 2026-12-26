# Montaje de los anuncios de Pilates con Maria AR: escenas del original + Maestra Caro + voz y textos argentinos
# uso: python3 ad.py PM01 [segundos]
import json,sys,subprocess,re,os,glob,wave,unicodedata as U,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(2)
K=sys.argv[1];LIM=float(sys.argv[2]) if len(sys.argv)>2 else 1e9
F=30;W,H=720,1280;AVR=1.15;SPD=1.2;FIN=3.0
B=json.load(open('guion/bloques.json'));TT={t['id']:t for t in json.load(open('guion/tts.json'))};IX={tuple(r):(k,i) for k,t in TT.items() for i,r in enumerate(t['refs'])}
CO=json.load(open('voz/cortes.json'));CE=json.load(open('voz/corteE.json'))
AD={'PM01':('000','H000',[('A',0)],'cap'),'PM02':('005','H005',[('A',1)],'cap'),'PM03':('006',None,[('H006',0),('B',0)],'bl'),'PM04':('008',None,[('D',0)],'pan'),
'PM05':('010',None,[('H010',0),('T10',0),('B',1)],'bl'),'PM06':('020',None,[('E',0)],'bl'),'PM07':('026',None,[('H026',0),('B',3)],'bl'),'PM08':('036','H036',[('H36b',0),('T10',1),('B',2)],'caja'),
'PM09':('037','H037',[('C',0)],'dos'),'PM10':('039','H039',[('A',2)],'cap')}
S,HI,BO,EST=AD[K];SRC=glob.glob(f'orig/{S}_*.mp4')[0];PL=json.load(open(f'pl/{S}.json'))
R=lambda *a:[i for x in a for i in (range(x[0],x[1]+1) if isinstance(x,tuple) else [x])]
TIPO={'000':{'X':R((3,5),8,10,11,13,14,16,(27,29)),'N':[30]},'005':{'X':R((9,11),14,16,17,19,20,22,(33,35)),'N':R((36,43))},'039':{'X':R((8,10),13,15,16,18,19,21,(32,34)),'N':R((35,42))},
'037':{'X':R((23,32),36,37,39,41,(47,52)),'N':[53]},'006':{'S':R((0,4)),'N':[5,25],'X':R((9,18),(21,24))},'010':{'I':R((0,4)),'X':R((5,7),(12,20),(23,26)),'N':[8,27]},
'020':{'X':R(0,1,(9,14)),'N':[5,15]},'026':{'X':R(0,1,4,6,(12,20),(34,37)),'P':[7],'L':R((22,33)),'N':[38]},'036':{'I':R((6,9)),'X':R((10,12),(17,25),(28,31)),'N':[13,32]},
'008':{'X':R(0,2,4,7,10,12,14,18,20,22),'P':[21],'N':[23]}}[S]
tp=lambda i:next((k for k,v in TIPO.items() if i in v),'-')
N=lambda s:re.findall(r'[a-z0-9]+',''.join(c for c in U.normalize('NFD',s.lower()) if not U.combining(c)))
VJ={};VA={}
def voz(k):
    if k not in VJ:
        VJ[k]=json.load(open(f'voz/{k}.json'));w=wave.open(f'voz/{k}.wav');VA[k]=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
        T=[p for p in TT[k]['x'].split('\n') if p.strip()];m={int(a):b for a,b in VJ[k]['m'].items()};g=0;VJ[k]['pal']=[]
        for p in T:
            r=[]
            for w_ in p.split():
                n=len(N(w_));q=[m[x] for x in range(g,g+n) if x in m];g+=n
                if n==0 and r: r[-1][0]+=' '+w_;continue
                r.append([w_,VJ[k]['w'][q[0]][1] if q else None,VJ[k]['w'][q[-1]][2] if q else None])
            VJ[k]['pal'].append(r)
    return VJ[k]
def linea(k,i):
    j=voz(k);p=j['par'];a=p[i];b=p[i+1] if i+1<len(p) else j['dur'];ws=[x for x in j['w'] if a-.05<=x[1]<b-.05]
    s0=ws[0][1] if ws else a;s1=ws[-1][2] if ws else b;s0=max(0,a-.02,s0-.1);s1=min(s1+.22,b if i+1<len(p) else j['dur'])
    pal=[list(x) for x in j['pal'][i]];n=len(pal)
    for q in range(n):      # completa los huecos (numeros escritos en cifras)
        if pal[q][1] is None or not s0-.1<=pal[q][1]<=s1+.1:
            e=next((z for z in range(q+1,n) if pal[z][1] is not None and s0-.1<=pal[z][1]<=s1+.1),None);t0=pal[q-1][2] if q else s0+.1;t1=pal[e][1] if e else s1-.2;c=(e or n)-q;d=max(.05,(t1-t0)/c)
            pal[q][1]=t0;pal[q][2]=t0+d
    return s0,s1,pal
def tempo(x,v,f='',ex=''):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={v:.4f}{ex}','-ar','48000','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
def borde(x,n=300):
    n=min(n,len(x)//4);r=np.linspace(0,1,n);x[:n]*=r;x[-n:]*=r[::-1];return x
# ---------- historia actuada: tiempo del original, voz argentina clavada en cada frase
P=lambda l,a,b,sp=None,x=None:(l,a,b,sp,x)
HIS={'H000':(18.98,[P(0,0,2.82),P(1,3.34,6.34),P(2,7.32,8.92),P(3,9.86,11.8),P(4,12.34,13.64),P(5,14.26,16.88),P(6,17.5,18.95)]),
'H005':(20.02,[P(0,.65,5.09),P(1,6.13,10.59),P(2,11.83,14.19),P(3,15.03,17.71),P(4,18.4,19.98)]),
'H037':(24.2,[P(0,0,1.52),P(1,2.2,4.72),P(2,5.14,7.52),P(3,8.22,12.4),P(4,12.52,16.48),P(5,16.82,17.68),P(6,19.02,20.72),P(7,21.24,24.05)]),
'H039':(23.7,[P(0,0,1.86),P(1,2.24,4),P(2,4.38,5.48),P(3,5.96,7.98),P(4,8.14,8.9,(0,1),'¿Viste?'),P(4,9.16,12.56,(1,99),'El test de Pilates con María hoy es gratis.'),P(5,12.92,15.48),P(6,15.98,16.92),P(7,17.1,18.7,(0,6),'Hacé el test de un minuto.'),P(7,18.82,19.7,(6,99),'Yo lo hice ayer.'),P(8,20,22.3,'sem','Hija, el casamiento es en cinco semanas.'),P(9,22.8,23.65,'lle')]),
'H036':(24.6,[P(0,0,1.7),P(1,2,3.64),P(2,4.2,5.6,(0,3),'Cincuenta y siete.'),P(2,5.84,6.6,(3,99),'Las dos.'),P(3,6.88,8.84),P(4,9.2,11.62),P(5,11.9,13.1),P(6,13.3,14.54),P(7,14.68,17.88),P(8,18.2,19.9,(0,4),'Veinte minutitos por día.'),P(8,20.4,21.9,(4,99),'Sentada en la silla.'),P(9,22.2,24.3)])}
T0=0;aud=np.zeros(0,np.float32);SUB=[]
if HI:
    T0,PZ=HIS[HI];aud=np.zeros(int(T0*48000),np.float32)
    for n,(l,a,b,sp,x) in enumerate(PZ):
        k,i=IX[(HI,l)];s0,s1,pal=linea(k,i);j=VJ[k]
        ws=[w for w in j['w'] if s0-.02<=w[1]<s1]
        if sp=='sem': s1=[w for w in j['w'] if w[0].startswith('semanas') and w[1]>20][0][2]+.06
        elif sp=='lle': s0=j['w'][-1][1]-.05;s1=j['w'][-1][2]+.2
        elif sp:
            q=ws[sp[0]:sp[1]] if not (HI=='H036' and l==2) else (ws[:-2] if sp[0]==0 else ws[-2:])
            if HI=='H036' and l==8: q=[w for w in ws if w[1]<[z for z in ws if N(z[0])[:1] and N(z[0])[0].startswith('sentad')][0][1]] if sp[0]==0 else ws[[N(z[0])[0].startswith('sentad') for z in ws].index(True):]
            s0=q[0][1]-.05;s1=q[-1][2]+.1
        d=s1-s0;nx=PZ[n+1][1] if n+1<len(PZ) else T0;v=max(min(max(d/(b-a+.12),.93),1.4),d/(nx-a-.02))
        y=borde(tempo(VA[k][int(max(0,s0)*24000):int(s1*24000)].copy(),v));o=int(a*48000);m=min(len(y),len(aud)-o);aud[o:o+m]+=y[:m]
        SUB.append(('h',a,nx-.02 if (HI=='H000' and l==2) or HI=='H039' else min(nx-.02,a+d/v+.12),x or B[HI]['L'][l]['x']))
        if v>1.3: print('  rapido',l,round(v,2))
# ---------- cuerpo
LT=[];t=T0;au=[]
for b,col in BO:
    for i,l in enumerate(B[b]['L']):
        o=l['t'][col] if col<len(l['t']) else None
        if not o: continue
        k,q=IX[(b,i)];s0,s1,pal=linea(k,q);y=borde(tempo(VA[k][int(s0*24000):int(s1*24000)].copy(),SPD));d=len(y)/48000;au.append(y)
        LT.append([t,t+d,k,s0,o[0],o[1],l['x'],b,i]);SUB+= [('p',t+(a-s0)/SPD,t+(z-s0)/SPD,w,len(LT)) for w,a,z in pal];t+=d
TV=t;TOT=t+FIN;aud=np.concatenate([aud]+au+[np.zeros(int(FIN*48000),np.float32)])
os.makedirs('out',exist_ok=True);(aud*.9).astype(np.float32).tofile(f'out/{K}.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i',f'out/{K}.f32','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000',f'out/{K}_f.wav'],check=True);os.remove(f'out/{K}.f32')
if K=='PM10':   # sin el apodo brasileño «Cida» (14,8-15,58 s)
    os.rename(f'out/{K}_f.wav',f'out/{K}_g.wav');subprocess.run(['ffmpeg','-y','-v','error','-i',f'out/{K}_g.wav','-af',"volume=0:enable='between(t,14.8,15.58)'",f'out/{K}_f.wav'],check=True);os.remove(f'out/{K}_g.wav');SUB=[tuple(x.replace(', Cida.','.') if isinstance(x,str) else x for x in z) for z in SUB]
# ---------- tomas
SEG=[]
if HI:
    for i,(a,b) in enumerate(PL):
        if a<T0-.05: SEG.append([a,min(b,T0),i,a,-1])
    SEG[-1][1]=T0
for q,(t0,t1,k,s0,a,z,tx,b,_) in enumerate(LT):
    L=[[i,max(a,pa),min(z,pb)] for i,(pa,pb) in enumerate(PL) if tp(i)!='N' and min(z,pb)-max(a,pa)>.15 and not (HI and pb<=T0+.3)]
    if not L: L=[[min((i for i in range(len(PL)) if tp(i)!='N' and not (HI and PL[i][1]<=T0+.3)),key=lambda i:abs(PL[i][0]-a)),a,z]]
    D=t1-t0;tot=sum(l[2]-l[1] for l in L)
    while len(L)>1:
        m=min(L,key=lambda l:l[2]-l[1])
        if (m[2]-m[1])/tot*D>=.6: break
        L.remove(m);tot=sum(l[2]-l[1] for l in L)
    c=t0
    for l in L: d=(l[2]-l[1])/tot*D;SEG.append([c,c+d,l[0],l[1],q]);c+=d
M=[]
for s in SEG:
    if M and M[-1][2]==s[2] and tp(s[2]) not in 'X': M[-1][1]=s[1]
    elif M and tp(M[-1][2])==tp(s[2])=='X' and M[-1][4]==s[4]: M[-1][1]=s[1]
    elif M and tp(M[-1][2])==tp(s[2]) and tp(s[2]) in 'LI' and tp(s[2])=='L': M[-1][1]=s[1]
    else: M.append(s[:])
SEG=M+[[TV,TOT,-1,0,-2]]
if os.environ.get('LISTA'): print(K,'historia',T0,'voz',round(TV,1),'total',round(TOT,1));[print('  %.1f-%.1f %s %s %s'%(a,b,i,tp(i),LT[q][6][:50] if q>=0 else '')) for a,b,i,_,q in SEG];sys.exit()
# ---------- graficos
FT={'A':'/System/Library/Fonts/Supplemental/Arial Black.ttf','B':'/System/Library/Fonts/Supplemental/Arial Bold.ttf','V':'/System/Library/Fonts/Supplemental/Verdana Bold.ttf'}
ft=lambda n,s:ImageFont.truetype(FT[n],s);WH,YE,BK=(255,255,255),(255,232,20),(0,0,0)
def fit(n,t,mx,s):
    while ft(n,s).getlength(t)>mx: s-=1
    return ft(n,s)
def caja(d,x,y,t,f,fg,bg,px=14,py=9,anc='m'):
    w=f.getlength(t);h=f.size*1.18;x0=x-w/2 if anc=='m' else x;d.rectangle((x0-px,y-h/2-py/2,x0+w+px,y+h/2+py/2),fill=bg);d.text((x0,y),t,font=f,fill=fg,anchor='lm')
def rotulos(im,i):
    d=ImageDraw.Draw(im)
    if S=='026' and i<=6 and i!=5:
        f=fit('B','sentada, sólo con un almohadón',480,29);d.rectangle((112,26,608,122),fill=YE)
        d.text((360,52),'¿Rodilla floja? Fortalecela',font=f,fill=BK,anchor='mm');d.text((360,94),'sentada, sólo con un almohadón',font=f,fill=BK,anchor='mm')
        if i in(2,3): d.rectangle((18,126,372,172),fill=WH);d.text((32,149),'1.º Almohadón en la rodilla: 10' if i==2 else '2.º Te sentás y te parás: 10',font=fit('B','1.º Almohadón en la rodilla: 10',326,24),fill=BK,anchor='lm')
    if S=='020':
        if i in(0,1): d.rectangle((150,34,570,132),fill=YE);d.text((360,60),'MUJER 50+: CUIDADO',font=ft('B',31),fill=BK,anchor='mm');d.text((360,103),'CON ESTE VENENO',font=ft('B',31),fill=BK,anchor='mm')
        if i in(2,3,4): d.rectangle((14,112,412,166),fill=WH);d.text((28,139),'1.º Flexión en la pared: 10' if i<4 else '2.º Pierna al costado: 10 y 10',font=fit('B','2.º Pierna al costado: 10 y 10',370,26),fill=BK,anchor='lm')
        if i in(13,14): d.rectangle((160,1082,560,1172),fill=YE);d.text((360,1106),'HACÉ EL TEST GRATIS',font=ft('B',28),fill=BK,anchor='mm');d.text((360,1146),'DE 1 MINUTO',font=ft('B',28),fill=BK,anchor='mm')
    if S=='006' and i==0:
        d.rectangle((60,588,660,646),fill=(24,58,190));d.text((360,617),'Esto es obligatorio para resolver',font=fit('A','Esto es obligatorio para resolver',570,32),fill=WH,anchor='mm')
        d.rectangle((0,646,720,700),fill=WH);d.text((360,673),'PIERNAS FLOJAS Y SIN FUERZA A LOS 50',font=fit('B','PIERNAS FLOJAS Y SIN FUERZA A LOS 50',690,33),fill=(24,58,190),anchor='mm')
# borra el texto quemado: letras blancas o amarillas con contorno negro
BANDA={'000':(765,965),'005':(790,965),'039':(740,965),'037':(820,1125),'036':(965,1095),'026':(995,1085),'020':(985,1125),'008':(770,890)}
def sincaja(v,y0,y1):
    RS=[];AL=[]
    for k in range(len(v)):
        a=v[k,y0:y1].astype(np.int16);osc=(a.max(2)<62).astype(np.uint8);bl=(a.min(2)>205)|((a[...,0]>185)&(a[...,1]>170)&(a[...,2]<120))
        m=(bl&(cv2.dilate(osc,np.ones((9,9),np.uint8))>0)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,31),np.uint8));n,la,st,ce=cv2.connectedComponentsWithStats(m);q=[]
        for j in range(1,n):
            x,y,w,h,ar=st[j]
            if w>=24 and 16<=h<=52 and abs(x+w/2-360)<200 and ar>.3*w*h: q.append([x,y,x+w,y+h])
        fil=[]
        for x0,ya,x1,yb in sorted(q,key=lambda z:z[1]):
            f=next((f for f in fil if min(f[3],yb)-max(f[1],ya)>10),None)
            if f: f[0]=min(f[0],x0);f[1]=min(f[1],ya);f[2]=max(f[2],x1);f[3]=max(f[3],yb)
            else: fil.append([x0,ya,x1,yb])
        o=[]
        for x0,ya,x1,yb in fil:
            if abs((x0+x1)/2-360)>14: x1=max(x1,720-x0);x0=720-x1
            c=np.maximum(a.astype(np.float32).mean(2),6);LR=np.log(.47);nf=c.shape[0]
            def bus(pos,din,eje):
                be=(9,None)
                for p in pos:
                    ii,oo=(p+1,p-2) if din>0 else (p-2,p+1)
                    if min(ii,oo)<0 or max(ii,oo)>=c.shape[eje]: continue
                    A,Bz=(c[ii,x0+4:x1-4],c[oo,x0+4:x1-4]) if eje==0 else (c[max(0,ya-4):yb+4,ii],c[max(0,ya-4):yb+4,oo])
                    e=float(np.median(np.abs(np.log(A/Bz)-LR)))
                    if e<be[0]: be=(e,p,float(np.median(A/Bz)))
                return be
            T=bus(range(ya-22,ya-3),1,0);Bb=bus(range(yb+4,yb+24),-1,0);Lf=bus(range(x0-16,x0-2),1,1);Rg=bus(range(x1+3,x1+17),-1,1)
            t=T[1] if T[0]<.45 else ya-13;b=Bb[1] if Bb[0]<.45 else yb+14;l=Lf[1] if Lf[0]<.45 else x0-8;ri=Rg[1] if Rg[0]<.45 else x1+8
            t=max(1,t or ya-13);b=min(nf-1,b or yb+14);o.append((l,t,ri,b));AL+=[z[2] for z in (T,Bb,Lf,Rg) if z[0]<.3]
        RS.append(o)
    if not AL: return v
    r=float(np.clip(np.median(AL),.36,.6))
    for k,o in enumerate(RS):
        if not o: continue
        z=v[k,y0:y1].astype(np.float32);m=np.zeros(z.shape[:2],np.uint8)
        for x0,t,x1,b in o:
            w=z[t:b,x0:x1];a=w.mean(2);le=((w.max(2)>150)|(a<14)).astype(np.uint8);le[:6]=0;le[-6:]=0;m[t:b,x0:x1]|=cv2.dilate(le,np.ones((9,9),np.uint8));z[t:b,x0:x1]=np.clip(w/r,0,255);cv2.rectangle(m,(x0,t),(x1,b),1,5)
        e=cv2.resize(z.astype(np.uint8),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);g=cv2.inpaint(e,cv2.resize(m,(e.shape[1],e.shape[0]),interpolation=cv2.INTER_NEAREST),4,cv2.INPAINT_TELEA);g=cv2.resize(g,(z.shape[1],z.shape[0]));s=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(5,5),0)[...,None]
        v[k,y0:y1]=np.clip(z*(1-s)+g*s,0,255).astype(np.uint8)
    return v
def limpia(v,i):
    if S not in BANDA or (S=='036' and i>5) or (S=='026' and i not in(2,3,9,10,11)) or (S=='020' and i>4): return v
    y0,y1=BANDA[S];v=v.copy()
    if S=='039' and i==3:  # bandera de Brasil en el esmalte
        for k in range(len(v)):
            c=v[k,1100:1260,170:320].astype(np.int16);g=((c[...,1]>c[...,0]+25)&(c[...,1]>c[...,2]+15)).astype(np.uint8)
            n,la,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)))
            for q in range(1,n):
                x,y,w,h,ar=st[q]
                if ar>150 and w<80 and h<90:
                    mk=np.zeros(g.shape,np.uint8);mk[max(0,y-4):y+h+4,max(0,x-4):x+w+4]=1;o=v[k,1100:1260,170:320]
                    lab=np.full_like(o,(212,120,140));sh=cv2.GaussianBlur(mk.astype(np.float32),(7,7),0)[...,None];v[k,1100:1260,170:320]=(o*(1-sh)+lab*sh).astype(np.uint8)
    if S=='037': return sincaja(v,800,1140)
    if S=='005' and i<9: return sincaja(v,770,1000)
    MS=[]
    for k in range(len(v)):
        z=v[k,y0:y1];a=z.astype(np.int16);osc=(a.max(2)<62).astype(np.uint8);bl=(a.min(2)>205)|((a[...,0]>185)&(a[...,1]>170)&(a[...,2]<120))
        if S=='036':
            c=cv2.morphologyEx((a.min(2)>228).astype(np.uint8),cv2.MORPH_OPEN,np.ones((4,22),np.uint8));c[:,:112]=0;c[:,618:]=0;m=cv2.dilate(cv2.morphologyEx(c,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),np.ones((21,25),np.uint8))
        else:
            m=(bl&(cv2.dilate(osc,np.ones((11,11),np.uint8))>0)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,45),np.uint8))
            n,la,st,_=cv2.connectedComponentsWithStats(m);ok=np.zeros_like(m)
            for q in range(1,n):
                x,y,w,h,ar=st[q]
                if w>=28 and 14<=h<=130: ok[la==q]=1
            m=cv2.dilate(ok,np.ones((21,27) if S in('005','037') else (23,33),np.uint8))
        MS.append(m)
    R=9 if S=='020' else 3
    for k in range(len(v)):
        z=v[k,y0:y1];m=np.max(MS[max(0,k-R):k+R+1],0) if S!='036' else MS[k]
        if m.any():
            e=cv2.resize(z,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);r=cv2.inpaint(e,cv2.resize(m,(e.shape[1],e.shape[0]),interpolation=cv2.INTER_NEAREST),4,cv2.INPAINT_TELEA);r=cv2.resize(r,(z.shape[1],z.shape[0]))
            s=cv2.GaussianBlur(m.astype(np.float32),(9,9),0)[...,None];v[k,y0:y1]=(z*(1-s)+r*s).astype(np.uint8)
    return v
def leer(f,st,n,sp=1,alfa=False,ex=''):
    c=4 if alfa else 3
    r=subprocess.run(['ffmpeg','-v','error','-threads','2','-ss',f'{max(0,st):.3f}','-i',f,'-vf',f'setpts=(PTS-STARTPTS)/{sp},fps={F}{ex},scale={W}:{H}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgba' if alfa else 'rgb24','-'],capture_output=True).stdout
    k=len(r)//(W*H*c);return np.frombuffer(r[:k*W*H*c],np.uint8).reshape(k,H,W,c)
def llena(v,n):
    if len(v)>=n: return v[:n]
    if len(v)<2: return np.repeat(v,n,0)
    return v[[(x if x<len(v) else 2*len(v)-2-x) for x in (k%(2*len(v)-2) for k in range(n))]]
j_ET=json.load(open('voz/E.json'))['par'][2]-.05
def archivo(k,s):
    if k=='A': return ('AT',0) if s<CO['AT']-.05 else ('A2',CO['AT'])
    if k=='C': return ('CT',0) if s<CO['CT']-.05 else ('C2',CO['CT'])
    if k=='E': return ('ET',0) if s<j_ET and os.path.exists('av/ET.mp4') else ('E',0) if s<CE-.05 else ('R',CE)
    return {'T':'L'}.get(k,k),0
def av(t,n,alfa=False):
    o=[];k=0
    while k<n:
        tt=t+k/F;q=max([j for j,l in enumerate(LT) if l[0]<=tt+1e-6] or [0]);l=LT[q];m=min(n-k,max(1,int(np.ceil((l[1]-tt)*F-1e-6)))) if q<len(LT)-1 else n-k
        f,b=archivo(l[2],l[3]);st=(l[3]-b+(tt-l[0])*SPD)/AVR+.8;v=leer('avatar/L_key.mov' if alfa else f'av/{f}.mp4',st,m,SPD/AVR,alfa)
        o.append(llena(v,m));k+=m
    return np.concatenate(o)
def zoom(v,z,cy=.3):
    if z==1: return v
    w,h=int(W/z)//2*2,int(H/z)//2*2;x=(W-w)//2;y=int((H-h)*cy);return np.stack([cv2.resize(f[y:y+h,x:x+w],(W,H)) for f in v])
fondo=None
def bg():
    global fondo
    if fondo is None: fondo=np.asarray(Image.open('caro/caro_A.png').convert('RGB').resize((W,H)).transpose(Image.FLIP_LEFT_RIGHT).crop((330,0,720,693)).resize((W,H)).filter(ImageFilter.GaussianBlur(13))).astype(np.float32)
    return fondo
def sobre(b,k):
    a=k[...,3:].astype(np.float32)/255;return (b*(1-a)+k[...,:3]*a).astype(np.uint8)
def inset(im,k,i):
    if i==0:
        q=Image.fromarray(im);d=ImageDraw.Draw(q);d.rectangle((14,985,560,1088),fill=WH);d.text((226,1012),'¿DEJASTE DE USAR MUSCULOSA',font=fit('B','¿DEJASTE DE USAR MUSCULOSA',400,30),fill=BK,anchor='mm');d.text((226,1056),'POR EL CHAU CHAU?',font=ft('B',28),fill=BK,anchor='mm');im=np.array(q)
    s=.78;g=cv2.resize(k,(int(W*s),int(H*s)),interpolation=cv2.INTER_AREA);y=645;h=H-y;g=g[:h];a=g[...,3];o=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),(3,3),0);x=276;w=W-x;g,a,o=g[:,:w],a[:,:w],o[:,:w]
    z=im[y:H,x:W].astype(np.float32);o=o[...,None]/255.;a=a[...,None]/255.;z=z*(1-o)+255*o;im[y:H,x:W]=(z*(1-a)+g[...,:3]*a).astype(np.uint8);return im
CEL={'006':7,'010':10,'036':15,'026':5,'020':7}
def celu(v):
    # cambia «COM MARIA» por «con MARÍA» en la pantalla del celular
    T=leer(glob.glob('orig/006_*.mp4')[0],42.85,1)[0][225:300,290:470]
    for k in range(len(v)):
        r=cv2.matchTemplate(v[k,185:340,250:510],T,cv2.TM_CCOEFF_NORMED);_,q,_,p=cv2.minMaxLoc(r)
        if q<.5: continue
        dx,dy=250+p[0]-290,185+p[1]-225;z=Image.fromarray(v[k]);col=tuple(int(c) for c in np.median(v[k,262+dy:292+dy,330+dx:345+dx].reshape(-1,3),0))
        n=Image.new('RGBA',(460,100),(0,0,0,0));d=ImageDraw.Draw(n);d.rectangle((2,20,436,82),fill=col);d.text((230,52),'con MARÍA',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia.ttf',74),fill=(214,170,92),anchor='mm');n=n.rotate(2.2,resample=Image.BICUBIC).resize((115,25),Image.LANCZOS)
        z.paste(n,(349+dx,267+dy),n);v[k]=np.asarray(z)
    return v
LIS=np.asarray(Image.open('app/lista.png').convert('RGB'));NAV=np.asarray(Image.open('app/nav.png').convert('RGB'));PLAY=np.asarray(Image.open('app/play.png').convert('RGB'));END=np.asarray(Image.open('app/fin.png').convert('RGB'));T8=np.asarray(Image.open('app/t008.png').convert('RGB')) if S=='008' else None
# ---------- subtitulos
SY={'cap':895,'bl':1000,'caja':1030,'dos':905,'pan':0}[EST];GR=[];c=[]
pw=[s for s in SUB if s[0]=='p'];mx,mc={'cap':(3,19),'bl':(3,20),'caja':(4,24),'dos':(5,28),'pan':(3,17)}[EST]
for i,s in enumerate(pw):
    c.append(s);nx=pw[i+1] if i+1<len(pw) else None
    if not nx or nx[4]!=s[4] or re.search(r'[.?!:;,]»?$',s[3]) or len(c)>=mx or sum(len(z[3])+1 for z in c)+len(nx[3])>mc: GR.append(('p',c[0][1],c[-1][2],' '.join(z[3] for z in c)));c=[]
GR=[s for s in SUB if s[0]=='h']+GR
def contorno(d,x,y,t,f,c,g=6): d.text((x,y),t,font=f,fill=c,anchor='lm',stroke_width=g,stroke_fill=BK)
def subim(g,ang=None):
    h=g[0]=='h';t=g[3].strip('«»');im=Image.new('RGBA',(W,240));d=ImageDraw.Draw(im);pl=t.split()
    def dos(p,f,m):
        if len(p)<2 or f.getlength(' '.join(p))<=m: return [p]
        k=min(range(1,len(p)),key=lambda k:abs(len(' '.join(p[:k]))-len(' '.join(p[k:]))));return [p[:k],p[k:]]
    if EST=='caja' and h or EST=='caja':
        f=ft('A',32);L=dos([x.upper().strip('.,') if not h else x.upper() for x in pl],f,560)
        for i,p in enumerate(L): caja(d,360,120+(i-(len(L)-1)/2)*46,' '.join(p),fit('A',' '.join(p),640,32),BK,WH,12,2)
    elif EST=='dos' or (h and S in('005','039')):
        f=ft('V',30);L=dos(pl,f,470)
        if h and S=='039':
            d.rounded_rectangle((62,62,658,178),18,fill=(16,16,16,238))
            for i,p in enumerate(L): x=' '.join(p);d.text((360,120+(i-(len(L)-1)/2)*48),x,font=fit('V',x,560,33),fill=YE if i==len(L)-1 else WH,anchor='mm')
            return im
        for i,p in enumerate(L):
            ult=i==len(L)-1;x=' '.join(p);x=x.upper() if ult and EST=='dos' else x;caja(d,360,120+(i-(len(L)-1)/2)*56,x,fit('V',x,600,30),YE if ult else WH,(18,18,18,205),14,8)
    elif EST in('cap','pan'):
        up=[x.upper().strip('.') for x in pl];s=43 if EST=='cap' else 27;m=600 if EST=='cap' else 350;L=dos(up,ft('A',s),m)
        if h and len(L)==2 and max(ft('A',s).getlength(' '.join(p)) for p in L)>660: s=36
        lar=max(up,key=len)
        for i,p in enumerate(L):
            f=fit('A',' '.join(p),680 if EST=='cap' else 368,s);w=f.getlength(' '.join(p));x=360-w/2;y=120+(i-(len(L)-1)/2)*s*1.32
            for q in p: contorno(d,x,y,q,f,YE if q==lar else WH,7 if EST=='cap' else 5);x+=f.getlength(q+' ')
    else:
        f=ft('B',46);L=dos(pl,f,ang or 560)
        for i,p in enumerate(L): x=' '.join(p);f=fit('B',x,ang or 640,46);contorno(d,360-f.getlength(x)/2,120+(i-(len(L)-1)/2)*56,x,f,WH,7)
    return im
peq=Image.new('RGBA',(W,40));ImageDraw.Draw(peq).text((360,20),'Dramatización · Personajes creados con IA',font=ft('B',17),fill=(255,255,255,200),anchor='mm',stroke_width=1,stroke_fill=(0,0,0,150))
wr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',f'out/{K}_f.wav','-map','0:v','-map','1:a','-c:v','h264_videotoolbox','-allow_sw','1','-b:v','2600k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'out/{K}.mp4'],stdin=subprocess.PIPE)
na=0;cs=(None,None)
for a,b,i,ini,q in SEG:
    f0,f1=round(a*F),round(min(b,LIM)*F);n=f1-f0
    if n<=0: continue
    ty=tp(i) if i>=0 else 'E'
    if ty=='E': V=np.repeat(END[None],n,0)
    elif ty=='X':
        lk=LT[q][2]=='T';V=av(a,n);V=zoom(V,[1,1.14,1.06,1.2][na%4] if LT[q][2]!='A' or LT[q][3]>30 else [1,1.06][na%2]);na+=1
    elif ty=='P': V=np.repeat(PLAY[None],n,0)
    elif ty=='L':
        V=[]
        for k in range(n): y=int((k/max(1,n))**1*(LIS.shape[0]-1400));z=LIS[y:y+H].copy();z[-124:]=NAV;V.append(z)
        V=np.stack(V)
    else:
        pa,pb=PL[i][0]+(.06 if a>0 else 0),PL[i][1]-.07;pa=PL[i][0]+1.95 if {'000':9,'005':15,'039':14,'037':35}.get(S)==i else pa;st=pa if ini-pa<.5 else min(ini,pb-.8);D=n/F;ex=''
        if q==-1: sp=1;st=a
        else: sp=min(1.35,max(.6,max(.3,pb-st)/D))
        if S=='008': ex=',crop=iw*0.4722:ih*0.6711:iw*0.4875:ih*0.0467'
        V=llena(leer(SRC,st,min(n,max(2,int((PL[i][1]-st)/sp*F))) if q>=0 else n,sp,ex=ex),n);V=limpia(V,i)
        if CEL.get(S)==i: V=celu(V.copy())
        if ty=='I': kk=av(a,n,True);V=np.stack([inset(V[k].copy(),kk[k],i) for k in range(n)])
        if ty=='S':
            kk=av(a,n);m=np.clip((700-np.arange(H))/50,0,1)[:,None,None];V=np.stack([(V[k]*(1-m)+np.roll(kk[k],-22,0)*m).astype(np.uint8) for k in range(n)])
    for k in range(n):
        t=(f0+k)/F
        if S=='008' and ty!='E':
            z=V[k];z=z if ty not in 'XP' else z;Y=T8.copy();Y[352:1044,300:684]=cv2.resize(z[:,5:715],(384,692),interpolation=cv2.INTER_AREA);im=Image.fromarray(Y)
        else: im=Image.fromarray(V[k].copy())
        if i>=0: rotulos(im,i)
        if ty=='E':
            d=ImageDraw.Draw(im);o=int(10*np.sin(t*7));d.polygon([(335,1190+o),(385,1190+o),(360,1232+o)],fill=(247,201,72))
        elif S!='008': im.paste(peq,(0,1236),peq)
        g=next((g for g in reversed(GR) if g[1]-.05<=t),None)
        if g and ty!='E' and t<=g[2]+.3:
            if cs[0] is not g: cs=(g,subim(g,400 if ty=='I' and S=='010' else None))
            if EST=='pan': im.paste(cs[1],(492-360,806-120),cs[1])
            elif ty=='I' and S=='010': im.paste(cs[1],(-138,(880 if i==0 else 1000)-120),cs[1])
            else: im.paste(cs[1],(0,(790 if g[0]=='h' and S=='039' else 1030 if g[0]=='p' and S=='037' else SY)-120),cs[1])
        wr.stdin.write(im.tobytes())
wr.stdin.close();wr.wait();print(K,'historia',T0,'total',round(TOT,1),'s',len(SEG),'tomas',na,'avatar',round(os.path.getsize(f'out/{K}.mp4')/1e6,1),'MB',flush=True)
