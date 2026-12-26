import fitz,os,shutil,json
D=os.path.expanduser('~/Desktop/apps-entrega/tiendas/hitna-medicina-bez-nagadanja/')
from fontTools.ttLib import TTCollection
S='/private/tmp/claude-501/s/882333355516/scratchpad/'
c=TTCollection('/System/Library/Fonts/Supplemental/Charter.ttc')
[f for f in c.fonts if f['name'].getDebugName(4)=='Charter Roman'][0].save(S+'charter.ttf')
F=fitz.Font(fontfile=S+'charter.ttf')
J=[('00.pdf',10,429.6,807.0,538.7,'(0,5 ml otopine 1 mg/ml)'),
   ('01.pdf',33,272.2,255.8,None,'200 ml tijekom 1 sata, zatim nastavak).'),
   ('01.pdf',36,56.7,233.2,538.8,'µg/kg/min kao kontinuirana infuzija (praktikum: krenite s 0,05 do 0,1 µg/kg/min). Put: in-'),
   ('01.pdf',36,350.9,268.5,538.8,'po 0,02 do 0,05 µg/kg/min svakih')]
for f in ('00.pdf','01.pdf'):
    if not os.path.exists(D+'orig-'+f): shutil.copy(D+f,D+'orig-'+f)
    d=fitz.open(D+'orig-'+f)
    for g,i,x,y,x1,t in J:
        if g!=f: continue
        p=d[i]; p.add_redact_annot(fitz.Rect(x-.4,y-7,540,y+1.5),fill=False); p.apply_redactions(images=0,graphics=0)
        w=x1-x if x1 else None; s=10.4
        n=F.text_length(t,s)
        if w and n>w: s=s*w/n
        tw=fitz.TextWriter(p.rect)
        if w and n<w:
            W=t.split(' '); gap=(w-sum(F.text_length(q,s) for q in W))/(len(W)-1); gap=min(gap,5)
            for q in W: tw.append((x,y),q,F,s); x+=F.text_length(q,s)+gap
        else: tw.append((x,y),t,F,s)
        tw.write_text(p,color=(.12,.11,.1)); print(f,i,round(s,2))
    d.subset_fonts(); d.save(D+f,garbage=3,deflate=True); d.close()
    d=fitz.open(D+f); print(f,len(d),os.path.getsize(D+f))
    for g,i,x,y,x1,t in J:
        if g==f: d[i].get_pixmap(dpi=120,clip=fitz.Rect(45,y-30,560,y+24)).save(S+f'z{i}_{int(y)}.png')
P=os.path.expanduser('~/Desktop/apps-entrega/packs/hitna-medicina-bez-nagadanja.json'); s=open(P).read()
for a,b in (('(5 ml otopine 1 mg/ml)','(0,5 ml otopine 1 mg/ml)'),('u 200 ml/kg tijekom','u 200 ml tijekom'),('0,05 do 0,5 mg/kg/min kao','0,05 do 0,5 µg/kg/min kao'),('krenite s 0,05 do 0,1 mg/min pa titrirajte','krenite s 0,05 do 0,1 µg/kg/min pa titrirajte'),('0,02 do 0,05 mg/min svakih','0,02 do 0,05 µg/kg/min svakih')):
    print(s.count(a),b); s=s.replace(a,b)
open(P,'w').write(s)
