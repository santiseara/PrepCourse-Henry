import fitz,sys
for f in sys.argv[1:]:
    d=fitz.open(f+'.pdf');t='\n'.join(f'--{i+1}--\n'+p.get_text() for i,p in enumerate(d));open(f+'.txt','w').write(t);print(f,len(d),len(t))
