import cv2,numpy as np
from render import SRC,limpiar
c=cv2.VideoCapture('orig.mp4'); T=[]
def g(s,t):
    c.set(cv2.CAP_PROP_POS_FRAMES,round(s*30000/1001)); ok,f=c.read(); f=cv2.resize(limpiar(f,s),(180,320)); cv2.putText(f,t,(3,14),0,.42,(0,255,255),1); return f
R=[]
for i,L in SRC.items():
    if i==43: continue
    for r in L:
        if r not in [x[1] for x in R]: R.append((i,r))
for i,(a,b) in R: T+= [g(a,f'{i} {a}'),g(a+.15,f'+.15'),g(b-.05,f'fin {b}')]
for a in np.arange(1.9,3.6,.1): T.append(g(a,f'INI {a:.1f}'))
N=24
while len(T)%N: T.append(np.zeros((320,180,3),np.uint8))
rows=[np.hstack(T[k:k+N]) for k in range(0,len(T),N)]; h=(len(rows)+1)//2
cv2.imwrite('bd0.jpg',np.vstack(rows[:h]))
cv2.imwrite('bd1.jpg',np.vstack(rows[h:])); print(len(T),len(rows))
