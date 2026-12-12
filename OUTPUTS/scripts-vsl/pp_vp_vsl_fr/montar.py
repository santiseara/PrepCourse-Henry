# Monta un VSL de pospago FR: avatar HeyGen + b-roll por frase + tapa + placas de precio + subtitulos, con la voz master.
import json,os,re,subprocess,sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
k=sys.argv[1]
P=os.path.dirname(os.path.abspath(__file__)); VP=os.path.expanduser('~/Desktop/Vidas Pasadas')
FF=os.path.expanduser('~/bin/ffmpeg'); F=25
W=f'/private/tmp/claude-501/s/748696655480/scratchpad/vp/m_{k}'; os.makedirs(f'{W}/clips',exist_ok=True)
OUT=f'{VP}/frances/pospagos/vsl'; os.makedirs(OUT,exist_ok=True)
AV=f'{P}/av/{k}.mp4'; VOZ=f'{P}/../voz/{k}_master.wav'
TAPA={'up1':'Le Cahier de maître Salim','up2':'Le Compte des Tiens','up3':'La Coupure de Lignée','up4':'Élias, Chaque Jour'}[k]
PRE={'up1':('41,80 €','20,90 €'),'up2':('57,80 €','28,90 €'),'up3':('29,80 €','14,90 €'),'up4':('25,80 €','12,90 €')}[k]
d=json.load(open(f'{P}/{k}_palabras.json')); G=d['palabras']; T=d['t']
TXT=open(f'{P}/../guion/{k}.txt').read()
def widx(frase):
    c=TXT.index(frase); return len(TXT[:c].split())
def pcm(path,dur):
    r=subprocess.run([FF,'-v','error','-t',str(dur),'-i',path,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.float32)
# 1) desfase del avatar respecto de la voz
a=pcm(VOZ,20); b=pcm(AV,22); n=len(a)+len(b)
c=np.fft.irfft(np.fft.rfft(b,n)*np.conj(np.fft.rfft(a,n)),n); lag=int(np.argmax(c[:8000*3]))
OFF=lag/8000; print('desfase avatar',OFF)
DUR=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VOZ],capture_output=True,text=True).stdout)
NF=int(round(DUR*F))
# 2) momentos del precio
pi=[i for i,g in enumerate(G) if 'euro' in g]
t1=T[pi[0]-[1,2,3][0]][0]
# arranque del numero tachado: la palabra despues de "vaut"
iv=max(i for i in range(pi[0]) if G[i] in ('vaut','vaut,'))
t1=T[iv+1][0]; ip=max(i for i in range(pi[1]) if G[i].startswith('prix')); t2=T[ip+1][0]
print('tachado',t1,'precio',t2)
# 3) linea de tiempo
C=json.load(open(f'{P}/cues.json'))[k]
br=[]
for frase,asset in C:
    s=T[widx(frase)][0]-0.04; br.append([s,asset])
segs=[]
for j,(s,asset) in enumerate(br):
    e=s+(3.0 if asset=='tapa' else 2.4)
    if j+1<len(br): e=min(e,br[j+1][0]-0.6)
    e=min(e,t1-0.4)
    if s<2.4 or e-s<1.0: print('salteo',asset); continue
    segs.append((int(round(s*F)),int(round(e*F)),asset))
plan=[];cur=0
for f0,f1,asset in segs:
    if f0>cur: plan.append({'f0':cur,'f1':f0,'t':'av'})
    plan.append({'f0':f0,'f1':f1,'t':asset}); cur=f1
