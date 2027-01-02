import os,sys
IDI=sys.argv.pop(1);os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{IDI}/.taller'))
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
F=f'../vsl/vsl-numerologia-{IDI}.mp4'
import json
P=json.load(open('linea.json'))['P']
def h(q):
    ts=[(p['f0']*.45+p['f1']*.55)/30 for p in P[q*34:(q+1)*34]]
    import cv2,numpy as np
    v=cv2.VideoCapture(F);O=[]
    for t in ts: v.set(0,t*1000);O.append(cv2.resize(v.read()[1],(200,356)))
    while len(O)%12:O.append(O[0]*0)
    cv2.imwrite(f'chk/v{q}.jpg',np.vstack([np.hstack(O[i:i+12]) for i in range(0,len(O),12)]))
list(ThreadPoolExecutor(3).map(h,range(6)))
