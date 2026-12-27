# tiempos por palabra en coreano: alinea por jamo (NFD), porque Whisper separa distinto las palabras
import re,difflib,unicodedata
DIG={'1분':'일분'}
def lim(s): return re.sub(r'[^\w]|_','',unicodedata.normalize('NFD',s))
def alinear(wd,GUION,L):
    A='';TA=[]
    for a,b,w in wd:
        z=lim(w); A+=z; TA+=[(a+(b-a)*i/len(z),a+(b-a)*(i+1)/len(z)) for i in range(len(z))]
    B='';DE=[]
    for j,g in enumerate(GUION): z=lim(g); B+=z; DE+=[j]*len(z)
    T=[None]*len(B); ig=0
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op=='equal': ig+=j2-j1
        for k in range(j2-j1):
            if op=='equal' or (op=='replace' and i2-i1==j2-j1): T[j1+k]=TA[i1+k]
            elif i2>i1: a,e=TA[i1][0],TA[i2-1][1]; T[j1+k]=(a+(e-a)*k/(j2-j1),a+(e-a)*(k+1)/(j2-j1))
            else:
                p=TA[i1-1][1] if i1 else 0; q=TA[i1][0] if i1<len(TA) else L; T[j1+k]=(p+(q-p)*k/(j2-j1),p+(q-p)*(k+1)/(j2-j1))
    out=[]
    for j,g in enumerate(GUION):
        ix=[T[i] for i,d in enumerate(DE) if d==j]
        if not ix: e=out[-1][1] if out else 0; ix=[(e,e+.02)]
        out.append([float(min(x[0] for x in ix)),float(max(x[1] for x in ix)),g])
    for j in range(1,len(out)): out[j][0]=max(out[j][0],out[j-1][0]); out[j][1]=max(out[j][1],out[j][0]+.02)
    return out, ig/len(B)
