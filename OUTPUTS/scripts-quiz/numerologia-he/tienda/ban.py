import subprocess,time,os
from PIL import Image
STAR='<svg viewBox="0 0 48 48"><path fill="#ffd778" d="M24 0 27 21 48 24 27 27 24 48 21 27 0 24 21 21Z"/></svg>'
h=f'''<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:2172px;height:724px;position:relative;overflow:hidden;background:radial-gradient(90% 130% at 72% 50%,#5a2a86,#2c0f4d 60%,#190730)}}
.f{{position:absolute;left:0;top:0;width:900px;height:724px;background:url(../orig/1797605921127_anaya-777-e2ed8a62.webp) 0 -70px/900px auto;-webkit-mask-image:linear-gradient(90deg,#000 80%,transparent)}}
.c{{position:absolute;left:930px;width:1200px;top:0;height:724px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;font-family:Arial;font-weight:700}}
h1{{font:800 96px/1.08 "New Peninim MT","Times New Roman";background:linear-gradient(100deg,#f8dc8c,#e0a03a 45%,#ffeeb0 70%,#d8952e);-webkit-background-clip:text;color:transparent;padding:0 8px 6px}}
.s{{font-size:46px;margin:14px 0 26px}}.p div{{display:flex;gap:24px;align-items:center;font-size:43px;height:68px}}.p svg{{width:42px}}.g{{margin-top:26px;border:2px solid #d9a648;border-radius:50px;padding:16px 44px;font-size:38px;color:#f3cd70}}</style><body dir=rtl><div class=f></div><div class=c><h1>הטקס העתיק<br>של הנומרולוגיה ההודית</h1><div class=s>3 לילות · 10 דקות · מספר המאסטר שלך</div><div class=p><div>{STAR}חישוב מספר הגורל ומספר השם</div><div>{STAR}הטקס המלא, צעד אחר צעד</div><div>{STAR}מתנה: התאריכים הסודיים של הכסף 2027</div></div><div class=g>תשלום מאובטח 100% · אחריות ל-30 יום</div></div>'''
open('ban.html','w').write(h)
if os.path.exists('ban.png'): os.remove('ban.png')
p=subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--hide-scrollbars','--allow-file-access-from-files','--user-data-dir=/private/tmp/claude-501/s/071665632479/scratchpad/chb','--window-size=2172,724','--screenshot='+os.path.abspath('ban.png'),'file://'+os.path.abspath('ban.html')],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
for _ in range(60):
    time.sleep(.4)
    if os.path.exists('ban.png'): time.sleep(.8);break
p.terminate();Image.open('ban.png').convert('RGB').save('/private/tmp/claude-501/s/071665632479/scratchpad/sube/banner-ni.webp',quality=88);Image.open('ban.png').convert('RGB').resize((1086,362)).save('ban.jpg')
