# -*- coding: utf-8 -*-
"""Mide el DESFASE real: lee la pildora con Vision en varios instantes, busca en
que momento del guion esta esa frase y calcula cuantos segundos de diferencia hay."""
import json, os, re, subprocess
W='/Users/santiagoseara/Desktop/emergency-medicine/anuncios'; WK=W+'/work'
FF=os.path.expanduser('~/bin/ffmpeg'); TMP='/private/tmp/claude-501/s/953580961375/scratchpad/_sync2'
SCAN='/private/tmp/claude-501/s/953580961375/scratchpad/scanY3'
os.makedirs(TMP, exist_ok=True)
lim=lambda t: re.sub(r"[^a-z0-9' ]",'',t.lower()).split()
PASOS=[0.12,0.22,0.32,0.42,0.52,0.62,0.72,0.82,0.92]
rutas, meta = [], []
for n in range(1,11):
    k='V%02d'%n
    mp4=[f for f in os.listdir(W) if f.startswith('EM%02d'%n) and f.endswith('.mp4')]
    if not mp4: continue
    d=json.load(open('%s/subs/%s.json'%(WK,k)))
    for s in PASOS:
        t=d['dur']*s
        png='%s/%s_%d.png'%(TMP,k,int(s*100))
        subprocess.run([FF,'-y','-loglevel','quiet','-ss',str(t),'-i',os.path.join(W,mp4[0]),
            '-frames:v','1','-vf','crop=1080:230:0:1275,scale=760:162',png],check=False)
        if os.path.exists(png): rutas.append(png); meta.append((k,t,d))
p=subprocess.run([SCAN],input='\n'.join(rutas),capture_output=True,text=True)
leido={}
for l in p.stdout.splitlines():
    c=l.split('\t')
    if len(c)>=3: leido[c[0]]=' '.join(x.split(';')[-1] for x in c[2].split('||') if x)
porvid={}
for ruta,(k,t,d) in zip(rutas,meta):
    v=lim(leido.get(ruta,''))
    if not v: continue
    pal=d['palabras']; np=[lim(p['w'])[0] if lim(p['w']) else '' for p in pal]
    # buscar la secuencia leida dentro del guion
    mejor=None
    for i in range(len(np)-len(v)+1):
        if np[i:i+len(v)]==v: mejor=(pal[i]['a'],pal[i+len(v)-1]['b']); break
    if mejor is None and v:
        for i,w in enumerate(np):
            if w==v[0] and len(v[0])>3: mejor=(pal[i]['a'],pal[i]['b']); break
    if mejor is None: continue
    a,b=mejor
    des = 0.0 if a-0.12 <= t <= b+0.12 else (t-b if t>b else t-a)
    porvid.setdefault(k,[]).append(des)
print('%-5s %7s %8s %s'%('','puntos','|desfase|','peor'))
todo=[]
for k in sorted(porvid):
    ds=porvid[k]; todo+=ds
    print('%-5s %6d  %7.2fs  %+.2fs'%(k,len(ds),sum(abs(x) for x in ds)/len(ds),max(ds,key=abs)))
print('\nTOTAL %d puntos · desfase medio %.2fs'%(len(todo),sum(abs(x) for x in todo)/len(todo)))
