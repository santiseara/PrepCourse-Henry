import sys,os,subprocess,glob,hashlib,shutil
A=os.path.expanduser('~/Desktop/Vidas Pasadas/noruego/anuncios/'); S=os.path.expanduser('~/PrepCourse-Henry/.subida/vp-no-1221/ads/'); os.makedirs(S,exist_ok=True)
for n in sys.argv[1:]:
    o=glob.glob(f'{A}VP-NO-{n}*')[0]; d=S+os.path.basename(o)
    if os.path.getsize(o)<9.3e6: shutil.copy2(o,d)
    else:
        L=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o])); br=min(2600,int(9.2*8192/L-100)); lg=f'/tmp/nop_{n}'
        b=['ffmpeg','-v','error','-y','-threads','3','-i',o,'-c:v','libx264','-preset','medium','-b:v',f'{br}k','-pix_fmt','yuv420p','-passlogfile',lg]
        subprocess.run(b+['-pass','1','-an','-f','null','/dev/null'],check=True); subprocess.run(b+['-pass','2','-c:a','aac','-b:a','96k','-movflags','+faststart',d],check=True)
    print(os.path.getsize(d),hashlib.sha256(open(d,'rb').read()).hexdigest(),d,flush=True)
