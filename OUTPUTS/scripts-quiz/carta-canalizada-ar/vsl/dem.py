# separa la música por partes (3 a la vez no: memoria); guarda no_vocals.wav
import torch,numpy as np,wave,sys
from demucs.pretrained import get_model; from demucs.apply import apply_model
w=wave.open('orig.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).T.astype(np.float32)/32768
m=get_model('htdemucs'); x=torch.tensor(a.copy()); r=x.mean(0); y=(x-r.mean())/r.std()
dev='mps' if torch.backends.mps.is_available() else 'cpu'; print(dev,flush=True)
s=apply_model(m,y[None],device=dev,split=True,overlap=.1,progress=False)[0]*r.std()+r.mean()
i=m.sources.index('vocals'); n=(s.sum(0)-s[i]).cpu().numpy(); o=wave.open('musica.wav','w'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(44100); o.writeframes((n.T.clip(-1,1)*32767).astype(np.int16).tobytes()); print('ok',np.abs(n).mean())
