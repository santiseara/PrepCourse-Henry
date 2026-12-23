# mueve de ~/Downloads los jahgNN.mp4 bajados de la web de HeyGen, comprobando que duren lo mismo que su audio
import os,sys,subprocess as s,shutil
D=lambda f:float(s.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout or 0)
n=int(sys.argv[1]); o=os.path.expanduser(f'~/Downloads/jahg{n:02d}.mp4'); d=f'heygen/a{n:02d}.mp4'
A=os.path.expanduser(f'~/PrepCourse-Henry/OUTPUTS/scripts-quiz/retrato-amor/ads-ja-1223/JA{n:02d}.mp3')
if os.path.exists(o):
    a,b=D(o),D(A)
    if abs(a-b)<2.5: shutil.move(o,d); print('OK',n,a,b)
    else: print('DURACION DISTINTA',n,a,b)
