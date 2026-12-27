# -*- coding: utf-8 -*-
"""Nombra los EMxx_EL.mp4 con las 2 primeras frases del hook (salen del guion griego, bloque **Ελληνικά**)."""
import re,os,sys,subprocess
R=os.path.expanduser('~/PrepCourse-Henry/'); D=os.path.expanduser('~/Desktop/emergency-medicine/anuncios-el/')
g=open(R+'OUTPUTS/2026-12-27-guiones-emergency-medicine-EL.md',encoding='utf8').read()
for n in [int(x) for x in sys.argv[1:]] or range(1,11):   # pasar sólo los que YA terminaron de renderizar
    t=re.search(r'## EM%02d\b.*?\*\*Ελληνικά\*\*\s*```\n(.*?)```'%n,g,re.S).group(1)
    f=re.findall(r'[^.!;]+[.!;]',re.sub(r'\s+',' ',t))[:2]
    h=' '.join(x.strip() for x in f).rstrip('.').replace(': ',' - ').replace('/','-').replace('?','')
    if n==10: h=f[0].strip().rstrip(".")   # el hook completo pasa el largo de nombre
    v='%sEM%02d_EL.mp4'%(D,n); nv='%sEM%02d - %s.mp4'%(D,n,h); print(os.path.basename(nv),flush=True)
    if os.path.exists(v): os.rename(v,nv)
