# -*- coding: utf-8 -*-
"""montar_sk.py N: replica eslovaca de los 6 videos portugueses de Vidas Pasadas (avatares HeyGen + b-roll limpio + subtitulos)."""
import json,re,sys,os,subprocess,unicodedata,difflib
import numpy as np
from PIL import Image,ImageDraw
N=int(sys.argv[1]); W,H,FPS=720,1280,30; B=f'build/{N}'; os.makedirs(B,exist_ok=True)
FONTS=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts')
NOM={1:'VP-SK-01 - Mal by si odvahu pozrieť sa, kým si bol pred týmto životom. Ja som ju mal a nevedel som, čo povedať',2:'VP-SK-02 - Čo keby som ti povedala, že sa dá zistiť, kým si bola pred týmto životom. Po toľkých rokoch som pochopila jednu vec',3:'VP-SK-03 - Každý sa rodí so svojím zvieraťom sily. A celý život nevieš, ktoré je tvoje, ani čo robí',4:'VP-SK-04 - Minulý život mi vysvetlil, prečo si s jedným človekom z mojej rodiny nikdy nerozumieme. Počúvaj',5:'VP-SK-05 - Strašne som závidela susede. Tá závisť ma zožierala zvnútra',6:'VP-SK-06 - Minulý život mi vysvetlil, prečo si s jedným človekom z rodiny nerozumieme (muž). Počúvaj'}
BR=os.path.expanduser('~/Desktop/Vidas Pasadas/portugues/.taller/ads/broll')  # b-roll limpio del PT (solo lectura)
# (frase donde arranca, plano[, flecha])  A/Z = avatar normal / avatar un poco mas cerca · numero = b-roll
E={1:[('Mal by', 'A'), ('Ja som ju', 'Z'), ('Mal som pocit', '4.30'), ('Zmluva takmer', 'A'), ('Potom som celý', '13.10'), ('Môj zať', 'Z'), ('Naliehal tak', '19.83'), ('Zadáš svoje', 'A'), ('Objavilo sa, kým', 'Z'), ('Desať minút som', 'A'), ('Nikomu som to', 'Z'), ('Potom sa vo', '34.57'), ('Už sa nebudím', 'A'), ('Kiež by', '42.27'), ('Dnes si kladiem', '45.57'), ('A čo z toho', 'A'), ('Ak máš pochybnosti', 'Z'), ('Je pod tlačidlom', 'A', 2), ('Volá sa Test', 'Z', 2), ('Na konci sa', '59.47', 2), ('Urob to dnes', 'A', 2), ('A potom mi', 'Z', 2)],
2:[('Čo keby', 'A'), ('že sa dá', 'Z'), ('Po toľkých', '2.87'), ('Ľudia za mnou', 'A'), ('prečo sa im', '7.50'), ('A hľadajú', '9.83'), ('Pretože skoro', 'Z'), ('a kým som bola', '14.73'), ('Dá sa to', '16.64'), ('Stačí tvoje', 'A'), ('Ťukni na', 'Z'), ('Nič to nestojí', '20.87'), ('Volá sa to', 'A'), ('Neodkladaj', '24.50')],
3:[('Každý sa rodí', 'S'), ('A celý život', 'SZ'), ('Moja kamarátka', '8.33'), ('Nakoniec si', 'S'), ('Každý ide', 'SZ'), ('Jeden je sova', '15.20'), ('druhý sokol', '15.43'), ('tretí vlk', '16.37'), ('A to zviera', 'S'), ('A to jej', 'E'), ('Jej ju nikdy', '21.60'), ('Odišla do', '23.40'), ('vrátila sa do', '24.53'), ('a nikdy sa', 'S'), ('A celý ten', 'E'), ('A dátum', '29.27'), ('Môže si to', 'E'), ('Áno, môžeš', 'S'), ('Chceš vedieť', 'SZ'), ('Ťukni na „Ďalšie', 'S'), ('Nič to nestojí', 'SZ'), ('Skôr než prejde', 'S'), ('Ťukni sem', 'SZ')],
4:[('Minulý život mi', 'A'), ('prečo si s', '2.47'), ('Počúvaj', 'Z'), ('nepoviem kto', '6.63'), ('Tak to bolo', 'A'), ('Išla som', '12.33'), ('a po desiatich', '16.00'), ('Odchádzala som', 'Z'), ('a doma som', '20.63'), ('Skúšala som', '22.33'), ('chodila na', 'A'), ('Potom som toho', '26.83'), ('Manžel sa už', 'Z'), ('Videl mi to', '31.97'), ('Švagriná ma na', 'A'), ('našla na záchode', '35.50'), ('Na druhý deň', 'Z'), ('a poslala mi', '38.27'), ('Spýta sa na', '40.60'), ('a ukáže ti', '43.10'), ('Urobila som si ho', 'A'), ('Neviem úplne', '49.17'), ('Viem len', 'Z'), ('A teraz je', 'A'), ('A čo z toho', 'Z'), ('Urobím pre teba', 'A'), ('Ťukni na „Ďalšie', 'Z', 1), ('Zistíš', 'A'), ('Urob si ho pred', 'Z'), ('Ťukni sem', 'A', 1), ('Aspoň preto', 'Z', 1)],
5:[('Strašne som', 'A'), ('A to, čo jej', 'Z'), ('Videla som', '8.10'), ('Ale vôbec', 'A'), ('Peniaze jej', '14.53'), ('Raz mi', 'Z'), ('až vtedy', 'A'), ('Dnes žije', '24.80'), ('a ja stále', '26.47'), ('Vieš, čo', 'Z'), ('ako ľahko žije', '29.93'), ('Ťukni na', 'A', 1), ('Za menej ako', 'Z', 0), ('Urob to ako', 'A', 0), ('A potom mi', 'Z', 1)],
6:[('Minulý život mi', 'A'), ('Počúvaj', 'Z'), ('Tak to bolo', 'A'), ('Cestou som', '11.57'), ('Išiel som', 'A'), ('Skúšal som', 'Z'), ('Žena sa už', 'A'), ('Švagriná ma na', 'Z'), ('a poslala mi', '33.60'), ('Spýta sa na', 'A'), ('a ukáže ti', '37.63'), ('Urobil som si ho', 'Z'), ('Neviem úplne', 'A'), ('Viem len', 'Z'), ('A teraz je', 'A'), ('Urobím pre teba', 'Z'), ('Ťukni na „Ďalšie', 'A', 1), ('Zistíš', 'Z'), ('Urob si ho pred', 'A'), ('Ťukni sem', 'Z', 1), ('Aspoň preto', 'A', 1)]}[N]
run=lambda c:subprocess.run(c,check=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
norm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('ł','l')).encode('ascii','ignore').decode())
NUM={'10':'desat','30':'tridsiatke','4':'stvrtej','1':'jeden','2':'druhy','3':'treti'}
def tiempos(k):
    G=open(f'voz/{k}.txt').read().split(); WH=json.load(open(f'voz/{k}.words.json')); a=[norm(x) for x in G]; b=[NUM.get(norm(w[0]),norm(w[0])) for w in WH]; T=[None]*len(G)
    ops=difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes()
    for o,i1,i2,j1,j2 in ops:
        if o=='equal':
            for q in range(i2-i1): T[i1+q]=[WH[j1+q][1],WH[j1+q][2]]
        elif i2>i1:
            t0=WH[j1][1] if j2>j1 else (WH[j1-1][2] if j1 else 0); t1=WH[j2-1][2] if j2>j1 else (WH[j1][1] if j1<len(WH) else t0+.3)
            L=[len(x)+1 for x in a[i1:i2]]; c=t0
            for q,l in enumerate(L): d=(t1-t0)*l/sum(L); T[i1+q]=[c,c+d]; c+=d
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
        n=len(tx.split())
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
a=[norm(x) for x in G]; cur=0; P=[]
for e in E:
    f=[norm(x) for x in e[0].split()]; i=next((i for i in range(cur,len(a)) if a[i:i+len(f)]==f),None); assert i is not None,e
    P.append([0 if not P else max(0,round((T[i][0]-.05)*FPS)),e[1],e[2] if len(e)>2 else 0]); cur=i+1
