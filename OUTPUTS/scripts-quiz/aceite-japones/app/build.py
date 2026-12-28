import sys,re,json,os,base64,io
sys.path.insert(0,'/Users/santiagoseara/Desktop/aceite-japones/.taller/prod')
import pdf as X
from contenido import *
_o=X.img
X.img=lambda k,w=760,ar=None:_o(k,520,ar)
B=X.B
def caps(fn):
    h=re.sub(r'(?s)^<div class="tapa".*?</small></div></div>','',fn())
    p=re.split(r'<h1 class="c"[^>]*>(.*?)</h1>',h);out=[]
    for i in range(1,len(p),2): out.append((p[i],p[i+1]))
    return out
n=[0];ck=[0]
def vivo(h,pre):
    c=[0]
    def f(m):
        c[0]+=1;k=f'{pre}{c[0]}'
        s=m.group(0)
        if 'class="k"' in s: return f'<input type="checkbox" class="ck" data-s="{k}">'
        if 'lin' in s: return f'<textarea class="ln" rows="1" data-s="{k}" aria-label="Escribe aquí"></textarea>'
        return f'<input class="bl" data-s="{k}" aria-label="Completa">'
    h=re.sub(r'<span class="k"></span>|<div class="lin"></div>|_{3,}(?:\s?/_{3,})?',f,h)
    h=h.replace('<td style="width:45%"></td>','<td><input class="bl w" data-s="%s_t"></td>'%pre)
    k=[0]
    def g(m): k[0]+=1;return f'data-s="{pre}_t{k[0]}"'
    return re.sub(r'data-s="%s_t"'%re.escape(pre),g,h)
def libro(id,t,s,tapa,fn,omit=()):
    c=[(a,b) for a,b in caps(fn) if a not in omit]
    return dict(id=id,t=t,s=s,tapa=tapa,c=[[a,vivo(b,f'{id}{i}_')] for i,(a,b) in enumerate(c)])
from PIL import Image
def tapa(k,w=230):
    m=Image.open(f'{B}/imagenes/{k}.jpg').convert('RGB');W,H=m.size;m=m.crop((int(W*.135),int(H*.105),int(W*.855),int(H*.89)));m.thumbnail((w,999));b=io.BytesIO();m.save(b,'WEBP',quality=74);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
L=[libro('g','Aceite Japonés Casero','La guía completa','p',X.principal,('El test de tu raíz','El calendario de las 12 noches')),
 libro('r1','La lámina Ichi, Ni, San','El ritmo en una hoja','b1',X.lamina),libro('r2','El shampoo casero de la abuela','Para retirar el aceite','b2',X.shampoo),
 libro('r3','Peinados de transición','Volumen en 5 minutos','b3',X.peinados),libro('r4','La consulta preparada','Qué pedir y qué preguntar','b4',X.consulta)]
L[1]['c'][0][0]='El ritmo de la abuela Hana'
for l in L: l['tapa']=tapa(l['tapa'])
ids=json.load(open(f'{B}/.taller/app/ids.json')) if os.path.exists(f'{B}/.taller/app/ids.json') else {}
UPS=[('u1','Emiko, Día y Noche','Una acompañante digital (IA) para escribirle durante las 12 noches','59,90'),('u2','Rostro de Seda','El masaje facial japonés en 21 noches','39,90'),('u3','Uñas Fuertes','28 días, cinco minutos por día','20,90'),('u4','Noches de Calma','21 noches para volver a dormir bien','59,90')]
ups=[dict(t=a,s=b,p=c,img=tapa(k),u='https://aceite-japones-casero.impultienda.ar/checkout?p='+ids[k]) for k,a,b,c in UPS if k in ids]
dib={a:X.cabeza(*v) for a,v in X.DIB.items()}
SEGS=[60,120,120,60,60,120,60]
D=dict(libs=L,test=TEST,niv=NIV,pasos=[dict(t=a,d=t,x=b,s=s,svg=dib.get(a,''),m=a in('Costados','Frente','Nuca','Coronilla')) for (a,t,b),s in zip(PASOS,SEGS)],noches=NOCHES,ups=ups,hero=_o('masaje',760,1.5))
CS=X.CSS[X.CSS.index('p{margin'):]
CS=re.sub(r'([\d.]+)in\b',lambda m:f'{float(m.group(1))*100:.0f}px',CS);CS=re.sub(r'([\d.]+)pt\b',lambda m:f'{float(m.group(1))*1.42:.0f}px',CS)
CS=re.sub(r'\.tapa[^{]*\{[^}]*\}','',CS);CS=re.sub(r'(^|\})([^{}@]+)\{',lambda m:m.group(1)+','.join('.lb '+s.strip() for s in m.group(2).split(','))+'{',CS)
css=CS+open(f'{B}/.taller/app/app.css').read()
js=open(f'{B}/.taller/app/app.js').read()
h='<!-- Aceite Japonés Casero: app de entrega --><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>'+css+'</style><div id="aj"></div><script>window.AJ='+json.dumps(D,ensure_ascii=False).replace('</','<\\/')+';</script><script>'+js+'</script>'
assert '{{' not in h
open(f'{B}/.taller/app/app.html','w').write(h);open(f'{B}/.taller/app/local.html','w').write('<!doctype html><html lang=es><meta charset=utf8><body style="margin:0">'+h);print(len(h)//1000,'KB',len(ups),'pospagos')
