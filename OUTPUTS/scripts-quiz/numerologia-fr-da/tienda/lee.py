import fitz,re,sys,os,unicodedata
L=sys.argv[1];base=os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller/tienda_pdf/')
for n in ('P','B1','B2','B3','U1','U2','U3','U4'):
    f=base+n+'_ok.pdf'
    if n in('B2','B3'): continue
    if not os.path.exists(f): print(n,'FALTA');continue
    d=fitz.open(f);T=[p.get_text() for p in d];t='\n'.join(T);open(base+n+'.txt','w').write('\n'.join(f'\n=== p{i+1}\n{x}' for i,x in enumerate(T)))
    heb=len(re.findall('[\u0590-\u05ff]',t));print(f'{n}: {len(d)} pags, {len(t.split())} palabras, hebreo {heb}, vacias {[i+1 for i,x in enumerate(T) if len(x.strip())<20]}')
    if n=='U4':
        ds={int(x) for x in re.findall(r'(?:Jour|JOUR|Dag|DAG)\s+(\d{1,2})\b',t)};print('  dias que faltan',sorted(set(range(1,91))-ds))
    if n=='U1':
        ds={int(x) for x in re.findall(r'(?:Jour|JOUR|Dag|DAG)\s+(\d{1,2})\b',t)};print('  dias que faltan',sorted(set(range(1,22))-ds))
    if n=='U2':
        c={tuple(sorted(map(int,x))) for x in re.findall(r'\b([1-9])\s*(?:-|–|·|\+|et|avec|og|med|&|×|x)\s*([1-9])\b',t)};print('  combinaciones que faltan',[(a,b) for a in range(1,10) for b in range(a,10) if (a,b) not in c])
    # sumas mal hechas
    bad=[]
    for m in re.finditer(r'((?:\d+\s*\+\s*)+\d+)\s*=\s*(\d+)',t):
        if sum(map(int,re.findall(r'\d+',m[1])))!=int(m[2]): bad.append(m[0].replace('\n',' '))
    print('  sumas mal:',bad[:12])
