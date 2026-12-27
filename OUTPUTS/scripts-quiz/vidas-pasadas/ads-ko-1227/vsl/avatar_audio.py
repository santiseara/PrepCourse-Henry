# Audio para HeyGen: solo las ventanas 'av' del timeline FR (+0,4 s de margen), separadas por 0,6 s de silencio. 2 archivos.
import json, numpy as np, wave, subprocess, os
P=os.path.dirname(os.path.abspath(__file__)); F=25; SR=48000
T=json.load(open(f'{P}/timeline_fr.json'))
w=wave.open(f'{P}/master_voz.wav'); A=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)
PAD=int(0.4*F); GAP=int(0.6*F)
win=[]
for e in T:
    if e['t']!='av': continue
    a=max(0,e['f0']-PAD); b=min(len(A)//(SR//F),e['f1']+PAD)
    if win and a<=win[-1][1]+GAP: win[-1][1]=b
    else: win.append([a,b])
tot=sum(b-a for a,b in win); half=tot/2; parts=[[],[]]; acc=0
for a,b in win: parts[0 if acc<half else 1].append([a,b]); acc+=b-a
mapa=[]
for k,ws in enumerate(parts):
    out=[]; pos=0
    for a,b in ws:
        out.append(A[a*SR//F:b*SR//F]); mapa.append(dict(parte=k,f0=a,f1=b,pos=pos)); pos+=b-a
        out.append(np.zeros((GAP*SR//F,2),np.int16)); pos+=GAP
    C=np.concatenate(out); fn=f'{P}/avatar_parte{k+1}.wav'
    ww=wave.open(fn,'wb'); ww.setnchannels(2); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes(C.tobytes()); ww.close()
    subprocess.run([os.path.expanduser('~/bin/ffmpeg'),'-v','error','-y','-i',fn,'-b:a','192k',fn[:-4]+'.mp3'],check=True)
    print(k+1, round(len(C)/SR,1),'s', len(ws),'ventanas')
json.dump(mapa,open(f'{P}/avatar_mapa.json','w'))
print('total avatar',round(tot/F,1),'s')
