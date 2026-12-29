import sys,json,re,subprocess,os,numpy as np
from concurrent.futures import ThreadPoolExecutor as PX
from scipy.io import wavfile
FF='/Users/santiagoseara/bin/ffmpeg'; W,H=720,1280; P='../../../polaco/.taller/ads/broll/'; K='tk/v/'; SFX=os.path.expanduser('~/SFX/alias/'); V=sys.argv[1]
def punt(w):  # devuelve a cada palabra la puntuación suelta (« ? », « : ») que el alineado había descartado
    tx={x[0]:x[2] for x in json.load(open('voz/cola.json'))}[f'FR3_{V}'].split(); o=[]
    for t in tx:
        if re.search(r'\w',t): o.append(t)
        elif t not in '«»' and o: o[-1]+=t
    assert len(o)==len(w); return o
J=json.load(open(f'wav/{V}.json')); J['w']=punt(J['w']); T=round((J['d']+.35)*30)/30
CU=f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}'; OWL='crop=iw*0.70:ih*0.70:iw*0.15:ih*0.02,'+CU
CINE='eq=contrast=1.06:saturation=.92,vignette=PI/5'; SEP='colorchannelmixer=.42:.72:.18:0:.36:.62:.15:0:.26:.46:.12,eq=contrast=1.08:brightness=-.03,noise=alls=16:allf=t,vignette=PI/4.2'
ACAL='fps=30,setsar=1,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709'
X=['-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-video_track_timescale','30000']
def sh(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: raise SystemExit(' '.join(map(str,c))+'\n'+r.stderr[-1500:])
# (inicio, archivo, desde, filtro, zoom, overlay(mov,retardo), velocidad)
z=lambda a,b:(a,b)
S={'01':[(0,'v1/mudo.mp4',0,'',None,None,1)],
'03':[(0,'par/118.mp4',0,'',None,None,1),(1.6,'par/62.mp4',0,'',None,None,1),(3.15,P+'v5_8.10.mp4',.6,CU+',eq=gamma=1.35,'+CINE,z(1.02,1.10),None,1),(4.98,K+'d16.mp4',16.7,CU+','+CINE,z(1.10,1.02),None,1),(6.2,'par/120.mp4',0,'',None,None,1),(7.85,K+'a115.mp4',20.6,CU+',eq=gamma=1.4,'+CINE,None,None,1),(9.0,P+'v4_12.33.mp4',.7,CU+','+CINE,z(1.02,1.08),None,1),(11.05,'par/15.mp4',0,'',None,None,1),(13.65,'par/91.mp4',0,'',None,None,1),(16.85,'gfx/form.mp4',0,'',None,None,1),(19.02,'par/86.mp4',0,'',None,None,1),(20.85,'v1/mudo.mp4',14.35,'',None,None,1)],
'04':[(0,'b/tri.mp4',0,'',None,None,1),(3.95,K+'b18.mp4',6.75,CU,z(1.02,1.09),None,1),(5.7,K+'c23.mp4',.8,CU,z(1.04,1.12),None,1),(7.85,K+'b32.mp4',23.7,OWL,None,None,1),(10.0,K+'b32.mp4',37.4,OWL,z(1,1.06),None,1),(10.9,K+'b36.mp4',22.9,CU,None,None,1),(12.95,K+'b36.mp4',9.1,CU,z(1.02,1.1),None,1),(15.1,K+'b36.mp4',71.3,CU,z(1.06,1.14),None,1),(17.45,'gfx/form.mp4',0,'',None,None,1),(20.75,K+'c23.mp4',5.3,CU+',eq=brightness=-.04',z(1.0,1.08),('gfx/bt.mov',.1),1)],
'05':[(0,'b/cabra.mp4',0,'',None,('gfx/a27.mov',0),1),(2.35,P+'v1_42.27.mp4',.3,CU+','+SEP,z(1.04,1.12),('gfx/a67.mov',.75),1),(4.55,P+'v2_20.87.mp4',.3,CU+','+SEP,z(1.02,1.08),('gfx/roll.mov',0),1),(5.98,'b/fuego.mp4',0,'',None,('gfx/once.mov',0),1),(12.1,K+'c52.mp4',4.2,CU,None,None,1),(14.0,P+'v1_13.10.mp4',.5,CU+','+CINE,z(1.02,1.09),None,1),(16.0,P+'v4_20.63.mp4',0,CU+','+CINE,None,None,1),(17.55,'par/07.mp4',0,'',None,None,1),(19.0,'gfx/form.mp4',0,'',None,None,1),(22.0,'b/cabra2.mp4',0,'',None,('gfx/bt.mov',.1),1)]}
EL='b/elias.mp4'
S['02']=[(0,EL,0,'',None,None,1),(2.27,EL,2.27,CU,z(1.13,1.17),None,1),(4.95,EL,4.95,'',z(1.02,1.05),None,1),(6.35,P+'v1_34.57.mp4',.8,CU+','+CINE,z(1.02,1.08),None,1),(7.75,P+'v5_14.53.mp4',.2,CU+','+CINE,z(1.02,1.08),None,1),(10.15,'par/120.mp4',0,'',None,None,1),(12.15,EL,12.15,CU,z(1.13,1.16),None,1),(13.38,P+'v4_40.60.mp4',.3,CU+','+CINE,z(1.02,1.07),None,1),(14.45,EL,14.45,'',None,None,1),(15.45,'gfx/tres.mp4',0,'',None,None,1),(21.0,'par/07.mp4',0,'',None,None,1),(23.08,EL,23.08,CU,z(1.12,1.16),None,1),(25.2,EL,25.2,'',z(1.0,1.03),('gfx/bt.mov',.1),1)]
E7='b/elias7.mp4'; BTO=('gfx/bt.mov',.1)
S['06']=[(0,K+'f31.mp4',.1,CU,z(1.0,1.05),None,1.0),(2.25,K+'f31.mp4',3.2,CU,z(1.05,1.3),None,1),(3.36,'par/75.mp4',0,CU,z(1.0,1.2),None,1),(4.47,K+'e89.mp4',1,CU,z(1.02,1.08),None,1),(5.9,'par/06.mp4',0,'',None,None,1),(7.44,K+'f28.mp4',.3,CU,None,None,1),(8.8,'par/07.mp4',0,'',None,None,1),(10.54,'par/24.mp4',0,CU,z(1.05,1.25),None,1),(12.42,P+'v4_12.33.mp4',.7,CU+','+CINE,z(1.02,1.08),None,1),(13.95,'par/109.mp4',0,CU,z(1.0,1.35),None,1),(15.42,'par/15.mp4',.5,'',None,None,1),(16.86,'gfx/form.mp4',0,'',None,None,1),(19.11,'par/104.mp4',0,CU,z(1.0,1.18),BTO,1)]
S['07']=[(0,E7,0,'',None,None,1),(1.35,E7,1.35,CU,z(1.12,1.15),None,1),(2.56,E7,2.56,'',z(1.0,1.02),('gfx/n1.mov',0),1),(3.74,'par/114.mp4',0,CU,z(1.0,1.08),None,1),(4.7,K+'f35.mp4',.3,CU+',eq=gamma=1.25',z(1.0,1.06),None,1),(5.98,E7,5.98,CU,z(1.10,1.12),('gfx/n2.mov',0),1),(6.95,'par/76.mp4',0,CU,z(1.0,1.18),None,1),(8.38,E7,8.38,'',z(1.0,1.03),None,1),(10.18,E7,10.18,CU,z(1.12,1.14),('gfx/n3.mov',0),1),(11.2,'par/88.mp4',0,'',None,None,1),(13.18,'par/33.mp4',0,'',None,None,1),(14.8,E7,14.8,'',z(1.0,1.02),None,1),(17.14,E7,17.14,CU,z(1.12,1.15),None,1),(18.42,'gfx/tres.mp4',2.6,'',None,None,1),(20.17,'gfx/form.mp4',.3,'',None,None,1),(21.69,E7,21.69,'',z(1.0,1.03),BTO,1)]
S['08']=[(0,'gfx/dia.mp4',0,'',None,None,1),(4.5,'par/74.mp4',0,'',None,('gfx/g1.mov',0),1),(7.19,'par/106.mp4',0,'',None,None,1),(9.68,'par/08.mp4',0,'',None,('gfx/g2.mov',0),1),(12.62,P+'v5_26.47.mp4',.2,CU+','+CINE,z(1.02,1.07),None,1),(13.52,'par/116.mp4',0,'',None,None,1),(15.16,P+'v4_22.33.mp4',.2,CU+','+CINE,z(1.02,1.1),('gfx/g3.mov',0),1),(17.66,'par/86.mp4',0,'',None,None,1),(18.98,P+'v1_4.30.mp4',.3,CU+','+CINE,z(1.02,1.08),None,1),(20.5,'gfx/dia.mp4',4.6,'',None,None,1),(22.28,'gfx/tres.mp4',1.48,'',None,None,1),(25.36,'par/61.mp4',0,CU,z(1.0,1.08),None,1),(27.32,'v1/mudo.mp4',14.35,'',None,None,1)]
S['09']=[(0,'gfx/vis.mp4',0,'',None,None,1),(4.42,P+'v1_34.57.mp4',.8,CU+','+CINE,z(1.02,1.08),None,1),(6.33,'gfx/vis.mp4',6.33,'',None,None,1),(8.9,'par/10.mp4',0,'',None,None,1),(11.42,'gfx/vis.mp4',11.42,'',None,None,1),(14.52,'v1/mudo.mp4',11.95,'',None,None,1),(16.85,'gfx/form.mp4',0,'',None,None,1),(18.98,'par/75.mp4',0,CU,z(1.0,1.22),BTO,1)]
S['10']=[(0,K+'e29.mp4',17.6,CU+',eq=contrast=1.05:brightness=-.05',z(1.0,1.08),None,1),(2.6,'gfx/carta1.mp4',0,'',None,None,1),(4.53,'par/78.mp4',0,'',None,None,1),(6.8,'par/17.mp4',0,'',None,None,1),(8.95,'par/10.mp4',0,'',None,None,1),(10.76,'gfx/carta2.mp4',0,'',None,None,1),(15.1,K+'f59.mp4',.6,CU,z(1.02,1.08),None,1),(16.7,'par/16.mp4',0,'',None,None,1),(18.47,'v1/mudo.mp4',12.2,'',None,None,1),(20.16,'par/104.mp4',0,CU,z(1.0,1.08),BTO,1),(21.82,'gfx/form.mp4',.4,'',None,None,1),(23.14,'v1/mudo.mp4',15.1,'',None,None,1)]
FX={'01':[('texto',.98,.07),('swoosh',4.55,.16),('ding',6.5,.13),('swoosh',8.4,.16),('ding',10.4,.13),('whoosh',12.15,.2),('pop',14.35,.25)],
'02':[('swoosh',6.3,.13),('papel',15.4,.3),('tick',17.5,.3),('tick',17.62,.3),('impacto',18.75,.22),('pop',25.3,.25)],
'03':[('swoosh',3.1,.12),('whoosh',7.8,.16),('subdrop',11.0,.3),('texto',17.05,.1),('pop',20.95,.25)],
'04':[('impacto',0,.2),('swoosh',3.9,.15),('swoosh',7.8,.15),('swoosh',10.85,.15),('subdrop',15.05,.28),('texto',17.65,.1),('pop',20.85,.25)],
'05':[('fuego',0,.22),('impacto',.02,.2),('camara',2.35,.2),('tick',6.8,.25),('tick',6.95,.25),('tick',7.12,.25),('tick',7.3,.25),('impacto',8.65,.28),('texto',19.2,.1),('pop',22.1,.25)],
'06':[('whoosh',.05,.16),('swoosh',3.3,.13),('swoosh',7.4,.13),('subdrop',10.5,.28),('whoosh',13.9,.2),('texto',17.05,.1),('pop',19.25,.25)],
'07':[('impacto',2.56,.16),('swoosh',3.7,.12),('impacto',5.98,.16),('subdrop',6.95,.28),('impacto',10.18,.16),('swoosh',14.75,.12),('impacto',19.1,.2),('texto',20.3,.1),('pop',21.85,.25)],
'08':[('tick',2.45,.28),('impacto',3.85,.2),('tick',4.5,.28),('tick',4.92,.28),('tick',5.3,.28),('swoosh',7.15,.12),('tick',9.7,.28),('tick',10.1,.28),('tick',10.45,.28),('swoosh',13.5,.12),('tick',15.2,.28),('tick',15.5,.28),('tick',15.85,.28),('papel',22.25,.25),('impacto',24.1,.2),('pop',27.45,.25)],
'09':[('swoosh',2.75,.14),('swoosh',4.4,.12),('swoosh',6.3,.14),('whoosh',11.35,.18),('subdrop',14.5,.26),('texto',17.05,.1),('pop',19.1,.25)],
'10':[('papel',2.55,.3),('swoosh',6.75,.12),('papel',10.7,.3),('whoosh',15.05,.16),('pop',20.3,.25),('texto',21.95,.1),('pop',23.2,.2)]}
def pre():
    if V=='04':
        n=[J['t0'][i]-.04 for i in(0,1,2)]; q=J['t0'][3]-.05
        b=lambda k,ini,fin:f"eq=brightness='if(between(t,{ini},{fin}),0,if(lt(t,{q}),-.20,0))':saturation='if(between(t,{ini},{fin}),1.1,if(lt(t,{q}),.45,1))':eval=frame"
        c=f'scale={W}:-2:flags=lanczos'
        fc=(f"[0]{c},crop=720:426:0:'ih*.07'[a0];[1]crop=iw:ih*.42:0:ih*.12,{c},crop=720:426[b0];[2]{c},crop=720:426:0:'ih*.25'[c0];"+f"[a0]{b(0,0,n[1])},{ACAL}[a];[b0]{b(1,n[1],n[2])},{ACAL}[b];[c0]{b(2,n[2],q)},{ACAL}[c];[a][b][c]vstack=3,pad=720:1280:0:1,drawbox=y=425:h=4:c=0xD9A860:t=fill,drawbox=y=851:h=4:c=0xD9A860:t=fill,scale=w='720*(1+.012*t)':h=-2:eval=frame,crop=720:1280,setsar=1[o]")
        sh([FF,'-v','error','-y','-ss','5.4','-t','4.2','-i',K+'c23.mp4','-ss','23.7','-t','4.2','-i',K+'b32.mp4','-ss','70.9','-t','4.2','-i',K+'b36.mp4','-filter_complex',fc,'-map','[o]','-t','4.1','-an',*X,'b/tri.mp4'])
    if V=='05':
        for g,ss,o,d in(('b11',.6,'cabra',2.6),('b11',3.1,'cabra2',3.6)):
            sh([FF,'-v','error','-y','-ss',str(ss),'-t',str(d+.3),'-i',K+g+'.mp4','-ss','6','-t',str(d+.3),'-i',K+'b108.mp4','-loop','1','-framerate','30','-t',str(d+.3),'-i','b/mask.png','-filter_complex',f"[0]{CU},eq=contrast=1.08:brightness=-.10:saturation=.95,colorbalance=rs=.14:gs=.02:bs=-.14,{ACAL},format=gbrp[a];[1]scale=1000:-2,crop=720:'min(ih,1280)',eq=contrast=1.25:brightness=-.10,{ACAL},format=gbrp,crop=720:'min(ih,760)':0:0,pad=720:1280:0:oh-ih:black[b0];[2]format=gbrp[mk];[b0][mk]blend=all_mode=multiply[b];[a][b]blend=all_mode=screen:all_opacity=.85,format=yuv420p[o]",'-map','[o]','-t',str(d),'-an',*X,f'b/{o}.mp4'])
        sh([FF,'-v','error','-y','-ss','20','-t','2.75','-i',K+'b108.mp4','-ss','14','-t','3.8','-i',K+'b108.mp4','-filter_complex',f"[0]crop=iw*.72:ih*.72:iw*.14:ih*.2,{CU},eq=brightness=-.18,{ACAL},settb=1/30000[a];[1]{CU},eq=brightness=-.16:saturation=1.1,{ACAL},settb=1/30000[b];[a][b]concat=2[o]",'-map','[o]','-an',*X,'b/fuego.mp4'])
    if V=='07':
        from montlag import lag; o=lag('hg/FR3_07.mp4','wav/07.wav'); sh([FF,'-v','error','-y','-ss',f'{o:.3f}','-i','hg/FR3_07.mp4','-an','-vf',f'{CU},{ACAL},tpad=stop_mode=clone:stop=20',*X,'b/elias7.mp4'])
    if V=='02':
        from montlag import lag; o=lag('hg/FR3_02.mp4','wav/02.wav'); print('desfase',o); sh([FF,'-v','error','-y','-ss',f'{o:.3f}','-i','hg/FR3_02.mp4','-an','-vf',f'{CU},{ACAL},tpad=stop_mode=clone:stop=20',*X,EL])
def seg(a):
    i,(t,f,ss,vf,zo,ov,k)=a; L=S[V]; fin=L[i+1][0] if i+1<len(L) else T; n=round(fin*30)-round(t*30); d=n/30; D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    disp=D-ss-.05; k=max(1,d/disp); 
    if k>1.02: print('  lento',V,i,f,f'{k:.2f}')
    c=[FF,'-v','error','-y','-threads','2','-ss',f'{ss:.3f}','-i',f]; v=(f'setpts={k:.4f}*(PTS-STARTPTS),' if k>1.02 else 'setpts=PTS-STARTPTS,')+(vf+',' if vf else CU+',')+ACAL
    if zo: v+=f",scale=w='2*trunc(360*({zo[0]}+{(zo[1]-zo[0])/d:.5f}*t))':h='2*trunc(640*({zo[0]}+{(zo[1]-zo[0])/d:.5f}*t))':eval=frame:flags=bicubic,crop={W}:{H}:(iw-{W})/2:(ih-{H})/2,setsar=1"
    v+=',tpad=stop_mode=clone:stop=30'
    if ov: c+=['-i',ov[0]]; fc=f"[0:v]{v}[a];[1:v]setpts=PTS-STARTPTS+{ov[1]}/TB,tpad=stop_mode=clone:stop=150[b];[a][b]overlay=0:0:eof_action=repeat,format=yuv420p[o]"
    else: fc=f'[0:v]{v}[o]'
    o=f'b/{V}_{i:02d}.mp4'; sh(c+['-filter_complex',fc,'-map','[o]','-an','-frames:v',str(n),*X,o]); return o
def subs(y):
    G,a,b=J['w'],J['t0'],J['t1']; gr=[];cur=[]; L=[]
    for i,g in enumerate(G):
        cur.append(i); tx=' '.join(G[j] for j in cur)
        if len(cur)==3 or len(tx)>=16 or re.search(r'[.?!:,]$',g) or i+1==len(G) or len(tx+' '+G[i+1])>19: gr.append(cur);cur=[]
    tc=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'; q=lambda s:s.upper().strip('.,:;?!«» ')
    o=['[Script Info]','ScriptType: v4.00+',f'PlayResX: {W}',f'PlayResY: {H}','WrapStyle: 2','','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: S,Arial Black,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,4.8,0,5,20,20,0,1','','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for k,g in enumerate(gr):
        sig=a[gr[k+1][0]] if k+1<len(gr) else 1e9; fg=min(sig,b[g[-1]]+.4); yy=y(a[g[0]])
        if yy is None: continue
        for m,i in enumerate(g):
            s=a[i]; e=a[g[m+1]] if m+1<len(g) else fg
            if e-s<.02: continue
            pop='\\fscx94\\fscy94\\t(0,90,\\fscx100\\fscy100)' if m==0 else ''
            o.append(f'Dialogue: 0,{tc(s)},{tc(e)},S,,0,0,0,,{{\\pos({W//2},{yy}){pop}}}'+' '.join('{\\c&H00F0FF&}'+q(G[j])+'{\\c&HFFFFFF&}' if j==i else q(G[j]) for j in g))
    open(f'b/{V}.ass','w').write('\n'.join(o)+'\n')
Y={'01':lambda t:790 if t<4.6 else None if t<12.2 else 880,'02':lambda t:960 if 15.4<t<20.9 else 800,'03':lambda t:855 if 16.8<t<19 else 880 if t>20.8 else 800,'04':lambda t:853 if t<3.9 else 855 if 17.4<t<20.7 else 840,'06':lambda t:855 if 16.8<t<19.1 else 840,'07':lambda t:960 if 18.4<t<20.15 else 855 if 20.15<t<21.65 else 800,'08':lambda t:1010 if t<4.45 or 20.45<t<22.25 else 960 if 22.25<t<25.3 else 880 if t>27.2 else 840,'09':lambda t:880 if 14.5<t<16.8 else 855 if 16.8<t<18.95 else 840,'10':lambda t:None if 2.5<t<4.5 or 10.7<t<15.05 else 880 if 18.4<t<20.1 or t>23.1 else 855 if t>21.75 else 840,'05':lambda t:855 if 18.95<t<21.95 else 840}
if __name__=='__main__':
    pre(); 
    with PX(4) as p: O=list(p.map(seg,enumerate(S[V])))
    open(f'b/{V}.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in O)); sh([FF,'-v','error','-y','-f','concat','-safe','0','-i',f'b/{V}.txt','-c','copy',f'b/{V}_m.mp4']); subs(Y[V])
    sr,y=wavfile.read(f'wav/{V}.wav'); m=np.zeros(round(T*sr),np.float32); m[:len(y)]+=y
    for n,t,g in FX[V]:
        r=subprocess.run([FF,'-v','error','-i',SFX+n+'.wav','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True); x=np.frombuffer(r.stdout,np.float32)[:int(2.6*sr)].copy(); x/=max(abs(x).max(),.01); f=min(len(x),int(.4*sr)); x[-f:]*=np.linspace(1,0,f); i=int(t*sr); e=min(len(m),i+len(x)); m[i:e]+=x[:e-i]*g*.8
    wavfile.write(f'b/{V}_a.wav',sr,m)
    sh([FF,'-v','error','-y','-i',f'b/{V}_m.mp4','-i',f'b/{V}_a.wav','-vf',f'ass=b/{V}.ass:fontsdir=fonts','-map','0:v','-map','1:a','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aformat=sample_rates=48000:channel_layouts=stereo','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{T:.3f}','-movflags','+faststart',f'b/F{V}.mp4']); print(V,T)
    sh([FF,'-v','error','-y','-i',f'b/F{V}.mp4','-vf',f'fps=1.25,scale=170:-2,tile=11x{int(T*1.25)//11+1}','-frames:v','1',f'b/H{V}.jpg'])
