import sys,os,json,re,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from plan import PLAN; import hoja_mano as HM
FF=os.path.expanduser('~/bin/ffmpeg'); FD=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts/'); SFX=os.path.expanduser('~/SFX/alias/')
MO=FD+'Montserrat-ExtraBold.ttf'; BA=FD+'BarlowCondensed-ExtraBold.ttf'; MUS=os.path.expanduser('~/Desktop/retrato-del-amor/.taller/musica/nastelbom-advertising-424209.mp3')
W,H,F=720,1280,25; PJ=json.load(open('pos.json')); D=PJ['dur']; POS=PJ['pos']; OFF=json.load(open('offset.json')); G=json.load(open('guiones.json'))
run=lambda a:subprocess.run([FF,'-y','-v','error']+[str(x) for x in a],check=True)
def placa(out,r,w,y0,big=60):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); y=y0
    for t,bg,fg in ((r,'#1B346E','#FFE94A'),(w,'#FFFFFF','#1b1b1b')):
        s=big
        while d.textlength(t,font=ImageFont.truetype(BA,s))>620: s-=1
        f=ImageFont.truetype(BA,s); tw=d.textlength(t,font=f); h=int(s*1.32); d.rounded_rectangle((W/2-tw/2-22,y,W/2+tw/2+22,y+h),10,fill=bg); d.text((W/2,y+h/2),t,font=f,fill=fg,anchor='mm'); y+=h+6
    im.save(out)
def extras(B):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(MO,17); t='Histoire mise en scène'; d.rounded_rectangle((18,22,38+d.textlength(t,font=f),54),8,fill=(0,0,0,120)); d.text((28,28),t,font=f,fill=(255,255,255,225)); im.save(B+'/sello.png')
    a=Image.new('RGBA',(160,200),(0,0,0,0)); ImageDraw.Draw(a).polygon([(55,0),(105,0),(105,105),(155,105),(80,195),(5,105),(55,105)],fill='white'); a.save(B+'/flecha.png')
