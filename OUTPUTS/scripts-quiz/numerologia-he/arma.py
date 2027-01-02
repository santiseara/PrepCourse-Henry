import base64,re,os,sys,json
from PIL import Image
D=os.path.expanduser('~/Desktop/numerologia/numerologia-he/');S='/private/tmp/claude-501/s/071665632479/scratchpad/num/'
O=D+'.taller/orig/'
css=open(D+'.taller/quiz/base.css').read();js=open(D+'.taller/quiz/quiz.js').read()
def im(f,w,q):
    i=Image.open(O+f).convert('RGB');i=i.resize((w,round(w*i.height/i.width)),Image.LANCZOS);p=D+'.taller/quiz/t.webp';i.save(p,quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
seg=open(D+'.taller/quiz/seg.txt').read().strip() if os.path.exists(D+'.taller/quiz/seg.txt') else '1200'
emb=open(D+'.taller/quiz/embed.txt').read().strip() if os.path.exists(D+'.taller/quiz/embed.txt') else ''
js=js.replace('@@SEG@@',seg).replace('@@ANAYA@@',im('1797605928786_anaya-retrato-bb9ddda6.webp',420,82)).replace('@@777@@',im('1797605921127_anaya-777-e2ed8a62.webp',860,80))
h=f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>הטקס העתיק של הנומרולוגיה ההודית</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;800&family=Heebo:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{css}
</head>
<body>
<div class="mandala-bg" id="mbg" aria-hidden="true"></div>
<header class="topbar" id="topbar"><div class="topbar-inner"><button type="button" class="back" id="back" aria-label="חזרה"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M9 18l6-6-6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><span class="back-spacer"></span></div><div class="track"><div class="fill" id="progress"></div></div></header>
<main id="app" class="wrap"></main>
<div class="foot">© 2026 · הטקס העתיק של הנומרולוגיה ההודית<br>תוכן דיגיטלי להעשרה אישית ולבידור. אינו תחליף לייעוץ רפואי, משפטי או פיננסי.</div>
<div id="reward" class="reward" aria-live="polite"><div class="reward-card"><div class="reward-om">✦</div><div class="reward-title" id="reward-title"></div><div class="reward-body" id="reward-body"></div></div></div>
<!-- ACÁ VA SOLO EL IFRAME DE PANDA -->
<template id="vsl-template">{emb}</template>
{js}
</body>
</html>'''
open(D+'landing/index.html','w').write(h);print(len(h.encode())//1024,'KB')
