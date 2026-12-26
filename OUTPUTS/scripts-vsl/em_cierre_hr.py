# -*- coding: utf-8 -*-
"""Nombra los EMxx_HR.mp4 con las 2 primeras frases del hook (salen del guion croata, bloque **Hrvatski**)."""
import re,os,subprocess
R=os.path.expanduser('~/PrepCourse-Henry/'); D=os.path.expanduser('~/Desktop/emergency-medicine/anuncios-hr/')
g=open(R+'OUTPUTS/2026-12-26-guiones-emergency-medicine-HR.md',encoding='utf8').read()
for n in range(1,11):
    t=re.search(r'## EM%02d\b.*?\*\*Hrvatski\*\*\s*```\n(.*?)```'%n,g,re.S).group(1)
    f=re.findall(r'[^.!?]+[.!?]',re.sub(r'\s+',' ',t))[:2]
    h=' '.join(x.strip() for x in f).rstrip('.').replace(': ',' - ').replace('/','-').replace('?','')
    if n==10: h=f[0].strip().rstrip(".")   # el hook completo pasa el largo de nombre
    v='%sEM%02d_HR.mp4'%(D,n); nv='%sEM%02d - %s.mp4'%(D,n,h); print(os.path.basename(nv),flush=True)
    if os.path.exists(v): os.rename(v,nv)
