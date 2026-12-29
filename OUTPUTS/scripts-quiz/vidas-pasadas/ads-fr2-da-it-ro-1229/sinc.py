import sys,cv2,numpy as np,json
L,V=sys.argv[1],sys.argv[2]; sys.argv=['x',L]
from montar import *
us=SEQ[V]; ini,T=pista(us); c=cv2.VideoCapture(f'build/{L}/{V}.mp4'); fr=lambda c,i:(c.set(1,i),c.read()[1])[1]
gx=lambda im:cv2.resize(cv2.cvtColor(im[150:740],cv2.COLOR_BGR2GRAY),(180,148)).astype(float)
for u in [us[0],'w2','m4','w5']:
    f,tb=base(u); t=ini[u]+AL[u]['d']*(.2 if u=='w2' else .6); i=round(t*30); im=gx(fr(c,i)); h=cv2.VideoCapture(f); hf=h.get(cv2.CAP_PROP_FPS); e=(tb+(i/30-ini[u])*K)*hf
    r=[(np.abs(im-gx(fr(h,round(e)+d))).mean(),d) for d in range(-10,11)]
    a=np.abs(load(f'unid/{L}_{u}.wav')); b=np.abs(uwav(u)); n=480; ea=np.array([a[int(j*n*K):int(j*n*K)+n].mean() if int(j*n*K)+n<len(a) else 0 for j in range(len(b)//n)]); eb=b[:len(ea)*n].reshape(-1,n).mean(1)
    q=max(range(-20,21),key=lambda s:np.corrcoef(ea[20:-20],np.roll(eb,s)[20:-20])[0,1])
    print(L,V,u,f'imagen {min(r)[1]/hf*1000:+.0f} ms','| voz acelerada',-q*10,'ms')
