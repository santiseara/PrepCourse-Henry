import subprocess
from concurrent.futures import ThreadPoolExecutor
from pdf import img,CH,B,TMP
T=[('p','Aceite Japonés Casero','El ritual de la raíz despierta','romero'),('b1','La Lámina Ichi, Ni, San','El ritmo en una hoja','manosab'),('b2','El Shampoo Casero de la Abuela','Suave, por la mañana','shampoo'),('b3','Peinados de Transición','Volumen en 5 minutos','peinado'),('b4','La Consulta Preparada','Qué pedir y qué preguntar','doctor'),('b5','Planner de las 12 Noches','Para el espejo','n3'),('u1','Emiko, Día y Noche','Tu acompañante digital','emiko'),('u2','Rostro de Seda','21 noches de masaje facial','vestido'),('u3','Uñas Fuertes','28 días','gotero'),('u4','Noches de Calma','21 noches para dormir bien','almohada'),
('c1','El Test de tu Raíz','7 preguntas','macro'),('c2','La Receta y la Lista','Menos de 10 minutos','olla'),('c3','Ichi, Ni, San','El ritual y las 12 noches','masaje'),('c4','La Puerta Cerrada','Diez hábitos','despierta'),('c5','Tus Dudas','Respondidas una por una','cuaderno')]
def libro(a,b,k,w=640,h=900):
    k=f'{B}/.taller/caras/0.png' if k=='emiko' else k
    return f'''<div style="position:relative;width:{w}px;height:{h}px;border-radius:8px 16px 16px 8px;overflow:hidden;background:url({img(k,900)}) center/cover;color:#FFF8EC"><div style="position:absolute;inset:0;background:linear-gradient(95deg,#0007 0,#0000 6%,#fff3 8%,#0000 12%),linear-gradient(#0000 38%,#1b100af5 78%)"></div><div style="position:absolute;inset:26px;border:2px solid #D9A43Aaa;border-radius:8px"></div><div style="position:absolute;left:60px;right:52px;bottom:70px"><div style="font:700 {78 if len(a)<25 else 66}px/1 'Cormorant Garamond',Georgia,serif">{a}</div><div style="font:500 29px/1.3 'Avenir Next',sans-serif;color:#EBCFA0;margin-top:20px">{b}</div></div></div>'''
SOM='box-shadow:12px 0 0 -2px #efe6d3,16px 6px 0 -2px #d8cbb0,36px 46px 70px #2e1d1399;border-radius:8px 16px 16px 8px'
F='<!doctype html><meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&display=swap" rel="stylesheet">'
def shot(n,body,w,h):
    f=f'{B}/.taller/prod/t_{n}.html';open(f,'w').write(F+body)
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars',f'--user-data-dir={TMP}/tp_{n}',f'--window-size={w},{h}','--virtual-time-budget=6000',f'--screenshot={TMP}/{n}.png','file://'+f],capture_output=True,timeout=90)
    from PIL import Image
    Image.open(f'{TMP}/{n}.png').convert('RGB').save(f'{B}/imagenes/{n}.jpg',quality=88)
def g(t):
    n,a,b,k=t
    shot(n,f'<body style="margin:0;width:900px;height:1200px;background:radial-gradient(circle at 50% 35%,#FFF8EC,#EBCFA0);display:flex;align-items:center;justify-content:center;overflow:hidden"><div style="{SOM};transform:rotate(-2deg)">{libro(a,b,k)}</div>',900,1200)
def hero():
    pos=[('b4',40,60,-11,.42),('b3',705,60,11,.42),('b2',-5,395,-7,.42),('b5',765,395,7,.42)]
    d={t[0]:t for t in T};h='<body style="margin:0;width:1080px;height:1080px;background:radial-gradient(circle at 50% 40%,#FFF8EC,#EBCFA0);overflow:hidden;position:relative">'
    for k,x,y,r,s in pos: h+=f'<div style="position:absolute;left:{x}px;top:{y}px;transform-origin:0 0;transform:scale({s})"><div style="{SOM};transform:rotate({r}deg)">{libro(*d[k][1:])}</div></div>'
    h+=f'<div style="position:absolute;left:255px;top:70px;transform-origin:0 0;transform:scale(.88)"><div style="{SOM}">{libro(*d["p"][1:])}</div></div><div style="position:absolute;left:0;right:0;bottom:36px;text-align:center"><span style="background:#1E3B2A;color:#FFF8EC;font:700 33px \'Avenir Next\',sans-serif;padding:20px 40px;border-radius:60px;border:3px solid #D9A43A">Guía digital + planner + 4 regalos</span></div>'
    shot('hero',h,1080,1080)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e: list(e.map(g,T))
    hero()
