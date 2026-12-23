# -*- coding: utf-8 -*-
"""montar_ja.py N: replica japonesa de los 6 videos portugueses de Vidas Pasadas (avatares HeyGen + b-roll limpio + subtitulos)."""
import json,re,sys,os,subprocess,unicodedata,difflib
import numpy as np
from PIL import Image,ImageDraw
N=int(sys.argv[1]); W,H,FPS=720,1280,30; B=f'build/{N}'; os.makedirs(B,exist_ok=True)
FONTS=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts')
NOM={1:'VP-JP-01 - この人生の前に、自分が誰だったのか。見てみる勇気、ありますか',2:'VP-JP-02 - この人生の前に、自分が誰だったのか。それがわかると言ったら、どうしますか',3:'VP-JP-03 - 人は誰でも、自分のパワーアニマルと一緒に生まれてくるんです。狼、鷲、ふくろう、熊',4:'VP-JP-04 - 家族の中に、どうしてもうまくいかない人がいる。その理由を、前世が教えてくれました',5:'VP-JP-05 - お隣さんが、うらやましくてたまりませんでした。その気持ちに、内側から食べられていくみたいで',6:'VP-JP-06 - 家族の中に、どうしてもうまくいかない人がいる。その理由を、前世が教えてくれました（男性）'}
IMG=lambda n:f'fotos/{n}.png' if n[0]=='b' else f'../vsl/broll/{n}.png'
BR=os.path.expanduser('~/Desktop/Vidas Pasadas/portugues/.taller/ads/broll')  # b-roll limpio del PT (solo lectura)
# (frase donde arranca, plano[, flecha])  A/Z = avatar normal / avatar un poco mas cerca · numero = b-roll
E={1:[('この人生の前','A'),('私は見ました','Z'),('私の人生では','4.30'),('いつも同じ','A'),('契約はもう','Z'),('そのあと一週間','13.10'),('娘の夫が','A'),('あまりにしつこい','19.83'),('名前と生年月日','A'),('そこに、私が','Z'),('スマホを','A'),('誰にも','Z'),('それから、私の中','34.57'),('自分は商売に','Z'),('朝の四時','A'),('三十代で','42.27'),('昔なら','45.57'),('そして、その人生の何を','A'),('疑って','Z'),('すぐ下の','A',2),('名前は、前世','Z',2),('最後に、この人生','59.47',2),('今日やって','A',2),('そしてあとで','Z',2)],
2:[('この人生の前','A'),('それがわかると','Z'),('長年','2.87'),('みなさん','A'),('どうして人生が','7.50'),('そして、あらゆる','9.83'),('だって','Z'),('この人生の前、私は','14.73'),('それは、知る','16.64'),('必要なのは','A'),('すぐ下','Z'),('お金は','20.87'),('名前は、前世','A'),('あとまわし','24.50')],
3:[('人は誰でも','S'),('でも、どれが','SZ'),('私の友人','#e181'),('最後には','S'),('誰もが','SZ'),('ふくろうの人','#b_buho'),('鷹の人','#b_aguila'),('狼の人','16.37'),('そしてその動物','S'),('その方の動物','E'),('定年','23.40'),('また働き','24.53'),('それが何だった','S'),('そのあいだ','E'),('いま聴いて','E'),('ええ','S'),('知りたい方','SZ'),('すぐ下','S'),('お金は','SZ'),('同じ疑問','S'),('こちらを','SZ')],
4:[('家族の中','A'),('その理由を','#b_familia'),('聞いて','Z'),('誰とは','A'),('生まれてから','Z'),('向かう道','#b_auto'),('なのに十分','#b_pelea'),('胸がつかえた','Z'),('家で、もう','20.63'),('全部、試し','22.33'),('カウンセリング','A'),('それから疲れ','26.83'),('夫はもう','Z'),('玄関で','#b_calle'),('ある誕生日','A'),('洗面所で','#b_lavabo'),('次の日','Z'),('前世診断を送って','#b_telefono'),('名前と生まれた','40.60'),('別の人生で','43.10'),('やってみたら','A'),('何が変わった','49.17'),('ただ、いまは','Z'),('今度は、あなた','A'),('その人生の何','Z'),('義理の姉が私に','A'),('すぐ下','Z',1),('この前の人生','A'),('次の親戚','Z'),('こちらを押して','A',1),('自分がどこか','Z',1)],
5:[('お隣','A'),('でも、知った','Z'),('うまくいって','#b_vecina'),('でも、まったく','A'),('お金はすぐ','#b_billetera'),('ある日','Z'),('繰り返して','A'),('いま、あの人','24.80'),('そして私は','26.47'),('それで、私が','Z'),('軽やかなあの人','29.93'),('すぐ下','A',1),('一分も','Z'),('同じ疑問','A'),('そしてあとで','Z',1)],
6:[('家族の中','A'),('聞いて','Z'),('生まれてから','A'),('向かう道','11.57'),('今日は優','A'),('全部、試し','Z'),('妻はもう','A'),('ある誕生日','Z'),('次の日','#b_telefono'),('名前と生まれた','A'),('別の人生で','37.63'),('やってみたら','Z'),('何が変わった','A'),('ただ、いまは','Z'),('今度は、あなた','A'),('妻の姉が僕に','Z'),('すぐ下','A',1),('この前の人生','Z'),('次の親戚','A'),('こちらを押して','Z',1),('自分がどこか','A',1)]}[N]
import budoux; PR=budoux.load_default_japanese_parser()
def seg(t):
    o=[]
    for l in t.split('\n'):
        if not l.strip(): continue
        ab=False
        for x in PR.parse(l.strip()):
            if ab: o[-1]+=x
            else: o.append(x)
            y=o[-1]; ab=y.count('「')>y.count('」') and len(y)<10
    return o
