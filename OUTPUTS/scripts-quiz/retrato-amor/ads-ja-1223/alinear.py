# tiempos por 文節: alinea en kana. La lectura se saca del texto ENTERO (suelto, 深|く se lee mal) y se reparte por carácter
import re,difflib,pykakasi
kk=pykakasi.kakasi(); lim=lambda s:re.sub(r'[^\w]|_','',s)
def lee(txt,dato):
    """txt sin signos + dato por carácter → lista (kana, dato)"""
    o=[];p=0
    for it in kk.convert(txt):
        n=len(it['orig']); h=it['hira'] or it['orig']
        for i,c in enumerate(h): o.append((c,dato[min(p+int(i*n/len(h)),len(dato)-1)]))
        p+=n
    return o
def alinear(wd,GUION,L):
    s='';tt=[]
    for a,b,w in wd:
        z=lim(w); s+=z; tt+=[(a+(b-a)*i/len(z),a+(b-a)*(i+1)/len(z)) for i in range(len(z))]
    X=lee(s,tt); A=[x[0] for x in X]; TA=[x[1] for x in X]
    s='';dd=[]
    for j,g in enumerate(GUION): z=lim(g); s+=z; dd+=[j]*len(z)
    X=lee(s,dd); B=[x[0] for x in X]; DE=[x[1] for x in X]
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
