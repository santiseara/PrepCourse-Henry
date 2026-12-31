import datetime,calendar,subprocess,os,html
red=lambda n: n if n<10 else red(sum(map(int,str(n))))
MES=["ינואר","פברואר","מרץ","אפריל","מאי","יוני","יולי","אוגוסט","ספטמבר","אוקטובר","נובמבר","דצמבר"]
def num(d): return red(red(d.day)+red(d.month)+red(d.year))
CSS='''@import url('https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;900&family=Noto+Sans+Hebrew:wght@400;600;800&display=swap');
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font:400 12.6pt/1.62 "Noto Sans Hebrew";color:#22201d;-webkit-print-color-adjust:exact;direction:rtl}
.p{width:210mm;height:297mm;padding:22mm 20mm 18mm;background:#faf5ef;page-break-after:always;position:relative;overflow:hidden}.p:after{content:attr(data-n);position:absolute;bottom:9mm;left:0;right:0;text-align:center;font-size:9pt;color:#a08a6a}
.tapa{background:radial-gradient(80% 60% at 50% 45%,#5a2a86,#2c0f4d 65%,#190730);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:0}.tapa:after{content:""}.tapa .m{position:absolute;inset:11mm;border:1px solid #d9a648}.tapa h1{font:900 44pt/1.15 "Frank Ruhl Libre";color:#f3cd70;margin:8mm 0}.tapa p{font-size:16pt}.tapa .n{font:700 60pt "Frank Ruhl Libre";color:#f3cd70}
h2{font:900 25pt/1.2 "Frank Ruhl Libre";color:#3b1a63;margin-bottom:5mm;padding-bottom:3mm;border-bottom:2px solid #e0a03a}h3{font:700 15.5pt/1.3 "Frank Ruhl Libre";color:#a8690a;margin:5mm 0 1.5mm}p{margin-bottom:3mm}ol,ul{padding-right:7mm;margin-bottom:4mm}li{margin-bottom:1.6mm}
.c{background:#f3e9d6;border-right:4px solid #c08a2a;padding:4mm 5mm;margin:4mm 0;border-radius:3px}table{border-collapse:collapse;width:100%;margin:3mm 0}td,th{border:1px solid #cdb88f;text-align:center;padding:2mm}th{background:#3b1a63;color:#fff;font-weight:600}
.cal{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm 5mm}.cal div.q{background:#fff;border:1px solid #e4d5b8;border-radius:4px;padding:2mm}.cal b.t{display:block;text-align:center;color:#3b1a63;font-size:10.5pt}.cal .g{display:grid;grid-template-columns:repeat(7,1fr);font-size:8pt;line-height:4.5mm;text-align:center;color:#8c857a}.cal .g u{text-decoration:none;font-weight:600;color:#c08a2a}.cal .s{background:#e0a03a;color:#2a1240;font-weight:800;border-radius:50%}
.l{border-bottom:1px solid #a99b84;height:11mm}.k{display:grid;grid-template-columns:repeat(10,1fr);gap:0}.k i{border:1px solid #b9a478;height:11mm;font-style:normal;background:#fff}.big{font:900 90pt/1 "Frank Ruhl Libre";color:#e0a03a;position:absolute;left:20mm;top:13mm;opacity:.9}.r{display:flex;align-items:center;gap:3mm;margin:3mm 0;font-size:13pt}.r s{text-decoration:none;flex:1;border-bottom:1.5px solid #6e6252;height:9mm}.x{display:inline-block;border:1.5px solid #6e6252;width:13mm;height:11mm;background:#fff;vertical-align:middle}'''
DISC='<div class="c">תוכן להעשרה אישית ולבידור. הוא אינו תחליף לייעוץ רפואי, משפטי או פיננסי.</div>'
def libro(nom,P):
    b=''.join(f'<section class="p {"tapa" if i==0 else ""}" data-n="{i+1}">{x}</section>' for i,x in enumerate(P))
    open(f'mio/{nom}.html','w').write(f'<!doctype html><html lang=he dir=rtl><meta charset=utf-8><title>{nom}</title><style>{CSS}</style>{b}</html>')
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--no-pdf-header-footer','--virtual-time-budget=9000','--user-data-dir=/private/tmp/claude-501/s/071665632479/scratchpad/chp','--print-to-pdf='+os.path.abspath(f'mio/{nom}.pdf'),'file://'+os.path.abspath(f'mio/{nom}.html')],stderr=subprocess.DEVNULL,timeout=60)
LET=[('א',1),('ב',2),('ג',3),('ד',4),('ה',5),('ו',6),('ז',7),('ח',8),('ט',9),('י',1),('כ ך',2),('ל',3),('מ ם',4),('נ ן',5),('ס',6),('ע',7),('פ ף',8),('צ ץ',9),('ק',1),('ר',2),('ש',3),('ת',4)]
TL='<table>'+''.join('<tr>'+''.join(f'<td style="font-size:15pt"><b>{a}</b> = {n}</td>' for a,n in LET[i:i+4])+'</tr>' for i in range(0,22,4))+'</table>'
GOR='''<ol><li>את היום מצמצמים לספרה אחת. למשל 14: 1 + 4 = <b>5</b></li><li>את החודש מצמצמים לספרה אחת. למשל מרץ: <b>3</b></li><li>את השנה מצמצמים לספרה אחת. למשל 1968: 1 + 9 + 6 + 8 = 24, ואז 2 + 4 = <b>6</b></li><li>מחברים את שלוש התוצאות: 5 + 3 + 6 = 14</li><li>מצמצמים שוב: 1 + 4 = <b>5</b>. זה מספר הגורל.</li></ol>'''
A=[11,22,33,44,88]
TM='<table><tr><th>הספרה האחרונה של התוצאה</th><th>מספר המאסטר שלך</th></tr>'+''.join(f'<tr><td style="font-size:14pt">{i} או {i+5}</td><td style="font-size:16pt"><b>{A[i]}</b></td></tr>' for i in range(5))+'</table>'
R=lambda t:f'<div class="r">{t}<s></s></div>'
# ---- regalo 2
ACC={1:('התחלה','יום להתחיל דבר אחד: לפתוח תיק, לשלוח פנייה ראשונה, להגיש בקשה. בחרי משימה אחת בלבד וסיימי את הצעד הראשון שלה.','מה הדבר שאני דוחה כבר יותר מחודש?'),
2:('שיתוף','יום לשיחה רגועה: לתאם ציפיות, לבקש עזרה, ליישב אי הבנה עם מישהו שאת חולקת איתו הוצאות.','עם מי אני צריכה לדבר לפני שאני מחליטה?'),
3:('שיחה','יום למילים: להתקשר, להסביר, להציג רעיון, לבקש הצעת מחיר. כתבי מראש משפט פתיחה אחד.','מה אני רוצה לבקש, במשפט אחד?'),
4:('סדר','יום לניירת: לעבור על חיובים, לסדר מסמכים, לבטל מה שכבר לא בשימוש. עשרים דקות מספיקות.','איזה חיוב אני לא מזהה?'),
5:('תנועה','יום לבדוק אפשרויות: להשוות מחירים, לשאול מה אפשר לשנות, לפתוח דלת חדשה בלי להתחייב.','איזו אפשרות עוד לא בדקתי?'),
6:('אחריות','יום לדברים של הבית: תשלומים משפחתיים, התחייבויות, הסכמות. חותמים רק אחרי שקראת עד הסוף.','על מה אני משלמת גם בשביל אחרים?'),
7:('בדיקה','יום שקט: לקרוא את האותיות הקטנות, לאסוף מידע, לא למהר. מותר לסיים אותו בלי החלטה.','איזה פרט חסר לי?'),
8:('תכנון','יום למספרים: תקציב, יעד לחודש הבא, משא ומתן על תנאים. שבי עם הסכומים האמיתיים מולך.','כמה נכנס, כמה יוצא, ומה נשאר?'),
9:('סגירה','יום לסיים: לסגור חשבון ישן, להחזיר מה שהבטחת, להיפרד ממה שכבר לא משרת אותך.','מה אני יכולה לסיים היום?')}
def cal(k):
    o='';n=0;c=calendar.Calendar(firstweekday=6)
    for m in range(1,13):
        g=''.join(f'<u>{x}</u>' for x in 'אבגדהוש')
        for d in c.itermonthdates(2027,m):
            if d.month!=m: g+='<span></span>'
            elif num(d)==k: g+=f'<span class="s">{d.day}</span>';n+=1
            else: g+=f'<span>{d.day}</span>'
        o+=f'<div class="q"><b class="t">{MES[m-1]}</b><div class="g">{g}</div></div>'
    return f'<div class="cal">{o}</div>',n
