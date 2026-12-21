import subprocess,tempfile,sys
from PIL import Image
u,out=sys.argv[1:3]; H=15600
# iframe de 390 px: Chrome headless no baja de 500
open('marco.html','w').write(f'<style>body{{margin:0}}</style><iframe src="{u}" style="width:390px;height:{H}px;border:0"></iframe>')
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--mute-audio','--allow-file-access-from-files','--user-data-dir='+tempfile.mkdtemp(),f'--window-size=500,{H}','--virtual-time-budget=12000','--screenshot=t.png','file:///Users/santiagoseara/Desktop/constelaciones-fr/.taller/marco.html'],capture_output=True)
im=Image.open('t.png').convert('RGB').crop((0,0,390,H)); n=6; k=H//n; o=Image.new('RGB',(390*n,k))
for i in range(n): o.paste(im.crop((0,i*k,390,(i+1)*k)),(i*390,0))
o.resize((390*n*6//7,k*6//7)).save(out)
