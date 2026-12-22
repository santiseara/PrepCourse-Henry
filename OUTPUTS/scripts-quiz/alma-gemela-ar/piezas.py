# tapas, banner del checkout y PDF de los regalos
import os,re,json,subprocess,html,base64
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); O='/Users/santiagoseara/PrepCourse-Henry/.subida/lag'; T=O+'/tmp'; os.makedirs(T,exist_ok=True); CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
FO='<link href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,500;0,700;0,800;1,500&family=Alegreya+Sans:wght@400;500;700;800&display=swap" rel="stylesheet">'
DIBJS=open(D+'/cartas_svg.js').read(); dib=lambda n:re.search(re.escape('"'+n+'"')+r":'(.*?)'",DIBJS)[1]
L=os.path.expanduser('~/Desktop/alma-gemela/.taller/looks/')
def ch(n,h,size=None,pdf=None):
    p=f'{T}/{n}.html'; open(p,'w').write(h); c=[CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={T}/u{n}','--virtual-time-budget=8000']
    subprocess.run(c+(['--no-pdf-header-footer',f'--print-to-pdf={pdf}'] if pdf else [f'--window-size={size}',f'--screenshot={T}/{n}.png'])+['file://'+p],capture_output=True,timeout=55)
def tapa(n,car,t,s):
    ch(n,f'''<meta charset=utf-8>{FO}<style>*{{margin:0;box-sizing:border-box}}body{{width:1000px;height:1414px;background:radial-gradient(circle at 50% 38%,#8a2341,#4a0c20 75%);color:#F3CF7E;font-family:Alegreya;text-align:center;position:relative}}.m{{position:absolute;inset:38px;border:3px solid #c79a4b;border-radius:26px}}.m:after{{content:"";position:absolute;inset:12px;border:1px solid #c79a4b88;border-radius:18px}}.k{{padding-top:112px;font:700 34px "Alegreya Sans";letter-spacing:.04em;color:#f6dfb0}}svg{{width:430px;height:516px;margin:44px auto 26px;display:block;fill:none;stroke:#F3CF7E;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 22px #e6a53c77)}}h1{{font-weight:800;font-size:96px;line-height:1.02;padding:0 90px;color:#ffe9b8;text-wrap:balance}}p{{font:500 40px/1.25 "Alegreya Sans";padding:26px 130px 0;color:#fbe9ef;text-wrap:balance}}.f{{position:absolute;bottom:92px;left:0;right:0;font:italic 500 44px Alegreya}}</style><div class=m></div><div class=k>Marta Ríos</div><svg viewBox="0 0 100 120">{dib(car)}</svg><h1>{t}</h1><p>{s}</p>''',"1000,1414")
    from PIL import Image; Image.open(f'{T}/{n}.png').convert('RGB').save(f'{O}/tapa-{n}.jpg',quality=88)
def banner(_=0):
    ch('ban',f'''<meta charset=utf-8>{FO}<style>*{{margin:0;box-sizing:border-box}}body{{width:2172px;height:724px;overflow:hidden;background:linear-gradient(100deg,#2c0512,#6b1230 60%,#3d0918);position:relative;font-family:"Alegreya Sans"}}.f{{position:absolute;left:0;top:0;width:900px;height:724px;background:url(file://{L}M_cam.png) 50% 9%/900px auto;-webkit-mask-image:linear-gradient(90deg,#000 72%,transparent)}}.d{{position:absolute;left:905px;top:46px;width:1220px;color:#fff}}h1{{font:800 124px/1 Alegreya;color:#ffe3a3;white-space:nowrap}}p{{font-size:54px;font-weight:500;margin:20px 0 26px;line-height:1.15}}li{{list-style:none;font-size:52px;font-weight:700;line-height:1.36;padding-left:62px;position:relative}}li:before{{content:"✦";position:absolute;left:0;color:#F3CF7E}}.g{{margin-top:26px;display:inline-block;border:3px solid #d9a648;border-radius:44px;padding:12px 40px;color:#F3CF7E;font-size:44px;font-weight:700}}</style><div class=f></div><div class=d><h1>Tu lectura está lista</h1><p>Marta la armó con tu carta y tus respuestas.</p><ul><li>Las dos iniciales de tu alma gemela</li><li>Cómo es, dónde se cruzan y cuándo</li><li>4 regalos incluidos con tu lectura</li></ul><div class=g>Pago seguro • La recibís en el momento</div></div>''',"2172,724")
    from PIL import Image; Image.open(f'{T}/ban.png').convert('RGB').save(f'{O}/banner-lectura-alma-gemela.webp',quality=86)
def md(s):
    s=re.sub(r'\{([^|}]*)\|([^|}]*)\|([^}]*)\}',r'\3',s); o='';ul=0
    for l in s.split('\n'):
        l=l.strip()
        if not l: continue
        l=re.sub(r'==(.+?)==',r'<b>\1</b>',re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',l))
        if l.startswith('- '): o+=('' if ul else '<ul>')+'<li>'+l[2:]+'</li>'; ul=1
        else: o+=('</ul>' if ul else '')+'<p>'+l+'</p>'; ul=0
    return o+('</ul>' if ul else '')
def libro(a):
    n,l=a; h=''
    if l.get('c'): h=''.join(f'<section><h2>{k+1}. {c[0]}</h2>{md(c[1])}</section>' for k,c in enumerate(l['c']))
    if l.get('dias'):
        u='';h='<section>'
        for k,d in enumerate(l['dias']):
            if d[0]!=u: u=d[0]; h+=('</section><section>' if k else '')+f'<h2>{u}</h2>'
            h+=f'<div class=i><b>Día {k+1}. </b>{md(" ".join(d[1:])) .replace("<p>","").replace("</p>","")}<i>☐ Hecho</i></div>'
        h+='</section>'
    if l.get('dic'): h='<section><h2>Las señales, una por una</h2>'+''.join(f'<div class=i><b>{d[0]}</b><br>{md(" ".join(d[1:])).replace("<p>","").replace("</p>","")}</div>' for d in l['dic'])+'</section>'
    ch('pdf'+n,f'''<meta charset=utf-8>{FO}<style>@page{{size:A5;margin:16mm 15mm}}@page:first{{margin:0}}*{{box-sizing:border-box}}body{{margin:0;font:400 12.5pt/1.5 "Alegreya Sans";color:#33161F}}.t{{height:209mm;background:url(file://{O}/tapa-{n}.jpg) 50%/cover}}section{{break-before:page}}h2{{font:800 21pt/1.12 Alegreya;color:#6B1230;margin:0 0 6mm}}p{{margin:0 0 3.4mm}}ul{{margin:0 0 4mm;padding-left:6mm}}li{{margin-bottom:1.6mm}}.i{{break-inside:avoid;border-bottom:.3mm solid #e6cbd3;padding:3mm 0}}.i i{{display:block;font-style:normal;color:#9E2F4B;font-size:11pt;margin-top:1mm}}.pie{{font-size:9.5pt;color:#7B5F67;margin-top:8mm}}</style><div class=t></div>{h}<p class=pie>Contenido con fines de entretenimiento y reflexión. No reemplaza consejo profesional. Marta Ríos es un personaje de la marca.</p>''',pdf=f'{O}/{ {"mapa":"El-Mapa-del-Alma-Gemela","dias":"21-Dias-de-Sincronicidad","dic":"Diccionario-de-Senales"}[n]}.pdf')
if __name__=='__main__':
    js=subprocess.run(['osascript','-l','JavaScript','-e',open(D+'/libros.js').read()+';JSON.stringify(LIBROS)'],capture_output=True,text=True); B=json.loads(js.stdout); print([(b['id'],b['t'],b['s'],list(b)) for b in B])
    k={'mapa':B[0],'dias':B[1],'dic':B[2]}
    J=[('main','Los Enamorados','Tu Lectura del Alma Gemela','Las dos iniciales, cómo es, dónde se cruzan y cuándo')]+[(n,c,k[n]['t'],k[n]['s']) for n,c in (('mapa','La Estrella'),('dias','El Sol'),('dic','El Ermitaño'))]+[('med','La Luna',B[3]['t'],B[3]['s'])]
    with ThreadPoolExecutor(3) as e: list(e.map(lambda a:tapa(*a),J)); banner()
    with ThreadPoolExecutor(3) as e: list(e.map(libro,k.items()))
