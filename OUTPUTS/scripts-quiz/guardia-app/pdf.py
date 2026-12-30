# pdf.py <tienda> <carpeta> [1..6] : los PDF imprimibles, con el mismo dibujo de la app.
import sys,subprocess,os
from prev import wrap
from concurrent.futures import ThreadPoolExecutor
def flaco(p):
    "baja el peso: coordenadas a 1 decimal (las matrices cm/Tm y el texto quedan igual) y recompresion"
    import fitz,re
    d=fitz.open(p)
    num=re.compile(rb'-?\d+\.\d{2,}'); r=lambda m:(b'%.1f'%float(m.group())).replace(b'.0',b'')
    for pg in d:
        for x in pg.get_contents():
            L=d.xref_stream(x).split(b'\n')
            d.update_stream(x,b'\n'.join(num.sub(r,l) if l.endswith((b' c',b' l',b' m',b' re',b' v',b' y')) else l for l in L))
    d.save(p+'.tmp',garbage=4,deflate=True,deflate_fonts=True,use_objstms=1); d.close(); os.replace(p+'.tmp',p)
def one(a):
    s,d,k=a; f=f'{d}/{s}-{k}'; open(f+'.html','w',encoding='utf8').write(wrap(s,"document.fonts.ready.then(function(){return Promise.all(['400','600','700'].map(function(w){return document.fonts.load(w+' 16px \"Roboto Condensed\"')}))}).then(function(){G.fill(G.pdf(%s))})"%k))
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--no-pdf-header-footer','--user-data-dir='+f+'.prof','--virtual-time-budget=20000','--print-to-pdf='+f+'.pdf','file://'+f+'.html'],stderr=subprocess.DEVNULL,timeout=110)
    os.remove(f+'.html'); flaco(f+'.pdf'); return f+'.pdf',os.path.getsize(f+'.pdf')
if __name__=='__main__':
    s,d=sys.argv[1:3]; ks=sys.argv[3:] or list('123456'); os.makedirs(d,exist_ok=True)
    with ThreadPoolExecutor(3) as ex: print(*ex.map(one,[(s,d,k) for k in ks]),sep='\n')
