import sys,os,json,re,subprocess,shutil,unicodedata
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from plan import PLAN,HOOK
FF=os.path.expanduser('~/bin/ffmpeg'); FD=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts/'); MO=FD+'Montserrat-ExtraBold.ttf'
MUS=os.path.expanduser('~/Desktop/retrato-del-amor/.taller/musica/nastelbom-advertising-424209.mp3'); FL=os.path.expanduser('~/SFX/alias/papel.wav')
W,H,F=720,1280,25; G=json.load(open('guiones.json')); CL=json.load(open('durclips.json'))
run=lambda a:subprocess.run([FF,'-y','-v','error']+[str(x) for x in a],check=True)
N=lambda s:re.findall(r'\w+',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
COL='setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709'
def tiempos(n,WD):
    # cada frase del plan se busca en orden dentro de las palabras del audio
    fl=[(z,w[1]) for w in WD for z in N(w[0])]; k=0; T=[]
    for s in PLAN[n]:
        q=N(s[0])
        for i in range(k,len(fl)-len(q)+1):
            if [a for a,_ in fl[i:i+len(q)]]==q: T.append(fl[i][1]); k=i+1; break
        else: raise SystemExit(f'YD{n:02d}: no encuentro «{s[0]}»')
    T[0]=0; return T
def lamina(kind,name,out):
    S=2; C=Image.new('RGB',(W*S,H*S),'#EADFCB' if kind=='P' else '#FBF8F1')
    if kind=='P':
        p=Image.open(f'paginas/{name}.png').convert('RGB'); pw=628*S; p=p.resize((pw,round(p.height*pw/p.width)),Image.LANCZOS); x,y=(W*S-pw)//2,74*S
        sh=Image.new('L',C.size,0); ImageDraw.Draw(sh).rectangle((x+8,y+22,x+pw+14,y+p.height+26),fill=120); sh=sh.filter(ImageFilter.GaussianBlur(34)); C.paste('#8c7a5e',(0,0),sh); C.paste(p,(x,y)); r=(x,y,pw,p.height)
    else:
        z=name.endswith('2'); im=Image.open(f'img/{name.rstrip("2") if z and name!="guerrero2" else name}_b.png').convert('RGB'); from PIL import ImageChops
        bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>30 else 0).getbbox(); m=30; im=im.crop((max(0,bb[0]-m),max(0,bb[1]-m),min(im.width,bb[2]+m),min(im.height,bb[3]+m)))
        if z and name!='guerrero2': im=im.crop((int(im.width*.12),int(im.height*.38),im.width,int(im.height*.72)))
        k=min(655*S/im.width,800*S/im.height); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); lay=Image.new('RGB',C.size,'white'); lay.paste(im,((W*S-im.width)//2,90*S+(800*S-im.height)//2)); C=ImageChops.multiply(C,lay); r=(0,90*S,W*S,800*S)
        d=ImageDraw.Draw(C); f=ImageFont.truetype(MO,30*S)
        for i,(c,t) in enumerate((('#C8423A','trabaja'),('#4F9160','sostiene'))): cx=(150+i*230)*S; d.ellipse((cx,52*S,cx+26*S,78*S),fill=c); d.text((cx+38*S,65*S),t,font=f,fill='#2b2622',anchor='lm')
    C.save(out); return r
def placa(out,r,w,y0):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); y=y0
    for t,bg,fg,s in ((r,'#5B2A4E','#FFFFFF',46),(w,'#E9B44C','#2b1a05',38)):
        while d.textlength(t,font=ImageFont.truetype(MO,s))>630: s-=1
        f=ImageFont.truetype(MO,s); tw=d.textlength(t,font=f); h=int(s*1.55); d.rounded_rectangle((W/2-tw/2-22,y,W/2+tw/2+22,y+h),10,fill=bg); d.text((W/2,y+h/2),t,font=f,fill=fg,anchor='mm'); y+=h+6
    im.save(out)
def cierre(out):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((70,560,650,690),22,fill='#E9B44C'); d.text((360,625),'Tocá el botón',font=ImageFont.truetype(MO,54),fill='#2b1a05',anchor='mm'); f=ImageFont.truetype(MO,58); d.text((360,470),'Yoga por Dentro',font=f,fill='white',anchor='mm',stroke_width=5,stroke_fill='#3a1a32'); d.polygon([(330,712),(390,712),(390,790),(424,790),(360,858),(296,790),(330,790)],fill='white'); im.save(out)
def main(n):
    B=f'build/{n:02d}'; shutil.rmtree(B,ignore_errors=True); os.makedirs(B); WD=json.load(open(f'voz/T{n:02d}.json')); dur=json.load(open('dur.json'))[str(n)]; T=round((dur+.7)*F)/F; fin=T-2.8
    ts=tiempos(n,WD); jobs=[]; efx=[]; used={}
    for j,s in enumerate(PLAN[n]):
        a=ts[j]; b=ts[j+1] if j+1<len(ts) else T; fa,fb=round(a*F),round(b*F); nf=max(fb-fa,1); o=f'{B}/s{j:02d}.mp4'; enc=['-an','-r',F,'-frames:v',nf,'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',o]
        if s[1]=='V':
            i=str(s[2]); st=float(s[3]); need=nf/F
            if st+need>CL[i]-.1: st=max(0,CL[i]-.1-need)
            sp=max(1,need/(CL[i]-.1)) if need>CL[i]-.1 else 1
            jobs.append(['-ss',f'{st:.2f}','-i',f'clips/{i}.mp4','-vf',f"setpts=PTS*{sp:.3f},fps={F},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{XB.get(i,.5)}:0,eq=brightness={BR.get(i,0)}:saturation=1.05,unsharp=5:5:0.4,tpad=stop_mode=clone:stop_duration=2,format=yuv420p,{COL}"]+enc)
        else:
            im=f'{B}/l{j:02d}.png'; r=lamina(s[1],s[2],im); f0,z0,z1=(s[3],1.12 if s[4]>1.2 else s[4],1.2 if s[4]>1.2 else s[5]) if s[1]=='P' else (.5,1.0,1.05)
            cy=r[1]+r[3]*f0; ty=(480 if z0>1.1 else 0)*2  # con zoom, el foco queda en la mitad de arriba, lejos del subtítulo
            z=f'({z0}+({z1}-{z0})*on/{nf})'; y=f'max(0,min(ih-ih/zoom,{cy:.0f}-{ty}/zoom))' if ty else f'(ih-ih/zoom)*{.3}'
            jobs.append(['-loop','1','-framerate',F,'-i',im,'-vf',f"zoompan=z='{z}':x='(iw-iw/zoom)/2':y='{y}':d=1:s={W}x{H}:fps={F},format=yuv420p,{COL}"]+enc)
            if j and s[1]=='P': efx.append(a)
    with ThreadPoolExecutor(4) as e: list(e.map(run,jobs))
    open(B+'/l.txt','w').write(''.join(f"file 's{j:02d}.mp4'\n" for j in range(len(ts))))
    tc=lambda x:f"{int(x//3600)}:{int(x//60%60):02d}:{x%60:05.2f}"; g=[];c=[]
    for w in WD:
        if c and (len(c)==3 or len(' '.join(z[0] for z in c+[w]))>19 or c[-1][0][-1] in '.?!:,"'): g.append(c);c=[]
        c.append(w)
    g.append(c); E=[]
    for i,q in enumerate(g):
        ge=min(g[i+1][0][1] if i+1<len(g) else dur+.25,q[-1][2]+.7)
        for k,w in enumerate(q):
            b=q[k+1][1] if k+1<len(q) else ge
            if b-w[1]>.02: E.append(f"Dialogue: 0,{tc(w[1])},{tc(b)},S,,0,0,0,,"+'{\\an5\\pos(360,960)}'+' '.join(('{\\c&H4CB4E9&}'+z[0]+'{\\c&HFFFFFF&}') if z is w else z[0] for z in q))
    open(B+'/s.ass','w').write(f"[Script Info]\nPlayResX: {W}\nPlayResY: {H}\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: S,Montserrat ExtraBold,54,&H00FFFFFF,&H00221018,&H80000000,0,1,6,1,5,30,30,30,1\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"+'\n'.join(E))
    placa(B+'/placa.png',*HOOK[n]); cierre(B+'/cierre.png')
    hk=' '.join(re.split(r'(?<=[.?!"])\s+(?=[A-ZÁÉÍÓÚ¿"])',G[str(n)].replace('."','"'))[:2]); hk=re.sub(r'[/:?¿*"<>|]','',hk).strip(' .'); hk=re.sub(r'\s+',' ',hk); hk=hk if len(hk)<=100 else hk[:100].rsplit(' ',1)[0]; os.makedirs('../anuncios',exist_ok=True); out=f'../anuncios/YD{n:02d} - {hk}.mp4'
    for z in os.listdir('../anuncios'):
        if z.startswith(f'YD{n:02d} '): os.remove('../anuncios/'+z)
    au=['-i',f'voz/F{n:02d}.wav','-stream_loop','-1','-i',MUS]; xi='';mx='[v][m]'
    for i,x in enumerate(efx): au+=['-i',FL]; xi+=f"[{2+i}:a]aformat=channel_layouts=stereo,atrim=0:0.9,volume=0.16,adelay={max(0,int(x*1000)-40)}:all=1[e{i}];"; mx+=f'[e{i}]'
    run(au+['-filter_complex',f"[0:a]aformat=channel_layouts=stereo,apad=whole_dur={T}[v];[1:a]atrim=0:{T},volume=0.10,afade=t=in:d=0.6,afade=t=out:st={T-1.2}:d=1.2[m];{xi}{mx}amix=inputs={2+len(efx)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[ao]",'-map','[ao]','-t',T,B+'/mix.wav'])
    run(['-f','concat','-i',B+'/l.txt','-i',B+'/placa.png','-i',B+'/cierre.png','-i',B+'/mix.wav','-filter_complex',f"[0:v]split[c1][c2];[c2]trim=start={fin},setpts=PTS-STARTPTS,gblur=sigma=14,eq=brightness=-0.14,setpts=PTS+{fin}/TB[bl];[c1][bl]overlay=eof_action=pass:enable='gte(t,{fin})'[z0];[z0][1:v]overlay=enable='lt(t,3.0)'[z1];[z1][2:v]overlay=enable='gte(t,{fin})'[z2];[z2]ass={B}/s.ass:fontsdir={FD}[vo]",'-map','[vo]','-map','3:a','-t',T,'-r',F,'-c:v','libx264','-preset','medium','-crf','20','-maxrate',f'{min(1500,int(9.2*8000/T-140))}k','-bufsize','2400k','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',out])
    print(n,T,'s',len(ts),'planos, más largo',round(max((ts[k+1] if k+1<len(ts) else T)-ts[k] for k in range(len(ts))),1),round(os.path.getsize(out)/1e6,1),'MB',out,flush=True)
XB={}; BR={'50716':.09,'32624':.05,'32626':.05,'45764':.05}
if os.path.exists('ajustes.json'): A=json.load(open('ajustes.json')); XB.update(A.get('xb',{})); BR.update(A.get('br',{}))
if __name__=='__main__':
    for n in map(int,sys.argv[1:]): main(n)
