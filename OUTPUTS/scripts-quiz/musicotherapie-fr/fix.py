import subprocess,sys,json,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
FF=os.path.expanduser('~/bin/ffmpeg'); b=sys.argv[1]; R=json.load(open('cuts.json'))[b]
W,H=720,1280; OR=(236,118,30); PU=(74,38,133)
F=lambda s:ImageFont.truetype('Anton.ttf',s)
cs=[];off=0
for x,y in R: cs.append(round((x-off)*30)); off+=y-x
A=cs[-1]-15; Z=cs[-1]+(170 if b in('13','31','52') else 20); FB=W*H*3
def dec(): return subprocess.Popen([FF,'-v','error','-threads','2','-i',f'out/{b}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
raw=subprocess.run([FF,'-v','error','-i',f'out/{b}.mp4','-vf',f'trim=start_frame={A}:end_frame={Z},setpts=PTS-STARTPTS','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).copy(); n=len(v); N0=cs[0]; cs=[c-A for c in cs]
def hold(a,z,k): v[a:z]=v[k]
def sticker(t1,s1,t2,s2,cx,cy,w,h,ang):
    S=Image.new('RGBA',(w+80,h+80),(0,0,0,0)); d=ImageDraw.Draw(S)
    hh=int(h*.38)
    d.rounded_rectangle((40,40+hh,40+w,40+h),22,fill=PU,outline='white',width=7)
    d.rounded_rectangle((40,40,40+w-16,40+hh+6),18,fill=OR,outline='white',width=7)
    d.text((40+(w-16)/2,40+hh/2+3),t1,font=F(s1),fill='white',anchor='mm'); d.text((40+w/2,40+hh+(h-hh)/2),t2,font=F(s2),fill='white',anchor='mm')
    S=S.rotate(ang,Image.BICUBIC); L=Image.new('RGBA',(W,H),(0,0,0,0)); L.paste(S,(cx-S.width//2,cy-S.height//2)); return np.asarray(L).astype(np.float32)
def fin(k0,box):
    x0,y0,x1,y1=box; k=k0; ref=np.median(v[k0,y0:y1,x0:x1].reshape(-1,3),0)
    fr=lambda k:(np.abs(v[k,y0:y1,x0:x1].astype(int)-ref).max(-1)<28).mean()
    b0=fr(k0)
    while k<n and fr(k)>b0*.7: k+=1
    return k
def pegar(L,a,z):
    al=L[...,3:]/255
    ys,xs=np.where(L[...,3]>0); s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]
    for k in range(a,z): v[k][s]=(v[k][s]*(1-al[s])+L[...,:3][s]*al[s]).astype(np.uint8)
c=cs[-1]
if b=='04': hold(c-8,c,c-9); hold(c,c+8,c+8)
if b in('17','41'): hold(c-6,c,c-7); hold(c,c+7,c+7)
if b=='13': hold(c-7,c,c-8)
if b in('13','52'):
    x0=0 if b=='13' else 0
    k=fin(c+6,(200,350,530,530))
    L=sticker('PLUS DE',78,'150 FICHES',82,366,392,392,352,6) if b=='13' else sticker('GARANTIE',80,'30 JOURS',96,362,390,404,360,6)
    pegar(L,c,k); hold(k-6,k+11,k-7); print(b,'sticker',c/30,k/30,'de',n/30)
if b=='31':
    hold(c,c+5,c+5); k=fin(c+6,(20,700,700,940))
    y0,y1=395,532; t=np.linspace(0,1,y1-y0)[:,None,None]
    d0=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(d0); f=F(74)
    p=['GARANTIE','30','JOURS']; ws=[d.textlength(q,font=f) for q in p]; g=22; tot=sum(ws)+2*g+36; x=(W-tot)/2
    d.text((x,466),p[0],font=f,fill='white',anchor='lm'); x+=ws[0]+g; d.rounded_rectangle((x,420,x+ws[1]+36,512),10,fill=OR); d.text((x+18,466),p[1],font=f,fill='white',anchor='lm'); x+=ws[1]+36+g; d.text((x,466),p[2],font=f,fill='white',anchor='lm')
    for q in range(c,k):
        r=v[q].astype(np.float32); v[q,y0:y1]=(r[y0-3:y0].mean(0)[None]*(1-t)+r[y1:y1+3].mean(0)[None]*t).astype(np.uint8)
    pegar(np.asarray(d0).astype(np.float32),c,k); hold(k-6,k+11,k-7); print(b,c/30,k/30,n/30)
p=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-i',f'out/{b}.mp4','-map','0:v','-map','1:a','-c:v','libx264','-threads','3','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',f'out/{b}_f.mp4'],stdin=subprocess.PIPE)
q=dec(); i=0; prev=None; held=None
while True:
    f=q.stdout.read(FB)
    if len(f)<FB: break
    if A<=i<A+n: f=v[i-A].tobytes()
    if b=='52':
        if i==N0-7: held=f
        if N0-6<=i<N0: f=held
    p.stdin.write(f); i+=1
p.stdin.close(); assert p.wait()==0