P=['<div class="m"></div><p>מתנה 2</p><h1>התאריכים הסודיים<br>של הכסף</h1><div class="n">2027</div><p>נומרולוגיה הודית · אנאיה שארמה</p>',
f'<h2>לפני שמתחילות</h2><p>בחוברת הזאת תמצאי את הימים החזקים שלך ב-2027, אחרי שתחשבי את מספר הגורל שלך. יום חזק הוא יום שהמספר שלו זהה למספר הגורל שלך.</p><p>אני משתמשת בימים האלה כדי לבחור <b>מתי</b> לעשות משהו שכבר החלטתי לעשות. הם לא מחליטים במקומי, וגם לא במקומך.</p><h3>איך עובדים עם החוברת</h3><ol><li>חשבי את מספר הגורל שלך בעמוד הבא.</li><li>עברי לעמוד של המספר שלך. הימים המסומנים בזהב הם הימים החזקים שלך.</li><li>העתיקי אותם ליומן שלך.</li><li>בערב שלפני כל יום חזק, הכיני פעולה אחת.</li><li>בסוף כל חודש, מלאי את דף המעקב.</li></ol>{DISC}<div class="c">לפני כל החלטה כספית בודקים את המספרים האמיתיים, ובמקרה הצורך מתייעצים עם איש מקצוע. גם ביום חזק.</div>',
f'<h2>מספר הגורל שלך</h2><p>דוגמה עם התאריך 14.3.1968:</p>{GOR}<h3>עכשיו את</h3>{R("היום שלי, מצומצם:")}{R("החודש שלי, מצומצם:")}{R("השנה שלי, מצומצמת:")}{R("סך הכול:")}{R("<b>מספר הגורל שלי:</b>")}<p style="margin-top:5mm">אם החודש שלך הוא 10, 11 או 12, גם אותו מצמצמים: 10 הוא 1, 11 הוא 2, 12 הוא 3.</p>',
'<h2>איזו פעולה מתאימה לכל מספר</h2>'+''.join(f'<h3>{k} · {a}</h3><p>{b}</p>' for k,(a,b,c) in list(ACC.items())[:5]),
'<h2>איזו פעולה מתאימה לכל מספר</h2>'+''.join(f'<h3>{k} · {a}</h3><p>{b}</p>' for k,(a,b,c) in list(ACC.items())[5:]),
'<h2>הערב שלפני והיום עצמו</h2><h3>בערב, עשר דקות</h3><ul><li>כתבי פעולה אחת למחר. רק אחת.</li><li>הכיני את המסמכים והסכומים שתצטרכי.</li><li>כתבי שאלה אחת שאת רוצה תשובה עליה.</li><li>הניחי הכול במקום אחד.</li></ul><h3>ביום עצמו</h3><ul><li>נשימה אחת עמוקה לפני שמתחילים.</li><li>בודקים שוב את הסכום, את התאריך ואת התנאים.</li><li>עושים את הפעולה.</li><li>כותבים שתי שורות: מה עשיתי ומה הצעד הבא.</li></ul><div class="c">אם מישהו לוחץ עלייך לחתום מיד, זה סימן לעצור. גם ביום חזק לא חותמים בלי לקרוא.</div><h3>המשפט שלי ליום חזק</h3><p>״אני עושה היום צעד אחד, בעיניים פקוחות.״</p><h3>פספסת יום?</h3><p>לא קרה כלום. הימים החזקים חוזרים בכל תשעה ימים בערך. עוברים לבא בתור.</p>']
for k in range(1,10):
    c,n=cal(k);a,b,q=ACC[k]
    P.append(f'<h2>מספר גורל {k} · {n} ימים חזקים ב-2027</h2>{c}<p style="margin-top:5mm"><b>{a}.</b> {b}</p><div class="c"><b>השאלה שלך לערב שלפני:</b> {q}</div>')
