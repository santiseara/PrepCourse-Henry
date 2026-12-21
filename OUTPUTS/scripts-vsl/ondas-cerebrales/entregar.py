"""Uso: entregar.py OC01 ... -> nombre final en anuncios/, copia liviana y transcripción del MP4 final."""
import sys,os,subprocess,re,json
T=os.path.expanduser('~/Desktop/ondas-cerebrales/')
S=os.path.expanduser('~/PrepCourse-Henry/.subida/ondas-cerebrales-t1/');os.makedirs(S,exist_ok=True)
N={'OC01':"What's the best way to open your third eye. Meditating",
'OC02':"If your pineal gland is calcified, you have no idea what your mind is capable of. Manifestation, visions",
'OC03':"I started listening to this yesterday at two in the afternoon. By five, I was already seeing something in my head",
'OC04':"The CIA trained agents to activate the third eye and manifest anything. I'm going to show you how to do it before bed",
'OC05':"In 1954, they studied something about your brain and kept it hidden for decades. Listen to what they discovered",
'OC06':"This video is being deleted everywhere. You have to do this if you want to connect with something bigger than yourself",
'OC07':"Attention. A report from 1954 reveals something about your brain that almost nobody knows",
'OC08':"Look what happens when your brain hears two slightly different tones, one in each ear. Your head has two hemispheres",
'OC09':"Put your headphones on before you keep watching. If this video showed up for you today, it's not a coincidence",
'OC10':"I've been driving a cab for thirty years, and last year I started getting lost. One day, I couldn't remember the address"}
import shutil
for c in sys.argv[1:]:
    o=f'{T}.taller/ed/{c}.mp4'; n=f'{c} - {N[c]}.mp4'
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o]))
    vol=subprocess.run(['ffmpeg','-hide_banner','-i',o,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
    shutil.copy2(o,f'{T}anuncios/{n}')
    br=int(9.2*8192/d-100); br=min(br,2600); log=f'/tmp/oc2p_{c}'
    b=['ffmpeg','-v','error','-y','-threads','3','-i',o,'-c:v','libx264','-preset','slow','-b:v',f'{br}k','-pix_fmt','yuv420p','-passlogfile',log]
    subprocess.run(b+['-pass','1','-an','-f','null','/dev/null'],check=True)
    subprocess.run(b+['-pass','2','-c:a','aac','-b:a','96k','-movflags','+faststart',S+n],check=True)
    print(c,round(d,1),br,'kbps',round(os.path.getsize(S+n)/1e6,2),'MB',re.findall(r'(?:mean|max)_volume: \S+',vol),flush=True)
