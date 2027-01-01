# build.py [local] : arma la app -> app.html (para pegar en Impul) o local.html
import json,sys,os
from cont import *
from urls import U
loc='local' in sys.argv
S={s['id']:s for s in json.load(open('sesiones.json'))}
X={}
for i,s in S.items():
    w,c=EX[i];X[i]=dict(t=s['t'].replace("'",'’').replace('trois minutes allongée','trois minutes sans te lever'),s=s['L']*s['n'],w=w,c=c,u=f'out/{i}.mp4' if loc else U[i],b=[[round(a,1),round(b,1),t.replace("'",'’')] for a,b,t in json.load(open(f'out/{i}.json'))])
CI='https://cdn.impultienda.ar/ebook-images/2719f59d-b3b0-4890-9a03-a8949a5a2012/'
UPS=json.load(open('ups.json'))
up=[dict(t=u['t'],s=u['s'],p=u['p'],b=u['b'],img=CI+u['img'],u='https://reset-vagal-28-fr.impultienda.ar/checkout?p='+u['id']) for u in UPS]
assert len(D)==28 and all(len(set(d[1]))==6 and set(d[1])<=set(X) for d in D)
DD=dict(ex=X,d=D,sem=SEM,rut=RUT,te=TEST,ha=HAB,ro=ROUT,re=REV,av=AVANT,urg=URG,up=up)
dj=json.dumps(DD,ensure_ascii=False).replace('</','<\\/')
h=('<!-- Reset Vagal 28 : app de entrega --><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">'
'<style>'+open('app.css').read()+'</style><div id="rv"></div><script>window.RV_D='+dj+';</script><script>'+open('app.js').read()+'</script>')
assert '{{' not in h
o='local.html' if loc else 'app.html';open(o,'w').write(('<!doctype html><meta charset=utf8>' if loc else '')+h);print(o,len(h.encode()))
