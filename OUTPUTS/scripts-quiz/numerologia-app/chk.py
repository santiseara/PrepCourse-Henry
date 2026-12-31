# chk.py L : la traducción tiene la misma forma, los mismos {marcadores} y nada en español
import json,re,sys
a=json.load(open('txt/es.json'));b=json.load(open(f'txt/{sys.argv[1]}.json'));E=[];same=[]
def w(x,y,p):
    if type(x)!=type(y): E.append((p,'tipo'));return
    if isinstance(x,dict):
        if set(x)!=set(y): E.append((p,'claves',set(x)^set(y)))
        for k in x:
            if k in y: w(x[k],y[k],p+'.'+k)
    elif isinstance(x,list):
        if len(x)!=len(y): E.append((p,'largo',len(x),len(y)))
        for i,(m,n) in enumerate(zip(x,y)): w(m,n,f'{p}[{i}]')
    elif isinstance(x,str):
        if sorted(set(re.findall(r'\{\w+\}',x)))!=sorted(set(re.findall(r'\{\w+\}',y))): E.append((p,'marcadores',y[:80]))
        if not y.strip(): E.append((p,'vacío'))
        if x==y and len(x)>12: same.append((p,x[:60]))
        if '{{' in y or '<' in y: E.append((p,'símbolos'))
        if len(x)>40 and not .5<len(y)/len(x)<1.6: E.append((p,'largo raro',len(x),len(y)))
w(a,b,'');print('ERRORES',len(E));[print(' ',e) for e in E];print('iguales al español',same)