def main(n):
    B=f'build/{n:02d}'; shutil.rmtree(B,ignore_errors=True); os.makedirs(B); hook,pl=PLAN[n]; dur=D[str(n)]; T=round((dur+.7)*F)/F; look,p0=POS[str(n)]; off=OFF[str(n)]
    WD=json.load(open(f'voz/T{n:02d}.json')); fin=max(T-3.3,0); jobs=[]; efx=[]; alt=0; hojas=[]
    for j,s in enumerate(pl):
        a=s[0]; b=pl[j+1][0] if j+1<len(pl) else T; fa,fb=round(a*F),round(b*F); nf=fb-fa; o=f'{B}/s{j:02d}.mp4'; enc=['-an','-r',F,'-frames:v',nf,'-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',o]
        if s[1]=='C':
            z=[1,1.17,1.07][alt%3]; alt+=1; cw,ch=int(W/z)//2*2,int(H/z)//2*2
            jobs.append(['-ss',f'{p0+off+fa/F:.3f}','-i',f'heygen/{look}.mp4','-vf',f"fps={F},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},crop={cw}:{ch}:(iw-{cw})/2:{int((H-ch)*.2)},scale={W}:{H}:flags=lanczos,tpad=stop_mode=clone:stop_duration=2,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709"]+enc)
        elif s[1]=='V':
            jobs.append(['-ss',s[3],'-i',f'tt/clips/{s[2]}.mp4','-vf',f"fps={F},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709"]+enc); efx.append((a,'papel',.2))
        else:
            hojas.append((s[2],nf/F,o,fa/F,(1.0,1.07) if j%2 else (1.07,1.0)))
            if j: efx.append((a,'papel',.2))
            for l in s[2]: efx.append((l[5],'scribble',.2,min(1.6,l[6]-l[5])))
    with ThreadPoolExecutor(3) as e: list(e.map(run,jobs))
    for li,d,o,t0,z in hojas: HM.render(li,d,o,t0,z)
    open(B+'/l.txt','w').write(''.join(f"file 's{j:02d}.mp4'\n" for j in range(len(pl))))
    ts=lambda x:f"{int(x//3600)}:{int(x//60%60):02d}:{x%60:05.2f}"
    g=[];c=[]
    for w in WD:
        if c and (len(c)==3 or len(' '.join(z[0] for z in c+[w]))>19 or c[-1][0][-1] in '.?!:,'): g.append(c);c=[]
        c.append(w)
    g.append(c); E=[]
    for i,q in enumerate(g):
        ge=min(g[i+1][0][1] if i+1<len(g) else dur+.25,q[-1][2]+.7)
        for k,w in enumerate(q):
            b=q[k+1][1] if k+1<len(q) else ge
            if b-w[1]>.02: E.append(f"Dialogue: 0,{ts(w[1])},{ts(b)},S,,0,0,0,,"+'{\\an5\\pos(360,960)}'+' '.join(('{\\c&H00E8FF&}'+z[0]+'{\\c&HFFFFFF&}') if z is w else z[0] for z in q))
    open(B+'/s.ass','w').write(f"[Script Info]\nPlayResX: {W}\nPlayResY: {H}\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: S,Montserrat ExtraBold,54,&H00FFFFFF,&H00000000,&H80000000,0,1,5,2,5,30,30,30,1\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"+'\n'.join(E))
    placa(B+'/placa.png',*hook,1030); placa(B+'/cierre.png','FAIS LE TEST GRATUIT','avec ta date de naissance',430,78); extras(B)
    hk=' '.join(re.split(r'(?<=[.?!])\s+',G[str(n)])[:2]); hk=re.sub(r'[/:?¿*"<>|]','',hk).strip(' .'); hk=re.sub(r'\s+',' ',hk); out=f'../anuncios/CN{n:02d} - {hk}.mp4'
    for z in os.listdir('../anuncios'):
        if z.startswith(f'CN{n:02d} '): os.remove('../anuncios/'+z)
    au=['-i',f'voz/F{n:02d}.wav','-stream_loop','-1','-i',MUS]; xi='';mx='[v][m]'
    for i,x in enumerate(efx): au+=['-i',SFX+x[1]+'.wav']; l=x[3] if len(x)>3 else 1.2; xi+=f"[{7+i}:a]aformat=channel_layouts=stereo,atrim=0:{l:.2f},volume={x[2]},adelay={max(0,int(x[0]*1000)-40)}:all=1[e{i}];"; mx+=f'[e{i}]'
    fc=(f"[0:v]split[c1][c2];[c2]trim=start={fin},setpts=PTS-STARTPTS,gblur=sigma=14,eq=brightness=-0.12,setpts=PTS+{fin}/TB[bl];[c1][bl]overlay=eof_action=pass:enable='gte(t,{fin})'[z0];"
        f"[z0][1:v]overlay=enable='lt(t,3.2)'[z1];[z1][2:v]overlay[z2];[z2][3:v]overlay=enable='gte(t,{fin})'[z3];[z3][4:v]overlay=x=280:y='670+18*sin(t*7)':enable='gte(t,{fin})'[z4];[z4]ass={B}/s.ass:fontsdir={FD}[vo];"
        "")
    fc=fc.rstrip(';'); ax=xi.replace('[7:a]','[7:a]')
    import re as R
    ax=R.sub(r'\[(\d+):a\]',lambda m:f"[{int(m[1])-5}:a]",xi)
    run(au+['-filter_complex',f"[0:a]aformat=channel_layouts=stereo,apad=whole_dur={T}[v];[1:a]atrim=0:{T},volume=0.10,afade=t=in:d=0.6,afade=t=out:st={T-1.2}:d=1.2[m];{ax}{mx}amix=inputs={2+len(efx)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[ao]",'-map','[ao]','-t',T,B+'/mix.wav'])
    run(['-f','concat','-i',B+'/l.txt','-i',B+'/placa.png','-i',B+'/sello.png','-i',B+'/cierre.png','-i',B+'/flecha.png','-i',B+'/mix.wav','-filter_complex',fc,'-map','[vo]','-map','5:a','-t',T,'-r',F,'-c:v','libx264','-preset','medium','-crf','20','-maxrate','1650k','-bufsize','3300k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out])
    print(n,T,'s',len(pl),'planos',round(os.path.getsize(out)/1e6,1),'MB',out,flush=True)
for n in map(int,sys.argv[1:]): main(n)
