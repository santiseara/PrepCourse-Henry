# -*- coding: utf-8 -*-
"""Planes de tarjetas de los 10 ads de Emergency Medicine en HEBREO (24/12/2026, copia de em_mk_planes_da.py).
Mismas tarjetas que la DA; 'desde'/'hasta' son palabras del guion hebreo (V%02d_he.txt); '#n' = n-esima aparicion."""
import json, re
C = lambda d='שישים', l='תשלום חד-פעמי - PDF מיד': {"tipo":"cierre","viejo":"339 ₪","nuevo":"69.90 ₪","linea":l,"y":560,"desde":d,"hasta":0}
P = {
"1": {"acentos":["דיסקציה","עצרו","תהרגו","קודם","שמונים","שישים"],"overlays":[
  {"tipo":"nota_voz","ini":"ד\"ר","rotulo":"הכונן","reloj":"00:06","y":250,"desde":"כאב","hasta":"הקו."},
  {"tipo":"triage","rotulo":"חדר 3","items":["גבר בן 68","כאב קורע בחזה","מקרין לגב"],"y":300,"desde":"אף","hasta":"בשמאל."},
  {"tipo":"orden","titulo":"לפי הסדר הזה","filas":[["קודם הדופק","הדופק"],["אחר כך לחץ הדם","לחץ הדם"],["CT אנגיו עכשיו","CT אנגיו"]],"y":420,"desde":"קודם","hasta":"עכשיו."},
  {"tipo":"placa","numero":"180","bajada":"פרוטוקולים, עמוד אחד לכל אחד","y":640,"desde":"הפרוטוקולים","hasta":"מתקשרים."},
  C()]},
"2": {"acentos":["אתכם","אנפילקסיס","אדרנלין","עכשיו","ההלם","שישים"],"overlays":[
  {"tipo":"triage","rotulo":"חדר 4 - טריאז'","items":["אורטיקריה בכל הגוף","השפתיים מתנפחות","הנשימה מצפצפת"],"y":330,"desde":"אורטיקריה","hasta":"אנפילקסיס."},
  {"tipo":"orden","titulo":"הסדר","filas":[["אדרנלין IM בירך","אדרנלין IM"],["לחזור אחרי 5-15 דקות","לחזור"],["השגחה של 6 שעות","6 שעות"]],"y":430,"desde":"אדרנלין.","hasta":"לפחות."},
  {"tipo":"placa","numero":"180","bajada":"פרוטוקולים למבוגרים","y":640,"desde":"מאה","hasta":"באמת."},
  C()]},
"3": {"acentos":["לפרכס","הסדר","אחד","באדום","נמוך","שישים"],"overlays":[
  {"tipo":"orden","titulo":"הוראה","filas":[["מנת התחלה","התחלה"],["למהול ב- ? ml","?"],["במשך ? דקות","?"]],"y":420,"desde":"הספר","hasta":"בוקר."},
  {"tipo":"mito","mito":"חסר לכם מידע","realidad":"חסר לכם הסדר","y":420,"desde":"צריכים","hasta":"הסדר."},
  {"tipo":"orden","titulo":"עמוד אחד לכל פרוטוקול","filas":[["איך מזהים אותו","מזהים"],["מה מזמינים קודם","קודם"],["מה נותנים ומתי","נותנים"],["מה אסור, באדום","באדום"]],"y":380,"desde":"מזהים","hasta":"לעזרה."},
  C(l="180 פרוטוקולים - PDF מיד")]},
"4": {"acentos":["דקות","שניות","הסדר","באדום","שישים"],"overlays":[
  {"tipo":"nota","valor":"20","etiqueta":"דקות עם הספר","y":380,"desde":"תוכן","hasta":"דקות."},
  {"tipo":"nota","valor":"30","etiqueta":"שניות עם העמוד","y":380,"desde":"פותח","hasta":"שניות."},
  {"tipo":"pagina","titulo":"כאב בחזה","reconoces":["ארבע לפנות בוקר, כאב קורע","מקרין לגב"],
   "gravedad":["לחץ דם בשתי הידיים","א.ק.ג לפני הכול"],"orden":["קודם הדופק","אחר כך לחץ הדם","CT אנגיו עכשיו"],
   "nunca":["בלי טרומבוליזה בדיסקציה"],"antes":["טרופונין חוזר","התקשרתם"],"y":150,"desde":"ככה","hasta":"מהחדר."},
  C(l="180 פרוטוקולים - תשלום חד-פעמי")]},
"5": {"acentos":["קודם","האשלגן","ותשעים","ושתיים","קלציום","באדום","שישים"],"overlays":[
  {"tipo":"nota_voz","ini":"ד\"ר","rotulo":"הכונן","reloj":"00:08","y":230,"desde":"שלוש","hasta":"בוקר."},
  {"tipo":"orden","titulo":"1 - קטואצידוזיס","filas":[["אשלגן לפני אינסולין","לפני"],["האשלגן הוא שהורג","הורג שהורג"]],"y":420,"desde":"קטואצידוזיס.","hasta":"הסוכר."},
  {"tipo":"orden","titulo":"2 - COPD","filas":[["היעד: 88-92","88-92"],["לא 100","לא"]],"y":420,"desde":"COPD","hasta":"באינטובציה."},
  {"tipo":"orden","titulo":"3 - אשלגן של 7","filas":[["קודם קלציום","קלציום"],["אחר כך לתוך התאים","התאים"],["להוציא מהגוף בסוף","בסוף"]],"y":420,"desde":"אשלגן#2","hasta":"בסוף."},
  C()]},
"6": {"acentos":["סיכון","גרוע","הורג","נכונים","שישים"],"overlays":[
  {"tipo":"mito","mito":"COPD על 100% זה ניצחון","realidad":"זה סיכון. היעד: 88-92","y":400,"desde":"מיתוס:","hasta":"ושתיים."},
  {"tipo":"mito","mito":"הוא כבר לא מצפצף, אז הוא משתפר","realidad":"חזה שקט זה גרוע יותר","y":400,"desde":"האסתמה","hasta":"טוב"},
  {"tipo":"mito","mito":"היפונתרמיה צריך לתקן מהר","realidad":"התקרה: 8-10 ב-24 שעות","y":400,"desde":"היפונתרמיה","hasta":"שעות."},
  {"tipo":"placa","numero":"180","bajada":"פרוטוקולים, אחד בכל עמוד","y":640,"desde":"עמוד","hasta":"מהבוץ."},
  C()]},
"7": {"acentos":["היפרקלמיה","המעבדה","קלציום","באדום","שישים"],"overlays":[
  {"tipo":"pagina","titulo":"היפרקלמיה","reconoces":["חולשה, חולה דיאליזה","חולה כליות, \"סתם עייף\""],
   "gravedad":["גלי T מחודדים, QRS רחב","א.ק.ג לפני המעבדה"],"orden":["מגינים על הלב: קלציום","מכניסים את האשלגן לתאים","מוציאים אותו מהגוף"],
   "nunca":["לא מחכים למעבדה כדי לטפל"],"antes":["א.ק.ג ביקורת","אשלגן חוזר","התקשרתם"],"y":150,"desde":"הנה","hasta":"התקשרתם."},
  {"tipo":"placa","numero":"180","bajada":"תמיד אותו מבנה","y":640,"desde":"שמונים.","hasta":"להסתכל."},
  C()]},
"8": {"acentos":["ארבע","חמש","שתיים","אחת","עשר","שישים"],"overlays":[
  {"tipo":"nota","valor":"4","etiqueta":"ספר הלימוד","y":420,"desde":"ספר","hasta":"ארבע."},
  {"tipo":"nota","valor":"5","etiqueta":"האפליקציה בטלפון","y":420,"desde":"האפליקציה","hasta":"חמש."},
  {"tipo":"nota","valor":"2","etiqueta":"הכונן בארבע לפנות בוקר","y":420,"desde":"הודעה","hasta":"שתיים."},
  {"tipo":"nota","valor":"1","etiqueta":"גוגל","y":420,"desde":"גוגל.","hasta":"אחת."},
  {"tipo":"nota","valor":"10","etiqueta":"אפס ספקות","y":420,"desde":"רפואה","hasta":"עשר."},
  C(l="180 פרוטוקולים - PDF מיד")]},
"9": {"acentos":["כלום","זיהום","קודם","בוכים","שישים"],"overlays":[
  {"tipo":"nota_voz","ini":"ד\"ר","rotulo":"35 שנה במיון","reloj":"00:10","y":230,"desde":"שלושים","hasta":"שלי."},
  {"tipo":"orden","titulo":"מה שהלוואי שהיו אומרים לי","filas":[["א.ק.ג תקין לא שולל כלום","כלום"],["בלבול חדש = זיהום","זיהום"],["לדעת מה עושים קודם","קודם"]],"y":400,"desde":"אחת.","hasta":"קודם."},
  {"tipo":"placa","numero":"180","bajada":"פרוטוקולים, עמוד אחד לכל אחד","y":640,"desde":"פרוטוקולים,","hasta":"הסדר."},
  C()]},
"10": {"acentos":["לחכות","ותשע","מהקפה","תשלום"],"overlays":[
  {"tipo":"triage","rotulo":"04:00 לפנות בוקר","items":["המטופל לא יכול לחכות","האחות מחכה להוראה","אתם מחשבים בראש"],"y":330,"desde":"לעמוד","hasta":"להוראה."},
  {"tipo":"orden","titulo":"תעשו את החשבון","filas":[["180 פרוטוקולים","180"],["39 אגורות לפרוטוקול","39 אגורות"],["פחות מקפה במכונה","מקפה"]],"y":420,"desde":"שישים","hasta":"למטה."},
  {"tipo":"orden","titulo":"המקרים של 04:00","filas":[["אלח דם - היפרקלמיה","אלח דם"],["קטואצידוזיס - שבץ","קטואצידוזיס"],["חזה אוויר בלחץ","חזה אוויר בלחץ"],["הריון חוץ רחמי","הריון"]],"y":420,"desde":"אלח","hasta":"באמת."},
  C(d="תשלום")]},
}
for v in P.values(): v['acentos'] = [a.strip('.,:;!?') for a in v['acentos']]
json.dump(P, open('/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/em_planes_he.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
# control: cada ancla existe y va en orden
lim = lambda w: w.strip().lower().strip('.,:;!?')
for n, v in P.items():
    pal = [lim(p) for p in open('/Users/santiagoseara/Desktop/emergency-medicine/anuncios-he/work/guiones/V%02d_he.txt' % int(n), encoding='utf-8').read().split()]
    for o in v['overlays']:
        def pos(t, ini=0):
            t, k = (t.split('#')+['1'])[:2]; t = lim(t); k = int(k)
            ix = [i for i, p in enumerate(pal) if p == t and i >= ini]
            return ix[k-1] if len(ix) >= k else None
        a = pos(o['desde']); b = len(pal) if o['hasta'] == 0 else (pos(o['hasta'], a) if a is not None else None)
        print(n, o['tipo'], a, b, '<<<<' if a is None or b is None else '', len(pal))
    for a in v['acentos']:
        if a not in pal: print('   acento sin uso', n, a)
