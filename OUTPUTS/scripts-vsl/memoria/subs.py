# Bloques de subtítulo (texto del guion, tiempos del audio). Salen a subs.json (para dibujar) y subs.ass (para el verificador).
import json,re,os
P=os.path.dirname(os.path.abspath(__file__)); d=json.load(open(f'{P}/palabras.json')); G=d['palabras']; N=d['t']; B=[];c=[]
import wave,numpy as np
wv=wave.open(f'{P}/master16k.wav'); A=np.frombuffer(wv.readframes(wv.getnframes()),np.int16).astype(float); E=np.sqrt(np.add.reduceat(A**2,np.arange(0,len(A),160))/160); U=np.percentile(E,90)*.10
mov=0
for k in range(len(G)):   # si la palabra 'empieza' en silencio, se corre al arranque real de la voz
    if k and not re.search(r'[.,;:?!…"]$',G[k-1]): continue
    i,j=int(N[k][0]*100),int(N[k][1]*100); q=i
    sil=[x for x in range(i,j) if E[x:x+4].max()<U]
    if sil:
        q=sil[-1]+3
        if q<j-4 and q-i>6: N[k]=[q/100,N[k][1]]; mov+=1
print('inicios corridos a la voz',mov)
for k,g in enumerate(G):
    if c and len(' '.join(G[x] for x in c+[k]))>22: B.append(c); c=[]
    c.append(k)
    if re.search(r'[.,;:?!…"]$',g) or len(c)>=4: B.append(c); c=[]
if c: B.append(c)
# una palabra sola y corta no merece bloque: se une al anterior si no hay punto de por medio
R=[]
for b in B:
    if R and len(b)==1 and len(G[b[0]])<=4 and not re.search(r'[.?!]$',G[R[-1][-1]]) and len(' '.join(G[x] for x in R[-1]+b))<=24: R[-1]=R[-1]+b
    else: R.append(b)
B=R; out=[]; ts=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"; ev=[]
for n,b in enumerate(B):
    s=N[b[0]][0]; e=N[b[-1]][1]+.12
    if n+1<len(B): s2=N[B[n+1][0]][0]; e=s2 if s2-e<.45 else min(e,s2)
    out.append(dict(a=s,b=max(e,s+.15),w=[[G[x],N[x][0]] for x in b])); ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},S,,0,0,0,,{' '.join(G[x] for x in b)}")
json.dump(out,open(f'{P}/subs.json','w'),ensure_ascii=False); open(f'{P}/subs.ass','w').write('[Events]\n'+'\n'.join(ev)+'\n')
print('bloques',len(out),'máx',max(len(' '.join(w[0] for w in o['w'])) for o in out))
