import subprocess,re,os
from concurrent.futures import ThreadPoolExecutor as P
N={'01':'Tape ton prénom et ta date de naissance, et regarde qui tu étais avant cette vie','02':'Tu ne crois pas aux vies antérieures. Très bien','03':'Dans chaque famille, il y a une personne avec qui ça coince. Tu arrives décidée à rester calme','04':'Loup, hibou, aigle. Lequel as-tu regardé en premier','05':"2027 est l'année de la Chèvre de feu. La dernière fois, c'était en 1967"}
FF='/Users/santiagoseara/bin/ffmpeg'
def I(p,af=''):
    r=subprocess.run([FF,'-hide_banner','-nostats','-i',p,'-vn','-af',af+'ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1]
def f(v):
    w=f'b/{v}_a.wav'; g=0; 
    ch=lambda g:f'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,volume={g:.2f}dB,alimiter=limit=0.80:level=0:attack=3:release=60,'
    for _ in range(4): g+=-14-I(w,ch(g))[0]
    o=f'../anuncios/VP-FR3-{v} - {N[v]}.mp4'
    r=subprocess.run([FF,'-v','error','-y','-i',f'b/F{v}.mp4','-i',w,'-map','0:v','-map','1:a','-c:v','copy','-af',ch(g)+'aformat=sample_rates=48000:channel_layouts=stereo','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',o],capture_output=True,text=True); return v,I(o),os.path.getsize(o)//1000,r.stderr[-200:]
with P(5) as p:
    for x in p.map(f,N): print(x)
