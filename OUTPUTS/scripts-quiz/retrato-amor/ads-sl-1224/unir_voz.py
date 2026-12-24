# une los tramos de cada anuncio, aprieta pausas y acelera 1,20 → mp3 para HeyGen (dentro del proyecto, si no file_upload lo rechaza)
import json,subprocess,re,os,sys,glob
D=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/retrato-amor/ads-sl-1224'); os.makedirs(D,exist_ok=True)
C=json.load(open('voz/tramos.json'))
import sys
SOLO=[int(x) for x in sys.argv[1:]] or range(1,11)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
tot=0
for n in SOLO:
    ks=sorted(k for k in C if k.startswith(f'g{n:02d}_')); fs=[f'voz/web/{k}.wav' for k in ks]
    if not all(os.path.exists(f) for f in fs): print(n,'faltan tramos'); continue
    ins=sum((['-i',f] for f in fs),[]); fc=';'.join(f'[{i}:a]aresample=44100,apad=pad_dur=0.35[p{i}]' for i in range(len(fs)))+';'+''.join(f'[p{i}]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1[a]'
    s=f'voz/g{n:02d}_join.wav'; subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[a]','-ac','1',s],check=True)
    e=subprocess.run(['ffmpeg','-hide_banner','-i',s,'-af','silencedetect=n=-38dB:d=0.40','-f','null','-'],capture_output=True,text=True).stderr; L=dur(s)
    a=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',e)];b=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
    if len(b)<len(a): b.append(L)
    keep=[];t=0
    for x,y in zip(a,b):
        if x<=.05: t=max(0,y-.08); continue
        if y>=L-.05: keep.append((t,min(L,x+.25))); t=L; break
        keep.append((t,x+.17)); t=y-.17
    if t<L-.02: keep.append((t,L))
    fc=';'.join(f'[0:a]atrim={p:.3f}:{q:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={q-p-.006:.3f}:d=0.006[k{i}]' for i,(p,q) in enumerate(keep))+';'+''.join(f'[k{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,atempo=1.2,loudnorm=I=-16:TP=-1.5[a]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-filter_complex',fc,'-map','[a]','-ar','44100','-ac','1',f'voz/g{n:02d}.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'voz/g{n:02d}.wav','-b:a','192k',f'{D}/SL{n:02d}.mp3'],check=True)
    w=len(open(f'voz/g{n:02d}.txt').read().split()); l2=dur(f'voz/g{n:02d}.wav'); tot+=l2; print(n,round(L,1),'→',round(l2,1),'s',round(w/l2,2),'pal/s')
print('total',round(tot),'s')
