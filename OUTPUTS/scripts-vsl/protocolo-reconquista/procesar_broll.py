import os, subprocess
BUENOS = {'t003':(0.3,3.0),'t007':(0.2,2.9),'t010':(0.1,1.4),'t011':(0.2,1.9),'t014':(0.3,3.6),
          't017':(1.0,3.2),'t018':(0.3,2.6),'t038':(0.2,2.1),'t054':(0.3,3.0),'t070':(0.5,3.4),
          't088':(0.2,2.1),'t111':(0.2,1.6),'t112':(0.1,1.3),'t119':(5.6,2.5),'t121':(1.0,3.2),
          't126':(0.4,3.4),'t165':(0.2,1.9),'t170':(0.6,3.4)}
D = os.path.expanduser('~/Desktop/protocolo-de-la-reconquista/vsl/broll')
FC=("[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.55:5:5:0.0,eq=saturation=1.05[v];"
    "[v]split=2[a][b];"
    "[b]crop=1080:860:0:1060,boxblur=44:3,eq=brightness=-0.45[bb];"
    "[1:v]format=gray,scale=1080:860[m];"
    "[bb][m]alphamerge[bl];"
    "[a][bl]overlay=0:1060:format=auto[o]")
for k,(ss,d) in BUENOS.items():
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'clips/{k}.mp4',
        '-ss',f'{ss:.2f}','-t',f'{d:.2f}','-i','mask_banda.png','-filter_complex',FC,'-map','[o]','-an',
        '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',f'{D}/{k}.mp4'], check=True)
# cerebro rosa y silueta: seek PRECISO (-ss despues de -i), si no cae en el keyframe anterior
for k,(t,d,extra) in {'cerebro1':(143.4,2.9,None),'silueta':(228.3,2.6,None)}.items():
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i','original.mp4','-ss',str(t),'-t',str(d),
        '-i','mask_banda.png','-filter_complex',FC,'-map','[o]','-an',
        '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',f'{D}/{k}.mp4'], check=True)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{D}/cerebro1.mp4',
    '-vf','hue=h=152:s=1.12,eq=contrast=1.06','-c:v','libx264','-crf','18','-preset','veryfast',
    '-pix_fmt','yuv420p',f'{D}/cerebro2.mp4'], check=True)
print('listos', len(BUENOS)+3)
