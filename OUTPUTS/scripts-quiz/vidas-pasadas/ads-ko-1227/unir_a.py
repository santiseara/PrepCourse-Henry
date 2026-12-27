# une el tramo bueno de aA con aA3 (y, si hace falta, los bloques de aC) dejando 1 s entre bloques, y corre los tiempos de whisper
import wave,json,sys,numpy as np
SR=24000
def rd(k): w=wave.open(f'audio/{k}.wav'); return np.frombuffer(w.readframes(w.getnframes()),np.int16)
def unir(dst,partes):
    out=[];W=[];t=0
    for k,fin in partes:
        b=rd(k); w=json.load(open(f'audio/{k}.words.json'))
        if fin: w=w[:fin]; b=b[:int((w[-1][2]+.25)*SR)]
        s=np.concatenate([b,np.zeros(SR,np.int16)]); out.append(s); W+=[[x,a+t,e+t] for x,a,e in w]; t+=len(s)/SR
    M=np.concatenate(out); o=wave.open(f'audio/{dst}.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(M.tobytes()); o.close()
    json.dump(W,open(f'audio/{dst}.words.json','w'),ensure_ascii=False); print(dst,round(t),'s',W[-3:])
