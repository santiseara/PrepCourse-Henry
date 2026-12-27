# Arma avatar_fr.mp4 (720x1280, 25 fps, largo del master) poniendo cada ventana renderizada en su lugar; el resto, quieto en el primer cuadro.
import json, os, subprocess
P=os.path.dirname(os.path.abspath(__file__)); F=25; FF=os.path.expanduser('~/bin/ffmpeg')
M=json.load(open(f'{P}/avatar_mapa.json')); W=f'{P}/av_tmp'; os.makedirs(W,exist_ok=True)
NF=json.load(open(f'{P}/timeline_fr.json'))[-1]['f1']
VF='scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=25,setsar=1'
ENC=['-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p']
import numpy as np
def rd(f): return np.frombuffer(subprocess.run([FF,'-v','error','-i',f,'-ac','1','-ar','2000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
OFF={}
for k in (1,2):
    a=rd(f'{P}/avatar_parte{k}.wav'); b=rd(f'{P}/heygen_parte{k}.mp4'); r=[]
    for s in (10,90,170):
        x=a[s*2000:(s+5)*2000]; r.append(max(range(0,4001,2),key=lambda j:np.dot(x,b[s*2000+j:(s+5)*2000+j]))/2000)
    assert max(r)-min(r)<0.05,(k,r); OFF[k-1]=float(np.median(r)); print('desfase parte',k,OFF[k-1])
segs=[]; cur=0
for n,m in enumerate(M):
    src=f"{P}/heygen_parte{m['parte']+1}.mp4"
    if m['f0']>cur:
        o=f'{W}/q{n:03d}.mp4'; subprocess.run([FF,'-y','-v','error','-i',f'{P}/heygen_parte1.mp4','-vf',VF+',trim=end_frame=1,loop=-1:1,setpts=N/25/TB','-frames:v',str(m['f0']-cur)]+ENC+[o],check=True); segs.append(o)
    o=f'{W}/s{n:03d}.mp4'; subprocess.run([FF,'-y','-v','error','-ss',f"{m['pos']/F+OFF[m['parte']]:.3f}",'-i',src,'-vf',VF,'-frames:v',str(m['f1']-m['f0'])]+ENC+[o],check=True); segs.append(o)
    cur=m['f1']
if cur<NF:
    o=f'{W}/qfin.mp4'; subprocess.run([FF,'-y','-v','error','-i',f'{P}/heygen_parte1.mp4','-vf',VF+',trim=end_frame=1,loop=-1:1,setpts=N/25/TB','-frames:v',str(NF-cur)]+ENC+[o],check=True); segs.append(o)
# Pegado en H.264 crudo (sin marcas de tiempo): el demuxer concat descartaba 1 cuadro por tramo y corria los labios.
with open(f'{W}/todo.h264','wb') as o:
    for x in segs: o.write(subprocess.run([FF,'-v','error','-i',x,'-map','0:v','-c','copy','-bsf:v','h264_mp4toannexb','-f','h264','-'],capture_output=True,check=True).stdout); os.remove(x)   # disco justo: borra cada tramo ya pegado
subprocess.run([FF,'-y','-v','error','-r','25','-i',f'{W}/todo.h264','-r','25']+ENC+[f'{P}/avatar_fr.mp4'],check=True)
import re
k=int(re.findall(r'frame=\s*(\d+)',subprocess.run([FF,'-hide_banner','-i',f'{P}/avatar_fr.mp4','-map','0:v','-c','copy','-f','null','-'],capture_output=True,text=True).stderr)[-1])
print('avatar_fr.mp4',k,'cuadros, esperado',NF); assert k==NF
os.remove(f'{W}/todo.h264')
