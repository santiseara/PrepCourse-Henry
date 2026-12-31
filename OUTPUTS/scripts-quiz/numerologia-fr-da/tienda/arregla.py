import json,re,sys,os
def carga(L,N):
    src=open('repasa2.py').read().split("C=json.load(open(ch))")[0];sys.argv=['repasa2.py',L,N];g={'__file__':os.path.abspath('repasa2.py')};exec(src,g);return g
IMP=dict(Prononcez='Prononce',Terminez='Termine',Écrivez='Écris',Nommez='Nomme',Transformez='Transforme',Cadrez='Cadre',Ajoutez='Ajoute',réduisez='réduis',additionnez='additionne',Ritualisez='Ritualise',Choisissez='Choisis',Formulez='Formule')
for L in('fr','da'):
    for N in('P','B1','U1','U2','U3','U4'):
        f=f'rep/{L}_{N}.json';C=json.load(open(f));n=0
        for k,v in C.items():
            w=re.sub(r'^(\W*(?:Étape \d+ : )?)(\w+ez)\b',lambda m:m[1]+IMP.get(m[2],m[2]),v) if L=='fr' else v
            s=re.sub(r'\s','',v)
            if s in('VIGTIGST','PASPÅ'): w={'VIGTIGST':'VIGTIGST','PASPÅ':'PAS PÅ'}[s]
            if w!=v: C[k]=w;n+=1
        if (L,N)==('da','U4'):
            g=carga(L,N)
            for k in('39.24','39.25'): C[k]=g['T'][k];print(k,C[k][:100])
        if (L,N)==('fr','U1'):
            g=carga(L,N);T=g['T'];ks=[k for k in T if (k.startswith('26.') and int(k[3:])>=12) or k.startswith('27.')]
            for x in g['TP'](4).map(g['ask'],[{k:T[k] for k in ks[i:i+3]} for i in range(0,len(ks),3)]): C.update(x)
            for k in ks: print(k,'|',T[k][:60],'=>',C[k][:60])
        if N=='U2':
            g=carga(L,N)
            for k,v in C.items():
                if v.startswith(('Une fois ta lecture notée','Får du','Når du dykker')) or 'år du dykker ned' in v: print('DESB',L,k,len(v),v,'\nORIG',len(g['T'][k]),g['T'][k])
        if L=='fr':
            for k,v in C.items():
                for m in re.finditer(r"\b(vous|votre|vos|v[oô]tres|\w{2,}ez)\b",v,re.I):
                    if not(N=='U2' and 45<=int(k.split('.')[0])<=54) and not re.search(r'(?i)^(assez|chez|nez)$',m[0]) and v[max(0,m.start()-4):m.end()]!='rendez': print('V',N,k,'…'+v[max(0,m.start()-60):m.end()+50])
        json.dump(C,open(f,'w'),ensure_ascii=False,indent=0);print(L,N,n)
C=json.load(open('rep/fr_U2.json'))
if 'sentir vivant.' in C['51.7']: C['51.7']=C['51.7'].replace('sentir vivant.','sentir vivants.');json.dump(C,open('rep/fr_U2.json','w'),ensure_ascii=False,indent=0)
