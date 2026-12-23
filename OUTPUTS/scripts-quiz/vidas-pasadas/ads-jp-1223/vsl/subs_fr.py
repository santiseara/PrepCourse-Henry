# Subtítulos FR con el mismo estilo del AR (cabecera de su subs.ass): texto exacto del guion, tiempos de whisper
import json,re,os
P=os.path.dirname(os.path.abspath(__file__)); ES=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/vsl')
d=json.load(open(f'{P}/palabras.json')); G=d['palabras']; N=d['t']
import unicodedata
an=lambda t:sum(1 if unicodedata.east_asian_width(c) in 'FWA' else .5 for c in t)
B=[];cur=[]
for k,g in enumerate(G):
    if cur and an(''.join(G[x] for x in cur)+g.strip('、。？！」'))>13: B.append(cur); cur=[]
    cur.append(k)
    if re.search(r'[。、？！：…」]$',g): B.append(cur); cur=[]
if cur: B.append(cur)
ts=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
ev=[]
for n,blk in enumerate(B):
    s=N[blk[0]][0]; e=N[blk[-1]][1]+0.10
    if n+1<len(B):
        s2=N[B[n+1][0]][0]; e=s2 if s2-e<0.45 else min(e,s2)
    txt=''.join(G[x] for x in blk).replace("'",'’').replace('—','').strip().strip('。、')
    txt=re.sub(r'\s+([?!:;,.…»”“])',r'\1',txt)
    ev.append(f"Dialogue: 0,{ts(s)},{ts(max(e,s+0.2))},S,,0,0,0,,{txt}")
H=open(f'{ES}/plan/subs.ass',encoding='utf-8').read().split('[Events]')[0]
H=re.sub(r'(Style: S,)[^,]+,[^,]+,',r'\1Hiragino Sans W6,40,',H)
open(f'{P}/subs.ass','w',encoding='utf-8').write(H+'[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'+'\n'.join(ev)+'\n')
print('bloques',len(ev))
