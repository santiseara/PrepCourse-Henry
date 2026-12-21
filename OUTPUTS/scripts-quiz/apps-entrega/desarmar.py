# Desarma app-<tienda>.bin: JSON + (pdf, tapa) por ebook -> tiendas/<tienda>/
import struct,json,sys,os
from pypdf import PdfReader
f=sys.argv[1]; d=open(f,'rb').read(); i=0; parts=[]
while i<len(d):
    n=struct.unpack('>Q',d[i:i+8])[0]; parts.append(d[i+8:i+8+n]); i+=8+n
H=json.loads(parts[0]); st=H['store']; o=os.path.join(os.path.dirname(f),st); os.makedirs(o,exist_ok=True)
for k,e in enumerate(H['ebooks']):
    p,m=parts[1+2*k],parts[2+2*k]
    e['f_pdf']=f'{k:02d}.pdf' if p else None; e['f_mk']=f'{k:02d}.img' if m else None
    if p: open(os.path.join(o,e['f_pdf']),'wb').write(p)
    if m: open(os.path.join(o,e['f_mk']),'wb').write(m)
    pg=len(PdfReader(os.path.join(o,e['f_pdf'])).pages) if p else 0
    print(k,e['type'],e['title'][:40],e['price'],e['orig'],'pdf',len(p),'pags',pg,'img',len(m))
json.dump(H,open(os.path.join(o,'tienda.json'),'w'),ensure_ascii=False,indent=1)
