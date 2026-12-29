import subprocess,re,os
from concurrent.futures import ThreadPoolExecutor as P
N={'06':"Tu entres quelque part pour la première fois. Et pourtant, tu sais déjà où est l'escalier",'07':"Trois signes que tu n'en es pas à ta première vie. Un, enfant, tu parlais d'un endroit où tu n'étais jamais allée",'08':'Regarde ton jour de naissance. Juste le jour','09':"Regarde bien cette image. Qu'est-ce que tu as vu en premier",'10':"Cette lettre a mis deux cents ans à t'arriver. Si tu lis ces mots, c'est que tu es revenue"}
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
