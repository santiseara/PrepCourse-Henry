# ida y vuelta: texto logico -> orden visual (bidi estandar) debe dar el mismo orden visual del PDF
import sys,re,unicodedata; sys.path.insert(0,'/Users/santiagoseara/Desktop/apps-entrega/motor')
from libro_he import *
from bidi.algorithm import get_display
f=sys.argv[1]  # uso: desde tiendas/<tienda>/  python3 prueba_he.py 02; n=bad=0; out=[]
for i,p in enumerate(fitz.open(f+'.pdf')):
    for r in renglones(p):
        if r['z'] not in (10.8,10.4,16.0,13.5,34.0,19.0) or not re.search(r'[0-9A-Za-z]',r['t']) : continue
        vis=''.join(c[2] for c in sorted(r['c'],key=lambda c:(c[0]+c[1])/2) if c[2].strip()); v2=re.sub(r'\s','',get_display(r['t'],base_dir='R'))
        q=lambda s:re.sub(r'[^0-9A-Za-z\u0590-\u05ff.%/–-]','',s)
        n+=1
        if q(vis)!=q(v2): bad+=1; out.append((i,r['t'][:110]))
print(f,'renglones con cifras/latin',n,'distintos',bad); [print('   ',o) for o in out[:14]]
