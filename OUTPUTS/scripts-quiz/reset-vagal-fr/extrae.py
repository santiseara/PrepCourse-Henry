import json,re,subprocess
s=open('../src/js/config.js').read();C=json.loads(s[s.index('window.FUNIL_CONFIG =')+21:].rstrip().rstrip(';'))
Q=C['quiz'];out=[];SK={'id','tipo','ico','cor','t_','x','y','img','layout','visual','bump','so','e','emoji','curto','perfil','logo','passo','resposta','proxima_pagina','termos','privacidade'}
def w(o,k=''):
    if isinstance(o,dict):
        for a,b in o.items():
            if a in('img','loops','img_pos','pontuacao') and isinstance(b,dict): continue
            if a in SK: continue
            w(b,a)
    elif isinstance(o,list):
        for b in o: w(b,k)
    elif isinstance(o,str) and re.search('[A-Za-zÁ-ú]{2}',o) and o not in('chip','badge','pulso') and o not in out: out.append(o)
w({k:Q[k] for k in('passos','analise','perfis','resultado','data','sinais','plan')})
json.dump(C,open('config.json','w'),ensure_ascii=False);json.dump(out,open('es.json','w'),ensure_ascii=False,indent=0);print(len(out),sum(map(len,out)))
for i,x in enumerate(out): print(i,x[:46])
