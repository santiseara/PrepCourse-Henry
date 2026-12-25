import base64,io,os
from PIL import Image
P='../paginas/'
def img(n,w,q=80,d=None):
    im=Image.open((d or P)+n+'.png').convert('RGB'); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
fichas=[('perro','Perro boca abajo'),('guerrero2','Guerrero II'),('silla','Silla'),('arbol','Árbol'),('triangulo','Triángulo'),('cobra','Cobra'),('puente','Puente'),('torsion','Torsión sentada'),('paloma','Paloma'),('pinza','Pinza sentada')]
car=''.join(f'<li><button type="button" class="hoja" data-i="{i}" aria-label="Ampliar ficha: {t}"><img src="{img(k,560,74)}" width="560" height="772" alt="Ficha de {t}: músculos pintados, error más común y qué decir" {"" if i<2 else "loading=lazy"}></button></li>' for i,(k,t) in enumerate(fichas))
T=open('plantilla.html').read()
T=T.replace('{{CAR}}',car)
for k,(n,w,q,d) in {'TAPA':('tapa',520,82,None),'PERRO':('perro_b',900,80,'../img/'),'PSOAS':('psoas',560,76,None),'ISQ':('isquios',560,76,None),'CLASE':('clase',560,76,None),'B1':('b1',300,78,None),'B2':('b2',300,78,None),'B3':('b3',300,78,None),'B4':('b4',300,78,None)}.items(): T=T.replace('{{'+k+'}}',img(n,w,q,d))
assert '{{' not in T
os.makedirs('../../landing',exist_ok=True)
open('../../landing/landing-yoga-por-dentro.html','w').write(T); open('../../landing/PEGAR-EN-IMPULTIENDA.txt','w').write(T); print(len(T)//1024,'KB')
