# Render del VSL: clips en cuadros exactos -> mudo.mp4 -> placas + subtítulos con PIL (palabra activa en caja amarilla) -> final.
import json,os,re,subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
P=os.path.dirname(os.path.abspath(__file__)); B=os.path.join(os.path.dirname(P),'broll'); FF=os.path.expanduser('~/bin/ffmpeg'); F=25
W=sys.argv[1]; modo=sys.argv[2] if len(sys.argv)>2 else 'todo'; os.makedirs(f'{W}/clips',exist_ok=True)
ID={}; [ID.update(json.load(open(f'{B}/{f}'))) for f in sorted(os.listdir(B)) if re.match(r'sel\d\.json',f)]
BR=json.load(open(f'{P}/broll.json')); R=json.load(open(f'{P}/timeline.json')); NF=R[-1]['f1']; D=json.load(open(f'{P}/palabras.json'))
ENC=['-an','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r','25']
# reencuadres del avatar: se alterna 1,00 / 1,12 / 1,06 al empezar una oración, cada 5-9 s
ini=[round(D['t'][i][0]*F) for i in range(1,len(D['t'])) if re.search(r'[.?!]"?$',D['palabras'][i-1])]
plan=[]; z=0; Z=[1.0,1.13,1.06,1.18]
for e in R:
    if e['t']=='br': plan.append(e); continue
    a=e['f0']
    while True:
        c=[x for x in ini if x>a+110 and x<e['f1']-60]; b=c[0]-2 if c else e['f1']
        plan.append(dict(f0=a,f1=b,t='av',z=Z[z%4])); z+=1
        if b==e['f1']: break
        a=b
assert all(plan[i]['f1']==plan[i+1]['f0'] for i in range(len(plan)-1)) and plan[-1]['f1']==NF
def cmd(i,p):
    n=p['f1']-p['f0']; out=f'{W}/clips/{i:04d}.mp4'
    if p['t']=='av':
        w,h=round(720*p['z']/2)*2,round(1280*p['z']/2)*2; return [FF,'-y','-v','error','-ss',f"{p['f0']/F:.3f}",'-i',f'{P}/avatar.mp4','-vf',f'scale={w}:{h}:flags=lanczos,crop=720:1280:{(w-720)//2}:{round((h-1280)*.26)},setsar=1','-frames:v',str(n)]+ENC+[out]
    b=BR[p['s']]
    if 'mock' in b: return [FF,'-y','-v','error','-i',f"{P}/{b['mock']}.png",'-vf',f"zoompan=z='min(1+on*0.0007,1.10)':x='iw/2-(iw/zoom/2)':y='ih*0.36-(ih/zoom*0.36)':d={n}:s=720x1280:fps=25,setsar=1",'-frames:v',str(n)]+ENC+[out]
    k=b.get('z',1); cx,cy=b.get('x',.5),b.get('y',.5); w,h=round(720*k/2)*2,round(1280*k/2)*2
    vf=f"setpts=(PTS-STARTPTS)/{b.get('v',1)},fps=25,scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280:(iw-720)*{cx}:(ih-1280)*{cy},setsar=1"
    return [FF,'-y','-v','error','-ss',str(b['t']),'-i',f"{B}/clips/{ID[b['c']]}.mp4",'-vf',vf,'-frames:v',str(n)]+ENC+[out]
def cuadros(p):
    m=re.findall(r'frame=\s*(\d+)',subprocess.run([FF,'-hide_banner','-i',p,'-map','0:v','-c','copy','-f','null','-'],capture_output=True,text=True).stderr); return int(m[-1]) if m else 0
def hacer(ip):
    i,p=ip; r=subprocess.run(cmd(i,p),capture_output=True,text=True); k=cuadros(f'{W}/clips/{i:04d}.mp4'); return None if k==p['f1']-p['f0'] else (i,p,k,r.stderr[-300:])
