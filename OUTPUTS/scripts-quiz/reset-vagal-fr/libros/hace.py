# hace.py : tapas PNG y PDF de los 7 libros + tapa del principal
import sys,os,json,base64,time,random,concurrent.futures as cf
sys.path.insert(0,'../app')
from base import CSS
import l1,l2,l3
from cdp import C
W=lambda y,a,c,o:f'<path d="M-20 {y}C80 {y-a} 140 {y+a} 250 {y}S420 {y-a} 520 {y}S620 {y+a} 700 {y}V900H-20Z" fill="{c}" opacity="{o}"/>'
moon='<circle cx="296" cy="380" r="74" fill="#e3c46f"/><circle cx="328" cy="358" r="66" fill="#163350"/>'
IC={'dormir':moon,'journal':'<g fill="none" stroke="#e3c46f" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M150 440L215 390L265 415L330 330L395 365L450 300"/></g><g fill="#fbf6ee"><circle cx="215" cy="390" r="11"/><circle cx="265" cy="415" r="11"/><circle cx="330" cy="330" r="11"/><circle cx="395" cy="365" r="11"/></g>',
'habitudes':''.join(f'<circle cx="{140+i*80}" cy="375" r="{30}" fill="{"#e3c46f" if i<2 else "none"}" stroke="#e3c46f" stroke-width="6"/>' for i in range(5)),
'assistante':'<rect x="170" y="300" width="260" height="140" rx="34" fill="#e3c46f"/><path d="M230 430l-10 50 60-46z" fill="#e3c46f"/><g stroke="#12293f" stroke-width="10" stroke-linecap="round"><path d="M214 345H386M214 392H330"/></g>',
'dos':'<g fill="none" stroke-linecap="round"><path d="M300 290C250 340 350 390 300 440S260 500 300 520" stroke="#e3c46f" stroke-width="16"/>'+''.join(f'<path d="M{x-34} {y}H{x+34}" stroke="#fbf6ee" stroke-width="9"/>' for x,y in((285,322),(303,360),(315,398),(300,438),(280,478)))+'</g>',
'assiette':'<circle cx="300" cy="385" r="104" fill="#fbf6ee"/><circle cx="300" cy="385" r="72" fill="none" stroke="#c8a24a" stroke-width="5"/><path d="M262 412C262 350 312 332 344 336C346 384 314 420 262 412ZM262 412L312 366" fill="#6f9c7c" stroke="#2F6B62" stroke-width="5" stroke-linecap="round"/><g stroke="#e3c46f" stroke-width="10" stroke-linecap="round"><path d="M150 310V460M450 310V460"/></g>',
'charge':'<g fill="#e3c46f">'+''.join(f'<rect x="{170+i*26}" y="{440-i*46}" width="{260-i*52}" height="34" rx="10" opacity="{1-i*.17}"/>' for i in range(4))+'</g>',
'reset':'<g fill="none" stroke="#e3c46f" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"><path d="M70 390H190L215 330L245 460L275 300L300 420L320 390C350 390 360 366 390 366S430 402 460 402S500 390 530 390"/></g>'}
L={'reset':('Reset Vagal 28',['Reset','Vagal 28'],'28 jours pour réapprendre|à ton corps à freiner',None),
'dormir':('Dormir d’une traite',['Dormir','d’une traite'],'La routine de 10 minutes,|minute par minute',l1.dormir),'journal':('Le Journal d’alerte',['Le Journal','d’alerte'],'28 pages, une minute|par jour',l1.journal),
'habitudes':('Les 5 habitudes qui gardent l’alarme allumée',['Les 5 habitudes','qui gardent','l’alarme allumée'],'Et le petit changement|pour chacune',l1.habitudes),
'assistante':('L’Assistante Calme',['L’Assistante','Calme'],'40 demandes à copier|dans ton assistant IA',l1.assistante),'dos':('Dos Léger',['Dos','Léger'],'21 jours de mouvements doux,|10 minutes par jour',l2.dos),
'assiette':('L’Assiette Apaisante',['L’Assiette','Apaisante'],'14 dîners simples|pour des soirées plus calmes',l2.assiette),'charge':('Moins de Charge Mentale',['Moins de','Charge Mentale'],'28 jours pour alléger|ce que tu portes en tête',l3.charge)}
def tapa(k):
    t=L[k];n=len(t[1]);z=58 if max(map(len,t[1]))<14 else 50
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 851" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#1f4260"/><stop offset="1" stop-color="#0c1d2e"/></linearGradient></defs><rect width="600" height="852" fill="url(#g)"/>'+W(600,40,'#2F6B62',.35)+W(660,-46,'#c8a24a',.22)+W(730,36,'#0a1826',.6)+IC[k]+''.join(f'<text x="300" y="{(140 if n<3 else 112)+i*(z+8)}" text-anchor="middle" font-family="Fraunces" font-weight="600" font-size="{z}" fill="#fbf6ee">{x}</text>' for i,x in enumerate(t[1]))+''.join(f'<text x="300" y="{600+i*34}" text-anchor="middle" font-family="Inter" font-size="25" fill="#f0e2bd">{x}</text>' for i,x in enumerate(t[2].split('|')))+'<text x="300" y="800" text-anchor="middle" font-family="Fraunces" font-weight="600" font-size="24" fill="#e3c46f">Reset Vagal 28</text></svg>'.replace('Reset Vagal 28' if k=='reset' else '\0','Programme guidé')
F='<!doctype html><meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600&family=Inter:wght@400;700&display=swap" rel="stylesheet">'
def uno(k):
    c=C(9900+list(L).index(k),600,851)
    try: haz(c,k)
    finally: c.end()
