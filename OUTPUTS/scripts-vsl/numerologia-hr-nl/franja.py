import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
import json,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('linea.json'))['P'];B=[p for p in P if p['t']=='B']
def h(q):
    v=cv2.VideoCapture(f'../vsl/vsl-numerologia-{IDI}.mp4');O=[]
    for p in B[q*36:(q+1)*36]:
        for a in (.25,.75):
            v.set(0,(p['f0']*(1-a)+p['f1']*a)*1000/30);c=cv2.resize(v.read()[1][690:900],(420,122));cv2.putText(c,str(p['i']),(3,14),0,.45,(0,255,0),1);O.append(c)
    while len(O)%6:O.append(O[0]*0)
    cv2.imwrite(f'chk/f{q}.jpg',np.vstack([np.hstack(O[i:i+6]) for i in range(0,len(O),6)]),[1,90])
list(ThreadPoolExecutor(4).map(h,range(4)))
