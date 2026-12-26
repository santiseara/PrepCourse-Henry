# -*- coding: utf-8 -*-
# Hoja anotada en árabe (Aref Ruqaa = letra ruq'a, la de la escritura a mano). Reusa el borrado de fr/papel/hoja_gen.py.
import os,sys,math,numpy as np
sys.path.insert(0,os.path.expanduser('~/Desktop/retrato-del-amor/.taller-ar')); from texto_ar import mascara
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__)); FR=os.path.join(AQ,'../../fr/papel'); os.chdir(FR)
src=open('hoja_gen.py').read(); exec(src[:src.index('# --- texto nuevo ---')])
ANG=7.6
L=[["الحرفان:",1500,520,140],["البرج: العذراء",1490,735,160],["الطول: ١٫٧٨ م",1515,890,160],["اللقاء: يوم ٢٧",1550,1045,160],["من الشهر القادم",1580,1185,160]]   # x = borde DERECHO, y = centro del renglón ahí
base=Image.fromarray(cv2.cvtColor(limpio,cv2.COLOR_BGR2RGB)); capa=Image.new('L',(W,H),0)
r=math.radians(ANG)
for t,x,y,tam in L:
    m,_=mascara(t,'Aref Ruqaa',tam); w,h=m.size; m=m.rotate(ANG,resample=Image.BICUBIC,expand=True)
    cx=x*s-w/2*math.cos(r); cy=y*s+w/2*math.sin(r); capa.paste(255,(int(cx-m.size[0]/2),int(cy-m.size[1]/2)),m)
al=cv2.GaussianBlur(np.array(capa).astype(np.float32)/255*.95,(0,0),.7)[...,None]
img=np.array(base).astype(np.float32)*(1-al)+np.array([24,18,17],np.float32)*al
o=Image.fromarray(img.clip(0,255).astype(np.uint8)); o.save(AQ+'/img_papel_ar.jpg',quality=92); o.resize((620,408),Image.LANCZOS).save(AQ+'/mesa-papel.webp',quality=86); print('ok')
