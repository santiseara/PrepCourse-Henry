# uso: montar.py tiempos  -> anclas.json (clip por clip)   |  montar.py clips i N -> renderiza su parte
import json,sys,subprocess,os,re
from plan import P,CROP
F=30;V=1.10
PL=json.load(open('original/planos.json'));PD=2103.9/6
if sys.argv[1]=='tiempos':
    R=[];off=0.0
    for b in P:
        T=json.load(open(f'voz2/{b}.json'))  # {'dur','par':[ini de cada parrafo]}
        ini=T['par']+[T['dur']]
        for i,L in enumerate(P[b]):
            a,z=off+(ini[i] if i else 0),off+ini[i+1]
            w=[2.2 if isinstance(x,str) else max(1.0,min(4.5,PL[int(x)][1]-PL[int(x)][0])) for x in L]
            s=sum(w);t=a
            for x,q in zip(L,w): R.append([t,t+(z-a)*q/s,x]);t+=(z-a)*q/s
        off+=T['dur']
    # partir tomas >6,5 s: reencuadre
    Q=[]
    for a,z,x in R:
        n=max(1,round((z-a)/5.2)) if z-a>6.8 else 1
        for k in range(n): Q.append([a+(z-a)*k/n,a+(z-a)*(k+1)/n,x,k,n])
    C=[];
    for a,z,x,k,n in Q: C.append(dict(f0=round(a*F),f1=round(z*F),x=x,k=k,n=n))
    json.dump(C,open('clips.json','w'));print(len(C),'tomas',off/60,'min','max',max(c['f1']-c['f0'] for c in C)/F,'min',min(c['f1']-c['f0'] for c in C)/F)
else:
    i,N=int(sys.argv[2]),int(sys.argv[3]);C=json.load(open('clips.json'));SOLO=set(map(int,sys.argv[4].split(','))) if len(sys.argv)>4 else None;os.makedirs('clips',exist_ok=True)
    uso={};bad=0
    for j,c in enumerate(C):
        x=c['x'];n=c['f1']-c['f0'];key=str(x);off=uso.get(key,0);D=n/F;uso[key]=off+D
        if j%N!=i: continue
        if SOLO and j not in SOLO: continue
        out=f'clips/{j:04d}.mp4'
        E=['-an','-frames:v',str(n),'-r','30','-c:v','h264_videotoolbox','-b:v','6M','-g','30','-pix_fmt','yuv420p',out]
        z0=1+.09*(c['k']%2)
        if isinstance(x,str) and not x.startswith('S:walter'):
            cmd=['-i',f'placas/{x[2:]}.png','-vf',f"zoompan=z='1+on*{.03/max(n,1):.6f}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1280x720:fps=30,setsar=1"]
        else:
            if isinstance(x,str): src=f'walter/{x[2:]}.mp4';st=0;L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)-.1
            else:
                a,b=PL[int(x)];a+=.10;b-=.12;p=min(5,int(a//PD));src=f'limpio2/p{p:02d}.mp4';st=a-p*PD;L=max(.3,min(b,(p+1)*PD-.1)-a)
            # arrancar donde quedo la toma anterior; si no alcanza, estirar hasta 1,7 y despues ida y vuelta
            if off+D<=L: st+=off;sp=1
            else:
                off=0;sp=min(1.7,max(1,D/L))
            vf=f'setpts=(PTS-STARTPTS)*{sp},fps=30'
            if L*sp<D-.05: m=min(L,8);vf=f'trim=0:{m:.3f},setpts=(PTS-STARTPTS)*{sp},fps=30,split[a][b];[b]reverse[c];[a][c]concat=n=2:v=1,loop=loop=20:size=32767,setpts=N/30/TB'
            cr=''
            if x!=int(x) if not isinstance(x,str) else False: X,Y,Wd=CROP[int(x)];cr=f',crop={Wd}:{Wd*9//16//2*2}:{X}:{Y}'
            w=int(1280*z0)//2*2;h=int(720*z0)//2*2
            vf+=cr+f',scale={w}:{h}:flags=lanczos,crop=1280:720,setsar=1'
            cmd=['-ss',f'{st:.3f}','-t',f'{L-(st-(a-p*PD) if not isinstance(x,str) else off)+.05:.3f}','-i',src,'-filter_complex',vf]
        r=subprocess.run(['ffmpeg','-y','-v','error']+cmd+E,capture_output=True,text=True)
        k=subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip().strip(',')
        if k!=str(n): bad+=1;print('MAL',j,x,k,n,r.stderr[-160:])
    print('parte',i,'mal',bad)
