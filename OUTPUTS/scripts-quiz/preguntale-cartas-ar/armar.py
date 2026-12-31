"""Arma el chat y el pospago. Uso: python3 armar.py"""
import os,io,base64,json
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/'; H=os.path.expanduser('~'); O=H+'/Desktop/preguntale-a-las-cartas/landing/'
R=lambda f:open(D+f,encoding='utf-8').read()
def uri(im,w,q=80):
    im=im.convert('RGB'); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
F={'rueda':'10_Wheel_of_Fortune','enamorados':'06_Lovers','sol':'19_Sun','luna':'18_Moon','estrella':'17_Star','colgado':'12_Hanged_Man'}
imgs=json.dumps({k:uri(Image.open(D+'cartas/RWS_Tarot_'+v+'.jpg'),300,78) for k,v in F.items()})
marta=uri(Image.open(D+'../retrato-amor/sitio/i/w/marta-mesa.webp').crop((85,15,415,345)),144,84)
def rep(t,*ps):
    for a,b in ps: assert t.count(a)>=1,a; t=t.replace(a,b)
    return t
q=rep(R('chat.html'),('{{IMG:marta}}',marta),('/*DATOS*/',R('datos.js')),('/*IMGS*/{}',imgs))
from pospagos_datos import P,P4
PO=R('pospago.html'); CSS=PO[PO.index('<link'):PO.index('</style>')+8]
def pos(n):
    d=P[n]; t=PO.replace('la tercera pregunta',{1:'la tercera pregunta',2:'la cuarta pregunta',3:'la quinta pregunta'}[n]).replace('Pospago 1','Pospago %d'%n)
    t=rep(t,*[('{{%s}}'%k,v) for k,v in d.items() if k.isupper()],('/*ELEGIR*/',d['elegir']),('/*CLAVE*/',d['clave']),('/*N*/',str(n)),('{{IMG:marta}}',marta),('/*DATOS*/',R('datos.js')+(R('datos2.js') if n>1 else '')),('{{TACHADO}}','$35.990'))
    assert '{{' not in t; return t
p=pos(1); p4=rep(R('pospago4.html'),('{{CSS}}',CSS),*[('{{%s}}'%k,v) for k,v in P4.items()],('{{IMG:marta}}',marta),('{{TACHADO}}','$35.990'))
os.makedirs(O+'para-la-tienda',exist_ok=True)
def w(n,t): open(O+n,'w',encoding='utf-8').write(t); print(n,len(t.encode())//1024,'KB')
w('para-la-tienda/chat-preguntale-a-las-cartas-AR.html',q); w('para-la-tienda/pospago-1-tercera-pregunta-AR.html',p); w('para-la-tienda/pospago-2-cuarta-pregunta-AR.html',pos(2)); w('para-la-tienda/pospago-3-quinta-pregunta-AR.html',pos(3)); w('para-la-tienda/pospago-4-carta-del-fondo-AR.html',p4)
w('1-VER-embudo.html',rep(q,("CHECKOUT:'/checkout',PRUEBA:false","CHECKOUT:'2-VER-pospago.html',PRUEBA:true")))
w('2-VER-pospago.html','<!DOCTYPE html><html lang="es-AR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pospago: tercera pregunta</title><style>body{margin:0;background:#0d0a24}</style></head><body>'+rep(p,('{price}','$17.990'),('/*PRUEBA*/false','true'))+'</body></html>')
import glob
IA=json.dumps({os.path.basename(f)[10:-4]:uri(Image.open(f),190,70) for f in sorted(glob.glob(D+'cartas/*.jpg'))})
app=rep(R('app.html'),('{{IMG:marta}}',uri(Image.open(D+'../retrato-amor/sitio/i/w/marta-mesa.webp').crop((85,15,415,345)),180,84)),('/*DATOS*/',R('datos.js')),('/*LECTURA*/',R('lectura.js')),('/*DATOS2*/',R('datos2.js')),('/*LECTURA2*/',R('lectura2.js')),('/*IMGS*/{}',IA)); assert '{{' not in app
w('para-la-tienda/app-de-entrega-AR.html',app)
