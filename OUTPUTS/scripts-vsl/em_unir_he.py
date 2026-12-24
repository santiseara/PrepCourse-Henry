import subprocess,os
FF=os.path.expanduser('~/bin/ffmpeg')
for v,n in (('V09',7),('V10',6)):
    a=[FF,'-y','-v','error']; f=''
    for i in range(1,n+1):
        a+=['-i',f'{v}p{i}.wav']
        t='silenceremove=start_periods=1:start_threshold=-45dB,areverse'
        f+=f'[{i-1}:a]{t},{t},apad=pad_dur=0.45[a{i}];'
    f+=''.join(f'[a{i}]' for i in range(1,n+1))+f'concat=n={n}:v=0:a=1[o]'
    subprocess.run(a+['-filter_complex',f,'-map','[o]',v+'.wav'],check=True); print(v,'ok')