if modo in('todo','mudo'):
    with ThreadPoolExecutor(6) as ex: mal=[x for x in ex.map(hacer,enumerate(plan)) if x]
    if mal: print(*mal,sep='\n'); sys.exit(1)
    open(f'{W}/l.txt','w').write(''.join(f"file '{W}/clips/{i:04d}.mp4'\n" for i in range(len(plan)))); subprocess.run([FF,'-y','-v','error','-f','concat','-safe','0','-i',f'{W}/l.txt','-c','copy',f'{W}/mudo.mp4'],check=True)
    print('mudo',cuadros(f'{W}/mudo.mp4'),'esperado',NF,'· planos',len(plan),flush=True); assert cuadros(f'{W}/mudo.mp4')==NF
    # hoja de control del b-roll: 3 cuadros por plano
    if modo=='mudo':
        bs=[(i,p) for i,p in enumerate(plan) if p['t']=='br']; S=Image.new('RGB',(6*3*101,((len(bs)+5)//6)*200),(90,0,0)); d=ImageDraw.Draw(S); import io
        for j,(i,p) in enumerate(bs):
            n=p['f1']-p['f0']
            for q,fr in enumerate((1,n//2,n-2)):
                b=subprocess.run([FF,'-v','error','-i',f'{W}/clips/{i:04d}.mp4','-vf',f'select=eq(n\\,{fr}),scale=98:174','-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout; S.paste(Image.open(io.BytesIO(b)),(j%6*303+q*99,j//6*200+20))
            d.text((j%6*303+2,j//6*200+3),f"{p['s']} {p['f0']/F:.0f}s",fill='white',font=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Montserrat-SemiBold.ttf'),13))
        S.save(f'{P}/control_broll.jpg',quality=85); sys.exit()
# ---- capas
import placas
Q=[]
for a,b,(im,x,y) in placas.E: A=np.asarray(im).astype(np.float32); Q.append((round(a*F),min(NF,round(b*F)),A[...,:3],A[...,3:]/255,x,y))
orden=sorted(range(len(Q)),key=lambda i:Q[i][0]); Q=[Q[i] for i in orden]
cont=lambda i,lado:any(j!=i and Q[j][5]+Q[j][2].shape[0]==Q[i][5]+Q[i][2].shape[0] and Q[j][2].shape==Q[i][2].shape and (Q[j][1]==Q[i][0] if lado==0 else Q[j][0]==Q[i][1]) for j in range(len(Q)))
QF=[(0 if cont(i,0) else 5,0 if cont(i,1) else 4) for i in range(len(Q))]
SU=json.load(open(f'{P}/subs.json')); TF=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Montserrat-ExtraBold.ttf'),46); cache={}
def sub(k,act):
    if (k,act) in cache: return cache[k,act]
    ws=[w[0] for w in SU[k]['w']]; e=TF.getlength(' ')+3; L=[TF.getlength(w) for w in ws]; tot=sum(L)+e*(len(ws)-1); f=TF
    if tot>650: f=ImageFont.truetype(TF.path,int(46*650/tot)); e=f.getlength(' ')+3; L=[f.getlength(w) for w in ws]; tot=sum(L)+e*(len(ws)-1)
    im=Image.new('RGBA',(720,96),(0,0,0,0)); d=ImageDraw.Draw(im); x=(720-tot)/2
    for i,w in enumerate(ws):
        if i==act: d.rounded_rectangle((x-9,14,x+L[i]+9,82),12,fill=(255,200,61,255)); d.text((x,48),w,font=f,fill=(16,28,44,255),anchor='lm')
        else: d.text((x,48),w,font=f,fill='white',anchor='lm',stroke_width=5,stroke_fill=(0,0,0,235))
        x+=L[i]+e
    A=np.asarray(im).astype(np.float32); cache.clear(); cache[k,act]=(A[...,:3],A[...,3:]/255); return cache[k,act]
SY=912; AF=[None]*NF
for k,s in enumerate(SU):
    for fr in range(round(s['a']*F),min(NF,round(s['b']*F))): AF[fr]=(k,max([i for i,w in enumerate(s['w']) if round(w[1]*F)<=fr],default=0))
rango=(0,NF) if modo!='muestra' else None
out=f'{W}/final.mp4'
def fuente():
    for i in range(len(plan)):
        b=subprocess.run([FF,'-v','error','-i',f'{W}/clips/{i:04d}.mp4','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; n=plan[i]['f1']-plan[i]['f0']; assert len(b)==n*720*1280*3,(i,len(b)/(720*1280*3),n)
        for k in range(n): yield b[k*2764800:(k+1)*2764800]
src=fuente()
wr=subprocess.Popen([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','25','-i','-','-i',f'{P}/master_voz.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
def mez(I,C,A,x,y,o=1.0): h,w=C.shape[:2]; r=I[y:y+h,x:x+w]; a=A*o; r[:]=(r*(1-a)+C*a+.5).astype(np.uint8)
for fr in range(NF):
    I=np.frombuffer(next(src),np.uint8).reshape(1280,720,3).copy()
    for (a,b,C,A,x,y),(fi,fo) in zip(Q,QF):
        if a<=fr<b: o=min(1,(fr-a+1)/fi if fi else 1,(b-fr)/fo if fo else 1); mez(I,C,A,x,y+round((1-min(1,(fr-a+1)/fi if fi else 1))*18),o)
    if AF[fr]: mez(I,*sub(*AF[fr]),0,SY)
    wr.stdin.write(I.tobytes())
    if fr%2000==0: print(fr,flush=True)
wr.stdin.close(); wr.wait(); print('final',cuadros(out),'esperado',NF)
