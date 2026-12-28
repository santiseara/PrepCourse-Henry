import fitz,sys,io
from PIL import Image
P='/Users/santiagoseara/Desktop/aceite-japones/producto/'
ims=[]
for k in sys.argv[2:]:
    for p in fitz.open(P+k+'.pdf'):
        x=p.get_pixmap(dpi=68);ims.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
n=9;w,h=ims[0].size;S=Image.new('RGB',(n*(w+6),-(-len(ims)//n)*(h+6)),'#888')
for i,m in enumerate(ims):S.paste(m,((i%n)*(w+6),i//n*(h+6)))
S.thumbnail((2400,2400));S.save(sys.argv[1],quality=85)
