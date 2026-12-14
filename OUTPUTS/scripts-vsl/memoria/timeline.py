# Línea de tiempo: cada b-roll entra en la palabra que lo nombra; el resto es avatar. Cuadros absolutos.
import json,os,re,unicodedata,difflib,subprocess,wave,numpy as np
P=os.path.dirname(os.path.abspath(__file__)); V=os.path.dirname(P); F=25; SR=48000; FF=os.path.expanduser('~/bin/ffmpeg')
def norm(t): t=unicodedata.normalize('NFD',t.lower()); return re.sub(r'[^a-z0-9]','',''.join(c for c in t if unicodedata.category(c)!='Mn'))
G=[]
for i in range(1,31): G+=[x for x in open(f'{V}/tramos/{i:02d}.txt').read().split() if norm(x)]
W=[w for w in json.load(open(f'{P}/words_master.json')) if norm(w[0])]
a=[norm(x) for x in G]; b=[norm(w[0]) for w in W]; Z=[None]*len(G); ok=0
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op=='equal':
        ok+=i2-i1
        for k in range(i2-i1): Z[i1+k]=(W[j1+k][1],W[j1+k][2])
    elif op=='replace':
        t0,t1=W[j1][1],W[j2-1][2]; L=[len(x)+1 for x in a[i1:i2]]; c=t0
        for k,l in enumerate(L): d=(t1-t0)*l/sum(L); Z[i1+k]=(c,c+d); c+=d
i=0
while i<len(G):
    if Z[i] is None:
        j=i
        while j<len(G) and Z[j] is None: j+=1
        t0=Z[i-1][1] if i else 0; t1=Z[j][0] if j<len(G) else t0+.3*(j-i)
        for k in range(i,j): Z[k]=(t0+(t1-t0)*(k-i)/(j-i),t0+(t1-t0)*(k-i+1)/(j-i))
        i=j
    else: i+=1
json.dump(dict(palabras=G,t=Z),open(f'{P}/palabras.json','w'),ensure_ascii=False)
PLAN=[('Domingo, mesa larga','asado1',3.0),('la semana pasada fueron las llaves','llaves',2.4),('en el mundo hay cincuenta','tierra',3.6),('En la Argentina, un informe','bsas',4.2),
('Adentro de tu cerebro','cerebro1',3.4),('Se llama hipocampo','cerebro2',3.4),('Pensalo como el bibliotecario','biblio1',3.2),('los libros quedan tirados','biblio2',2.2),
('dormir mal.','insomnio',2.4),('tu cerebro no se apaga','cerebro3',4.4),('la tele prendida','celular',2.8),
('Trabajás sentado','oficina',1.8),('a tu casa... y te','sillon',2.0),('la mitad hizo ejercicio','mayores1',3.6),('el hipocampo creció','cerebro4',3.0),('no hace falta que te anotes','caminar1',3.4),
('Tu cerebro vive de lo','cerebro5',3.0),('la sangre viaja por vasos','vasos1',3.6),('los van castigando','vasos2',3.0),('te tomaste la presión','presion',3.2),
('Una charla es uno','cafe1',3.6),('el café con tu amiga','cafe2',1.5),('el truco de los jueves','truco',1.5),
('un grupo de monjas','convento',3.8),('Cuando estudiaron su cerebro','cerebro6',3.2),('Imaginate una ciudad','ciudad1',3.4),('Si hay veinte calles','ciudad2',2.4),('Estudiar, leer, aprender','leer',3.0),
('un estudio con más de dos mil','mayores2',4.0),('armamos Memoria Activa','guia1',3.6),('tu rutina para dormir','dormir',2.2),('arrancás a caminar','caminar2',2.6),('comidas simples con cosas','verdura',2.6),('cocinar sin mirar','cocinar',2.2),
('con una hoja de preguntas','hoja',3.6),('Cada día abrís la guía','guia2',3.4),('Volvamos a esa mesa','asado2',2.6),('una caminata, una noche','caminar3',2.4)]
def t(fr):
    f=[norm(x) for x in fr.split()]; h=[i for i in range(len(a)) if a[i:i+len(f)]==f]; assert len(h)>=1,fr; return Z[h[0]][0]
wv=wave.open(f'{P}/master_voz.wav'); A=np.frombuffer(wv.readframes(wv.getnframes()),np.int16).reshape(-1,2); NF=int(round(len(A)/SR*F))
R=[];c=0
for fr,s,d in PLAN:
    f0=max(0,int(round((t(fr)-.06)*F))); 
    if R and f0<c: f0=c
    if f0-c<25 and f0>c and R: R[-1]['f1']=f0; c=f0     # no dejar destellos de avatar < 1 s
    if f0<25: f0=0
    if f0>c: R.append(dict(f0=c,f1=f0,t='av'))
    f1=f0+int(round(d*F)); R.append(dict(f0=f0,f1=f1,t='br',s=s)); c=f1
R.append(dict(f0=c,f1=NF,t='av'))
assert R[0]['f0']==0 and all(R[i]['f1']==R[i+1]['f0'] for i in range(len(R)-1)) and all(e['f1']>e['f0'] for e in R)
json.dump(R,open(f'{P}/timeline.json','w'),indent=0)
for e in R:
    if e['t']=='br': print(f"{e['f0']/F:6.1f}s {e['s']:9s} {(e['f1']-e['f0'])/F:.1f}s")
av=sum(e['f1']-e['f0'] for e in R if e['t']=='av')/F; print('alineadas',ok,'/',len(G),'· avatar %.0fs de %.0fs'%(av,NF/F),'· tramo de avatar más largo %.0fs'%max((e['f1']-e['f0'])/F for e in R if e['t']=='av'))
# audio para HeyGen: ventanas de avatar +0,4 s, separadas por 0,6 s; 3 partes
PAD=10;GAP=15;win=[]
for e in R:
    if e['t']!='av': continue
    x,y=max(0,e['f0']-PAD),min(NF,e['f1']+PAD)
    if win and x<=win[-1][1]+GAP: win[-1][1]=y
    else: win.append([x,y])
tot=sum(y-x for x,y in win); parts=[[],[],[]]; ac=0
for x,y in win: parts[min(2,int(ac/(tot/3)))].append((x,y)); ac+=y-x
M=[]
for k,ws in enumerate(parts):
    out=[];pos=0
    for x,y in ws:
        out+=[A[x*1920:y*1920],np.zeros((GAP*1920,2),np.int16)]; M.append(dict(parte=k,f0=x,f1=y,pos=pos)); pos+=y-x+GAP
    C=np.concatenate(out); fn=f'{P}/avatar_parte{k+1}.wav'; w=wave.open(fn,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(C.tobytes()); w.close()
    subprocess.run([FF,'-v','error','-y','-i',fn,'-b:a','192k',fn[:-4]+'.mp3'],check=True); print('parte',k+1,'%.1fs'%(len(C)/SR),len(ws),'ventanas', os.path.getsize(fn[:-4]+'.mp3')//1024,'KB')
json.dump(M,open(f'{P}/avatar_mapa.json','w'))
