# -*- coding: utf-8 -*-
"""Tapas (900x1240) y 24 fotos 3:2 de los incluidos, con páginas reales de cada PDF. Sin créditos: HTML + Chrome."""
import os,sys,subprocess,fitz
from concurrent.futures import ThreadPoolExecutor
from pdf import P,W,CH
from PIL import Image
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../scripts-vsl'))
from tsl_yoga_ar import T
FF='@font-face{font-family:Fr;src:url(../img/Fraunces.ttf);font-weight:100 900}@font-face{font-family:In;src:url(../img/Inter.ttf);font-weight:100 900}*{box-sizing:border-box;margin:0}'
# (texto que ubica la página real, dibujo de la tapa)
D={1:[('CÓMO CONTESTÁS','s2'),('1 · La clase de hoy','guerrero2_b'),('6 · Hombro','perro_b'),('Para preparar una clase','triangulo_b'),('Abrí ChatGPT','s2'),('Hay días en que no sale nada','arbol_b')],
2:[('Semana 1 · Ordenar','s3'),('1 · A alguien cercano','s3'),('0 a 5','s3'),('Que se vea que sabés','guerrero2_b'),('Un ejemplo, con números','torsion_b'),('La persona más fácil','s3')],
3:[('9 · La casa a la noche','s1'),('Bajá la velocidad','torsion_b'),('Bajen sin apuro','puente_b'),('Empiecen a escuchar','s1'),('Pasa. No te acerques','s4'),('La mochila','cobra_b')],
4:[('Taller 4 · Noche','s4'),('HOJA PARA LLEVARSE','paloma_b'),('21 días antes','s4'),('Salón por 3 horas','torsion_b'),('1 · A tus alumnos','s3'),('En enero y febrero','guerrero2_b')]}
def shot(n,h,w,hh,css):
    f=f'{W}/fotos/{n}.html';open(f,'w').write(f'<meta charset=utf8><style>{FF}{css}</style>{h}')
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir=/tmp/chf-{n}',f'--window-size={w},{hh}',f'--screenshot={W}/fotos/{n}.png',f'file://{f}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=50);os.remove(f)
def main():
    J=[]
    for u,(k,t,sub,im,c,s) in enumerate(P,1):
        d=fitz.open(f'{W}/pdf/{k}.pdf')
        J.append((f'tapa{u}',f'<div class=t><h2>{t}</h2><p>{sub}</p><div class=c><div style="background-image:url(../img/{im}.png)"></div></div></div>',900,1240,f'.t{{width:900px;height:1240px;padding:78px 70px;position:relative;color:#FBF3E4;background:{c};overflow:hidden}}.t h2{{font:600 112px/.94 Fr}}.t p{{font:400 31px/1.35 In;margin-top:26px;max-width:680px}}.c{{position:absolute;left:0;right:0;bottom:0;height:700px;background:#FBF8F1}}.c div{{position:absolute;inset:40px 44px;background:center/contain no-repeat;mix-blend-mode:multiply}}'))
        for i,(q,dib) in enumerate(D[u],1):
            pg=[n for n in range(2,len(d)) if d[n].search_for(q)];assert pg,(u,i,q);n=pg[0]
            for a,m in ((n,'a'),(min(n+1,len(d)-1),'b')): d[a].get_pixmap(dpi=150).save(f'{W}/fotos/p{u}{i}{m}.png')
            ti=T['ups'][u]['incluye'][i-1][0];rg=i==6;fs=62 if len(ti)<24 else 50 if len(ti)<30 else 45
            cel=(u,i) in((1,1),(1,5),(3,1),(2,2))
            h=f'''<div class=e><div class="b b2" style="background-image:url(p{u}{i}b.png)"></div><div class="{"cel" if cel else "b b1"}" {"" if cel else f'style="background-image:url(p{u}{i}a.png)"'}>{f'<i style="background-image:url(p{u}{i}a.png)"></i>' if cel else ""}</div>
<div class=l><small>{t.replace("<br>"," ")}</small><h2 style="font-size:{fs}px">{"Regalo<br>sorpresa" if rg else ti}</h2><div class=c><div style="background-image:url(../img/{dib}.png)"></div></div>{"<u></u><s></s><em></em><em class=x></em>" if rg else ""}</div></div>'''
            css=f'''.e{{width:1100px;height:734px;position:relative;overflow:hidden;background:radial-gradient(70% 80% at 34% 34%,#8d5a7f,#4a2140 58%,#260e21)}}.e:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(transparent,rgba(20,6,17,.55));z-index:0}}
.b{{position:absolute;background:#FBF8F1 top/100% auto no-repeat;width:410px;height:600px;border-radius:5px;box-shadow:0 26px 50px rgba(0,0,0,.45)}}.b1{{left:560px;top:62px;transform:rotate(4deg)}}.b2{{left:640px;top:92px;transform:rotate(11deg);filter:brightness(.86)}}{".b1{filter:blur(5px)}.b2{filter:blur(6px) brightness(.8)}" if rg else ""}
.cel{{position:absolute;left:600px;top:44px;width:338px;height:650px;border-radius:46px;background:#120a10;padding:14px;box-shadow:0 30px 60px rgba(0,0,0,.55),inset 0 0 0 2px #5d4a57;transform:rotate(5deg)}}.cel i{{display:block;width:100%;height:100%;border-radius:34px;background:#FBF8F1 top/114% auto no-repeat;background-position:-20px 12px}}
.l{{position:absolute;left:120px;top:66px;width:430px;height:596px;z-index:3;border-radius:4px 10px 10px 4px;overflow:hidden;background:{c};color:#FBF3E4;padding:38px 34px;transform:rotate(-4deg);box-shadow:0 34px 60px rgba(0,0,0,.55),-3px 0 0 rgba(0,0,0,.25)}}.l:before{{content:"";position:absolute;left:0;top:0;bottom:0;width:20px;background:linear-gradient(90deg,rgba(0,0,0,.32),rgba(255,255,255,.14) 60%,transparent);z-index:4}}.l small{{font:600 19px In;opacity:.85}}.l h2{{font:600 60px/1 Fr;margin-top:12px;text-wrap:balance}}.l .c{{position:absolute;left:0;right:0;bottom:0;height:316px;background:#FBF8F1}}.l .c div{{position:absolute;inset:20px 26px;background:center/contain no-repeat;mix-blend-mode:multiply}}
u{{position:absolute;left:0;right:0;top:300px;height:44px;background:linear-gradient(#f3c66b,#d79a2c);z-index:5}}s{{position:absolute;top:0;bottom:0;left:320px;width:44px;background:linear-gradient(90deg,#f3c66b,#d79a2c);z-index:5}}em{{position:absolute;left:246px;top:262px;width:96px;height:64px;border:15px solid #e9b44c;border-radius:60% 40% 50% 50%;z-index:6;transform:rotate(16deg)}}em.x{{left:338px;transform:scaleX(-1) rotate(16deg)}}'''
            J.append((f'yd-up{u}-{i}',h,1100,734,css))
    with ThreadPoolExecutor(4) as e: list(e.map(lambda j:shot(*j),J))
    for n,*_ in J:
        im=Image.open(f'{W}/fotos/{n}.png').convert('RGB')
        im.save(f'{W}/tapas/{n}.jpg',quality=90) if n[0]=='t' else im.save(f'{W}/fotos/{n}.webp',quality=84);os.remove(f'{W}/fotos/{n}.png')
    for f in os.listdir(W+'/fotos'):
        if f.startswith('p') and f.endswith('.png'): os.remove(f'{W}/fotos/{f}')
    S=Image.new('RGB',(6*330,4*224+330),'#777')
    for u in range(1,5):
        S.paste(Image.open(f'{W}/tapas/tapa{u}.jpg').resize((235,324)),((u-1)*250,3))
        for i in range(1,7): S.paste(Image.open(f'{W}/fotos/yd-up{u}-{i}.webp').resize((326,218)),((i-1)*330,330+(u-1)*224))
    S.save('/private/tmp/claude-501/s/084076419462/scratchpad/fotos.jpg',quality=90)
main()
