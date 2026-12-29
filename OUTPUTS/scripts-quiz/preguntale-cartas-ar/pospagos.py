"""8 páginas de pospago: la tercera pregunta (nueva) + 3 adaptadas de carta-canalizada-tarot. Sale a .subida/plc/"""
import os,re,shutil,html
R=os.path.expanduser('~/PrepCourse-Henry/'); S=R+'OUTPUTS/scripts-vsl/tsl_hs_ar/carta-canalizada-tarot/'; O=R+'.subida/plc/'
NOM='Preguntale a las Cartas'
PARES=[('Entrás igual a tu carta','Entrás igual a tus respuestas'),('Carta Canalizada',NOM),('Tu carta ya es tuya','Tus respuestas ya son tuyas'),('vas a leer lo que siente','vas a leer lo que dicen las cartas'),('Ya tenés su carta','Ya tenés tus respuestas'),('ya tiene su carta','ya hizo su pregunta'),('Tener su carta no alcanza','Tener la respuesta no alcanza'),('quienes reciben su carta','quienes me preguntan'),('La carta te dice qué siente','Las cartas te dicen qué siente'),('Tu carta te muestra lo que siente','Tu lectura te muestra lo que está pasando')]
def ad(f):
    s=open(S+f,encoding='utf-8').read()
    for a,b in PARES: s=s.replace(a,b)
    return s
P={'DS2':ad('DS1.html'),'UP2':ad('UP1.html'),'UP3':ad('UP3.html'),'UP4':ad('UP4.html'),'DS3':ad('DS3.html'),'DS4':ad('DS4.html')}
d=ad('DS2.html')
for a,b in [('abrirle el camino la noche del 31</b>, para que el año que viene tu persona te encuentre.','la pregunta que te queda sin contestar</b>, y la que te va a volver a la cabeza esta noche.'),('en el Ritual de Año Nuevo','en tu tercera pregunta'),('Sumar el Ritual de Año Nuevo','Abrir mi tercera pregunta')]:
    assert a in d,a; d=d.replace(a,b)
P['DS1']=d; P['UP1']=open(O+'pospago-1-tercera-pregunta-AR.html',encoding='utf-8').read()
os.makedirs(O+'paginas',exist_ok=True)
for k,v in sorted(P.items()):
    open(O+f'paginas/{k}.html','w',encoding='utf-8').write(v)
    t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',v,flags=re.S)))
    print(k,len(v),v.count('data-pp-accept'),v.count('data-pp-decline'),[t[m.start()-30:m.end()+30].replace('\n',' ') for m in re.finditer(r'\bcarta\b|Año Nuevo|31\b|Canaliz',t)])