for i in range(0,12): P.append(f'<h2>דף מעקב · {MES[i]} 2027</h2>{R("הימים החזקים שלי החודש:")}<table><tr><th style="width:22mm">תאריך</th><th>מה תכננתי</th><th>מה עשיתי</th><th>הצעד הבא</th></tr>'+'<tr><td style="height:24mm"></td><td></td><td></td><td></td></tr>'*5+f'</table>{R("מה למדתי החודש:")}{R("")}')
libro('B2',P)
# ---- regalo 3
Q=['<div class="m"></div><p>מתנה 3</p><h1>דפי החישוב<br>להדפסה</h1><p>נומרולוגיה הודית · אנאיה שארמה</p>',
f'<h2>לפני שמדפיסות</h2><p>אלה הדפים שמלווים את הטקס שלך. הדפיסי אותם על דף A4 רגיל, בשחור לבן או בצבע. אפשר להדפיס כל דף כמה פעמים שתרצי.</p><ul><li>דף מספר הגורל</li><li>דף מספר השם</li><li>דף מספר המאסטר</li><li>דף לכל אחד משלושת הלילות</li><li>דף מעקב ל-7 ימים</li></ul>{DISC}<h3>טבלת האותיות</h3>{TL}<p>אותיות סופיות מקבלות את אותו ערך של האות הרגילה.</p>']
for t in('שלי','של אדם נוסף'): Q.append(f'<h2>מספר הגורל {t}</h2>{R("שם:")}{R("תאריך לידה:")}<h3>1. היום</h3><p><span class="x"></span> + <span class="x"></span> = <span class="x"></span> &nbsp; אם יצאו שתי ספרות: <span class="x"></span> + <span class="x"></span> = <span class="x"></span></p><h3>2. החודש</h3><p><span class="x"></span> + <span class="x"></span> = <span class="x"></span></p><h3>3. השנה</h3><p><span class="x"></span> + <span class="x"></span> + <span class="x"></span> + <span class="x"></span> = <span class="x"></span> &nbsp; ואז <span class="x"></span> + <span class="x"></span> = <span class="x"></span></p><h3>4. סך הכול</h3><p><span class="x"></span> + <span class="x"></span> + <span class="x"></span> = <span class="x"></span> &nbsp; ואז <span class="x"></span> + <span class="x"></span> = <span class="x"></span></p><h3>מספר הגורל</h3><p><span class="x" style="width:32mm;height:26mm"></span></p><div class="c">ממשיכים לחבר עד שנשארת ספרה אחת. דוגמה: 14.3.1968 הוא 5 + 3 + 6 = 14, ולכן 5.</div>')
K=lambda t:f'<h3>{t}</h3><p style="margin:0">אות</p><div class="k">{"<i></i>"*10}</div><p style="margin:0">ערך</p><div class="k">{"<i></i>"*10}</div>'
for t in('שלי','של אדם נוסף'): Q.append(f'<h2>מספר השם {t}</h2>{K("שם פרטי")}{K("שם משפחה")}{K("שם נוסף")}{R("סכום כל האותיות:")}{R("מצומצם לספרה אחת:")}<div class="c">דוגמה: נועה לוי = 5 + 6 + 7 + 5 + 3 + 6 + 1 = 33. מצומצם: 3 + 3 = 6.</div>')
Q.append(f'<h2>מספר המאסטר שלי</h2>{R("סכום אותיות השם × 2 =")}{R("יום הלידה × 3 =")}{R("שנת הלידה =")}{R("סך הכול:")}{R("הספרה האחרונה:")}{TM}{R("<b>מספר המאסטר שלי:</b>")}<div class="c">דוגמה: סכום השם 38, נולדה ב-14 בשנת 1968. 76 + 42 + 1968 = 2086. הספרה האחרונה היא 6, ולכן מספר המאסטר הוא 22.</div>')
for i,(n,z) in enumerate((('הראשון','לפתוח'),('השני','להקשיב'),('השלישי','לסגור'))): Q.append(f'<h2>הלילה {n} · {z}</h2>{R("תאריך ושעה:")}<ul>'+''.join(f'<li>{x}</li>' for x in ((['כתבתי את מספר המאסטר במרכז דף לבן','אמרתי את המנטרה: אום גאם גנפטאיי נמהה','קיפלתי את הדף 3 פעמים','הנחתי אותו מתחת למזרן']) if i==0 else ['הדף נמצא מתחת למזרן','אמרתי את המנטרה: אום גאם גנפטאיי נמהה','נשמתי שלוש נשימות איטיות']+(['מחר בבוקר אני מוציאה את הדף'] if i==2 else [])))+'</ul><h3>לפני השינה: מה אני רוצה לשחרר</h3>'+'<div class="l"></div>'*4+'<h3>בבוקר: מה אני זוכרת</h3>'+'<div class="l"></div>'*5)
Q.append('<h2>7 הימים שאחרי</h2><table><tr><th style="width:18mm">יום</th><th>מה שמתי לב אליו</th><th>פעולה קטנה אחת</th></tr>'+''.join(f'<tr><td style="height:26mm"><b>{i}</b></td><td></td><td></td></tr>' for i in range(1,8))+'</table>')
libro('B3',Q)
# ---- pagina 27 del principal
open('mio/tm.html','w').write(TM)
if __name__=='__main__':
    import fitz
    for n,k in(('B2',len(P)),('B3',len(Q))): print(n,len(fitz.open(f'mio/{n}.pdf')),k)
