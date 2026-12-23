"""Arma la landing de Carta Canalizada AR. Uso: python3 armar.py [iframe-panda.txt]"""
import os,re,sys,io,base64,math
from PIL import Image,ImageDraw,ImageFont
B=os.path.expanduser('~/Desktop/carta-canalizada-ar/'); Y=B+'.taller/yeda/'; D=os.path.dirname(os.path.abspath(__file__))+'/'
R=lambda p:open(p,encoding='utf-8').read()
def uri(im,w,q=80):
    im=im.convert('RGB'); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if im.width>w else im
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def marta():
    im=Image.open(os.path.expanduser('~/Desktop/retrato-del-amor/.taller/looks/L8_bordo.jpg')).convert('RGB')  # 1536x2752
    c=im.crop((150,330,1390,1992)).resize((760,1019),Image.LANCZOS); W,H=c.size
    g=Image.new('L',(1,H)); [g.putpixel((0,y),int(235*max(0,(y/H-.70)/.30)**1.1)) for y in range(H)]
    c.paste(Image.new('RGB',c.size,(16,10,34)),(0,0),g.resize((W,H)))
    f=ImageFont.truetype(B+'.taller/cormorant.ttf',78); 
    try: f.set_variation_by_axes([600])
    except Exception: pass
    d=ImageDraw.Draw(c); t='MARTA RÍOS'; x=(W-d.textlength(t,font=f)-9*4)/2
    for ch in t: d.text((x,H-125),ch,font=f,fill=(240,214,158)); x+=d.textlength(ch,font=f)+4
    return c,im.crop((490,440,1090,1040))
def sello():
    st=''.join(f'<path d="M0-4 1-1 4 0 1 1 0 4-1 1-4 0-1-1Z" transform="translate({x} {y}) scale({s})"/>' for x,y,s in [(40,92,1),(160,92,1),(52,70,.7),(148,70,.7),(100,170,1.1)])
    return ('<svg viewBox="0 0 200 200" role="img" aria-label="Marta Ríos, Carta Canalizada"><defs><path id="ar" d="M30 100A70 70 0 0 1 170 100"/><path id="ab" d="M20 100A80 80 0 0 0 180 100"/></defs>'
    '<circle cx="100" cy="100" r="97" fill="#130e30" stroke="#e6c37a" stroke-width="3"/><circle cx="100" cy="100" r="91" fill="none" stroke="#c9a24f" stroke-width="1"/>'
    '<g fill="#e6c37a" font-family="Cormorant Garamond,serif" font-weight="700" text-anchor="middle"><text font-size="21" letter-spacing="2"><textPath href="#ar" startOffset="50%">MARTA RÍOS</textPath></text><text font-size="12.5" letter-spacing="1.6"><textPath href="#ab" startOffset="50%">CARTA CANALIZADA</textPath></text>'+st+'</g>'
    '<g fill="#1e1840" stroke="#e6c37a" stroke-width="1.8"><rect x="62" y="68" width="32" height="50" rx="4" transform="rotate(-13 78 93)"/><rect x="106" y="68" width="32" height="50" rx="4" transform="rotate(13 122 93)"/><rect x="83" y="62" width="34" height="54" rx="4"/></g>'
    '<circle cx="100" cy="87" r="8" fill="#e6c37a"/><g stroke="#e6c37a" stroke-width="1.5">'+''.join(f'<path d="M{100+10.5*math.cos(a):.1f} {87+10.5*math.sin(a):.1f}L{100+14*math.cos(a):.1f} {87+14*math.sin(a):.1f}"/>' for a in [k*math.pi/4 for k in range(8)])+'</g>'
    '<rect x="80" y="124" width="40" height="26" rx="2" fill="#e6c37a"/><path d="M80 125l20 15 20-15" fill="none" stroke="#130e30" stroke-width="1.8"/></svg>')
def main():
    m,mc=marta(); A=Y+'assets/'
    I={'poster':uri(Image.open(B+'imagenes/poster.jpg') if os.path.exists(B+'imagenes/poster.jpg') else Image.open(A+'vsl-poster.jpg'),405,78),'tarot':uri(Image.open(A+'tarot-cards.jpg'),800,76),'pergamino':uri(Image.open(A+'produto-scroll.jpg'),800,76),'marta':uri(m,760,80),'martachica':uri(mc,200,82)}
    m.save(B+'imagenes/marta-rios.jpg',quality=92)
    css=R(Y+'styles.css'); css=re.sub(r'/\*.*?\*/','',css,flags=re.S); css=re.sub(r'@font-face\s*\{.*?\}','',css,flags=re.S); css=re.sub(r'\n\s*\n+','\n',css)
    css+='''
[hidden]{display:none!important}img{max-width:100%}.feature-img,.about-photo{height:auto!important}.price-now{font-variant-numeric:lining-nums}h1,h2,h3,h4{font-weight:700}
.vsl iframe{position:absolute;inset:0;width:100%!important;height:100%!important;border:0}
.hero h1,.h2,.q-title{text-wrap:balance}
.tic{display:grid!important;place-items:center;font-size:34px;background:#1e1840}
.logo-emblem svg,.footer-logo svg{width:100%;height:auto;display:block}.footer-logo{width:84px}
.err{color:#ff9db2;font-size:14px;margin-top:8px;font-weight:600}
#li1{overflow-wrap:anywhere}.summary .v,.sq-text,#resultTitle{overflow-wrap:anywhere}
#stepResult .seal{width:138px;height:138px;font-size:13px}
#pedido .btn-ghost{min-height:44px}
:focus-visible{outline:2px solid #f0cd86;outline-offset:3px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;scroll-behavior:auto!important}}
'''
    h=R(D+'cuerpo.html')
    if len(sys.argv)>1:
        f=R(sys.argv[1]).strip(); assert f.startswith('<iframe') and f.endswith('</iframe>'); h=h.replace('<template id="vsl-template"></template>','<template id="vsl-template">'+f+'</template>')
    for k,v in I.items(): h=h.replace('{{IMG:'+k+'}}',v)
    h=h.replace('{{SELLO}}',sello(),1).replace('{{SELLO}}',re.sub(r'\b(ar|ab)"',r'\1b"',sello()).replace('"#ar"','"#arb"').replace('"#ab"','"#abb"')); assert '{{' not in h
    o=('<!DOCTYPE html>\n<html lang="es-AR">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<title>Carta Canalizada con Tarot | Descubrí lo que él siente y nunca se animó a decirte</title>\n<meta name="description" content="Recibí una carta canalizada con lo que él siente y nunca se animó a decirte. Lectura de tarot personalizada, al instante en tu mail.">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,600&family=Inter:wght@400;500;600;700;800&display=swap">\n<style>'+css+'</style>\n</head>\n<body>\n'+h+'\n<script>\n'+R(D+'logica.js')+'</script>\n</body>\n</html>\n')
    open(B+'landing/landing-carta-canalizada-AR.html','w').write(o); print(len(o)//1024,'KB')
def app():
    t=R(D+'app_plantilla.html').replace('{{SELLO}}',sello()).replace('{{IMG}}',uri(marta()[1],160,82)).replace('/*TEXTOS*/',R(D+'textos_carta.js')); assert '{{' not in t
    open(B+'producto/app-carta-canalizada-AR.html','w').write(t); print('app',len(t)//1024,'KB')
main(); app()
