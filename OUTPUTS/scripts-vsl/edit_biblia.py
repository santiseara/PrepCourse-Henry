# -*- coding: utf-8 -*-
"""Editor de SANTA BIBLIA (español neutro, 2026-12-16). Uso: edit_biblia.py plan.py NN salida.mp4
Toma: ('t',clip,ini[,opciones]) = clip de TikTok · ('a',lamina[,opciones]) = grabado/pintura de dominio público animado.
opciones: fx,fy (foco 0-1), z (zoom inicial), crop=(x0,y0,x1,y1) en fracción, dir=1/-1
"""
import os,sys,json,subprocess,re,random,math
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/private/tmp/claude-501/s/912731814461/scratchpad'; DIR='/Users/santiagoseara/PrepCourse-Henry/OUTPUTS'
W,H,FPS=1080,1920,30
FR=DIR+'/scripts-quiz/fonts/Fraunces.ttf'; MO=DIR+'/scripts-vsl/fonts/Montserrat-ExtraBold.ttf'
SFX=os.path.expanduser('~/SFX/alias/')
ORO=(240,190,80); VER=4
def fr(sz,w=700):
    f=ImageFont.truetype(FR,sz)
    try:
        ax=f.get_variation_axes(); v=[]
        for a in ax:
            n=a['name'].decode() if isinstance(a['name'],bytes) else a['name']
            v.append(w if 'eight' in n else (144 if 'ptical' in n else 0))
        f.set_variation_by_axes(v)
    except Exception: pass
    return f
def run(c,**k): 
    r=subprocess.run(c,capture_output=True,**k)
    if r.returncode: raise SystemExit('ffmpeg: '+r.stderr.decode()[-800:])
exec(open(sys.argv[1]).read()); NN=sys.argv[2]; OUT=sys.argv[3]; P=PLANES[NN]
V=json.load(open(f'{S}/voz/fin/{NN}.json')); WD=V['w']; D=V['dur']; TOT=round((D+0.35)*FPS); TMP=f'{S}/ed/tmp{NN}'; os.makedirs(TMP,exist_ok=True)
def lanzar(o): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
VIN=np.clip(1.08-.62*(((xx-W/2)/(W*.78))**2+((yy-H*.45)/(H*.72))**2),.25,1)[...,None]
FIJO={'d/y_moises01':(.14,.13,.86,.85),'d/y_moises00':(.19,.11,.86,.79),'d/y_moises02':(.05,.02,.95,.86),'d/y_codex01':(.14,.12,.9,.82),'i/01_3a':(.02,.04,.98,.96)}
def recorte(img,a):
    h,w=a.shape[:2]; b=os.path.basename(img)
    if img in FIJO: x0,y0,x1,y1=FIJO[img]
    elif re.match(r'p\d+$',b) and b!='p262':
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); m=((cv2.GaussianBlur(g,(0,0),w/150)<150)*255).astype(np.uint8); m[:, :3]=m[:, -3:]=0
        best=None
        for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]+():
            x,y,ww,hh=cv2.boundingRect(c)
            if ww<w*.8 and hh>h*.4 and ww>w*.4 and x>w*.03 and (best is None or ww*hh>best[2]*best[3]): best=(x,y,ww,hh)
        if not best: best=(int(.26*w),int(.17*h),int(.62*w),int(.62*h)); print('  recorte a mano',b)
        x,y,ww,hh=best; return a[int(y+.025*hh):int(y+.975*hh),int(x+.03*ww):int(x+.97*ww)]
    elif b[0] in 'bo': x0,y0,x1,y1=.035,.03,.965,.965
    elif b[:2]=='t_': x0,y0,x1,y1=.05,.05,.95,.94
    else: x0,y0,x1,y1=.01,.01,.99,.99
    return a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
