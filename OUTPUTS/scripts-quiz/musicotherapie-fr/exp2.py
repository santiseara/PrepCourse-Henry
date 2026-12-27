import subprocess,os,json,sys
from concurrent.futures import ThreadPoolExecutor
FF=os.path.expanduser('~/bin/ffmpeg'); FP=os.path.expanduser('~/bin/ffprobe'); O=os.path.expanduser('~/PrepCourse-Henry/.subida/musicotherapie-1227')
N=[('04_f',"Je cherchais juste un jeu d'imitation sonore pour une enfant présentant un retard de langage"),
('20',"Vous avez remarqué que certaines musicothérapeutes arrivent toujours avec une nouvelle activité prête"),
('18',"Laissez-moi vous montrer quelque chose que chaque musicothérapeute qui suit des enfants devrait avoir"),
('13_f',"L'orthophoniste qui suit le même petit garçon que moi m'a demandé ce que je faisais en séance"),
('31_f',"L'enfant ne reste pas des mois au même stade parce qu'il est arrivé à sa limite"),
('52_f',"Quand chaque enfant repart avec une activité adaptée à son objectif, c'est un pas de plus"),
('17_f',"Je passais tout mon dimanche sur YouTube à la recherche de petites chansons"),
('41_f',"Deux types de musicothérapeutes arrivent en séance"),
('09',"Musicothérapeute qui suivez des enfants, vous devez découvrir ces 150 activités"),
('45',"Venez apprendre cette activité simple pour aider l'enfant à montrer quel instrument il a entendu")]
def go(a):
    i,(b,h)=a; s=f'out/{b}.mp4'; d=float(subprocess.run([FP,'-v','error','-show_entries','format=duration','-of','csv=p=0',s],capture_output=True,text=True).stdout)
    o=f'{O}/MT{i:02d} - {h}.mp4'; k=int(8.75*8192/d-135)
    if os.path.getsize(s)<9.0e6: import shutil; shutil.copy(s,o)
    else:
        k=min(k,2600)
        for p in (1,2): subprocess.run([FF,'-v','error','-y','-i',s,'-c:v','libx264','-threads','4','-preset','slow','-b:v',f'{k}k','-pass',str(p),'-passlogfile',f'chk/pq{i}','-pix_fmt','yuv420p']+(['-an','-f','null','/dev/null'] if p==1 else ['-c:a','aac','-b:a','128k','-movflags','+faststart',o]),check=True)
    return f'MT{i:02d} {d:.1f}s {os.path.getsize(o)/1e6:.2f} MB'
a,z=int(sys.argv[1]),int(sys.argv[2])
with ThreadPoolExecutor(2) as e:
    for r in e.map(go,list(enumerate(N,1))[a:z]): print(r,flush=True)
