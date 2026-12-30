# final.py parte i N : pega clips + subtitulos por tramo (paralelo). Subtitulos: texto del GUION con tiempos del audio, 3-4 palabras, activa amarilla
import json,re,sys,subprocess,unicodedata,numpy as np
from PIL import Image,ImageDraw,ImageFont
from plan import P
from motas import limpiar,raya
F=30;i,N=int(sys.argv[1]),int(sys.argv[2])
C=json.load(open('clips.json'));B={t['id']:t['x'] for t in json.load(open('bloques.json'))}
S=[];off=0
for b in P:
    J=json.load(open(f'voz2/{b}.json'));W=J['w'];m={int(a):v for a,v in J['m'].items()};g=0;ws=[]
    for w in re.sub(r'\s+([?!:;])',r'~\1',B[b]).split():
        t=re.findall(r'[a-z0-9]+',''.join(c for c in unicodedata.normalize('NFD',w.lower().replace('œ','oe')) if not unicodedata.combining(c)))
        h=[m[g+j] for j in range(len(t)) if g+j in m];g+=len(t)
        ws.append([w,W[h[0]][1] if h else None,W[h[-1]][2] if h else None])
    for k,w in enumerate(ws):
        if w[1] is None:
            a=ws[k-1][2] if k else 0;n=next((q for q in range(k,len(ws)) if ws[q][1] is not None),None);z=ws[n][1] if n is not None else J['dur'];c=(n if n is not None else len(ws))-k
            w[1]=a;w[2]=a+max(.05,(z-a)/c)
    cur=[]
    for k,w in enumerate(ws):
        cur.append([w[0],off+w[1],off+w[2]])
        if re.search(r'[.?!,:;]$',w[0]) or len(cur)>=4 or sum(len(x[0]) for x in cur)>21 or k==len(ws)-1: S.append(cur);cur=[]
    off+=J['dur']
AF={}
for k,s in enumerate(S):
    e=min(s[-1][2]+.35,S[k+1][0][1] if k+1<len(S) else 1e9)
    for fr in range(round(s[0][1]*F),round(e*F)): AF[fr]=(k,max([q for q,w in enumerate(s) if round(w[1]*F)<=fr],default=0))
TF='/Users/santiagoseara/Library/Fonts/BarlowCondensed-ExtraBold.ttf';FT=ImageFont.truetype(TF,54);cache={}
def sub(k,a):
    if (k,a) in cache: return cache[k,a]
    ws=[re.sub(r'[.,;:]$','',w[0]).replace('~',' ').upper() for w in S[k]];sp=14;L=[FT.getlength(w) for w in ws];tot=sum(L)+sp*(len(ws)-1)
    im=Image.new('RGBA',(1280,84),(0,0,0,0));d=ImageDraw.Draw(im);x=(1280-tot)/2
    for q,w in enumerate(ws): d.text((x,42),w,font=FT,fill=(255,214,10) if q==a else 'white',anchor='lm',stroke_width=5,stroke_fill=(0,0,0));x+=L[q]+sp
    A=np.asarray(im).astype(np.float32);cache.clear();cache[k,a]=(A[...,:3],A[...,3:]/255);return cache[k,a]
SL=np.zeros(C[-1]['f1']+1,bool)
for c in C:
    if isinstance(c['x'],str): SL[c['f0']:c['f1']]=True
RY=np.zeros(C[-1]['f1']+1,bool)
for c in C:
    if c['x'] in (337,340): RY[c['f0']:c['f1']]=True
n=len(C);a,z=n*i//N,n*(i+1)//N;f0,f1=C[a]['f0'],C[z-1]['f1']
open(f'clips/l{i}.txt','w').write(''.join(f"file '{j:04d}.mp4'\n" for j in range(a,z)))
src=subprocess.Popen(['ffmpeg','-v','error','-f','concat','-safe','0','-i',f'clips/l{i}.txt','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<24)
wr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-c:v','h264_videotoolbox','-b:v','3500k','-g','60','-pix_fmt','yuv420p',f'clips/F{i:02d}.mp4'],stdin=subprocess.PIPE)
# tramos donde Walter habla a camara (avatar): reemplaza el cuadro entero, alineado al audio
HB=json.load(open('walter/habla.json'));OFFS=float(open('walter/desfase.txt').read());O={};q_=0
for b_ in P: O[b_]=q_;q_+=json.load(open(f'voz2/{b_}.json'))['dur']
LIM=sorted({c['f0'] for c in C}|{C[-1]['f1']});snap=lambda f:min(LIM,key=lambda x:abs(x-f)) if min(abs(x-f) for x in LIM)<=9 else f
TR=[(snap(round((O[v]+a_)*F)),snap(round((O[v]+z_)*F)),t_-a_-O[v]) for v,a_,z_,t_ in HB]
hp=None
def habla(fr):
    global hp
    for a_,z_,d_ in TR:
        if a_<=fr<z_:
            if hp is None or hp[1]!=(a_,z_):
                if hp: hp[0].kill()
                st=max(0,fr/F+d_+OFFS)
                hp=(subprocess.Popen(['ffmpeg','-v','error','-ss',f'{st:.3f}','-i','walter/habla.mp4','-vf','fps=30,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<24),(a_,z_),[None])
            x=hp[0].stdout.read(2764800)
            if len(x)==2764800: hp[2][0]=x
            return hp[2][0]
for fr in range(f0,f1):
    b=src.stdout.read(2764800)
    if len(b)<2764800: print('CORTO',i,fr);break
    I=np.frombuffer(b,np.uint8).reshape(720,1280,3).copy()
    hh=habla(fr)
    if hh is not None:
        # plano entero y plano corto alternados cada ~7 s, como cortes de camara
        import cv2
        I=np.frombuffer(hh,np.uint8).reshape(720,1280,3).copy();a_=next(a_ for a_,z_,_ in TR if a_<=fr<z_)
        if ((fr-a_)//210)%2: I=cv2.resize(I[0:540,40:1000],(1280,720),interpolation=cv2.INTER_LINEAR)
        b=I.tobytes()
    elif not SL[fr]:
        limpiar(I)
        if RY[fr]: raya(I)
        b=I.tobytes()
    if fr in AF:
        c,al=sub(*AF[fr]);r=I[602:686];r[:]=(r*(1-al)+c*al).astype(np.uint8);b=I.tobytes()
    wr.stdin.write(b)
wr.stdin.close();wr.wait();print('parte',i,f1-f0)
