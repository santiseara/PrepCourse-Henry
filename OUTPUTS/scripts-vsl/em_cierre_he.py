# -*- coding: utf-8 -*-
"""Nombra los EMxx_HE.mp4 con las 2 primeras frases del hook (salen del guion hebreo, bloque **Hebreo**)."""
import re,os,subprocess
R=os.path.expanduser('~/PrepCourse-Henry/'); D=os.path.expanduser('~/Desktop/emergency-medicine/anuncios-he/')
g=open(R+'OUTPUTS/2026-12-24-guiones-emergency-medicine-HE.md',encoding='utf8').read()
for n in range(1,11):
    t=re.search(r'## EM%02d\b.*?\*\*Hebreo\*\*\s*```\n(.*?)```'%n,g,re.S).group(1)
    f=re.findall(r'[^.!?]+[.!?]',re.sub(r'\s+',' ',t))[:2]
    h=' '.join(x.strip() for x in f).rstrip('.').replace(': ',' - ').replace('/','-').replace('?','')
    if n==10: h=h.split(' עם מטופל')[0]   # nombre de archivo: tope de 255 bytes
    v='%sEM%02d_HE.mp4'%(D,n); nv='%sEM%02d - %s.mp4'%(D,n,h); print(os.path.basename(nv),flush=True)
    if os.path.exists(v): os.rename(v,nv)
