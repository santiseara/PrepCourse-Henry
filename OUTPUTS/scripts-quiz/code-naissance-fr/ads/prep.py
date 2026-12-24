import subprocess,json,os
from concurrent.futures import ThreadPoolExecutor
FF=os.path.expanduser('~/bin/ffmpeg'); FP=os.path.expanduser('~/bin/ffprobe')
dur=lambda f:float(subprocess.run([FP,'-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
# ritmo parejo: 1,20 a las lentas, menos a las que ya vienen rápidas
T={1:1.0,2:1.2,3:1.06,4:1.2,5:1.12,6:1.1,7:1.12,8:1.16,9:1.05,10:1.0}
def f(n):
    subprocess.run([FF,'-y','-v','error','-i',f'voz/N{n:02d}.wav','-af',f'silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,silenceremove=stop_periods=-1:stop_duration=0.42:stop_threshold=-40dB:stop_silence=0.3,atempo={T[n]},loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1',f'voz/F{n:02d}.wav'],check=True); return n,round(dur(f'voz/F{n:02d}.wav'),2)
with ThreadPoolExecutor(5) as e: D=dict(e.map(f,range(1,11)))
print(D); P={}
for look,(a,b) in {'cuisine':(1,6),'bureau':(2,4),'jardin':(3,5),'salon':(8,9),'cafe':(7,10)}.items():
    subprocess.run([FF,'-y','-v','error','-i',f'voz/F{a:02d}.wav','-i',f'voz/F{b:02d}.wav','-filter_complex','[0]apad=pad_dur=0.8[a];[1]apad=pad_dur=0.6[b];[a][b]concat=n=2:v=0:a=1','-b:a','160k',f'up/CN_{look}.mp3'],check=True)
    P[a]=[look,0]; P[b]=[look,round(D[a]+.8,3)]
json.dump(dict(dur=D,pos=P),open('pos.json','w')); print(P)