plan.append({'f0':cur,'f1':NF,'t':'av'})
json.dump(plan,open(f'{W}/plan.json','w'))
ENC=['-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','25','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def cmd(i,p):
    n=p['f1']-p['f0']; out=f'{W}/clips/{i:04d}.mp4'; t=p['t']
    if t=='av':
        return [FF,'-y','-v','error','-ss',f"{p['f0']/F+OFF:.3f}",'-i',AV,'-vf','scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1','-frames:v',str(n)]+ENC+[out]
    if t.startswith('b:'):
        z=["zoompan=z='if(lte(zoom,1.0),1.12,max(1.001,zoom-0.0006))'","zoompan=z='min(zoom+0.0007,1.12)'"][i%2]+f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=25"
        return [FF,'-y','-v','error','-i',f"{VP}/.taller/vsl/broll/{t[2:]}.png",'-vf',f'scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,{z},setsar=1','-frames:v',str(n)]+ENC+[out]
    if t.startswith('p:'):
        f=[x for x in os.listdir(f"{VP}/.taller/pospagos-ar/pdf/img/{t[2:].split('/')[0]}") if x.startswith(t.split('/')[1])][0]
        src=f"{VP}/.taller/pospagos-ar/pdf/img/{t[2:].split('/')[0]}/{f}"
        vf=f"scale=-2:1300,crop=720:1280:'(in_w-720)*(0.25+0.5*n/{n})':10,setsar=1"
        return [FF,'-y','-v','error','-loop','1','-i',src,'-vf',vf,'-frames:v',str(n)]+ENC+[out]
    if t=='tapa':
        src=f"{VP}/frances/producto/pospagos/tapa - {TAPA}.jpg"
        fc=(f"[0]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,gblur=sigma=30,eq=brightness=-0.25[bg];"
            f"[0]scale=560:-2[fg0];[fg0]scale='560*(1+0.06*n/{n})':-2:eval=frame[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-60:eval=frame,setsar=1")
        return [FF,'-y','-v','error','-loop','1','-i',src,'-filter_complex',fc,'-frames:v',str(n)]+ENC+[out]
def frames(path):
    r=subprocess.run([FF,'-hide_banner','-i',path,'-map','0:v','-c','copy','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'frame=\s*(\d+)',r); return int(m[-1]) if m else 0
def hacer(ip):
    i,p=ip; out=f'{W}/clips/{i:04d}.mp4'; n=p['f1']-p['f0']
    r=subprocess.run(cmd(i,p),capture_output=True,text=True); kk=frames(out)
    return None if kk==n else (i,p['t'],n,kk,r.stderr[-300:])
for f in os.listdir(f'{W}/clips'): os.remove(f'{W}/clips/{f}')
with ThreadPoolExecutor(6) as ex: mal=[x for x in ex.map(hacer,enumerate(plan)) if x]
if mal: print('MAL',mal); sys.exit(1)
open(f'{W}/lista.txt','w').write(''.join(f"file '{W}/clips/{i:04d}.mp4'\n" for i in range(len(plan))))
subprocess.run([FF,'-y','-v','error','-f','concat','-safe','0','-i',f'{W}/lista.txt','-c','copy',f'{W}/mudo.mp4'],check=True)
print('cuadros',frames(f'{W}/mudo.mp4'),'esperados',NF)
# 4) placas de precio
FN=os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf')
def placa(txt,col,tachar,path):
    im=Image.new('RGBA',(720,1280),(0,0,0,0)); dr=ImageDraw.Draw(im); f=ImageFont.truetype(FN,96)
    w=dr.textlength(txt,font=f); x=(720-w)/2; y=150
    dr.text((x+5,y+6),txt,font=f,fill=(0,0,0,235)); dr.text((x,y),txt,font=f,fill=col,stroke_width=3,stroke_fill=(0,0,0,255))
    if tachar:
        yy=y+62; dr.line([(x-10,yy+5),(x+w+10,yy+5)],fill=(0,0,0,220),width=12); dr.line([(x-10,yy),(x+w+10,yy)],fill=(235,40,40,255),width=11)
    im.save(path)
placa(PRE[0],(255,255,255,255),True,f'{W}/pl_tachado.png'); placa(PRE[1],(255,214,10,255),False,f'{W}/pl_precio.png')
# 5) subtitulos (mayusculas, blanco con borde, a ~75 % de la altura)
B=[];cur=[]
for i,g in enumerate(G):
    cur.append(i); txt=' '.join(G[x] for x in cur)
    if re.search(r'[.,;:?!…»)]$',g) or len(cur)>=4 or len(txt)>=20: B.append(cur); cur=[]
if cur: B.append(cur)
ts=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
ev=[]
for n_,blk in enumerate(B):
    s=T[blk[0]][0]; e=T[blk[-1]][1]+0.10
    if n_+1<len(B):
        s2=T[B[n_+1][0]][0]; e=s2 if s2-e<0.45 else min(e,s2)
    txt=' '.join(G[x] for x in blk).replace("'",'’').strip().upper()
    txt=re.sub(r'\s*([?!:;»])',r' \1',txt)
    ev.append(f"Dialogue: 0,{ts(s)},{ts(max(e,s+0.2))},S,,0,0,0,,{txt}")
H=("[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n"
   "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
   "Style: S,Montserrat ExtraBold,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,4,2,2,50,50,300,1\n\n[Events]\n"
   "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
open(f'{W}/subs.ass','w',encoding='utf-8').write(H+'\n'.join(ev)+'\n')
# 6) final
e2=min(t2+4.5,DUR)
fc=(f"[0:v][2:v]overlay=0:0:enable='between(t,{t1:.2f},{t2-0.05:.2f})'[a];[a][3:v]overlay=0:0:enable='between(t,{t2:.2f},{e2:.2f})'[b];"
    f"[b]ass={W}/subs.ass:fontsdir={os.path.expanduser('~/Library/Fonts')}[v]")
dst=f'{OUT}/VSL-{k.upper()}-FR.mp4'
subprocess.run([FF,'-y','-v','error','-i',f'{W}/mudo.mp4','-i',VOZ,'-loop','1','-i',f'{W}/pl_tachado.png','-loop','1','-i',f'{W}/pl_precio.png',
  '-filter_complex',fc,'-map','[v]','-map','1:a','-t',f'{DUR:.3f}','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',
  '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',dst],check=True)
json.dump({'tachado':round(t1,2),'precio':round(t2,2),'dur':round(DUR,2),'off':OFF},open(f'{W}/info.json','w'))
print('listo',dst)
