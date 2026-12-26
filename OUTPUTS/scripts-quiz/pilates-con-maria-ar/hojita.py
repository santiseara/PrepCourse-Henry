import sys,subprocess
from PIL import Image,ImageDraw
k,a,b,p=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);W,H=225,400;C=8
f=k if '/' in k else f'out/{k}.mp4'
r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-vf',f'fps=1/{p}:round=down,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
n=len(r)//(W*H*3)
if not n: sys.exit('sin cuadros')
S=Image.new('RGB',(C*W,-(-n//C)*(H+12)))
for i in range(n): x,y=i%C*W,i//C*(H+12);S.paste(Image.frombytes('RGB',(W,H),r[i*W*H*3:(i+1)*W*H*3]),(x,y+12));ImageDraw.Draw(S).text((x,y),f'{a+(i+.5)*p:.1f}',fill='yellow')
S.save(sys.argv[5])
