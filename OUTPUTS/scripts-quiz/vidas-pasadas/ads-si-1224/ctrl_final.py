import json,subprocess,os as _o; _o.chdir(_o.path.dirname(_o.path.abspath(__file__)))
import json,subprocess,os,re,sys,numpy as np,difflib,unicodedata
FF=os.path.expanduser('~/bin/ffmpeg');V=sys.argv[1];W=os.path.dirname(V)
print(subprocess.run([FF,'-hide_banner','-i',V],capture_output=True,text=True).stderr[-900:])
def vid(f,t,n): return np.frombuffer(subprocess.run([FF,'-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v',str(n),'-vf','crop=260:200:230:380,scale=65:50,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,50,65).astype(float)
T=json.load(open('timeline_fr.json'));M=json.load(open('avatar_mapa.json'));R=[]
av=[e for e in T if e['t']=='av' and e['f1']-e['f0']>50]
for e in av[::4]+[av[-1]]:
    m=[m for m in M if m['f0']<=e['f0'] and m['f1']>=e['f1']]
    if not m: print('sin ventana',e);continue
    m=m[0];a=vid(V,e['f0']/25+.4,24);b=vid(f"heygen_parte{m['parte']+1}.mp4",(m['pos']+e['f0']-m['f0'])/25+.8+.4-.4,44)
    c=[np.mean(abs(np.diff(a,axis=0)-np.diff(b[j:j+24],axis=0))) for j in range(20)];R.append((round(e['f0']/25),int(np.argmin(c))-10))
print('labios: (segundo, cuadros de desfase)',R)
def au(f): return np.frombuffer(subprocess.run([FF,'-v','error','-i',f,'-ac','1','-ar','4000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
a=au(V);b=au('master_voz.wav')
print('voz desfase ms',[(t,max(range(-600,601),key=lambda j:np.dot(b[t*4000:(t+4)*4000],a[t*4000+j:(t+4)*4000+j]))/4) for t in(10,200,400,600,int(len(b)/4000)-15)], 'dur',len(a)/4000,len(b)/4000)
from faster_whisper import WhisperModel
m=WhisperModel(_o.environ.get('WM','small'),device='cpu',compute_type='int8')   # WM=medium si la máquina está libre
nm=lambda t:re.sub(r'[^\w ]','',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('ł','l')) if unicodedata.category(c)!='Mn')).strip()
S=[x.split(',',9) for x in open('subs.ass',encoding='utf-8') if x.startswith('Dialogue')]
h=lambda t:sum(float(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
ok=0;n=0
for i in range(15,len(S)-4,60):
    t0=h(S[i][1]);t1=h(S[i+3][2]);subprocess.run([FF,'-v','error','-y','-ss',f'{t0:.2f}','-t',f'{t1-t0:.2f}','-i',V,'-ac','1','-ar','16000',W+'/c.wav'])
    o=nm(' '.join(s.text for s in m.transcribe(W+'/c.wav',language="sl")[0]));g=nm(' '.join(x[9].strip() for x in S[i:i+4]));r=difflib.SequenceMatcher(None,o,g).ratio();n+=1;ok+=r>.85
    if r<=.85: print(round(t0,1),round(r,2),'| SUB',g,'| OIDO',o)
print('subtitulos ok',ok,'de',n)
