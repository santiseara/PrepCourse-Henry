# -*- coding: utf-8 -*-
"""montar_ko.py N: replica coreana de los 6 videos portugueses de Vidas Pasadas (avatares HeyGen + b-roll limpio + subtitulos)."""
import json,re,sys,os,subprocess,unicodedata,difflib
import numpy as np
from PIL import Image,ImageDraw
N=int(sys.argv[1]); W,H,FPS=720,1280,30; B=f'build/{N}'; os.makedirs(B,exist_ok=True)
FONTS=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts')
NOM={1: 'VP-KR-01 - 이번 생 이전에 내가 누구였는지, 들여다볼 용기 있으세요. 저는 봤습니다', 2: 'VP-KR-02 - 이번 생 이전에 내가 누구였는지, 알 수 있다고 하면 어떻게 하시겠어요', 3: 'VP-KR-03 - 사람은 누구나 자기만의 파워 애니멀과 함께 태어나요. 늑대, 독수리, 부엉이, 곰', 4: 'VP-KR-04 - 우리 가족 중에, 아무리 해도 안 맞는 사람이 있어요. 그 이유를 전생이 알려 줬어요', 5: 'VP-KR-05 - 옆집 언니가 부러워서 죽을 것 같았어요. 그 마음이 속에서부터 저를 갉아먹는 것 같았죠', 6: 'VP-KR-06 - 우리 가족 중에, 아무리 해도 안 맞는 사람이 있어요. 그 이유를 전생이 알려 줬어요 (남성)'}
IMG=lambda n:f'fotos/{n}.png' if n[0]=='b' else f'../vsl/broll/{n}.png'
BR=os.path.expanduser('~/Desktop/Vidas Pasadas/portugues/.taller/ads/broll')  # b-roll limpio del PT (solo lectura)
# (frase donde arranca, plano[, flecha])  A/Z = avatar normal / avatar un poco mas cerca · numero = b-roll
E={1: [('이번 생 이전에 내가', 'A'), ('저는 봤습니다', 'Z'), ('제 인생에서는', '4.30'), ('늘 똑같았어요', 'A'), ('계약은 거의', 'Z'), ('그러고 나면 일주일', '13.10'), ('우리 사위가', 'A'), ('하도 그러길래', '19.83'), ('이름하고 생년월일을', 'A'), ('거기에 제가', 'Z'), ('휴대폰을 손에', 'A'), ('아무한테도', 'Z'), ('그 뒤로 제 안에서', '34.57'), ('나는 장사할', 'Z'), ('새벽 네 시에', 'A'), ('서른 살에', '42.27'), ('예전 같으면', '45.57'), ('그리고 그 삶의', 'A'), ('의심되시죠', 'Z'), ('바로 아래', 'A', 2), ('이름은 전생', 'Z', 2), ('마지막에, 이번', '59.47', 2), ('오늘 해 보세요', 'A', 2), ('그리고 나중에', 'Z', 2)], 2: [('이번 생 이전에 내가', 'A'), ('알 수 있다고', 'Z'), ('오랜 세월', '2.87'), ('다들 지쳐서', 'A'), ('왜 내 인생은', '7.50'), ('그러고는 온갖', '9.83'), ('멈춰 서서', 'Z'), ('이번 생 이전에, 나는', '14.73'), ('그거, 알 수', '16.64'), ('이름하고', 'A'), ('바로 아래', 'Z'), ('돈은 안', '20.87'), ('이름은 전생', 'A'), ('나중으로', '24.50')], 3: [('사람은 누구나', 'S'), ('그런데 어느 게', 'SZ'), ('제 친구는', '#e181'), ('나중엔 자기가', 'S'), ('누구나 자기 동물과', 'SZ'), ('어떤 사람은 부엉이', '#b_buho'), ('어떤 사람은 매', '#b_aguila'), ('또 어떤 사람은 늑대', '16.37'), ('그리고 그 동물이', 'S'), ('그분 동물은', 'E'), ('한 번도 길을', 'S'), ('정년퇴직하고', '23.40'), ('다시 일하러', '24.53'), ('그러면서도', 'SZ'), ('그동안 내내', 'E'), ('지금 듣고', 'E'), ('네, 지금', 'S'), ('궁금하시면', 'SZ'), ('바로 아래', 'S'), ('돈은 안', 'SZ'), ('똑같은 의문', 'S'), ('여기를 눌러', 'SZ')], 4: [('우리 가족', 'A'), ('그 이유를', '#b_familia'), ('들어 보세요', 'Z'), ('누군지는', 'A'), ('평생 그랬어요', 'Z'), ('가는 길에', '#b_auto'), ('십 분만', '#b_pelea'), ('가슴이 꽉', 'Z'), ('집에서 이번이', '20.63'), ('별걸 다', '22.33'), ('편지도', 'A'), ('그러다 지쳐서', '26.83'), ('남편은 이제', 'Z'), ('현관에서', '#b_calle'), ('어느 생일', 'A'), ('화장실에서', '#b_lavabo'), ('다음 날 전화', 'Z'), ('전생 테스트를 보내', '#b_telefono'), ('이름하고 태어난', '40.60'), ('다른 생에서', '43.10'), ('해 봤더니', 'A'), ('뭐가 달라졌는지', '49.17'), ('그런데 이제는', 'Z'), ('이번엔 제가 물어볼게요', 'A'), ('그 삶의 무엇이', 'Z'), ('올케가 저한테 해', 'A'), ('바로 아래', 'Z', 1), ('바로 앞의 생', 'A'), ('다음 명절', 'Z'), ('여기 누르고', 'A', 1), ('내가 어디', 'Z', 1)], 5: [('옆집 언니', 'A'), ('그런데 알게', 'Z'), ('잘 풀리는', '#b_vecina'), ('그런데 전혀', 'A'), ('돈은 금방', '#b_billetera'), ('어느 날 언니', 'Z'), ('자꾸 되풀이된', 'A'), ('지금 언니는', '24.80'), ('그리고 저는', '26.47'), ('그래서 제가', 'Z'), ('홀가분하게 사는 언니를', '29.93'), ('바로 아래', 'A', 1), ('일 분도', 'Z'), ('똑같은 의문', 'A'), ('그리고 나중에', 'Z', 1)], 6: [('우리 가족', 'A'), ('들어 보세요', 'Z'), ('평생 그랬어요', 'A'), ('가는 길에', '11.57'), ('오늘은 다정', 'A'), ('별걸 다', 'Z'), ('아내는 이제', 'A'), ('어느 생일', 'Z'), ('다음 날 전화', '#b_telefono'), ('이름하고 태어난', 'A'), ('다른 생에서', '37.63'), ('해 봤더니', 'Z'), ('뭐가 달라졌는지', 'A'), ('그런데 이제는', 'Z'), ('이번엔 제가 물어볼게요', 'A'), ('처형이 저한테 해', 'Z'), ('바로 아래', 'A', 1), ('바로 앞의 생', 'Z'), ('다음 명절', 'A'), ('여기 누르고', 'Z', 1), ('내가 어디', 'A', 1)]}[N]
seg=lambda t:[x for x in t.split() if norm(x)]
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
    if re.search(r'[.,?!]$',g) or len(cur)==4 or len(tx)+nx>12: gr.append(cur);cur=[]
if cur: gr.append(cur)
tc=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'; lim=lambda s:re.sub(r'[.,]','',s)
L=['[Script Info]','ScriptType: v4.00+',f'PlayResX: {W}',f'PlayResY: {H}','WrapStyle: 2','','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: S,Apple SD Gothic Neo Heavy,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,4,1.2,5,30,30,0,1','','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for q,g in enumerate(gr):
    fin=T[gr[q+1][0]][0] if q+1<len(gr) else TOT/FPS; fin=min(fin,T[g[-1]][1]+.6)
    if not amar: L.append(f'Dialogue: 0,{tc(T[g[0]][0])},{tc(fin)},S,,0,0,0,,{{\\pos({W//2},{y})}}'+' '.join(lim(G[j]) for j in g)); continue
    for m,i in enumerate(g):
        t0=T[i][0]; t1=T[g[m+1]][0] if m+1<len(g) else fin
        if t1-t0<.02: continue
        L.append(f'Dialogue: 0,{tc(t0)},{tc(t1)},S,,0,0,0,,{{\\pos({W//2},{y})}}'+' '.join('{\\c&H00E6FF&}'+lim(G[j])+'{\\c&HFFFFFF&}' if j==i else lim(G[j]) for j in g))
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