for i,p in enumerate(P): p.append(P[i+1][0] if i+1<len(P) else TOT)
# segmentos
ENC=['-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r',str(FPS)]
segs=[]
for i,(f0,tp,fl,f1) in enumerate(P):
    n=f1-f0; d=n/FPS; o=f'{B}/s{i:02d}.mp4'
    if tp[0] in 'AZSE':
        key=tp[0] if N==3 else ''; fu=next(x for x in FU if x[0]-.2<=(f0+f1)/2/FPS<x[1]+.3 and (N!=3 or x[2]==f'v3{key.lower()}')); src=f'hg/{fu[2]}.mp4'; ss=f0/FPS-fu[0]+fu[3]+LAG[key]
        z=1.09 if tp.endswith('Z') else 1.0; vf=f'fps={FPS},scale={round(W*z/2)*2}:{round(H*z/2)*2}:flags=lanczos,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.3,tpad=stop_mode=clone:stop_duration=2,setsar=1'
        run(['ffmpeg','-v','error','-y','-ss',f'{max(0,ss):.3f}','-i',src,'-vf',vf,'-an','-frames:v',str(n),*ENC,o])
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
    cur.append(i); tx=' '.join(G[j] for j in cur)
    nx=len(G[i+1]) if i+1<len(G) else 99
    if re.search(r'[.,:;?!]["”“]?$',g) or len(cur)==3 or len(tx)+nx>21: gr.append(cur);cur=[]
if cur: gr.append(cur)
tc=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'; lim=lambda s:re.sub(r'[„“”"«».,:;]','',s).upper()
L=['[Script Info]','ScriptType: v4.00+',f'PlayResX: {W}',f'PlayResY: {H}','WrapStyle: 2','','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: S,Montserrat ExtraBold,47,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,4,1.2,5,30,30,0,1','','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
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
