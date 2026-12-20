# une tramos de cada ad, aprieta pausas y acelera -> voz/<k>.wav y mp3. Factor: para ~17-18 car/s como el original
import subprocess,re,os,sys,glob
D=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/vidas-pasadas/ads-sk-1220'); os.makedirs(D,exist_ok=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
for k in sys.argv[1:]:
    fs=sorted(glob.glob(f'voz/web/{k}_*.wav')); ins=sum((['-i',f] for f in fs),[])
    fc=';'.join(f'[{i}:a]aresample=44100,apad=pad_dur=0.35[p{i}]' for i in range(len(fs)))+';'+''.join(f'[p{i}]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1[a]'
    s=f'voz/fin/{k}_join.wav'; subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[a]','-ac','1',s],check=True)
    e=subprocess.run(['ffmpeg','-hide_banner','-i',s,'-af','silencedetect=n=-38dB:d=0.40','-f','null','-'],capture_output=True,text=True).stderr; L=dur(s)
    a=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',e)];b=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
    if len(b)<len(a): b.append(L)
    keep=[];t=0
    for x,y in zip(a,b):
        if x<=.05: t=max(0,y-.08); continue
        if y>=L-.05: keep.append((t,min(L,x+.25))); t=L; break
        keep.append((t,x+.17)); t=y-.17
    if t<L-.02: keep.append((t,L))
    net=sum(q-p for p,q in keep); ch=len(re.sub(r'\s','',open(f'voz/{k}.txt').read())); r=ch/net; at=min(1.2,max(1.0,18.5/r))
    fc=';'.join(f'[0:a]atrim={p:.3f}:{q:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={q-p-.006:.3f}:d=0.006[k{i}]' for i,(p,q) in enumerate(keep))+';'+''.join(f'[k{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,atempo={at:.4f},loudnorm=I=-16:TP=-1.5[a]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-filter_complex',fc,'-map','[a]','-ar','44100','-ac','1',f'voz/fin/{k}.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'voz/fin/{k}.wav','-b:a','192k',f'{D}/{k}.mp3'],check=True)
    print(k,len(fs),round(L,1),'→',round(dur(f'voz/fin/{k}.wav'),1),'s · x',round(at,2),'·',round(ch/dur(f'voz/fin/{k}.wav'),1),'car/s')
