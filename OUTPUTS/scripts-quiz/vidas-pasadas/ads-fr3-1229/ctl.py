import subprocess,re,sys
from concurrent.futures import ThreadPoolExecutor as P
def f(v):
    p=f'b/F{v}.mp4'; r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-vf','blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.0005:d=0.5','-af','silencedetect=n=-38dB:d=0.5,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    g=lambda x:re.findall(x,r); q=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.replace('\n',' ')
    I=g(r'I:\s+(-?[\d.]+) LUFS')[-1]; pk=g(r'Peak:\s+(-?[\d.]+)')[-1]; a,b,d=g(r'silence_start: ([\d.]+)'),g(r'black_start:([\d.]+)'),g(r'freeze_start: ([\d.]+)')
    return f'{v} {q} | I {I} pico {pk} | silencio {a} negro {b} congelado {d}'
with P(3) as x: print('\n'.join(x.map(f,('01','02','03','04','05'))))
