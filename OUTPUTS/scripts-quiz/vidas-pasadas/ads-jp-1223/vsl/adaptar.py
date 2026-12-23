import json,re,sys,os
F=sys.argv[1]
T=json.load(open('plan/timeline_base.json')) if os.path.exists('plan/timeline_base.json') else json.load(open('plan/timeline_fr.json'))
R={77:40,94:22,113:194,117:99,6:91,26:22,135:45,149:132,167:168,174:155,182:116,209:99}
falta=[i for i,e in enumerate(T) if e['t'] in('el','im') and not os.path.exists(f'broll/e{R.get(i,i)}.png')]
print('faltan',falta)
if falta: sys.exit(1)
ns=0
for i,e in enumerate(T):
    if e['t'] in('el','im'): T[i]={'f0':e['f0'],'f1':e['f1'],'t':'im','asset':f'e{R.get(i,i)}'}; ns+=1
json.dump(T,open('plan/timeline_fr.json','w')); print('planos b-roll',ns)
s=open(F+'/render_fr.py').read()
s=s.replace('finlandes','japones').replace('VSL-EDELLINEN-ELAMASI','VSL-ANATA-NO-ZENSEI').replace("{ES}/broll/","{V}/broll/").replace("ThreadPoolExecutor(4)","ThreadPoolExecutor(3)")
assert '{V}/broll' in s; open('plan/render_fr.py','w').write(s)
s=open(F+'/ctrl_final.py').read(); s=s.replace('language="fi"','language="ja"').replace("r'[^\\w ]'","r'[^\\w]'"); open('plan/ctrl_final.py','w').write(s); print('ja' in s, "[^\\w]'" in s)
s=open(F+'/subs_fr.py').read()
a=s.index('B=[];cur=[]'); b=s.index('ts=lambda')
s=s[:a]+'''import unicodedata
an=lambda t:sum(1 if unicodedata.east_asian_width(c) in 'FWA' else .5 for c in t)
B=[];cur=[]
for k,g in enumerate(G):
    if cur and an(''.join(G[x] for x in cur)+g.strip('、。？！」'))>13: B.append(cur); cur=[]
    cur.append(k)
    if re.search(r'[。、？！：…」]$',g): B.append(cur); cur=[]
if cur: B.append(cur)
'''+s[b:]
s=s.replace("' '.join(G[x] for x in blk)","''.join(G[x] for x in blk)").replace(".strip()\n",".strip().strip('。、')\n",1)
s=s.replace("open(f'{P}/subs.ass','w'","H=re.sub(r'(Style: S,)[^,]+,[^,]+,',r'\\1Hiragino Sans W6,40,',H)\nopen(f'{P}/subs.ass','w'")
open('plan/subs_fr.py','w').write(s)
