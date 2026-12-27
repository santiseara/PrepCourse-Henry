# -*- coding: utf-8 -*-
# Corrige unidades en los ebooks IA griegos de Emergency (27/12/2026). Reusa las fuentes NotoSerif embebidas:
# el PDF separa griego y latin en subconjuntos distintos, por eso se elige la fuente letra por letra.
import fitz,os,shutil,glob
D=os.path.expanduser('~/Desktop/apps-entrega/tiendas/epeigousa-iatriki-xoris-eikasies/')
S='/private/tmp/claude-501/s/031309506041/scratchpad/'
FS={'R':[],'B':[]}
for f in sorted(glob.glob(D+'0?.pdf')):
    d=fitz.open(f)
    for x in {x for p in d for x in p.get_fonts(True)}:
        for w,n in (('R','NotoSerif-Regular'),('B','NotoSerif-Bold')):
            if x[3].endswith(n):
                try: FS[w].append(fitz.Font(fontbuffer=d.extract_font(x[0])[3]))
                except Exception: pass
for w,n in (('R','Times New Roman'),('B','Times New Roman Bold')): FS[w].append(fitz.Font(fontfile='/System/Library/Fonts/Supplemental/'+n+'.ttf'))
def runs(t,w):
    out=[]
    for c in t:
        F=next((F for F in FS[w] if F.has_glyph(ord(c))),None) if c!=' ' else (out[-1][0] if out else FS[w][0])
        assert F is not None,(c,w)
        if out and out[-1][0] is F: out[-1][1]+=c
        else: out.append([F,c])
    return out
K=(.122,.106,.086)
J={'00.pdf':[(10,79.4,120.8,'R',10.8,'Αδρεναλίνη σε ανακοπή: 0,1 mg/ml ενδοφλέβια ή ενδοοστικά, με δόση 1 mg.')],
'01.pdf':[(3,80.0,190.5,'B',16,'Αδρεναλίνη (ανακοπή): 0,1 mg/ml, μόνο ενδοφλέβια'),
          (3,87.9,370.5,'R',10.8,'Επιβεβαίωσε στην αμπούλα τη συγκέντρωση για ανακοπή (0,1 mg/ml).')],
'06.pdf':[(16,56.7,282.8,'R',10.8,'σου δίνει βασικό ρυθμό σε ml ανά kg ανά ώρα, ο οποίος μετά προσαρμόζεται στην κλινική'),
          (16,56.7,300.8,'R',10.8,'εικόνα και στο εκάστοτε πρωτόκολλο για ειδικές καταστάσεις.'),
          (16,56.7,330.0,'R',10.8,'Υπολογισμός (σε ml/kg ανά ώρα):'),
          (16,87.9,353.2,'R',10.8,'Για τα πρώτα 10 kg: 4 ml/kg/ώρα.'),
          (16,87.9,370.5,'R',10.8,'(Παράδειγμα: παιδί 10 kg, 40 ml/ώρα.)'),
          (16,87.9,397.5,'R',10.8,'Πρόσθεσε για τα επόμενα 10 kg (από 10 έως 20 kg): 2 ml/kg/ώρα.'),
          (16,87.9,429.8,'R',10.8,'Για κάθε kg πάνω από τα 20 kg: 1 ml/kg/ώρα.'),
          (16,87.9,462.0,'R',10.8,'Τελικά, κάνε το άθροισμα. Παιδί 25 kg: 40, 20 και 5, δηλαδή 65 ml/ώρα. Για το'),
          (16,87.9,480.0,'R',10.8,'σύνολο 24ώρου, πολλαπλασίασε επί 24.')]}
for f,L in J.items():
    if not os.path.exists(D+'orig-'+f): shutil.copy(D+f,D+'orig-'+f)
    d=fitz.open(D+'orig-'+f); pg={x[0] for x in L}
    for i,x,y,w,s,t in L: d[i].add_redact_annot(fitz.Rect(x-.6,y-s*.78,541,y+s*.2),fill=False)
    for i in pg: d[i].apply_redactions(images=0,graphics=0)
    for i,x,y,w,s,t in L:
        tw=fitz.TextWriter(d[i].rect)
        for F,q in runs(t,w): tw.append((x,y),q,F,s); x+=F.text_length(q,s)
        assert x<541,(t,x); tw.write_text(d[i],color=K)
    d.save(D+f,garbage=3,deflate=True); d.close(); d=fitz.open(D+f)
    for i in pg: d[i].get_pixmap(dpi=75).save(S+f'p_{f[:2]}_{i}.png')
    print(f,len(d),os.path.getsize(D+f))
