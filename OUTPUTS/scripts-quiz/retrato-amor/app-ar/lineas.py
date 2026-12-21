import sys
from pypdf import PdfReader
from collections import Counter
def lineas(f):
    out=[]
    for n,p in enumerate(PdfReader(f).pages):
        L=[]
        def v(t,cm,tm,fd,fs):
            if t.strip():
                y=round(tm[5]*cm[3]+cm[5]) ; s=round(abs(fs*tm[3]*cm[3] if tm[3] else fs),1); L.append((y,round(tm[4]*cm[0]+cm[4]),s,(fd or {}).get('/BaseFont','')[8:],t))
        p.extract_text(visitor_text=v); out.append(L)
    return out
if __name__=='__main__':
    P=lineas(sys.argv[1]); c=Counter((s,f) for p in P for (y,x,s,f,t) in p for _ in t); print(c.most_common(14))
    for l in P[int(sys.argv[2])][:40]: print(l)
