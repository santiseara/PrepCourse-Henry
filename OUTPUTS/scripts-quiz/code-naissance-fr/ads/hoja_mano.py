# hoja de papel donde la cuenta se escribe sola, sincronizada con la voz
import os,math,random,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H,F=720,1280,25; FF=os.path.expanduser('~/bin/ffmpeg')
HAND='/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf'
INK=(27,52,110); RED=(196,58,38)
_bg=None
def fondo():
    global _bg
    if _bg is None:
        rng=np.random.default_rng(4); w,h=900,1600
        # mesa de madera
        y=np.arange(h)[:,None]; x=np.arange(w)[None,:]
        g=np.sin(x/9+np.sin(y/170)*2.2+rng.normal(0,.12,(h,w)))*7+np.sin(x/41+y/900)*9
        m=np.stack([96+g,62+g*.75,38+g*.5],2)+rng.normal(0,3,(h,w,1))
        im=Image.fromarray(np.clip(m,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))
        # hoja cuadriculada
        pw,ph=760,1330; p=np.full((ph,pw,3),(250,246,234),float)+rng.normal(0,2.2,(ph,pw,1)); p=Image.fromarray(np.clip(p,0,255).astype('uint8')); d=ImageDraw.Draw(p)
        for k in range(0,pw,38): d.line((k,0,k,ph),fill=(203,217,230),width=1)
        for k in range(0,ph,38): d.line((0,k,pw,k),fill=(203,217,230),width=1)
        d.line((96,0,96,ph),fill=(232,150,150),width=2)
        for k in range(6): d.ellipse((30,130+k*215,58,158+k*215),fill=(70,45,28))
        p=p.convert('RGBA'); sh=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(sh).rectangle((82,142,82+pw,142+ph),fill=(0,0,0,170))
        im=im.convert('RGBA'); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20))); im.alpha_composite(p,(70,128))
        # luz de lámpara
        yy,xx=np.mgrid[0:h,0:w]; r=np.hypot((xx-330)/760,(yy-430)/1150); v=np.clip(1.08-.52*r**1.7,.35,1.08)
        a=np.asarray(im.convert('RGB')).astype(float)*v[...,None]*np.array([1.02,.985,.93]); _bg=Image.fromarray(np.clip(a,0,255).astype('uint8'))
    return _bg.copy()
def lapicera():
    S=3; im=Image.new('RGBA',(330*S,330*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    # diagonal: punta en (0,0) hacia abajo-derecha
    def q(a,b,wa,wb,c):
        n=(-.7071,.7071); u=.7071
        P=[(a*u+n[0]*wa,a*u+n[1]*wa),(b*u+n[0]*wb,b*u+n[1]*wb),(b*u-n[0]*wb,b*u-n[1]*wb),(a*u-n[0]*wa,a*u-n[1]*wa)]
        d.polygon([(x*S+6*S,y*S+6*S) for x,y in P],fill=c)
    q(0,34,.8,7,(212,172,88,255)); q(10,33,.5,1,(110,80,30,255)); q(34,42,8,10,(235,205,130,255)); q(42,150,10,14,(22,30,48,255)); q(46,148,3,4,(70,86,120,255)); q(150,162,15,15,(222,184,96,255)); q(162,400,15,15,(26,36,58,255)); q(164,400,4,4,(80,96,130,255))
    return im.resize((330,330),Image.LANCZOS)
PEN=None
def render(lineas,dur,out,t0=0.0,zoom=(1.0,1.10),centro=(.5,.42)):
    """lineas: (texto,x,y,tam,color,t_ini,t_fin) o ('O',cx,cy,r,color,t_ini,t_fin) círculo o ('_',x1,y,x2,color,ti,tf) raya. coords sobre 900x1600"""
    global PEN
    if PEN is None: PEN=lapicera()
    base=fondo(); caps=[]
    for L in lineas:
        k,a,b,c,col,ti,tf=L; ly=Image.new('RGBA',base.size,(0,0,0,0)); d=ImageDraw.Draw(ly)
        if k not in('O','_'):
            f=ImageFont.truetype(HAND,c); d.text((a,b),k,font=f,fill=col+(238,)); bb=d.textbbox((a,b),k,font=f)
            pos=[]; x=a
            for ch in k: w=d.textlength(ch,font=f); pos.append((x,x+w,ch)); x+=w
            caps.append(('T',ly,bb,ti,tf,pos))
        else: caps.append((k,None,L,ti,tf,None))
    p=subprocess.Popen([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    N=round(dur*F); fija=base.convert('RGBA'); hechas=set(); last=(520,900)
    for n in range(N):
        t=t0+n/F; tip=None; fr=None
        for i,c in enumerate(caps):
            if i in hechas or t<c[3]: continue
            q=min(1,(t-c[3])/max(.05,c[4]-c[3]))
            if c[0]=='T':
                x0,y0,x1,y1=c[2]; xx=x0+(x1-x0)*q
                m=c[1].crop((0,0,int(xx)+1,base.size[1]))
                tgt=fija if q>=1 else (fr or fija.copy())
                tgt.alpha_composite(m if q<1 else c[1],(0,0))
                if q<1: fr=tgt; tip=(xx,(y0+y1)/2+math.sin(t*31)*(y1-y0)*.36)
            else:
                L=c[2]; tgt=fija if q>=1 else (fr or fija.copy()); d=ImageDraw.Draw(tgt)
                if c[0]=='O':
                    _,cx,cy,r,col,_,_=L; P=[(cx+r*(1+.03*math.sin(3*a))*math.cos(a-1.9),cy+r*.93*math.sin(a-1.9)+a*1.2) for a in np.linspace(0,6.75*q,int(70*q)+2)]
                else:
                    _,x1,y,x2,col,_,_=L; P=[(x1+(x2-x1)*s,y+math.sin(s*5)*2) for s in np.linspace(0,q,int(30*q)+2)]
                d.line(P,fill=col+(255,),width=8,joint='curve')
                if q<1: fr=tgt; tip=P[-1]
            if q>=1: hechas.add(i)
        cur=(fr or fija).copy()
        if tip is None: tip=(last[0]*.86+655*.14,last[1]*.86+1080*.14)
        last=tip
        sh=Image.new('RGBA',PEN.size,(0,0,0,0)); sh.paste((0,0,0,90),(0,0),PEN); 
        cur.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)),(int(tip[0])+8,int(tip[1])+12)); cur.alpha_composite(PEN,(int(tip[0])-6,int(tip[1])-6))
        z=zoom[0]+(zoom[1]-zoom[0])*(n/max(1,N-1)); cw,ch=900/z*.86,1600/z*.86; cx=900*centro[0]; cy=1600*centro[1]
        x=min(max(0,cx-cw/2),900-cw); y=min(max(0,cy-ch/2),1600-ch)
        p.stdin.write(cur.convert('RGB').resize((W,H),Image.BICUBIC,box=(x,y,x+cw,y+ch)).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    render([('14 / 06 / 1958',215,330,92,INK,.2,1.8),('1+4+6+1+9+5+8',190,520,82,INK,2,3.6),('= 34',560,660,92,INK,3.7,4.2),('3 + 4 = 7',260,820,110,INK,4.3,5.2),('O',640,890,92,RED,5.2,5.8)],6.5,'build/test.mp4')
