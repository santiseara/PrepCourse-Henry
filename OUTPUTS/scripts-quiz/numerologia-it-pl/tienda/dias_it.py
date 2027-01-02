# agrega al diario italiano los dias 46-59 uno por uno, despues de la p.48
import fitz,os,subprocess,tempfile
B=os.path.expanduser('~/Desktop/numerologia/numerologia-it/.taller/tienda_pdf/')
D=[("Ritorni","Quale numero è tornato più spesso in queste settimane?","Scrivilo in grande in alto alla pagina di oggi."),
("Meno","Quale numero o pensiero compare meno di prima?","Annotalo e scrivi accanto: «lo lascio andare»."),
("Conferma","Che cosa, oggi, ti è sembrato più semplice da capire?","Racconta quel momento in una riga sola."),
("Stesso orario","A che ora ti è più facile scrivere?","Scegli quell’ora e mettici un promemoria fino al giorno 60."),
("Spazio","Dove tieni il diario quando non lo usi?","Dagli un posto fisso, con la penna accanto."),
("Dubbio","Di che cosa dubiti oggi?","Scrivi «oggi dubito di…» e fermati lì, senza spiegare."),
("Pazienza","Quale risposta stai aspettando con troppa fretta?","Scrivi «non ancora» accanto a quella domanda."),
("Perdono","Per quale errore ti giudichi ancora?","Scrivi a te stessa due righe gentili su quell’errore."),
("Corpo","Dove senti tensione quando vedi un numero che si ripete?","Fai tre respiri lenti con una mano su quel punto."),
("Casa","Quale angolo di casa eviti di guardare?","Sistemane una parte piccola, per cinque minuti."),
("Parole non dette","Che cosa non hai detto a qualcuno?","Scrivilo qui. Non devi inviarlo."),
("Confini","A che cosa hai detto sì senza volerlo?","Prepara una frase breve per dire no la prossima volta."),
("Fiducia","Quale tua scelta, in questi giorni, è stata giusta?","Scrivila e aggiungi come l’hai riconosciuta."),
("Vigilia","Quali tre pagine, dal giorno 46, vuoi rileggere domani?","Segnale con una piega: serviranno per la revisione.")]
css="@import url('https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400..700&family=Fraunces:opsz,wght@9..144,400..700&display=swap');@page{size:595.92pt 841.92pt;margin:0}*{box-sizing:border-box;margin:0;padding:0}.g{width:595.92pt;height:841.9pt;background:#FAF5EE;padding:62pt 57pt;page-break-after:always;overflow:hidden;color:#1f1b18;font:400 10.8pt/17.4pt Newsreader}h2{font:600 16pt/20pt Fraunces;margin:0 0 8pt}h2:before,h3:before{content:'';display:inline-block;width:12pt;height:2pt;background:#F59E0B;margin-right:11pt;vertical-align:middle}h3{font:600 13pt/17pt Fraunces;margin:0 0 4pt}.d{margin-top:17pt}.r{border-bottom:.6pt solid #cfc4b4;height:19pt}"
def pag(a,b,intro):
    h='<div class=g>'+intro
    for i in range(a,b):
        t,q,z=D[i-46];h+=f'<div class=d><h3>Giorno {i} · {t}</h3><p>{q}</p><p><b>Piccola azione:</b> {z}</p><div class=r></div></div>'
    return h+'</div>'
H=f"<!doctype html><html lang=it><meta charset=utf-8><style>{css}</style>"+pag(46,53,'<h2>Dal giorno 46 al 59, un giorno alla volta</h2><p>Una domanda e una piccola azione per ogni giorno. Il giorno 60 trovi la pausa di revisione.</p>')+pag(53,60,'')
f=os.path.abspath('rep/dias_it');open(f+'.html','w').write(H)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--no-pdf-header-footer','--virtual-time-budget=15000','--user-data-dir='+tempfile.mkdtemp(),'--print-to-pdf='+f+'.pdf','file://'+f+'.html'],capture_output=True,timeout=90)
d=fitz.open(B+'U4_ok.pdf');n=fitz.open(f+'.pdf');assert len(n)==2 and len(d)==66,(len(n),len(d))
assert 'Semplicità: meno' in d[47].get_text()
bg=d[47].get_pixmap(dpi=36);print('fondo',bg.pixel(5,5))
d.insert_pdf(n,start_at=48);d.save(B+'U4_ok2.pdf',garbage=4,deflate=True)
import re
d=fitz.open(B+'U4_ok2.pdf');t=' '.join(p.get_text() for p in d);g={int(x) for x in re.findall(r'(?i)giorno (\d+)\b',t)};print(len(d),[x for x in range(1,91) if x not in g])
from PIL import Image
o=Image.new('RGB',(3*600,850))
for c,i in enumerate((47,48,49)):
    p=d[i];x=p.get_pixmap(matrix=fitz.Matrix(600/p.rect.width,600/p.rect.width));o.paste(Image.frombytes('RGB',(x.w,x.h),x.samples),(c*600,0))
S='/private/tmp/claude-501/s/843739439755/scratchpad/';o.save(S+'dias.jpg')
import shutil;shutil.copy(B+'U4_ok2.pdf',S+'it_U4.pdf')
