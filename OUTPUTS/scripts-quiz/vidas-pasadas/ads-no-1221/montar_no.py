# -*- coding: utf-8 -*-
"""montar_no.py N: replica noruega de los 6 videos portugueses de Vidas Pasadas (avatares HeyGen + b-roll limpio + subtitulos)."""
import json,re,sys,os,subprocess,unicodedata,difflib
import numpy as np
from PIL import Image,ImageDraw
N=int(sys.argv[1]); W,H,FPS=720,1280,30; B=f'build/{N}'; os.makedirs(B,exist_ok=True)
FONTS=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts')
NOM={1:'VP-NO-01 - Ville du turt å se hvem du var før dette livet. Jeg turte, og jeg visste ikke hva jeg skulle si',2:'VP-NO-02 - Hva om jeg sa at det går an å finne ut hvem du var før dette livet. Etter så mange år har jeg forstått én ting',3:'VP-NO-03 - Alle blir født med sitt eget kraftdyr. Og du går gjennom hele livet uten å vite hvilket som er ditt',4:'VP-NO-04 - Et tidligere liv forklarte meg hvorfor jeg aldri går overens med en bestemt person i familien min. Hør her',5:'VP-NO-05 - Jeg var fryktelig misunnelig på naboen min. Den misunnelsen spiste meg opp innvendig',6:'VP-NO-06 - Et tidligere liv forklarte meg hvorfor jeg aldri går overens med en person i familien min (mann). Hør her'}
BR=os.path.expanduser('~/Desktop/Vidas Pasadas/portugues/.taller/ads/broll')  # b-roll limpio del PT (solo lectura)
# (frase donde arranca, plano[, flecha])  A/Z = avatar normal / avatar un poco mas cerca · numero = b-roll
E={1:[('Ville du', 'A'), ('Jeg turte', 'Z'), ('Jeg hadde en', '4.30'), ('Kontrakten var', 'A'), ('Så gikk jeg', '13.10'), ('Svigersønnen min', 'Z'), ('Han maste', '19.83'), ('Du skriver', 'A'), ('Der sto det', 'Z'), ('Jeg satt i', 'A'), ('Jeg viste det', 'Z'), ('Så var det', '34.57'), ('Jeg våkner', 'A'), ('Jeg skulle ønske', '42.27'), ('I dag stiller', '45.57'), ('Og hva fra', 'A'), ('Tviler du', 'Z'), ('Den ligger', 'A', 2), ('Den heter', 'Z', 2), ('Til slutt dukker', '59.47', 2), ('Gjør det i', 'A', 2), ('Og fortell meg', 'Z', 2)],
2:[('Hva om', 'A'), ('det går an', 'Z'), ('Etter så', '2.87'), ('Folk kommer', 'A'), ('hvorfor livet', '7.50'), ('Og de leter', '9.83'), ('For nesten', 'Z'), ('Hvem var jeg', '14.73'), ('Det går an', '16.64'), ('Alt som', 'A'), ('Trykk på', 'Z'), ('Det koster', '20.87'), ('Det heter', 'A'), ('Ikke utsett', '24.50')],
3:[('Alle blir født', 'S'), ('Og du går', 'SZ'), ('Venninnen min', '8.33'), ('Til slutt trodde', 'S'), ('Alle går gjennom', 'SZ'), ('Én er ugle', '15.20'), ('en annen falk', '15.43'), ('en tredje ulv', '16.37'), ('Og det dyret', 'S'), ('Og hennes', 'E'), ('For henne', '21.60'), ('Hun ble pensjonist', '23.40'), ('gikk tilbake', '24.53'), ('og fikk aldri', 'S'), ('Og hele den', 'E'), ('Og så er', '29.27'), ('Kan den som', 'E'), ('Ja, det kan', 'S'), ('Vil du vite', 'SZ'), ('Trykk på', 'S'), ('Den koster', 'SZ'), ('Før det går', 'S'), ('Trykk her', 'SZ')],
4:[('Et tidligere liv', 'A'), ('hvorfor jeg aldri', '2.47'), ('Hør her', 'Z'), ('jeg sier ikke', '6.63'), ('Slik har det', 'A'), ('Jeg var fast', '12.33'), ('og etter ti', '16.00'), ('Jeg dro derfra', 'Z'), ('og hjemme lovet', '20.63'), ('Jeg har prøvd', '22.33'), ('jeg har gått', 'A'), ('Så fikk jeg', '26.83'), ('Mannen min', 'Z'), ('Han så det', '31.97'), ('Svigerinnen min fant', 'A'), ('gråtende på badet', '35.50'), ('Dagen etter', 'Z'), ('og sendte meg', '38.27'), ('Den spør om', '40.60'), ('og viser deg', '43.10'), ('Jeg tok den', 'A'), ('Jeg kan ikke', '49.17'), ('Jeg vet bare', 'Z'), ('Og nå er', 'A'), ('Og hva fra', 'Z'), ('Jeg gjør for', 'A'), ('Trykk på', 'Z', 1), ('Du får vite', 'A'), ('Ta den før', 'Z'), ('Trykk her', 'A', 1), ('Om ikke annet', 'Z', 1)],
5:[('Jeg var fryktelig', 'A'), ('Og det som', 'Z'), ('Jeg så hvor', '8.10'), ('Men sånn var', 'A'), ('Pengene forsvant', '14.53'), ('En dag fortalte', 'Z'), ('Først da', 'A'), ('I dag lever', '24.80'), ('og jeg står', '26.47'), ('Vet du hva', 'Z'), ('hvor lett hun', '29.93'), ('Trykk på', 'A', 1), ('På under ett', 'Z', 0), ('Gjør som henne', 'A', 0), ('Og fortell meg', 'Z', 1)],
6:[('Et tidligere liv', 'A'), ('Hør her', 'Z'), ('Slik har det', 'A'), ('På vei dit', '11.57'), ('Jeg var fast', 'A'), ('Jeg har prøvd', 'Z'), ('Kona mi', 'A'), ('Svigerinnen min fant', 'Z'), ('og sendte meg', '33.60'), ('Den spør om', 'A'), ('og viser deg', '37.63'), ('Jeg tok den', 'Z'), ('Jeg kan ikke', 'A'), ('Jeg vet bare', 'Z'), ('Og nå er', 'A'), ('Jeg gjør for', 'Z'), ('Trykk på', 'A', 1), ('Du får vite', 'Z'), ('Ta den før', 'A'), ('Trykk her', 'Z', 1), ('Om ikke annet', 'A', 1)]}[N]
run=lambda c:subprocess.run(c,check=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
norm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('ł','l')).encode('ascii','ignore').decode())
NUM={'10':'ti','30':'tretti','4':'fire','1':'ett','7':'sju'}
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
