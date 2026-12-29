import json,numpy as np,subprocess
from prep import load,save,SR
from guiones import VOZ
for X in 'MP':
    t=.3;o=[np.zeros(int(.3*SR),np.float32)];T={}
    for L in ('DA','IT','RO'):
        for u in VOZ[X][1]:
            y=load(f'unid/{L}_{u}.wav');T[f'{L}_{u}']=[round(t,3),round(t+len(y)/SR,3)];o+=[y,np.zeros(int(.7*SR),np.float32)];t+=len(y)/SR+.7
    save(f'hg_in/TODO_{X}.wav',np.concatenate(o));json.dump(T,open(f'hg_in/TODO_{X}.json','w'));subprocess.run(['ffmpeg','-v','error','-y','-i',f'hg_in/TODO_{X}.wav','-b:a','192k',f'hg_in/TODO_{X}.mp3']);print(X,round(t,1))
