# -*- coding: utf-8 -*-
import fitz,subprocess,os
from libros import TM
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def pdf(n,h):
    open(f'mio/{n}.html','w').write(h)
    subprocess.run([CH,'--headless=new','--no-pdf-header-footer','--virtual-time-budget=9000','--user-data-dir=/private/tmp/claude-501/s/071665632479/scratchpad/chp','--print-to-pdf='+os.path.abspath(f'mio/{n}.pdf'),'file://'+os.path.abspath(f'mio/{n}.html')],stderr=subprocess.DEVNULL,timeout=60)
    return fitz.open(f'mio/{n}.pdf')
F="<!doctype html><html lang=he dir=rtl><meta charset=utf-8><style>@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Hebrew:wght@400;600;700&family=Noto+Sans+Hebrew:wght@400;700&display=swap');@page{size:595.92pt 841.92pt;margin:0}*{box-sizing:border-box;margin:0}body{font-family:'Noto Serif Hebrew';color:#1f1b16;-webkit-print-color-adjust:exact}.g{width:595.92pt;height:841.9pt;position:relative;page-break-after:always;overflow:hidden}"
L={'U1':[(9,(57,62,469,77),'ת לא חייבת אומץ של דרמה כדי לעבוד עם אש ונר. את רק צריכה שקט קטן במקום הנכון,',1),
(9,(57,563,539,578),'לא מצליחה להתרכז—אל תנסי “להכריח” אש. בנומרולוגיה ההודית את עובדת עם כוונה, לא עם מאבק. כוונה',1),
(10,(77,508,517,522),'כדי לצמצם טעויות: שימי מראש את הכוס, הנייר והעט באותו צד קבוע. כשאת עייפה, הידיים עושות את',1),
(11,(57,215,539,230),'וכשאת רק רוצה להתחיל. תבחרי מקום קבוע בבית שבו נוח להניח את הכול, ובכל יום תוציאי את הדברים לפי',1),
(12,(57,91,539,106),'את יכולה לסדר את הסט כמו שאת אוהבת, אבל חשוב שיהיה עקבי. העקביות מפחיתה עומס מחשבתי',1),
(12,(85,383,517,398),'אם את משתמשת בנר באותו טקס: הכניסי את האש רק אחרי שהכול מסודר, כדי שלא תזוזי בזמן חם',1),
(12,(57,637,539,652),'הצהרה קטנה של כיוון. אפשר לכתוב: “אני בוחרת שקט. אני חוזרת לעצמי.” ואז—את סוגרת את הדף,',1),
(12,(398,654,539,669),'ושומרת על אותו סמן במחברת.',0)],
'U2':[(67,(213,643,532,662),'תלמדי איך להפוך מספרים לתרגול של קרבה—עם גבולות',0),(70,(57,108,539,123),None,1),(70,(57,552,539,566),'בסיום, תרגלי טקס קצר בכל פעם שאת עומדת לשתף תובנה. הוא לוקח שניות, אבל הוא משנה את כל',1)],
'U4':[(5,(226,232,517,247),'איפה את מרגישה תקועה או עמוסה (במילים פשוטות, בלי לשפוט)',0),(24,(169,368,511,384),'עשי פעולה אחת קטנה: כתבי עכשיו “אני בוחרת…” ובחרי פעולה מיקרו אחת.',0)],
'P':[(9,(425,234,539,248),'בחרי תאריך והתחילי כך:',0)]}
L['U2'][1]=(70,(57,108,539,123),'זה מידע על גבול. הדרך הנכונה היא לעצור, להודות, ולהציע בחירה מחדש. אפשר לומר: “אני מבינה שזה לא',1)
D={}
for n,ls in L.items():
    d=fitz.open(f'pdf/ni_{n}.pdf');D[n]=d;h=F+'</style>'
    for p,b,t,j in ls:
        pg=d[p-1];x=pg.get_pixmap(clip=fitz.Rect(b[0]-4,b[1]+2,b[0]-1,b[1]+5));c=tuple(v/255 for v in x.pixel(1,1))
        pg.add_redact_annot(fitz.Rect(b[0]-1,b[1]+.5,b[2]+1,b[3]-.5),fill=c);pg.apply_redactions(images=0,graphics=0)
        sz=13.5 if b[3]-b[1]>17 and n=='U2' else 10.4 if b[0] in(77,85) else 10.8
        h+=f'<div class=g><div class=t data-j={j} style="position:absolute;left:{b[0]}pt;width:{b[2]-b[0]}pt;top:{b[1]}pt;height:{b[3]-b[1]}pt;line-height:{b[3]-b[1]}pt;font-size:{sz}pt;white-space:nowrap;{"text-align:justify;text-align-last:justify;" if j else ""}"><span>{t}</span></div></div>'
    h+='<script>document.fonts.ready.then(()=>document.querySelectorAll(".t").forEach(e=>{let s=parseFloat(e.style.fontSize);while(e.firstChild.getBoundingClientRect().width>e.clientWidth+1&&s>8){s-=.1;e.style.fontSize=s+"pt"}if(e.dataset.j==1)e.style.whiteSpace="normal"}))</script>'
    o=pdf('ov_'+n,h)
    for i,(p,*_) in enumerate(ls): d[p-1].show_pdf_page(d[p-1].rect,o,i)
