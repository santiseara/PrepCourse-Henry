# Uniones de renglón de los PDF coreanos (¿lleva espacio o es palabra partida?) con Kiwi: pip install kiwipiepy (en un venv). Escribe uniones.json en la carpeta de la tienda; lo usa libro_ko.py.
import fitz,json,os,sys
from kiwipiepy import Kiwi
k=Kiwi()
T=os.path.expanduser('~/Desktop/apps-entrega/tiendas/sarang-ui-chosanghwa/')
out={}
for f in ('02','04','05'):
    for p in fitz.open(T+f+'.pdf'):
        L=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip()
                if t: L.append((round(l['bbox'][0]),l['bbox'][1],round(l['spans'][0]['size'],1),t))
        for a,b in zip(L,L[1:]):
            if a[2]==b[2] and 0<b[1]-a[1]<a[2]*1.9 and len(a[3])>2:
                r,sp=k.glue([a[3][-40:],b[3][:40]],return_space_insertions=True); out[a[3]+'\n'+b[3]]=bool(sp[0])
json.dump(out,open(T+'uniones.json','w'),ensure_ascii=False,indent=0)
v=list(out.items()); print(len(v),sum(x[1] for x in v))
for a,s in v[::14]:
    x,y=a.split('\n'); print(x[-14:]+(' ␣ ' if s else '|')+y[:12])