def haz(c,k):
    h=F+'<style>body{margin:0}svg{display:block;width:600px;height:851px}</style>'+tapa(k);open(f'out/{k}-t.html','w').write(h);c.go('file://'+os.path.abspath(f'out/{k}-t.html'),1);c.js('document.fonts.ready.then(()=>1)');c.c('Emulation.setDeviceMetricsOverride',width=600,height=851,deviceScaleFactor=2,mobile=False)
    open(f'out/{k}.png','wb').write(base64.b64decode(c.c('Page.captureScreenshot',format='png')['data']))
    if L[k][3]:
        open(f'out/{k}.html','w').write(F+f'<html lang="fr"><title>{L[k][0]}</title><style>{CSS}</style><div class="cv">{tapa(k)}</div>'+L[k][3]());c.go('file://'+os.path.abspath(f'out/{k}.html'),1.5);c.js('document.fonts.ready.then(()=>1)')
        open(f'out/{k}.pdf','wb').write(base64.b64decode(c.c('Page.printToPDF',printBackground=True,preferCSSPageSize=True,displayHeaderFooter=True,headerTemplate='<span></span>',footerTemplate='<div style="width:100%;text-align:center;font:8px Arial;color:#8a7a5a"><span class="pageNumber"></span></div>')['data']))

if __name__=='__main__':
    os.makedirs('out',exist_ok=True);ks=sys.argv[1:] or list(L)
    with cf.ThreadPoolExecutor(3) as e: list(e.map(uno,ks))
    import fitz,re
    from PIL import Image
    for k in ks:
        if not L[k][3]: continue
        d=fitz.open(f'out/{k}.pdf');t=' '.join(x.get_text() for x in d);v=[i+1 for i,x in enumerate(d) if len(x.get_text())<60 and i];print(k,len(d),'pags',os.path.getsize(f'out/{k}.pdf')//1024,'KB vous:',re.findall(r'\b(?:vous|votre|vos)\b',t,re.I)[:3],'cortas',v)
        P=[x.get_pixmap(dpi=50) for x in d];n=10;w,h=P[0].width,P[0].height;P=P[:40];S=Image.new('RGB',(n*(w+4),-(-len(P)//n)*(h+4)),'#888')
        for i,x in enumerate(P): S.paste(Image.frombytes('RGB',(x.width,x.height),x.samples),((i%n)*(w+4),(i//n)*(h+4)))
        S.save(f'out/{k}-h.jpg',quality=80)
    S=Image.new('RGB',(8*304,430));[S.paste(Image.open(f'out/{k}.png').convert('RGB').resize((300,426)),(304*i,0)) for i,k in enumerate(L)];S.save('out/tapas.jpg')
