# Arma avatar.mp4 (720x1280, 25 fps, largo del master): cada ventana en su lugar; lo demás, quieto (queda tapado por el b-roll).
import json,os,subprocess,numpy as np
P=os.path.dirname(os.path.abspath(__file__)); F=25; FF=os.path.expanduser('~/bin/ffmpeg')
M=json.load(open(f'{P}/avatar_mapa.json')); W=f'{P}/av_tmp'; os.makedirs(W,exist_ok=True); NF=json.load(open(f'{P}/timeline.json'))[-1]['f1']
VF='fps=25,setsar=1'; ENC=['-an','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p']
def rd(f): return np.frombuffer(subprocess.run([FF,'-v','error','-i',f,'-ac','1','-ar','2000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
OFF={}
for k in (1,2,3):
    a=rd(f'{P}/avatar_parte{k}.wav'); b=rd(f'{P}/heygen_parte{k}.mp4'); r=[]
    for s in (8,70,125):
        x=a[s*2000:(s+5)*2000]; r.append(max(range(0,4001),key=lambda j:np.dot(x,b[s*2000+j:(s+5)*2000+j]))/2000)
    print('desfase parte',k,r); assert max(r)-min(r)<0.05; OFF[k-1]=float(np.median(r))
json.dump(OFF,open(f'{P}/desfase.json','w'))
segs=[];cur=0
def quieto(n,o): subprocess.run([FF,'-y','-v','error','-i',f'{P}/heygen_parte1.mp4','-vf',VF+',trim=end_frame=1,loop=-1:1,setpts=N/25/TB','-frames:v',str(n)]+ENC+[o],check=True); segs.append(o)
for n,m in enumerate(M):
    if m['f0']>cur: quieto(m['f0']-cur,f'{W}/q{n:03d}.mp4')
    o=f'{W}/s{n:03d}.mp4'; subprocess.run([FF,'-y','-v','error','-ss',f"{m['pos']/F+OFF[m['parte']]:.3f}",'-i',f"{P}/heygen_parte{m['parte']+1}.mp4",'-vf',VF,'-frames:v',str(m['f1']-m['f0'])]+ENC+[o],check=True); segs.append(o); cur=m['f1']
if cur<NF: quieto(NF-cur,f'{W}/qfin.mp4')
open(f'{W}/l.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
# el concat deja pts corridos: se pasan los cuadros crudos en orden y se recodifican, si no los cortes por tiempo atrasan los labios
e=subprocess.Popen([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','yuv420p','-s','720x1280','-r','25','-i','-']+ENC+['-g','25',f'{P}/avatar.mp4'],stdin=subprocess.PIPE)
N=[];c=0
for m in M:
    if m['f0']>c: N.append(m['f0']-c)
    N.append(m['f1']-m['f0']); c=m['f1']
if c<NF: N.append(NF-c)
assert len(N)==len(segs) and sum(N)==NF
for x,n in zip(segs,N):
    b=subprocess.run([FF,'-v','error','-i',x,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],capture_output=True).stdout; T=720*1280*3//2; k=len(b)//T
    assert k==n or '/q' in x,(x,k,n)
    e.stdin.write((b+b[-T:]*max(0,n-k))[:n*T])
e.stdin.close(); e.wait()
import re; r=subprocess.run([FF,'-hide_banner','-i',f'{P}/avatar.mp4','-map','0:v','-c','copy','-f','null','-'],capture_output=True,text=True).stderr
print('cuadros',re.findall(r'frame=\s*(\d+)',r)[-1],'esperado',NF)
