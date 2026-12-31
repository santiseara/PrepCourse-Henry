"""Rebajas 1 a 4 (mismos juegos y 50 %). Base: .subida/plc/paginas (lo que estaba en vivo). Salen a .subida/plc/nuevas/"""
import os,re
R=os.path.expanduser('~/PrepCourse-Henry/.subida/plc/'); O=R+'nuevas/'; os.makedirs(O,exist_ok=True)
MARCA="<script>document.querySelector('#hsar [data-pp-accept]').addEventListener('click',function(){try{var d=JSON.parse(localStorage.getItem('plc')||'{}');d.ok=d.ok||{};d.ok[%d]=1;localStorage.setItem('plc',JSON.stringify(d))}catch(e){}},true);</script>\n"
J={1:[],
2:[('<b>tenerme a mano cada vez que el corazón te late fuerte</b>, a la hora que sea.','<b>la duda que te queda dando vueltas</b>, con su propia tirada y su respuesta escrita.'),('en el Asistente de Marta','en tu próxima pregunta'),('Sumar el Asistente de Marta','Abrir mi próxima pregunta')],
3:[('<b>reconocer a tu persona cuando aparezca</b>, y no dejarla pasar.','<b>la última pregunta de esta mesa</b>. Después junto las cartas.'),('en las 7 Señales','en tu última pregunta'),('Sumar las 7 Señales','Abrir mi última pregunta')],
4:[('Es que lo que vivió tu familia termine en vos</b>.','Es <b>la carta que quedó abajo de todo</b>, y lo que trae cada uno de tus próximos 12 meses.'),('en el Corte de Linaje','en la Carta del Fondo'),('Sumar el Corte de Linaje','Ver la Carta del Fondo')]}
for n,ps in J.items():
    s=open(R+f'paginas/DS{n}.html',encoding='utf-8').read()
    for a,b in ps:
        assert a in s,(n,a); s=s.replace(a,b)
    assert not re.search('Asistente|Señales|Linaje',re.sub(r'<style.*?</style>','',s,flags=re.S)),n
    if n<4: s+=MARCA%n
    open(O+f'DS{n}.html','w',encoding='utf-8').write(s); print(n,len(s),s.count('data-pp-accept'),s.count('data-pp-decline'))
D=os.path.expanduser('~/Desktop/preguntale-a-las-cartas/landing/para-la-tienda/')
for n,f in enumerate(['tercera-pregunta','cuarta-pregunta','quinta-pregunta','carta-del-fondo'],1):
    open(O+f'UP{n}.html','w',encoding='utf-8').write(open(D+f'pospago-{n}-{f}-AR.html',encoding='utf-8').read())
