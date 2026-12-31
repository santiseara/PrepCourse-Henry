import json,wave,subprocess,numpy as np
L=json.load(open('linea.json'));SR=24000;M={}
def r(g): w=wave.open(f'voz/final_{g}.wav');return np.frombuffer(w.readframes(w.getnframes()),np.int16)
J=[(g,p) for g in('o1','o2','o3') for p in L[g]['P']];C=[('c',p) for p in L['c']['P'] if p['t'][0]=='A'];tot=sum(p['f1']-p['f0'] for _,p in C);a=0;c1=[];c2=[]
for x in C: (c1 if a<tot/2 else c2).append(x);a+=x[1]['f1']-x[1]['f0']
X={g:r(g) for g in L}
def runs(l):   # planos A pegados = un solo tramo continuo
    o=[]
    for g,p in l:
        if o and o[-1][0]==g and o[-1][2]==p['f0']: o[-1][2]=p['f1'];o[-1][3].append(p)
        else: o.append([g,p['f0'],p['f1'],[p]])
    return o
for k,l in enumerate((J,c1,c2)):
    au=[np.zeros(SR//5,np.int16)];t=6
    for g,a,b,ps in runs(l):
        s=X[g][a*800:b*800].copy();h=240;s[:h]=s[:h]*np.linspace(0,1,h);s[-h:]=s[-h:]*np.linspace(1,0,h)
        for p in ps: M[f"{g}-{p['i']}"]=[k,t+p['f0']-a]
        au+=[s,np.zeros(15*800,np.int16)];t+=b-a+15
    y=np.concatenate(au);w=wave.open(f'heygen/sube/av{k}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'heygen/sube/av{k}.wav','-b:a','96k',f'heygen/sube/rv28-av{k}.mp3']);print(k,round(len(y)/SR,1))
json.dump(M,open('mapa.json','w'))