run=lambda c:subprocess.run(c,check=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
norm=lambda s:re.sub(r'[\W_]','',unicodedata.normalize('NFKC',s))
def tiempos(k):
    G=seg(open(f'voz/{k}.txt').read()); WH=json.load(open(f'voz/{k}.words.json')); a=''.join(norm(x) for x in G); b='';bt=[]
    for w,t0,t1 in WH:
        w=norm(w)
        for q,c in enumerate(w): b+=c; bt.append((t0+(t1-t0)*q/len(w),t0+(t1-t0)*(q+1)/len(w)))
    C=[None]*len(a)
    for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o=='equal':
            for q in range(i2-i1): C[i1+q]=bt[j1+q]
        elif i2>i1:
            t0=bt[j1][0] if j2>j1 else (bt[j1-1][1] if j1 else 0); t1=bt[j2-1][1] if j2>j1 else (bt[j1][0] if j1<len(bt) else t0+.3)
            for q in range(i2-i1): C[i1+q]=(t0+(t1-t0)*q/(i2-i1),t0+(t1-t0)*(q+1)/(i2-i1))
    T=[];p=0
    for g in G: n=len(norm(g)); T.append([C[p][0],C[p+n-1][1]]); p+=n
    return G,T
rd=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def lag(v,w):
    a,b=rd(v),rd(w); b=b[:32000]; c=np.correlate(a[:56000],b,'valid'); l=int(np.argmax(c)); r=c[l]/(np.linalg.norm(a[l:l+len(b)])*np.linalg.norm(b)+1e-9); print('desfase',v,round(l/8000,3),'corr',round(float(r),2)); return l/8000
if N!=3:
    k=f'v{N}'; G,T=tiempos(k); VOZ=f'voz/{k}.wav'; LAG={'':lag(f'hg/{k}.mp4',VOZ)}; FU=[(0,1e9,k,0)]
else:
    # intercala turnos
    GS,TS=tiempos('v3s'); GE,TE=tiempos('v3e'); tur=[(q.upper(),tx) for q,tx in json.load(open('voz/v3_turnos.json'))]; G=[];T=[];FU=[];pz=[];t=0;iS=iE=0;filt='';prev=None;jun=[]
    for q,tx in tur:
        n=len(seg(tx))
        if jun and jun[-1][0]==q: jun[-1][1]+=n
        else: jun.append([q,n])
    for m,(q,n) in enumerate(jun):
        g,tt,i=(GS,TS,iS) if q=='S' else (GE,TE,iE); ult=i+n>=len(g); L=dur(f'voz/v3{q.lower()}.wav')
        a=max(0,tt[i][0]-.06) if i else 0; b=L if ult else (tt[i+n-1][1]+tt[i+n][0])/2
        b=min(b,tt[i+n-1][1]+.16)
        pz.append((q,a,b)); G+=g[i:i+n]; T+=[[x-a+t,y-a+t] for x,y in tt[i:i+n]]; FU.append((t,t+b-a,'v3'+q.lower(),a)); t+=b-a
        if q=='S': iS+=n
        else: iE+=n
    fc=';'.join(f"[{0 if q=='S' else 1}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,areverse,afade=t=in:d=0.02,areverse[x{i}]" for i,(q,a,b) in enumerate(pz))+';'+''.join(f'[x{i}]' for i in range(len(pz)))+f'concat=n={len(pz)}:v=0:a=1,apad=pad_dur=0.2[a]'
    VOZ=f'{B}/voz.wav'; run(['ffmpeg','-v','error','-y','-i','voz/v3s.wav','-i','voz/v3e.wav','-filter_complex',fc,'-map','[a]',VOZ]); LAG={'S':lag('hg/v3s.mp4','voz/v3s.wav'),'E':lag('hg/v3e.mp4','voz/v3e.wav')}
TOT=round((dur(VOZ)+.15)*FPS)
# anclas
txt='';ct=[]
for g,(t0,t1) in zip(G,T):
    g=norm(g)
    for q in range(len(g)): ct.append(t0+(t1-t0)*q/len(g))
    txt+=g
cur=0; P=[]
for e in E:
    i=txt.find(norm(e[0]),cur); assert i>=0,e
    P.append([0 if not P else max(0,round((ct[i]-.05)*FPS)),e[1],e[2] if len(e)>2 else 0]); cur=i+1
for i,p in enumerate(P): p.append(P[i+1][0] if i+1<len(P) else TOT)
# segmentos
ENC=['-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r',str(FPS)]
segs=[]
for i,(f0,tp,fl,f1) in enumerate(P):
    n=f1-f0; d=n/FPS; o=f'{B}/s{i:02d}.mp4'
    if os.environ.get('SOLO'): segs.append(o); continue
    if tp[0] in 'AZSE':
        key=tp[0] if N==3 else ''; fu=next(x for x in FU if x[0]-.2<=(f0+f1)/2/FPS<x[1]+.3 and (N!=3 or x[2]==f'v3{key.lower()}')); src=f'hg/{fu[2]}.mp4'; ss=f0/FPS-fu[0]+fu[3]+LAG[key]
        z=1.09 if tp.endswith('Z') else 1.0; vf=f'fps={FPS},scale={round(W*z/2)*2}:{round(H*z/2)*2}:flags=lanczos,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.3,tpad=stop_mode=clone:stop_duration=2,setsar=1'
        run(['ffmpeg','-v','error','-y','-ss',f'{max(0,ss):.3f}','-i',src,'-vf',vf,'-an','-frames:v',str(n),*ENC,o])
    elif tp[0]=='#':
        z=f"scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,zoompan=z='1.02+0.0009*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},setsar=1"
        run(['ffmpeg','-v','error','-y','-i',IMG(tp[1:]),'-vf',z,'-frames:v',str(n),*ENC,o])
    else:
        src=f'{BR}/v{N}_{tp}.mp4'; cd=dur(src); k=max(1.0,(d+.05)/cd)
        z=f",zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}" if k>1.6 else ''
        if k>1.6: print('  b-roll corto',tp,round(cd,2),'para',round(d,2))
        ks=min(k,2.0); run(['ffmpeg','-v','error','-y','-i',src,'-vf',f'setpts={ks:.3f}*PTS,fps={FPS},tpad=stop_mode=clone:stop_duration=6{z},setsar=1','-an','-frames:v',str(n),*ENC,o])
    segs.append(o)
open(f'{B}/l.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs)); run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{B}/l.txt','-c','copy',f'{B}/mudo.mp4'])
# subtitulos
amar=N in (1,3,5); y={1:774,3:774,5:782,2:748,4:800,6:800}[N]; gr=[];cur=[]
for i,g in enumerate(G):
    cur.append(i); tx=''.join(norm(G[j]) for j in cur)
    nx=len(norm(G[i+1])) if i+1<len(G) else 99
    if re.search(r'[。、？！]」?$',g) or len(cur)==4 or len(tx)+nx>11: gr.append(cur);cur=[]
