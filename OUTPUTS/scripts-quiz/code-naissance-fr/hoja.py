import sys,fitz
from PIL import Image
d=fitz.open(sys.argv[1]); sel=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(d)); im=[]
for i in sel:
    q=d[i].get_pixmap(dpi=68); im.append(Image.frombytes('RGB',(q.width,q.height),q.samples))
w,h=im[0].size; c=5; r=-(-len(im)//c); o=Image.new('RGB',(w*c,h*r),'white')
for i,x in enumerate(im): o.paste(x,(i%c*w,i//c*h))
o.save(sys.argv[2]); print(sys.argv[1].split('/')[-1],len(d))
