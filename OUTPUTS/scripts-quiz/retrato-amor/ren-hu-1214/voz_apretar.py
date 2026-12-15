import subprocess,re,os
D=os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-quiz/retrato-amor/ren-hu-1214')
for n in range(36,46):
    s=f'g{n}_raw.wav'
    e=subprocess.run(['ffmpeg','-hide_banner','-i',s,'-af','silencedetect=n=-38dB:d=0.30','-f','null','-'],capture_output=True,text=True).stderr
    L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',s],capture_output=True,text=True).stdout)
    a=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',e)];b=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
    if len(b)<len(a): b.append(L)
    keep=[];t=0
    for x,y in zip(a,b):
        if x<=.05: t=max(0,y-.08); continue
        if y>=L-.05: keep.append((t,min(L,x+.25))); t=L; break
        keep.append((t,x+.12)); t=y-.12
    if t<L-.02: keep.append((t,L))
    fc=';'.join(f'[0:a]atrim={p:.3f}:{q:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={q-p-.006:.3f}:d=0.006[k{i}]' for i,(p,q) in enumerate(keep))+';'+''.join(f'[k{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,loudnorm=I=-16:TP=-1.5[a]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-filter_complex',fc,'-map','[a]','-ar','44100','-ac','1',f'g{n}.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'g{n}.wav','-b:a','192k',f'{D}/HU{n}.mp3'],check=True)
    L2=sum(q-p for p,q in keep); w=len(open(f'g{n}.txt').read().split()); print(n,round(L,1),'->',round(L2,1),'s',round(w/L2,2),'pal/s')
