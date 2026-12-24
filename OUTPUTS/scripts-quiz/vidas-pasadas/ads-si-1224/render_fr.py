# CZ: sin setpts=N/25/TB al pegar: cuando cambian las etiquetas de color entre clips (bt709 / sin etiqueta) el filtro se reconfigura, N vuelve a 0 y se perdían cuadros (18513 de 18773).
# Renderiza timeline2.json en cuadros exactos, pega, mete la voz del master y quema los subtitulos.
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
P=os.path.dirname(os.path.abspath(__file__)); V=os.path.dirname(P); ES=os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/vsl'); FF=os.path.expanduser('~/bin/ffmpeg')
A=[x for x in sys.argv[1:] if not x.startswith('--')]
W=A[0] if A else os.path.expanduser('~/Desktop/Vidas Pasadas/esloveno/.taller/vsl/render')   # disco local
os.makedirs(f'{W}/clips',exist_ok=True)
F=25; plan=json.load(open(f'{P}/timeline_fr.json'))
ENC=['-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','25']
BLUR="split[a][b];[b]crop=720:120:0:970,gblur=sigma=18[bl];[a][bl]overlay=0:970"
def cmd(i,p):
    n=p['f1']-p['f0']; out=f'{W}/clips/{i:04d}.mp4'
    if p['t']=='av':
        return [FF,'-y','-v','error','-ss',f"{p['f0']/F:.3f}",'-i',f'{P}/avatar_fr.mp4','-vf','setsar=1','-frames:v',str(n)]+ENC+[out]
    if p['t']=='el':
        vf=f"setpts=(PTS-STARTPTS)/{p['vel']},fps=25,crop=308:548:48:0,scale=720:1280:flags=lanczos,unsharp=5:5:0.5,setsar=1"   # encuadre por arriba de su subtitulo: queda fuera de cuadro
        return [FF,'-y','-v','error','-ss',f"{p['ini']:.3f}",'-i',f'{ES}/vsl-ellos-720.mp4','-filter_complex',vf,'-frames:v',str(n)]+ENC+[out]
    if p['t']=='pl':
        z=f"zoompan=z='min(zoom+0.00022,1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=25"
        return [FF,'-y','-v','error','-i',f"{V}/placas/{p['asset']}.png",'-vf',f'scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,{z},setsar=1','-frames:v',str(n)]+ENC+[out]
    if p['t']=='im':
        z=["zoompan=z='if(lte(zoom,1.0),1.14,max(1.001,zoom-0.00035))'","zoompan=z='min(zoom+0.0005,1.14)'","zoompan=z='1.10':x='(iw-iw/zoom)*(on/%d)'"%n][i%3]
        if 'x=' not in z: z+=":x='iw/2-(iw/zoom/2)'"
        z+=f":y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=25"
        return [FF,'-y','-v','error','-i',f"{ES}/broll/{p['asset']}.png",'-vf',f'scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,{z},setsar=1','-frames:v',str(n)]+ENC+[out]
def frames(path):
    r=subprocess.run([FF,'-v','error','-i',path,'-map','0:v','-c','copy','-f','null','-'],capture_output=True,text=True)
    r=subprocess.run([os.path.expanduser('~/bin/ffmpeg'),'-hide_banner','-i',path,'-map','0:v','-c','copy','-f','null','-'],capture_output=True,text=True).stderr
    import re; m=re.findall(r'frame=\s*(\d+)',r); return int(m[-1]) if m else 0
def hacer(ip):
    i,p=ip; out=f'{W}/clips/{i:04d}.mp4'; n=p['f1']-p['f0']
    if os.path.exists(out) and frames(out)==n: return None
    r=subprocess.run(cmd(i,p),capture_output=True,text=True)
    k=frames(out)
    return None if k==n else (i,p['t'],n,k,r.stderr[-300:])
with ThreadPoolExecutor(4) as ex: mal=[x for x in ex.map(hacer,enumerate(plan)) if x]
if mal:
    for m in mal: print('MAL',m)
    sys.exit(1)
print('clips ok',len(plan))
open(f'{W}/lista.txt','w').write(''.join(f"file '{W}/clips/{i:04d}.mp4'\n" for i in range(len(plan))))
with open(f'{W}/todo.h264','wb') as o:
    for i in range(len(plan)):
        o.write(subprocess.run([FF,'-v','error','-i',f'{W}/clips/{i:04d}.mp4','-map','0:v','-c','copy','-bsf:v','h264_mp4toannexb','-f','h264','-'],capture_output=True,check=True).stdout)
        os.remove(f'{W}/clips/{i:04d}.mp4')   # disco justo
subprocess.run([FF,'-y','-v','error','-r','25','-i',f'{W}/todo.h264','-r','25','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'{W}/mudo.mp4'],check=True)
NF=plan[-1]['f1']; k=frames(f'{W}/mudo.mp4'); print('cuadros mudo',k,'esperados',NF)
assert k==NF
os.remove(f'{W}/todo.h264')
subprocess.run([FF,'-y','-v','error','-i',f'{W}/mudo.mp4','-i',f'{P}/master_voz.wav','-map','0:v','-map','1:a',
   '-vf',f"ass={P}/subs.ass:fontsdir={os.path.expanduser('~/Library/Fonts')}",
   '-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{W}/VSL-TVOJE-PRETEKLO-ZIVLJENJE.mp4'],check=True)
import shutil
if '--prueba' not in sys.argv:
    os.makedirs(os.path.expanduser('~/Desktop/Vidas Pasadas/esloveno/vsl'),exist_ok=True); shutil.move(f'{W}/VSL-TVOJE-PRETEKLO-ZIVLJENJE.mp4',os.path.expanduser('~/Desktop/Vidas Pasadas/esloveno/vsl/VSL-TVOJE-PRETEKLO-ZIVLJENJE.mp4'))
print('listo',f'{W}/VSL-TVOJE-PRETEKLO-ZIVLJENJE.mp4')
