# arma los quizzes fr y da a partir del quiz hebreo (mismo codigo y diseno; solo cambia idioma y sentido de lectura)
import base64,re,os,json
from PIL import Image
B=os.path.expanduser('~/Desktop/numerologia/');HE=B+'numerologia-he/.taller/'
css0=open(HE+'quiz/base.css').read();js0=open(HE+'quiz/quiz.js').read()
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from tx4 import Tx
def im(f,w,q):
    i=Image.open(HE+'orig/'+f).convert('RGB');i=i.resize((w,round(w*i.height/i.width)),Image.LANCZOS);p='/tmp/_t.webp';i.save(p,quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
A=im('1797605928786_anaya-retrato-bb9ddda6.webp',420,82);S7=im('1797605921127_anaya-777-e2ed8a62.webp',860,80)
def sub1(s,a,b,n=1): assert s.count(a)>=1,a;return s.replace(a,b)
css=sub1(css0,'translateX(-18px)','translateX(18px)');css=sub1(css,'margin-right: -8px','margin-left: -8px');css=sub1(css,'text-align: right','text-align: left')
for L,c in Tx.items():
    D=B+f'numerologia-{L}/';q=D+'.taller/quiz/';rd=lambda f,d:open(q+f).read().strip() if os.path.exists(q+f) else d
    js=js0;a=js.index('var CFG = {');b=js.index('(function () {\n  "use strict"')
    js=js[:a]+'var CFG = '+json.dumps(dict(producto=c['prod'],precio=16.9,moneda='USD',checkout='/checkout',img_anaya=A,img_777=S7,t=c['t']),ensure_ascii=False)+';\n\n'+js[b:]
    js=js.replace('@@SEG@@',rd('seg.txt','1200'));js=re.sub(r'function dataIt\(d, m\) \{[^}]*\}',lambda m:'function dataIt(d, m) { '+c['fecha']+' }',js)
    js=js.replace('אנאיה שארמה',c['anaya']);js=sub1(js,'.replace(/ß/g, "ss")','.replace(/ß/g, "ss").replace(/ø/g, "o").replace(/Ø/g, "O").replace(/đ/g, "d").replace(/Đ/g, "D").replace(/ł/g, "l").replace(/Ł/g, "L")')
    js=re.sub(r'"[א-ת]":\d,?','',js);js=js.replace('א-ת','')
    h=f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['prod']}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;800&family=Heebo:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{css}
</head>
<body>
<div class="mandala-bg" id="mbg" aria-hidden="true"></div>
<header class="topbar" id="topbar"><div class="topbar-inner"><button type="button" class="back" id="back" aria-label="{c['volver']}"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><span class="back-spacer"></span></div><div class="track"><div class="fill" id="progress"></div></div></header>
<main id="app" class="wrap"></main>
<div class="foot">© 2027 · {c['prod']}<br>{c['pie']}</div>
<div id="reward" class="reward" aria-live="polite"><div class="reward-card"><div class="reward-om">✦</div><div class="reward-title" id="reward-title"></div><div class="reward-body" id="reward-body"></div></div></div>
<!-- ACÁ VA SOLO EL IFRAME DE PANDA -->
<template id="vsl-template">{rd('embed.txt','')}</template>
{js}
</body>
</html>'''
    assert not re.search('[א-ת]',h),re.search('.{30}[א-ת].{30}',h)
    open(D+'landing/index.html','w').write(h);print(L,len(h.encode())//1024,'KB')
    open(q+'prueba.py','w').write(open(HE+'quiz/prueba.py').read().replace('numerologia-he','numerologia-'+L).replace('9377',{'it':'9395','pl':'9396'}[L]).replace('רותם בן דוד',c['nombre'].replace("'","\\\\'")))
