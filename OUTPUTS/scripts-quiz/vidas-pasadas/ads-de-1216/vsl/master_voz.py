# Voz PL (3.8 Flash Lite, ya habla rapido): tramos + 0,35 s de aire, SIN acelerar, silencios >0,36 recortados a 0,34 (19 car/s, como AR y HU)
import numpy as np, wave, glob, os, subprocess, re, json
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P=f'{V}/plan'; FF=os.path.expanduser('~/bin/ffmpeg')
orden=[f'{V}/voz/web/{k}.wav' for k in sorted(json.load(open(f'{V}/voz/tramos.json')))]
# tramos del modelo Lite (cuota del 3.8 agotada): se les baja el tono al nivel del 3.8
LITE=json.load(open(f'{V}/voz/web/lite.json')) if os.path.exists(f'{V}/voz/web/lite.json') else {}
def corr(f):
    n=os.path.basename(f)[:-4]
    if n not in LITE['files']: return f
    r=LITE['ratio']; o=f'{V}/voz/web/pc_{n}.wav'
    subprocess.run([FF,'-v','error','-y','-i',f,'-af',f'asetrate={24000*r:.1f},aresample=24000,atempo={1/r:.5f}','-ar','24000','-ac','1',o],check=True); return o
orden=[corr(f) for f in orden] if LITE else orden
def leer(f):
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32); assert w.getframerate()==24000; return a
aire=np.zeros(int(0.35*24000),np.float32); A=[]
for f in orden: A+=[leer(f),aire]
A=np.concatenate(A)
# normalizar volumen por tramo ya viene parejo; escribir crudo
w=wave.open(f'{P}/voz_cruda.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(A.clip(-32768,32767).astype(np.int16).tobytes()); w.close()
subprocess.run([FF,'-hide_banner','-loglevel','error','-y','-i',f'{P}/voz_cruda.wav','-af','atempo=1.0','-ar','48000',f'{P}/voz120.wav'],check=True)
log=subprocess.run([FF,'-hide_banner','-i',f'{P}/voz120.wav','-af','silencedetect=noise=-35dB:d=0.36','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
w=wave.open(f'{P}/voz120.wav'); B=np.frombuffer(w.readframes(w.getnframes()),np.int16); SR=48000
keep=[];c=0
for a,b in zip(ss,se):
    a2,b2=int((a+0.17)*SR),int((b-0.17)*SR)
    if b2>a2: keep.append((c,a2)); c=b2
keep.append((c,len(B)))
C=np.concatenate([B[a:b] for a,b in keep])
w=wave.open(f'{P}/voz_cut.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(C.tobytes()); w.close()
subprocess.run([FF,'-hide_banner','-loglevel','error','-y','-i',f'{P}/voz_cut.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-ac','2','-c:a','pcm_s16le',f'{P}/master_voz.wav'],check=True)
d=float(re.findall(r'Duration: (\d+:\d+:[\d.]+)',subprocess.run([FF,'-i',f'{P}/master_voz.wav'],capture_output=True,text=True).stderr)[0].split(':')[2])+60*int(re.findall(r'Duration: \d+:(\d+)',subprocess.run([FF,'-i',f'{P}/master_voz.wav'],capture_output=True,text=True).stderr)[0])
print('cruda',len(A)/24000,'· x1.20',len(B)/SR,'· sin silencios',len(C)/SR,'· master',d,'· cortes',len(ss))
