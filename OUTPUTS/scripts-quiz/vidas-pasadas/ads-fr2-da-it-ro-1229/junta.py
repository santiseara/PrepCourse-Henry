# junta.py L W|M|P : une unidades (con 0.7 s entre medio) en hg_in/<L>_<X>.mp3 + tiempos
import sys,json,numpy as np
from prep import load,save,SR
from guiones import VOZ
L,X=sys.argv[1:]; us=VOZ['W1'][1]+VOZ['W2'][1] if X=='W' else VOZ[X][1]
t=0.3; o=[np.zeros(int(.3*SR),np.float32)]; T={}
for u in us:
    y=load(f'unid/{L}_{u}.wav'); T[u]=[round(t,3),round(t+len(y)/SR,3)]; g=np.zeros(int(.7*SR),np.float32); o+=[y,g]; t+=len(y)/SR+.7
z=np.concatenate(o); save(f'hg_in/{L}_{X}.wav',z); json.dump(T,open(f'hg_in/{L}_{X}.json','w'))
import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i',f'hg_in/{L}_{X}.wav','-b:a','192k',f'hg_in/{L}_{X}.mp3']); print(L,X,round(t,1),'s')
