import subprocess,sys,json,glob
from PIL import Image
for n in sys.argv[1:]:
    c=0;F=[]
    i=0
    import os
    while os.path.exists(f'tmp{n}/v{i:02d}.mp4.txt') and c<3000:
        nf=json.load(open(f'tmp{n}/v{i:02d}.mp4.txt'))[1]; F.append(c+nf//2); c+=nf; i+=1
    e='+'.join(f'eq(n,{x})' for x in F)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{n}.mp4','-vf',f"select='{e}',scale=200:-2,tile=12x4,format=yuvj420p",'-fps_mode','vfr','-frames:v','1','-q:v','3',f'out/h{n}.jpg'],check=True)
