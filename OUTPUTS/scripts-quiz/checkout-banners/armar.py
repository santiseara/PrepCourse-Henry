import time,json,os,subprocess,sys,html
from textos import T
H=os.path.dirname(os.path.abspath(__file__)); CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
STAR='<svg viewBox="0 0 48 48"><defs><radialGradient id="g"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#ffe08a"/><stop offset="1" stop-color="#e09a2c"/></radialGradient></defs><path fill="url(#g)" d="M24 0 27 21 48 24 27 27 24 48 21 27 0 24 21 21Z"/></svg>'
# árabe: El Messiri (título) y Tajawal (textos), embebidas; el alto de línea va más holgado por las marcas
AR='''@font-face{font-family:"El Messiri";font-weight:700;src:url(file://%s/ElMessiri-700.ttf)}@font-face{font-family:Tajawal;font-weight:400 800;src:url(file://%s/Tajawal-Bold.ttf)}.s,.p,.g{font-family:Tajawal!important}.t{line-height:1.3!important}'''%((os.path.expanduser('~/Desktop/retrato-del-amor/.taller-ar/fonts'),)*2)
def pag(slug):
    t=T[slug]; mol,l,ti,su,pu,pie=t[:6]; rtl=l in('he','ar'); e=html.escape
    per=''
    if mol=='vp':
        f="'Hiragino Mincho ProN'" if l=='ja' else "'AppleMyungjo'" if l=='ko' else "'Snell Roundhand'" if l not in('bg','uk','el','he') else ('Georgia' if l!='he' else "'New Peninim MT'")
        per=f'<div class="per" style="font-family:{f};{"" if l not in("bg","uk","el") else "font-style:italic;"}font-weight:{700 if "Snell" in f else 400}">'+''.join(f'<div class="fit" data-w="318" data-s="{66 if "Snell" in f else 50}">{e(x)}</div>' for x in t[7])+'</div>'
    y=(20,235,352,574) if mol=='vp' else (22,250,362,574)
    if l=='ja': tfj='"Hiragino Mincho ProN"'
    tf='Georgia' if not rtl else '"New Peninim MT","Times New Roman"'
    if l=='ja': tf=tfj
    if l=='ko': tf='AppleMyungjo,"Nanum Myeongjo"'
    if l=='ar': tf='"El Messiri","Geeza Pro"'
    marco='border:2px solid #d9a648;border-radius:44px' if mol=='vp' else 'border-top:2px solid #d9a648;border-bottom:2px solid #d9a648'
    base=f'{mol}_base_{l}' if os.path.exists(f'{H}/base/{mol}_base_{l}.png') else f'{mol}_base'
    return f'''<!doctype html><meta charset=utf-8><html lang={l}><style>{AR if l=='ar' else ''}*{{margin:0;box-sizing:border-box}}body{{width:2172px;height:724px;background:url(file://{H}/base/{base}.png);position:relative;overflow:hidden}}
.c{{position:absolute;left:1322px;width:818px;text-align:center;white-space:nowrap}}.c>div,.per>div,.p>div{{width:max-content}}.c>.fit,.per>.fit{{margin-inline:auto}}
.t{{font-family:{tf};font-style:{"normal" if rtl or l in("ja","ko") else "italic"};font-weight:700;line-height:1.14;filter:drop-shadow(0 3px 4px rgba(0,0,0,.6))}}.t div{{background:linear-gradient(100deg,#f8dc8c,#e0a03a 45%,#ffeeb0 70%,#d8952e);-webkit-background-clip:text;color:transparent;padding:0 8px 4px}}
.s,.p,.g{{font-family:"Lucida Grande",{'"Apple SD Gothic Neo"' if l=="ko" else '"Hiragino Sans"'},Arial}}.s{{font-weight:700;color:#fff;line-height:1.26;text-shadow:0 2px 5px rgba(0,0,0,.6)}}
.p{{text-align:start;color:#fff;left:1372px;width:768px}}.p>div{{display:flex;align-items:center;gap:26px;height:62px}}.p svg{{width:44px;height:44px;flex:none}}
.g{{height:80px;display:flex;align-items:center;justify-content:center;color:#f3cd70;{marco};box-shadow:0 0 18px rgba(230,165,60,.25)}}
.per{{position:absolute;left:830px;top:152px;width:340px;transform:rotate(-6deg);text-align:center;color:#2c1608;line-height:1.02;white-space:nowrap}}</style>
<body dir={"rtl" if rtl else "ltr"}>{per}<div class="c t" style="top:{y[0]}px">{''.join(f'<div class="fit" data-w="806" data-s="{s}">{e(x)}</div>' for x,s in zip(ti,(76,84)))}</div>
<svg style="position:absolute;left:1410px;top:{y[1]-42}px" width=640 height=30><defs><linearGradient id=l><stop offset=0 stop-color="#e0a03a" stop-opacity=0 /><stop offset=.5 stop-color="#ffe7a0"/><stop offset=1 stop-color="#e0a03a" stop-opacity=0 /></linearGradient></defs><path d="M0 24Q180 0 330 12T640 4Q480 22 330 17T0 24" fill="url(#l)"/></svg>
<div class="c s" style="top:{y[1]}px">{''.join(f'<div class="fit" data-w="800" data-s="40">{e(x)}</div>' for x in su)}</div>
<div class="c p" style="top:{y[2]}px">{''.join(f'<div>{STAR}<span class="fit" data-w="690" data-s="37">{e(x)}</span></div>' for x in pu)}</div>
<div class="c g" style="top:{y[3]}px"><span class="fit" data-w="750" data-s="36">{e(pie)}</span></div>
<script>for(const g of document.querySelectorAll('.t,.s,.p,.g,.per')){{const f=[...g.querySelectorAll('.fit')];let k=1;for(const e of f){{e.style.fontSize=e.dataset.s+'px';e.style.whiteSpace='nowrap';const r=e.dataset.w/e.offsetWidth;if(g.matches('.t,.per'))e.style.fontSize=e.dataset.s*Math.min(1,r)+'px';else k=Math.min(k,r)}}if(!g.matches('.t,.per'))f.forEach(e=>e.style.fontSize=e.dataset.s*k+'px')}}</script>'''
def uno(slug):
    p=f'{H}/out/{slug}.html'; open(p,'w').write(pag(slug)); png=p[:-4]+'png'
    pr=subprocess.Popen([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run','--allow-file-access-from-files',f'--user-data-dir=/tmp/chb-{slug}','--window-size=2172,724',f'--screenshot={png}','file://'+p],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for _ in range(80):
        time.sleep(.5)
        if os.path.exists(png) and os.path.getsize(png)>1e5: time.sleep(.5); break
    pr.terminate(); pr.wait()
    from PIL import Image
    Image.open(png).convert('RGB').save(f'{H}/out/banner-{slug}.webp',quality=88); os.remove(p); os.remove(png)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    L=sys.argv[1:] or list(T)
    with ThreadPoolExecutor(3) as x: list(x.map(uno,L))
