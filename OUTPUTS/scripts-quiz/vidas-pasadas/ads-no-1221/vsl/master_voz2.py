# Voz UA (3.8 Flash TTS, Orus, 9 tramos W0-W8 de q_vsl9.json): por tramo -> recorta silencios >0,36 a 0,34, empareja ritmo (OBJ car/s sin espacios) y volumen; une con 0,34 s
import numpy as np,wave,os,subprocess,re,json
FF=os.path.expanduser('~/bin/ffmpeg'); T=dict(json.load(open('../voz/q_vsl9.json'))); SR=48000; import sys; OBJ=float(sys.argv[1]) if len(sys.argv)>1 else 16.2; os.makedirs('tr',exist_ok=True); P=[]; mapa={}; t0=0
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),np.int16)
for k in sorted(T):
    t=T[k] if isinstance(T[k],str) else ' '.join(map(str,T[k])); n=len(re.sub(r'\s','',t)); a=f'tr/{k}a.wav'
    subprocess.run([FF,'-v','error','-y','-i',f'../voz/web/{k}.wav','-af','loudnorm=I=-18:TP=-2:LRA=11','-ar',str(SR),'-ac','1',a],check=True); B=rd(a)
    lg=subprocess.run([FF,'-hide_banner','-i',a,'-af','silencedetect=noise=-38dB:d=0.4','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall(r'silence_start: ([-\d.]+)',lg)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',lg)]; 
    if len(se)<len(ss): se.append(len(B)/SR)
    keep=[];c=0
    for x,y in zip(ss,se):
        i=0 if x<.05 else int((x+.2)*SR); j=len(B) if y>len(B)/SR-.05 else int((y-.2)*SR)
        if j>i: keep.append((c,i)); c=j
    keep.append((c,len(B))); C=np.concatenate([B[i:j] for i,j in keep if j>i]); b=f'tr/{k}b.wav'
    w=wave.open(b,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(C.tobytes()); w.close()
    r=n/(len(C)/SR); v=min(1.2,max(1.0,OBJ/r)); d=f'tr/{k}c.wav'
    subprocess.run([FF,'-v','error','-y','-i',b,'-af',f'atempo={v:.4f},loudnorm=I=-16:TP=-1.5:LRA=11','-ar',str(SR),'-ac','1',d],check=True); D=rd(d)
    P+=[D,np.zeros(int(.1*SR),np.int16)]; mapa[k]=round(t0,2); t0+=len(D)/SR+.1; print(k,'ritmo',round(r,1),'x',round(v,2),'->',round(len(D)/SR,1))
M=np.concatenate(P); w=wave.open('voz_cut.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(M.tobytes()); w.close()
subprocess.run([FF,'-v','error','-y','-i','voz_cut.wav','-ac','2','-c:a','pcm_s16le','master_voz.wav'],check=True); json.dump(mapa,open('mapa_tramos.json','w')); print('master',round(len(M)/SR,1))
