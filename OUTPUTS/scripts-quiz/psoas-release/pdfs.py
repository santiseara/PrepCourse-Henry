# -*- coding: utf-8 -*-
import os,subprocess,sys
import numpy as np
from PIL import Image
sys.dont_write_bytecode=True
from contenido import *
G=sys.argv[1]; OUT=os.path.expanduser('~/Desktop/psoas-release/producto/'); F=OUT+'fuente/'; I=F+'img/'
IDS=[['thomas','rest','calves','tilt','cat','bridge'],['march','mermaid','switch','circles','slides','happy'],['squeeze','ball','figure4','child','twist','squat'],['chair','rotation','pigeon','lunge','butterfly','side'],['o1','o2','o3','o4','o5','o6']]
def cut(v,a,b): return a+int(np.argmin(np.convolve(v[a:b],np.ones(5)/5,'same')[2:-2]))+2
for g,ids in enumerate(IDS):
    im=Image.open(f'{G}/g{g}.png').convert('RGB'); A=np.asarray(im).astype(int); H,W=A.shape[:2]
    bg=np.median(A[:12].reshape(-1,3),axis=0); M=np.abs(A-bg).sum(2)>40
    y=cut(M.sum(1),int(H*.42),int(H*.58))
    for r in range(2):
        y0,y1=(0,y) if r==0 else (y,H); R=M[y0:y1]; v=R.sum(0)
        xs=[0,cut(v,int(W*.29),int(W*.38)),cut(v,int(W*.62),int(W*.71)),W]
        for c in range(3):
            s=R[:,xs[c]:xs[c+1]]; ys=np.where(s.sum(1)>2)[0]; xx=np.where(s.sum(0)>2)[0]
            p=im.crop((xs[c]+xx[0],y0+ys[0],xs[c]+xx[-1]+1,y0+ys[-1]+1))
            w,h=p.size; cw=int(max(w+24,(h+24)*1.45)); ch=int(max(h+24,cw/1.45)); k=Image.new('RGB',(cw,ch),tuple(int(t) for t in bg)); k.paste(p,((cw-w)//2,(ch-h)//2))
            k.resize((cw*2,ch*2),Image.LANCZOS).save(I+ids[r*3+c]+'.jpg',quality=88)
Image.open(f'{G}/g5.png').convert('RGB').resize((1536,1032),Image.LANCZOS).save(I+'body.jpg',quality=90)
CSS='''@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800;900&family=Inter:wght@400;500;600;700&display=swap');
@page{size:A4;margin:0}*{box-sizing:border-box;-webkit-print-color-adjust:exact}body{margin:0;font:11.5pt/1.6 Inter,sans-serif;color:#24302a}
.p{width:210mm;height:296.8mm;padding:20mm 20mm 22mm;background:#fff;position:relative;overflow:hidden;break-after:page}.p:last-child{break-after:auto}
h1,h2,h3{font-family:Montserrat,sans-serif;line-height:1.12;margin:0}h2{font-size:27pt;font-weight:800;color:#1b3a2b}h3{font-size:14pt;font-weight:800;color:#1b3a2b;margin:6mm 0 2mm}
p{margin:0 0 4mm}.k{font:800 9.5pt Montserrat;letter-spacing:.12em;text-transform:uppercase;color:#d9561d;margin-bottom:3mm}.lead{font-size:14pt;color:#5b615d;margin:4mm 0 8mm}
.f{position:absolute;left:20mm;right:20mm;bottom:10mm;font-size:8.5pt;color:#8a928d;display:flex;justify-content:space-between;border-top:1px solid #e6e0d8;padding-top:3mm}
.cov{background:#f7f3ee;padding:0;text-align:center}.cov .t{padding:24mm 16mm 0}.cov .b{font:800 17pt Montserrat;color:#1b3a2b}.cov .pill{display:inline-block;background:#f26a2e;color:#fff;font:800 14pt Montserrat;padding:2mm 8mm;border-radius:20mm;margin:7mm 0 0}
.cov h1{font-size:47pt;font-weight:900;color:#1b3a2b;margin-top:9mm;text-transform:uppercase}.cov .s{font:700 19pt Montserrat;color:#e05f24;margin-top:6mm}.cov img{position:absolute;left:15mm;bottom:42mm;width:180mm;max-height:125mm;object-fit:contain}.cov .band{position:absolute;left:0;right:0;bottom:0;height:27mm;background:#1b3a2b;color:#fff;font:700 15pt/27mm Montserrat}
.im{background:#f7f3ee;border-radius:5mm;text-align:center;padding:3mm;margin:5mm 0}.im img{max-width:100%;height:82mm;object-fit:contain;display:block;margin:auto}
.dose{display:inline-block;background:#1b3a2b;color:#fff;font:700 10.5pt Montserrat;padding:2mm 5mm;border-radius:20mm;margin-top:4mm}
ol{list-style:none;margin:0;padding:0;counter-reset:a}ol li{counter-increment:a;position:relative;padding:0 0 2.6mm 11mm}ol li:before{content:counter(a);position:absolute;left:0;top:.2mm;width:7mm;height:7mm;border-radius:50%;background:#f26a2e;color:#fff;font:800 9.5pt/7mm Montserrat;text-align:center}
.two{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:3mm}.c{background:#f7f3ee;border-radius:4mm;padding:4.5mm 5mm;font-size:10.5pt;line-height:1.5}.c b.h{display:block;font:800 9pt Montserrat;letter-spacing:.08em;text-transform:uppercase;color:#d9561d;margin-bottom:1.5mm}.c.g{background:#1b3a2b;color:#fff}.c.g b.h{color:#ff9a6b}
.toc div{display:flex;gap:6mm;padding:3.1mm 0;border-bottom:1px solid #e6e0d8}.toc span{flex:0 0 28mm;font:800 9.5pt/1.9 Montserrat;color:#d9561d;text-transform:uppercase}
table{width:100%;border-collapse:collapse;font-size:10.5pt}th{font:800 9pt Montserrat;text-align:left;color:#fff;background:#1b3a2b;padding:3mm}td{padding:3mm;border-bottom:1px solid #e6e0d8;vertical-align:middle}.box{display:inline-block;width:6mm;height:6mm;border:1.6px solid #f26a2e;border-radius:1.5mm;vertical-align:middle}
.day{display:grid;grid-template-columns:17mm 1fr 8mm;gap:4mm;align-items:center;border:1px solid #e6e0d8;border-radius:4mm;padding:2.2mm 4mm;margin-bottom:2.2mm}.day .n{font:900 20pt/1 Montserrat;color:#f26a2e}.day .n small{display:block;font:700 7.5pt Montserrat;color:#5b615d}.day b{font:800 10pt Montserrat;color:#1b3a2b}.mv{display:flex;gap:3mm;margin-top:1mm}.mv div{flex:1;font-size:8.3pt;line-height:1.25;display:flex;align-items:center;gap:2mm}.mv img{width:17mm;height:12mm;object-fit:cover;border-radius:1.5mm}
.row{display:grid;grid-template-columns:52mm 1fr;gap:6mm;align-items:center;border-bottom:1px solid #e6e0d8;padding:2.5mm 0}.row img{width:52mm;height:31mm;object-fit:contain;background:#f7f3ee;border-radius:3mm}.row b{font:800 12pt Montserrat;color:#1b3a2b}.row i{font-style:normal;color:#d9561d;font-weight:700}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:6mm}.card{border:1.2px dashed #b9c2bc;border-radius:4mm;padding:4mm;height:122mm;overflow:hidden}.card img{width:100%;height:44mm;object-fit:contain;background:#f7f3ee;border-radius:3mm}.card b.t{display:block;font:800 12pt/1.2 Montserrat;color:#1b3a2b;margin-top:3mm}.card i{font-style:normal;font-weight:700;color:#d9561d;font-size:9.5pt}.card ul{margin:2mm 0 0;padding-left:4.5mm;font-size:8.8pt;line-height:1.4}
.map{position:relative}.map img{width:100%;border-radius:4mm;display:block}.map span{position:absolute;width:8mm;height:8mm;margin:-4mm;border-radius:50%;background:#f26a2e;color:#fff;font:800 11pt/8mm Montserrat;text-align:center;box-shadow:0 0 0 1.2mm rgba(242,106,46,.3)}'''
class Doc:
    def __init__(s,t): s.t=t; s.h=[]; s.n=0
    def cov(s,title,sub,img,pill=''): s.h.append(f'<div class="p cov"><div class="t"><div class="b">Psoas Release</div>{f"<div class=pill>{pill}</div>" if pill else ""}<h1>{title}</h1><div class="s">{sub}</div></div><img src="img/{img}.jpg"><div class="band">Digital PDF guide</div></div>'); s.n+=1
    def pg(s,b): s.n+=1; s.h.append(f'<div class="p">{b}<div class="f"><span>{s.t}</span><span>{s.n}</span></div></div>')
    def save(s,fn):
        h=F+fn+'.html'; open(h,'w').write(f'<!doctype html><html lang=en><meta charset=utf-8><title>{s.t}</title><style>{CSS}</style><body>{"".join(s.h)}')
        subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--no-pdf-header-footer','--virtual-time-budget=9000',f'--user-data-dir={G}/prof',f'--print-to-pdf={OUT}{fn}.pdf','file://'+h],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL); print(fn,s.n)
safe='<div class="k">Please read first</div><h2>Your safety comes first</h2><p class="lead">Two minutes that take care of you.</p>'+''.join(f'<div class="c" style="margin-bottom:4mm">{x}</div>' for x in SAFE)
NM={k:v[0] for k,v in EX.items()}
# GUIA
d=Doc('Psoas Release · The 13-Lesson Guide'); d.cov('Psoas Release','The 13-lesson guide','lunge')
d.pg('<div class="k">Welcome</div><h2>How to use this guide</h2><p class="lead">15 minutes a day, on your floor, at your pace.</p><p>You don\'t need to be flexible or fit to start. You need a little space, a little time and the willingness to go slowly.</p><h3>The method in four moves</h3><ol><li><b>Calm.</b> Breathing and rest, so the area stops guarding (Lesson 1).</li><li><b>Move.</b> Small, easy motion for your sacrum, hips and pelvis (Lessons 2, 4 and 5).</li><li><b>Release and strengthen.</b> Glutes, pelvic floor, piriformis and lower back (Lessons 3, 6, 7 and 8).</li><li><b>Open and keep.</b> Advanced hips, stretching and daily habits (Lessons 9, 10, 11 and Wrap-Up).</li></ol><h3>Your daily 15 minutes</h3><p>Read one lesson, do its exercises, then finish with two minutes of Constructive Rest. Repeat a lesson as many days as you like. If you want the whole thing organized day by day, follow your bonus, the 21-Day Psoas Release Plan.</p><h3>What you need</h3><p>A mat or blanket, a firm cushion, a chair and a tennis ball.</p><div class="c g"><b class="h">The only rule</b>You should be able to breathe slowly the whole time. If you are holding your breath, do less.</div>')
d.pg(safe)
d.pg('<div class="k">Contents</div><h2>Your 13 lessons</h2><div class="toc" style="margin-top:8mm">'+''.join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b,*_ in LES)+'</div>')
for a,b,c,ps,ex,tip in LES:
    d.pg(f'<div class="k">{a}</div><h2>{b}</h2><p class="lead">{c}</p><div style="font-size:12.5pt">'+''.join(f'<p>{p}</p>' for p in ps)+'</div>'+f'<div class="c g" style="margin-top:7mm"><b class="h">{"Your starting point" if a=="Intro" else "Take it into your day"}</b>{tip}</div><h3 style="margin-bottom:4mm">In this lesson you will practice</h3><div class="two">'+''.join(f'<div class="c" style="text-align:center"><img src="img/{x}.jpg" style="height:40mm;max-width:100%;object-fit:contain"><br><b>{NM[x]}</b></div>' for x in ex)+'</div>')
    for x in ex:
        n,ds,st,er,fe=EX[x]
        d.pg(f'<div class="k">{a} · Exercise</div><h2>{n}</h2><div class="dose">{ds}</div><div class="im"><img src="img/{x}.jpg"></div><ol>'+''.join(f'<li>{s}</li>' for s in st)+f'</ol><div class="two"><div class="c"><b class="h">What you should feel</b>{fe}</div><div class="c"><b class="h">Common mistake</b>{er}</div></div>')
TEST='<table><tr><th>Test</th><th>Day 1</th><th>Day 7</th><th>Day 14</th><th>Day 21</th></tr>'+''.join(f'<tr style="height:17mm"><td><b>{t}</b><br><small>{u}</small></td><td></td><td></td><td></td><td></td></tr>' for t,u in [('Edge-of-Bed Check, right','Thigh: floats / level / drops'),('Edge-of-Bed Check, left','Thigh: floats / level / drops'),('Stand-up stiffness','0 to 10 after sitting 10 minutes'),('Bridge hold','Seconds, up to 45')])+'</table>'
d.pg('<div class="k">Your progress</div><h2>Starting tests record</h2><p class="lead">Write down what you notice, without judging it.</p>'+TEST+'<h3>What feels different?</h3>'+'<div style="border-bottom:1px solid #cfd6d1;height:12mm"></div>'*6)
d.save('Psoas-Release-The-13-Lesson-Guide')
# B1
d=Doc('21-Day Psoas Release Plan'); d.cov('21-Day Psoas Release Plan','one clear page per week','bridge','BONUS 1')
d.pg('<div class="k">Start here</div><h2>How your 21 days work</h2><p class="lead">Three moves a day. 10 to 15 minutes. One box to check.</p><ol><li>Open the page for your week and find today.</li><li>Do the three moves in order, following the doses in your 13-lesson guide or your Quick Exercise Cards.</li><li>Have time left? Finish with Constructive Rest.</li><li>Check the box.</li></ol><h3>If you miss a day</h3><p>Continue with the next one. Don\'t double up and don\'t start over.</p><h3>If something feels like too much</h3><p>Do half the reps, or replace that move with Calves-on-Chair Breathing. Sharp or increasing pain means stop.</p><div class="c g"><b class="h">Before day 1</b>Read the safety page of your main guide. If you are pregnant, injured, recently had surgery or have severe pain, check with your health professional first.</div>')
for w,t,ds in PLAN:
    d.pg(f'<div class="k">{w}</div><h2 style="margin-bottom:7mm">{t}</h2>'+''.join(f'<div class="day"><div class="n"><small>DAY</small>{n}</div><div><b>{l}</b><div class="mv">'+''.join(f'<div><img src="img/{x}.jpg">{NM[x]}</div>' for x in ex)+'</div></div><span class="box"></span></div>' for n,l,ex in ds)+'<h3>One thing I noticed this week</h3><div style="border-bottom:1px solid #cfd6d1;height:9mm"></div>')
d.pg('<div class="k">Your progress</div><h2 style="margin-bottom:8mm">Your test record</h2>'+TEST+'<h3>After day 21</h3><p>Do the 12-minute sequence from Lesson 11 three times a week. On long sitting days, add one of your Express Routines.</p>')
d.save('Bonus-1-21-Day-Psoas-Release-Plan')
# B2
XY=[(26.8,49.6),(28.4,61.8),(33.7,60),(67.8,26),(64.7,47.5),(71,50.7),(64.5,63.4),(72,96.5)]
d=Doc('Release Point Map'); d.cov('Release Point Map','8 points · 4 circuits','ball','BONUS 2')
d.pg('<div class="k">The map</div><h2 style="margin-bottom:6mm">Your 8 release points</h2><div class="map"><img src="img/body.jpg">'+''.join(f'<span style="left:{x}%;top:{y}%">{i}</span>' for i,(x,y) in enumerate(XY,1))+'</div><div class="two" style="gap:2mm 8mm;margin-top:6mm">'+''.join(f'<div><b style="color:#d9561d">{p[0]}</b> &nbsp;{p[1]}</div>' for p in POINTS)+'</div><div class="c" style="margin-top:6mm"><b class="h">How much pressure</b>From 4 to 6 out of 10. Find a tender spot, stay, take five slow breaths, then move on. Work both sides.</div>')
for k in (0,4): d.pg(f'<div class="k">Points {k+1} to {k+4}</div><h2 style="margin-bottom:6mm">Point by point</h2>'+''.join(f'<div class="c" style="margin-bottom:5mm"><h3 style="margin:0 0 2mm">{n}. {t}</h3><b style="color:#d9561d">{tl} · {tm}</b><p style="margin:2mm 0 0;font-size:11.5pt">{h}</p></div>' for n,t,tl,h,tm in POINTS[k:k+4]))
d.pg('<div class="k">Ready to use</div><h2 style="margin-bottom:6mm">4 circuits</h2>'+''.join(f'<div class="c" style="margin-bottom:4mm"><h3 style="margin:0">{a}</h3><b style="color:#d9561d">About {b}</b><div style="font:800 17pt Montserrat;color:#1b3a2b;margin-top:2mm">{c}</div></div>' for a,b,c in CIRC)+'<h3>Where you should never press</h3><p>Your belly, your spine, your ribs, the front crease of your groin, the back of your knee, or any swollen, bruised or numb area. The psoas itself sits deep behind your abdominal organs, so in this method you release it with breathing, position and movement, not with a ball.</p><p>Skip ball and roller work if you are pregnant, take blood thinners, or have osteoporosis or blood clots, unless your doctor says it is fine.</p>')
d.save('Bonus-2-Release-Point-Map')
# B3
ON={a:(b,c) for a,b,c in OFF}
d=Doc('Express Routines for Office & Car'); d.cov('Express Routines','for Office &amp; Car','o3','BONUS 3')
d.pg('<div class="k">Start here</div><h2>Small breaks, big difference</h2><p class="lead">5 routines of 3 to 5 minutes. No mat, no changing clothes.</p><p>Your body doesn\'t need a perfect chair. It needs changes. Choose one routine and link it to something you already do: the mid-morning coffee, the end of a call, arriving home.</p><div class="c g"><b class="h">Car safety</b>Never do these while driving. Park somewhere safe, turn the engine off and set the parking brake first. Check that your chair doesn\'t roll before using it for support.</div><h3>Your 5 routines</h3><table>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c,_ in EXP)+'</table>')
for a,b,c,m in EXP:
    d.pg(f'<div class="k">{c}</div><h2>{a}</h2><div class="dose">{b}</div><div style="height:6mm"></div>'+''.join((f'<div class="row" style="grid-template-columns:70mm 1fr;padding:4mm 0"><img style="width:70mm;height:46mm" src="img/{x}.jpg"><div><b>{ON[x][0]}</b><br><i>{t}</i><br>{ON[x][1]}</div></div>' if x!='walk' else f'<div class="c" style="margin-bottom:4mm"><b class="h">Walk first</b>{t}. Let your arms swing and take long, easy steps.</div>') for x,t in m))
d.save('Bonus-3-Express-Routines-Office-and-Car')
# B4
d=Doc('Morning & Night Routine'); d.cov('Morning &amp; Night Routine','wake up without stiffness','side','BONUS 4')
for k,t,l,m,e in [('7 minutes in bed','Your morning routine','Before your feet touch the floor.',MORN,'When you finish, roll onto your side and push up with your arms. Don\'t sit straight up.'),('8 minutes before sleep','Your night routine','Lights low, phone away.',NIGHT,'If you fall asleep halfway through, it worked.')]:
    d.pg(f'<div class="k">{k}</div><h2>{t}</h2><p class="lead" style="margin:2mm 0 3mm">{l}</p>'+''.join(f'<div class="row"><img src="img/{x}.jpg"><div><b>{NM[x]}</b><br><i>{tm}</i><br>{nt}</div></div>' for x,tm,nt in m)+f'<p style="margin-top:4mm"><b>{e}</b></p>')
d.pg('<div class="k">Good to know</div><h2>Make your bed work for you</h2><p class="lead">Small changes for the hours you spend lying down.</p><h3>On your side</h3><p>Pillow between your knees and ankles, knees softly bent.</p><h3>On your back</h3><p>Pillow under your knees, so the front of your hips can rest.</p><h3>On your stomach</h3><p>If it is the only way you fall asleep, put a thin pillow under your pelvis.</p><h3>If your mattress is very soft</h3><p>Do the Glute Bridge on the floor instead.</p><div class="c g" style="margin-top:8mm"><b class="h">Keep it easy</b>Nothing here should hurt. Mornings need smaller movements than evenings.</div>')
d.save('Bonus-4-Morning-and-Night-Routine')
# B5
d=Doc('Quick Exercise Cards'); d.cov('Quick Exercise Cards','every move at a glance','mermaid','BONUS 5')
cs=[(x,n,ds,st[1:4] if len(st)>4 else st[:4]) for x,(n,ds,st,_,_) in EX.items()]
cs=[(x,EX[x][0],EX[x][1],EX[x][2]) for x in EX]+[(a,b,'30 to 60 seconds',[s.strip().rstrip('.')+'.' for s in c.split('. ')]) for a,b,c in OFF]
for i in range(0,len(cs),4): d.pg('<div class="cards">'+''.join(f'<div class="card"><img src="img/{x}.jpg"><b class="t">{n}</b><i>{ds}</i><ul>'+''.join(f'<li>{s}</li>' for s in st)+'</ul></div>' for x,n,ds,st in cs[i:i+4])+'</div>')
d.save('Bonus-5-Quick-Exercise-Cards')