def arte(img,nf,o,op,seed):
    r=random.Random(seed); a=cv2.imread(f'{S}/art/{img}.jpg')
    if op.get('crop'): x0,y0,x1,y1=op['crop']; h,w=a.shape[:2]; a=a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    a=recorte(img,a)
    if img=='i/09_3a':   # monedas sobre blanco: fondo oscuro cálido
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); m=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8); tmp=a.copy()
        for pt_ in [(2,2),(a.shape[1]-3,2),(2,a.shape[0]-3),(a.shape[1]-3,a.shape[0]-3),(a.shape[1]//2,3)]: cv2.floodFill(tmp,m,pt_,(0,0,0),(9,9,9),(9,9,9),cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
        k_=cv2.GaussianBlur(cv2.dilate(m[1:-1,1:-1],np.ones((7,7))),(0,0),2)[...,None]/255.; a=(a*(1-k_)+np.array([16,22,30])*k_).astype(np.uint8)
    h,w=a.shape[:2]; gris=os.path.basename(img)[0] in 'boxp' or 'moises' in img or img in('i/01_4a',)
    if img=='d/y_codex01': a=np.clip(a.astype(np.float32)*1.35*np.array([.8,.95,1.08]),0,255).astype(np.uint8)
    if gris:
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); lo,hi=np.percentile(g,(3,97)); g=np.clip((g.astype(np.float32)-lo)/(hi-lo+1),0,1)**1.22
        sh=np.array([8,12,16],np.float32); li=np.array([188,226,243],np.float32); a=(sh+(li-sh)*g[...,None]).astype(np.uint8)
    enc=op.get('enc',.60 if w/h>1.15 and op.get('z',1)<1.35 and not gris else 0)
    if enc and W/(w*enc)<H/h:
        nh=int(h); tot=int(w*enc*H/W); fondo=cv2.resize(a,(max(1,w//24),max(1,h//24)),interpolation=cv2.INTER_AREA); fondo=cv2.GaussianBlur(fondo,(0,0),2.2); fondo=cv2.resize(fondo,(w,tot),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.42
        top=int((tot-h)*op.get('alto',.30)); masc=np.ones(h,np.float32); m=int(h*.09); r_=np.linspace(0,1,m); masc[:m]=r_; masc[-m:]=r_[::-1]; masc=masc[:,None,None]
        fondo[top:top+h]=fondo[top:top+h]*(1-masc)+a.astype(np.float32)*masc; a=np.clip(fondo,0,255).astype(np.uint8); h,w=a.shape[:2]; op=dict(op); op['fy']=.5; op['z']=op.get('z',1.03)
    s0=max(W/w,H/h)
    if max(w,h)*s0>4200: pass
    z0=op.get('z',1.06); z1=z0*(1+.045*nf/FPS); 
    if op.get('dir',r.choice([1,-1]))<0: z0,z1=z1,z0
    fx,fy=op.get('fx',.5),op.get('fy',.45); dx=r.choice([-1,1])*.03
    pt=[(r.random()*W,r.random()*H,r.uniform(1.2,4.2),r.uniform(-14,14),r.uniform(-46,-14),r.random()*6.3) for _ in range(34)]
    p=lanzar(o)
    for k in range(nf):
        q=k/max(1,nf-1); z=z0+(z1-z0)*q; s=s0*z
        # leve vaivén de cámara en perspectiva: profundidad
        cx=(fx+dx*(q-.5))*w; cy=fy*h; hw,hh=W/2/s,H/2/s
        cx=min(max(cx,hw),w-hw); cy=min(max(cy,hh),h-hh)
        t=.012*math.sin((q-.5)*2.2)*dx/abs(dx)
        src=np.float32([[cx-hw*(1-abs(t)+t),cy-hh*(1-abs(t)+t)],[cx+hw*(1-abs(t)-t),cy-hh*(1-abs(t)-t)],[cx+hw*(1-abs(t)-t),cy+hh*(1-abs(t)-t)],[cx-hw*(1-abs(t)+t),cy+hh*(1-abs(t)+t)]])
        Mx=cv2.getPerspectiveTransform(src,np.float32([[0,0],[W,0],[W,H],[0,H]]))
        f=cv2.warpPerspective(a,Mx,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        luz=1+.035*math.sin(k/7.+seed)+.02*math.sin(k/3.1)
        f=f*VIN*luz
        ov=np.zeros((H//2,W//2,3),np.float32)
        for (x,y,rr,vx,vy,ph) in pt:
            T=k/FPS; X=int((x+vx*T+10*math.sin(T*1.3+ph))%W/2); Y=int((y+vy*T)%H/2); b=.35+.65*abs(math.sin(T*1.7+ph)); cv2.circle(ov,(X,Y),max(1,int(rr)),(70*b,165*b,235*b),-1,cv2.LINE_AA)
        ov=cv2.resize(cv2.GaussianBlur(ov,(0,0),1.8),(W,H)); f=np.clip(f+ov*.75,0,255).astype(np.uint8)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
SEL=json.load(open(f'{S}/sel.json')); LIM=json.load(open(f'{S}/limpias.json')); TODAS=json.load(open(f'{S}/ventanas.json'))
def clip(c,ini,nf,o,op):
    op=dict(op); key=c; d=nf/FPS
    for k,a,b,y0,y1 in TODAS:
        if k==key and a-1-.01<=ini<b-1:
            op.setdefault('crop',(0,y0,1,y1)); libre=b-1+.35-ini
            if d>libre+.02: op['vel']=max(.45,libre/d); print(f'  {key}:{ini} {d:.1f}s con {libre:.1f}s libres → vel {op["vel"]:.2f}')
            break
    else: print('  sin ventana limpia',key,ini)
    g=cv2.imread(f'{S}/fr/{key}_{int(ini)+2:03d}.jpg'); g=g if g is not None else cv2.imread(f'{S}/fr/{key}_{int(ini)+1:03d}.jpg')
    if g is not None:
        hh=g.shape[0]; fila=np.percentile(g.max(2),96,axis=1)>18; ix=np.where(fila)[0]
        if len(ix):
            y0,y1=ix[0]/hh,(ix[-1]+1)/hh
            if y0>.012 or y1<.988: cr=list(op.get('crop',(0,0,1,1))); cr[1]=max(cr[1],y0+.006); cr[3]=min(cr[3],y1-.006); op['crop']=cr
    c=SEL[c]
    f=f'{S}/tt/clips2/{c}.mp4'
    if not os.path.exists(f): f=f'{S}/tt/clips/{c}.mp4'
    vf=''
    if op.get('crop'): x0,y0,x1,y1=op['crop']; vf+=f'crop=iw*{x1-x0}:ih*{y1-y0}:iw*{x0}:ih*{y0},'
    z=op.get('z',1.0); fx,fy=op.get('fx',.5),op.get('fy',.5)
    vf+=f"setpts=PTS/{op.get('vel',1)},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,scale=iw*{z}:-2,crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},setsar=1,eq=contrast=1.03:brightness=.025:saturation=.92,vignette=PI/7,tpad=stop_mode=clone:stop_duration=2,format=yuv420p"
    run(['ffmpeg','-v','error','-y','-ss',f'{ini:.2f}','-i',f,'-an','-vf',vf,'-frames:v',str(nf),'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-r',str(FPS),o])
# ---- tomas: cada fila = (palabra ancla o segundo, toma) ; el corte cae al empezar esa palabra
nn=lambda t:re.sub(r'[^\wáéíóúñü]','',t.lower())
def ancla(a,desde):
    if isinstance(a,(int,float)): return float(a)
    q=[nn(x) for x in a.split()]
    for i in range(len(WD)-len(q)+1):
        if WD[i][1]>=desde-.01 and [nn(WD[i+j][0]) for j in range(len(q))]==q: return max(0,WD[i][1]-.07)
    raise SystemExit(f'{NN}: no encuentro «{a}» después de {desde:.1f}')
T=[];t=0
for a,tm in P['tomas']: t=ancla(a,t+.05 if T else 0); T.append((t,tm))
T[0]=(0,T[0][1]); cu=[round(x*FPS) for x,_ in T]+[TOT]
for i in range(len(T)):
    d=(cu[i+1]-cu[i])/FPS
    if d<.7 or d>4.6: print(f'  ojo toma {i} dura {d:.1f}s {T[i][1][:3]}')
if '--chequeo' in sys.argv: print(NN,len(T),'tomas ok'); sys.exit()
parts=[]
for i,(t0,tm) in enumerate(T):
    nf=cu[i+1]-cu[i]; o=f'{TMP}/v{i:02d}.mp4'; op=tm[-1] if isinstance(tm[-1],dict) else {}; firma=json.dumps([tm,nf,VER],default=str); g=o+'.txt'
    if not(os.path.exists(g) and open(g).read()==firma and os.path.exists(o)):
        print(' ',i,tm[:3],round(nf/FPS,1),flush=True) if '-v' in sys.argv else None
        if tm[0]=='a': arte(tm[1],nf,o,op,i+int(NN)*31)
        else: clip(tm[1],tm[2],nf,o,op)
        open(g,'w').write(firma)
    parts.append(o)
# ---- gráficos
def txtw(d,t,f,sp=0): return d.textlength(t,font=f)+sp*max(0,len(t)-1)
def esp(d,x,y,t,f,fill,sp):
    for ch in t: d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+sp
def sombra(im,r=14,al=150):
    a=im.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*al/255)); s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(a); s=s.transform(im.size,Image.AFFINE,(1,0,0,0,1,-8)); return Image.alpha_composite(s,im)
def cartel(t,p):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); L=t.split('\n'); sz=76
    while max(d.textlength(l,font=fr(sz)) for l in L)>W-190: sz-=2
    f=fr(sz); w=max(d.textlength(l,font=f) for l in L); lh=int(sz*1.2); y=P.get('gancho_y',270); d.rounded_rectangle(((W-w)/2-38,y-26,(W+w)/2+38,y+lh*len(L)+26),14,fill=(14,12,10,205))
    for l in L: d.text(((W-d.textlength(l,font=f))/2,y),l,font=f,fill=(255,252,242,255)); y+=lh
    sombra(im).save(p)
def rotulo(t,sub,p):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=fr(54,650); g=fr(38,400); tt=t.upper(); w=max(txtw(d,tt,f,3),d.textlength(sub,font=g) if sub else 0); y=880; h=150 if sub else 100
    d.rectangle((0,y,w+110,y+h),fill=(14,12,10,220)); d.rectangle((0,y,12,y+h),fill=ORO+(255,)); esp(d,52,y+16,tt,f,(250,232,190,255),3)
    if sub: d.text((52,y+88),sub,font=g,fill=(240,236,226,255))
    sombra(im).save(p)
def numero(t,sub,p):
    im=Image.new('RGBA',(W,H),(0,0,0,110)); d=ImageDraw.Draw(im); sz=270; ny=P.get('numero_y',760) if not sub else 760
    while d.textlength(t,font=fr(sz,800))>W-150: sz-=6
    f=fr(sz,800); b=d.textbbox((0,0),t,font=f); lay=Image.new('RGBA',(W,H),(0,0,0,0)); e=ImageDraw.Draw(lay); e.text(((W-(b[2]-b[0]))/2-b[0],ny-(b[3]-b[1])/2-b[1]),t,font=f,fill=ORO+(255,))
    if sub:
        sz2=56
        while e.textlength(sub,font=fr(sz2,550))>W-120: sz2-=2
        g=fr(sz2,550); e.text(((W-e.textlength(sub,font=g))/2,760+(b[3]-b[1])/2+50),sub,font=g,fill=(255,252,242,255))
    Image.alpha_composite(im,sombra(lay,18,230)).save(p)
def cita(t,ref,p):
    im=Image.new('RGBA',(W,H),(0,0,0,70)); lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); L=t.split('\n'); sz=70
    while max(d.textlength(l,font=fr(sz,500)) for l in L)>W-250: sz-=2
    f=fr(sz,500); g=fr(38,450); lh=int(sz*1.28); h=lh*len(L)+190; y=P.get('cita_y',1290-h); d.rounded_rectangle((72,y,W-72,y+h),10,fill=(240,229,205,255)); d.rectangle((72,y,W-72,y+10),fill=(150,24,28,255))
    yy_=y+50
    for l in L: d.text((125,yy_),l,font=f,fill=(38,28,20,255)); yy_+=lh
    d.line((125,yy_+22,W-125,yy_+22),fill=(190,170,135,255),width=2); d.text((125,yy_+38),ref,font=g,fill=(150,24,28,255)); Image.alpha_composite(im,sombra(lay,20,200)).save(p)
def boton(p,dy):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=fr(66,750); t='Toca más información'; w=d.textlength(t,font=f); y=1010; d.rounded_rectangle(((W-w)/2-60,y,(W+w)/2+60,y+140),70,fill=ORO+(255,)); d.text(((W-w)/2,y+26),t,font=f,fill=(28,20,12,255))
    for k in range(2): c=y+190+k*62+dy; d.line([(W/2-52,c),(W/2,c+44),(W/2+52,c)],fill=(255,252,242,255),width=15,joint='curve')
    sombra(im).save(p)
G=[];sfx=[]
cartel(P['gancho'],f'{TMP}/g0.png'); G.append((f'{TMP}/g0.png',0,min(P.get('gancho_fin',5.5),D))); sfx.append(('whoosh',0.0,.35))
for k,(a,tipo,x,y_,dur_) in enumerate(P['placas'],1):
    t0=ancla(a,0)+.07; p=f'{TMP}/g{k}.png'; {'rotulo':rotulo,'numero':numero,'cita':cita}[tipo](x,y_,p); G.append((p,t0,t0+dur_)); sfx.append(({'rotulo':'swoosh','numero':'boom','cita':'papel'}[tipo],t0,{'rotulo':.22,'numero':.30,'cita':.45}[tipo]))
tc=ancla('toca más información',D-8); boton(f'{TMP}/c0.png',0); boton(f'{TMP}/c1.png',16); sfx.append(('ding',tc,.3))
G.sort(key=lambda g:g[1])
for a,b in zip(G,G[1:]):
    if a[2]>b[1]+.01: print(f'  placas encimadas {a} {b}')
# ---- subtítulos: 2-3 palabras, activa en dorado
def at(s): s=max(0,s); return f'{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}'
gr=[];c=[]
for i,w in enumerate(WD):
    c.append(i); tx=' '.join(WD[j][0] for j in c)
    sig=len(tx)+1+len(WD[i+1][0]) if i+1<len(WD) else 99
    if re.search(r'[.,:;?!]$',w[0]) or len(c)==3 or sig>18: gr.append(c);c=[]
if c: gr.append(c)
ev=[]
for gi,c in enumerate(gr):
    fin=WD[gr[gi+1][0]][1] if gi+1<len(gr) else D
    if WD[c[0]][1]>=tc-.02: continue
    fin=min(fin,WD[c[-1]][2]+.5,tc)
    for q,i in enumerate(c):
        a=WD[i][1]; b=WD[c[q+1]][1] if q+1<len(c) else fin
        if b<=a: b=a+.04
        tx=' '.join((r'{\c&H50BEF0&}' if j==i else r'{\c&HFFFFFF&}')+re.sub(r'[«»]','',WD[j][0]) for j in c)
        pop=r'{\fscx90\fscy90\t(0,80,\fscx100\fscy100)}' if q==0 else ''
        ev.append(f'Dialogue: 0,{at(a)},{at(b)},S,,0,0,0,,{{\\pos(540,1385)}}{pop}{tx}')
open(f'{TMP}/s.ass','w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Montserrat ExtraBold,{P.get('sub',92)},&H00FFFFFF&,&H00FFFFFF&,&H00100C08&,&H80000000&,-1,0,0,0,100,100,0,0,1,7,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(ev)+'\n')
# ---- audio aparte, WAV continuo
ins=['-i',f'{S}/voz/fin/{NN}.wav','-stream_loop','-1','-i',f'{S}/mus/cama.wav']; fc=f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur=1,asplit[v][k];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={P.get('mus',-11)}dB[m];[m][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=30:release=350[md];"
mx='[v][md]'
for i,(n,t0,v) in enumerate(sfx): ins+=['-i',f'{SFX}{n}.wav']; fc+=f"[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:1.6,afade=t=out:st=1.2:d=0.4,volume={v},adelay={int(t0*1000)}|{int(t0*1000)}[x{i}];"; mx+=f'[x{i}]'
fc+=f"{mx}amix=inputs={len(sfx)+2}:normalize=0:duration=longest,atrim=0:{TOT/FPS:.4f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,asetpts=N/SR/TB,afade=t=out:st={TOT/FPS-.3:.3f}:d=0.3[o]"
run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[o]','-t',f'{TOT/FPS:.4f}','-c:a','pcm_s16le',f'{TMP}/a.wav'])
# ---- montaje
CAT=f'{TMP}/cat.mp4'; ii=[]
for p in parts: ii+=['-i',p]
run(['ffmpeg','-v','error','-y']+ii+['-filter_complex',''.join(f'[{k}:v]settb=1/{FPS},setpts=N,setsar=1[p{k}];' for k in range(len(parts)))+''.join(f'[p{k}]' for k in range(len(parts)))+f'concat=n={len(parts)}:v=1:a=0[o]','-map','[o]','-fps_mode','passthrough','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',CAT])
cnt=int(re.findall(r'frame=\s*(\d+)',subprocess.run(['ffmpeg','-hide_banner','-i',CAT,'-f','null','-'],capture_output=True,text=True).stderr)[-1])
if cnt!=TOT: raise SystemExit(f'{NN}: la unión da {cnt} cuadros y deben ser {TOT}')
ins=['-i',CAT]; fc=f'[0:v]settb=1/{FPS},setpts=N[b0];'; b='b0'
for i,(p,a,z) in enumerate(G,1):
    ins+=['-loop','1','-framerate',str(FPS),'-t',f'{z-a:.3f}','-i',p]; fc+=f"[{i}:v]format=rgba,fade=t=in:st=0:d=0.18:alpha=1,fade=t=out:st={max(.2,z-a-.22):.3f}:d=0.22:alpha=1,setpts=PTS+{a:.3f}/TB[g{i}];[{b}][g{i}]overlay=0:0:eof_action=pass[b{i}];"; b=f'b{i}'
n=len(G)+1
ins+=['-loop','1','-framerate',str(FPS),'-i',f'{TMP}/c0.png','-loop','1','-framerate',str(FPS),'-i',f'{TMP}/c1.png']
fc+=f"[{b}][{n}:v]overlay=0:0:enable='gte(t,{tc:.2f})*lt(mod(t,.6),.3)'[q];[q][{n+1}:v]overlay=0:0:enable='gte(t,{tc:.2f})*gte(mod(t,.6),.3)'[r];[r]ass={TMP}/s.ass:fontsdir={DIR}/scripts-vsl/fonts,format=yuv420p[o]"
run(['ffmpeg','-v','error','-y']+ins+['-i',f'{TMP}/a.wav','-filter_complex',fc,'-map','[o]','-map',f'{n+2}:a','-frames:v',str(TOT),'-fps_mode','cfr','-r',str(FPS),'-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT])
print(NN,'listo',len(T),'tomas',round(TOT/FPS,1),'s')