if cur: gr.append(cur)
tc=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'; lim=lambda s:re.sub(r'[。、]','',s)
L=['[Script Info]','ScriptType: v4.00+',f'PlayResX: {W}',f'PlayResY: {H}','WrapStyle: 2','','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: S,Hiragino Sans W8,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,4,1.2,5,30,30,0,1','','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for q,g in enumerate(gr):
    fin=T[gr[q+1][0]][0] if q+1<len(gr) else TOT/FPS; fin=min(fin,T[g[-1]][1]+.6)
    if not amar: L.append(f'Dialogue: 0,{tc(T[g[0]][0])},{tc(fin)},S,,0,0,0,,{{\\pos({W//2},{y})}}'+''.join(lim(G[j]) for j in g)); continue
    for m,i in enumerate(g):
        t0=T[i][0]; t1=T[g[m+1]][0] if m+1<len(g) else fin
        if t1-t0<.02: continue
        L.append(f'Dialogue: 0,{tc(t0)},{tc(t1)},S,,0,0,0,,{{\\pos({W//2},{y})}}'+''.join('{\\c&H00E6FF&}'+lim(G[j])+'{\\c&HFFFFFF&}' if j==i else lim(G[j]) for j in g))
open(f'{B}/s.ass','w').write('\n'.join(L)+'\n')
# flechas
nf=max(p[2] for p in P); col=(255,225,0) if N==6 else (200,10,32); fi=[]; filt=f"[0:v]ass={B}/s.ass:fontsdir={FONTS}[v0]"; ult='v0'
if nf:
    aw,ah=(100,130) if nf==2 else (126,180); im=Image.new('RGBA',(aw*4,ah*4),(0,0,0,0)); d=ImageDraw.Draw(im); X,Y=aw*4,ah*4; d.polygon([(X*.28,0),(X*.72,0),(X*.72,Y*.5),(X,Y*.5),(X/2,Y),(0,Y*.5),(X*.28,Y*.5)],fill=col+(255,)); im.resize((aw,ah),Image.LANCZOS).save(f'{B}/fl.png')
    en='+'.join(f'between(n,{p[0]},{p[3]-1})' for p in P if p[2]); ys=[870,1014] if nf==2 else [934]; fi=['-i',f'{B}/fl.png']
    filt+=';'+f'[2:v]split={len(ys)}'+''.join(f'[f{i}]' for i in range(len(ys)))
    for i,yy in enumerate(ys): filt+=f";[{ult}][f{i}]overlay=x={(W-aw)//2}:y='{yy}+8*sin(2*PI*t/0.9)':enable='{en}'[w{i}]"; ult=f'w{i}'
OUT=f'../../anuncios/{NOM[N]}.mp4'
run(['ffmpeg','-v','error','-y','-i',f'{B}/mudo.mp4','-i',VOZ,*fi,'-filter_complex',filt,'-map',f'[{ult}]','-map','1:a','-af','aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11,apad','-t',f'{TOT/FPS:.3f}','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',OUT])
json.dump([[p[0]/FPS,p[3]/FPS,p[1]] for p in P],open(f'{B}/planos.json','w')); print('FIN',NOM[N],len(P),'planos',round(dur(OUT),1),'s',round(os.path.getsize(OUT)/1e6,1),'MB')