S=F+'''.g{background:#faf5ef;padding:56pt}h2{font:700 15pt/1.4 'Noto Sans Hebrew';margin:16pt 0 6pt;padding-right:20pt;position:relative}h2:before{content:"";position:absolute;right:0;top:9pt;width:12pt;height:2pt;background:#f59e0b}p{font-size:10.8pt;line-height:1.65;margin-bottom:6pt}.c{background:#f4ecd8;border-right:2.5pt solid #a16207;padding:12pt 16pt;margin:12pt 0;font-size:10.4pt;line-height:1.6}q{quotes:none;display:block;border-right:2pt solid #f59e0b;padding-right:14pt;color:#a16207;font-size:15pt;font-style:italic;margin-top:16pt}table{width:100%;border-collapse:collapse;margin:8pt 0}th{background:#f59e0b;color:#fff;padding:7pt;font:700 11pt 'Noto Sans Hebrew'}td{border-bottom:1px solid #d9c9a5;text-align:center;padding:7pt}.r{border-bottom:1px solid #8a7a5c;height:24pt;font-size:10.8pt}</style>'''
o=pdf('p27',S+f'''<div class=g><h2 style="margin-top:0">דוגמה מהירה כדי שתהיי בטוחה שזה אותו כלל</h2><p>נניח שסכום אותיות השם המלא הוא 38. מכפילים אותו ב-2 ומקבלים 76. יום הלידה הוא 14, ומכפילים אותו ב-3: מקבלים 42. שנת הלידה היא 1968. עכשיו מחברים: 76 + 42 + 1968 = 2086. לא מצמצמים את התוצאה. מביטים רק על הספרה האחרונה, שהיא 6, וממשיכים לטבלה.</p><h2>הטבלה המלאה: ספרה אחרונה מול מספר מאסטר</h2><p>מצאי את הספרה האחרונה של התוצאה שלך בעמודה הימנית. לידה כתוב מספר המאסטר שלך.</p>{TM}<p>בדוגמה שלנו הספרה האחרונה היא 6, ולכן מספר המאסטר הוא 22.</p><div class=c>שימי לב: אם תצמצמי את התוצאה לספרה אחת, תקבלי מספר אחר. כאן מסתכלים רק על הספרה האחרונה.</div><q>במספר מאסטר אין ניחוש. יש ספרה אחרונה שקובעת כיוון.</q></div>''')
d=D['P'];i=next(i for i in range(len(d)) if i==26);d.delete_page(26);d.insert_pdf(o,from_page=0,to_page=0,start_at=26)
DI=[(76,'8','מה נעשה לי קל יותר מאז היום הראשון?','כתבי שלושה דברים, גם אם הם קטנים.'),(77,'5','איזה מספר חזר השבוע, ובאיזה רגע?','רשמי את השעה והמקום ליד המספר.'),(78,'1','איזו החלטה קיבלתי לבד?','אמרי אותה בקול, במשפט אחד.'),(79,'2','מי היה לידי בתקופה הזאת?','שלחי לאותו אדם הודעת תודה.'),(80,'4','איזה הרגל נשאר איתי?','קבעי לו שעה קבועה ביום.'),(81,'9','מה כבר סיים את תפקידו?','הוציאי מהבית חפץ אחד שלא בשימוש.'),(82,'3','על מה עוד לא דיברתי?','כתבי את המשפט הראשון של השיחה.'),(83,'7','איפה אני צריכה יותר שקט?','חמש דקות בלי טלפון.'),(84,'6','מה עשיתי בשביל אחרים, ומה בשביל עצמי?','קבעי דבר אחד בשבוע שהוא רק שלך.'),(85,'5','איזה שינוי הפחיד אותי ובסוף עבר בשלום?','כתבי מה עזר לך אז.'),(86,'8','מה אני רוצה להמשיך לסדר בענייני כסף?','בדקי חשבון אחד או חיוב אחד.'),(87,'1','מה הצעד הבא שלי?','כתבי אותו עם תאריך.'),(88,'11','איזה סימן היה הכי חשוב לי בכל 90 הימים?','חזרי לדף שלו וסמני אותו.'),(89,'2','מה הייתי אומרת לעצמי של היום הראשון?','כתבי לה מכתב של חמש שורות.')]
B=''
for k in range(0,14,5): B+='<div class=g>'+('<p>בימים האחרונים את אוספת את מה שלמדת. שלוש דקות ביום: קוראת את השאלה, כותבת תשובה קצרה, ועושה פעולה אחת.</p>' if k==0 else '')+''.join(f'<h2>יום {a} · מספר {b}</h2><p><b>השאלה:</b> {c}</p><p><b>הפעולה:</b> {e}</p><div class=r></div><div class=r></div>' for a,b,c,e in DI[k:k+5])+'</div>'
B+='<div class=g><h2 style="margin-top:0">יום 90 · לסגור את המעגל</h2><p>היום לא מחפשים סימן חדש. חוזרים לדף ״מה היה לפני״, קוראים אותו לאט, וממלאים את הדף הזה.</p>'+''.join(f'<h2>{x}</h2><div class=r></div><div class=r></div><div class=r></div>' for x in('מה היה לפני 90 ימים','מה השתנה','מה אני רוצה להשאיר','מה אני משחררת','הצעד הבא שלי, עם תאריך'))+'<div class=c>הסימנים הם כלי להתבוננות ולא תחזית. בהחלטות על בריאות, כסף או משפט, פני לאיש מקצוע.</div><q>לא חיפשת תשובות מבחוץ. למדת להקשיב.</q></div>'
o=pdf('u4fin',S+B);print('u4fin',len(o));d=D['U4'];d.delete_page(58);d.insert_pdf(o,to_page=3)
for n,d in D.items(): d.save(f'mio/{n}.pdf',garbage=4,deflate=True);print(n,len(d),os.path.getsize(f'mio/{n}.pdf')//1024)
