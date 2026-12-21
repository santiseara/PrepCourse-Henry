"""Voz a -14,5 LUFS + cama con ducking suave; cambia solo el audio (video copiado) en anuncios/ y en la copia de Drive."""
import subprocess,numpy as np,soundfile as sf,re,glob,os,sys
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
R=48000;T=os.path.expanduser('~/Desktop/ondas-cerebrales/');S=os.path.expanduser('~/PrepCourse-Henry/.subida/ondas-cerebrales-t1/')
def lufs(p): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr)[-1])
C,_=sf.read(T+'musica/pista-original-096.wav',dtype='float32');C=sosfiltfilt(butter(2,60,'high',fs=R,output='sos'),C,axis=0)
C/=np.sqrt((C[15*R:80*R]**2).mean())
n=2*R;w=np.linspace(0,1,n)[:,None]**.5;L=C[12*R:]  # la vuelta entra donde la pista ya está en pleno
for c in sys.argv[1:]:
    src=f'{T}.taller/ed/{c}.mp4'
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]));N=int(d*R)
    v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N]
    t0=13.0 if c=='OC02' else 0;k=int(t0*R)
    tmp=f'{T}.taller/musica/{c}'
    sf.write(tmp+'_v.wav',v[k:],R);g=10**((-14.5-lufs(tmp+'_v.wav'))/20);v[k:]*=g
    if k: sf.write(tmp+'_i.wav',v[:k],R);v[:k]*=10**((-18-lufs(tmp+'_i.wav'))/20)
    b=C.copy()
    while len(b)<N-k: b=np.concatenate([b[:-n],b[-n:]*w[::-1]+L[:n]*w,L[n:]])
    b=b[:N-k]*10**(-26/20);f=int(.6*R);b[-f:]*=np.linspace(1,0,f)[:,None]
    e=np.abs(v[k:]).max(1);e=uniform_filter1d(maximum_filter1d(e[::48],220),200);duck=1-0.42*np.clip(e/.12,0,1);duck=np.interp(np.arange(N-k),np.arange(len(duck))*48,duck)
    b*=duck[:,None];x=v.copy();x[k:]+=b
    sf.write(tmp+'.wav',x,R,subtype='FLOAT')
    db=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9)
    lim=['-af','alimiter=limit=0.84:level=false:attack=3:release=60','-c:a','aac','-ar','48000']
    for dst,br in((glob.glob(f'{T}anuncios/{c} - *.mp4')[0],'160k'),(glob.glob(f'{S}{c} - *.mp4')[0],'96k')):
        o=tmp+'_tmp.mp4';vid=src if 'anuncios' in dst else dst
        subprocess.run(['ffmpeg','-v','error','-y','-i',vid,'-i',tmp+'.wav','-map','0:v','-map','1:a','-c:v','copy',*lim,'-b:a',br,'-movflags','+faststart',o],check=True);os.replace(o,dst)
    print(c,round(d,1),'s | total',lufs(dst),'LUFS | voz',round(db(v[k:]),1),'música',round(db(b),1),'|',round(os.path.getsize(dst)/1e6,2),'MB',flush=True)
