"""copia el anuncio a anuncios/ con el nombre del hook y arma la version de Drive (<9 MB). python3 final.py PM04 ..."""
import json,os,shutil,subprocess,sys
W=os.path.dirname(os.path.abspath(__file__))+'/';A=W+'../anuncios/';D=os.path.expanduser('~/PrepCourse-Henry/.subida/pilates-maria/');os.makedirs(A,exist_ok=True);os.makedirs(D,exist_ok=True)
N=json.load(open(W+'nombres.json'))
for k in sys.argv[1:]:
    n=f'{k} - {N[k]}'
    if len(n)>150: n=n[:150].rsplit(' ',1)[0]+'…'
    n+='.mp4';shutil.copy2(W+f'out/{k}.mp4',A+n)
    q=subprocess.run(['ffmpeg','-hide_banner','-i',A+n],capture_output=True,text=True).stderr;h,m,s=q.split('Duration: ')[1].split(',')[0].split(':');T=int(h)*3600+int(m)*60+float(s)
    b=int(8.6*8*1024*1024/T/1000-96);b=min(b,1800)
    subprocess.run(['nice','-n','5','ffmpeg','-y','-v','error','-i',A+n,'-c:v','libx264','-preset','fast','-threads','3','-b:v',f'{b}k','-maxrate',f'{int(b*1.6)}k','-bufsize',f'{b*3}k','-c:a','aac','-b:a','96k','-movflags','+faststart',D+n],check=True)
    print(k,round(T,1),'s',round(os.path.getsize(D+n)/1048576,2),'MB',flush=True)
