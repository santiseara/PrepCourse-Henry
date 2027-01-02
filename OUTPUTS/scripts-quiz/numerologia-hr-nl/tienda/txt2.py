import fitz,sys,os,re
L=sys.argv[1];B=os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller/tienda_pdf/')
for n in('P','B1','U1','U2','U3','U4'):
    d=fitz.open(B+n+'.pdf');t=''.join(f'\n=== p{i+1}\n'+p.get_text() for i,p in enumerate(d));open(B+n+'.txt','w').write(t)
    print(n,len(d),'pags',len(t),'ingles',sorted(set(re.findall(r'KEY TAKEAWAY|WATCH OUT|CHAPTER|TIP|NOTE|EXAMPLE|[Dd]er |og ',t)))[:6])
