import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
# un audio por tramo largo de HeyGen: planos A con .5 s de silencio entre medio. mapa.json dice donde quedo cada plano
import json,wave,numpy as np
L=json.load(open('linea.json'));w=wave.open('voz/final.wav');SR=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)
A=[p for p in L['P'] if p['t']=='A'];tot=sum(p['f1']-p['f0'] for p in A);G=4;M={};g=0;ac=0;au=[];t=0
def cierra(g,au):
    y=np.concatenate(au+[np.zeros(SR//2,np.int16)]);o=wave.open(f'heygen/sube/av{g}.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(y.tobytes());o.close();print(g,round(len(y)/SR,1))
for p in A:
    if ac>=tot*(g+1)/G and g<G-1: cierra(g,au);g+=1;au=[];t=0
    a,b=int(p['f0']/30*SR),int(p['f1']/30*SR);s=x[a:b].copy();h=240;s[:h]=s[:h]*np.linspace(0,1,h);s[-h:]=s[-h:]*np.linspace(1,0,h)
    M[p['i']]=[g,t];au+=[s,np.zeros(int(.5*SR),np.int16)];t+=(len(s)+int(.5*SR))/SR;ac+=p['f1']-p['f0']
cierra(g,au);json.dump(M,open('mapa.json','w'))
