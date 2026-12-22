# -*- coding: utf-8 -*-
"""Nombra los EMxx_DA.mp4 con las 2 primeras frases del hook (salen del guion danes, bloque **Dansk**)."""
import re,os,subprocess
R=os.path.expanduser('~/PrepCourse-Henry/'); D=os.path.expanduser('~/Desktop/emergency-medicine/anuncios-da/')
g=open(R+'OUTPUTS/2026-12-21-guiones-emergency-medicine-DA.md',encoding='utf8').read()
for n in range(1,11):
    t=re.search(r'## EM%02d\b.*?\*\*Dansk\*\*\s*```\n(.*?)```'%n,g,re.S).group(1)
    f=re.findall(r'[^.!?]+[.!?]',re.sub(r'\s+',' ',t))[:2]
    h=' '.join(x.strip() for x in f).rstrip('.').replace(': ',' - ').replace('/','-').replace('?','')
    v='%sEM%02d_DA.mp4'%(D,n); nv='%sEM%02d - %s.mp4'%(D,n,h); print(os.path.basename(nv),flush=True)
    if os.path.exists(v): os.rename(v,nv)
