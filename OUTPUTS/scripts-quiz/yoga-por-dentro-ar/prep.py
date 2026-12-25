import json,base64,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
FF=os.path.expanduser('~/bin/ffmpeg'); FP=os.path.expanduser('~/bin/ffprobe')
dur=lambda f:float(subprocess.run([FP,'-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
W=json.load(open('voz/w.json')); G=json.load(open('guiones.json'))
C='silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,silenceremove=stop_periods=-1:stop_duration=0.38:stop_threshold=-40dB:stop_silence=0.26'
def f(n):
    open(f'voz/N{n:02d}.wav','wb').write(base64.b64decode(W[str(n)].split(',',1)[1])); r0=dur(f'voz/N{n:02d}.wav')
    subprocess.run([FF,'-y','-v','error','-i',f'voz/N{n:02d}.wav','-af',C,'-ac','1',f'voz/C{n:02d}.wav'],check=True)
    p=len(G[str(n)].split()); d=dur(f'voz/C{n:02d}.wav'); t=min(1.2,max(1.0,182/(p/d*60)))
    subprocess.run([FF,'-y','-v','error','-i',f'voz/C{n:02d}.wav','-af',f'atempo={t:.3f},loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1',f'voz/F{n:02d}.wav'],check=True)
    e=dur(f'voz/F{n:02d}.wav'); print(n,'cruda',round(r0,1),'sin silencios',round(d,1),'x',round(t,2),'final',round(e,1),'ppm',round(p/e*60)); return n,round(e,2)
import sys
L=list(map(int,sys.argv[1:])) or range(1,11); D=json.load(open('dur.json')) if os.path.exists('dur.json') else {}
with ThreadPoolExecutor(5) as e: D.update({str(a):b for a,b in e.map(f,L)})
json.dump(D,open('dur.json','w'))
