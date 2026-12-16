# reparte el JSON bajado de AI Studio en wavs + control: duracion, silencios >2 s, whisper vs guion
import json,base64,sys,os,subprocess,re,difflib,unicodedata
D=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(sys.argv[1])); Q={q[0]:q[2] for q in json.load(open(D+'/cola.json'))}
for i in range(7): Q[f'a{i}']=open(f'{D}/producto/audio/a{i}.txt').read()
dest=lambda k: f'{D}/vsl/voz/web/{k}.wav' if k[0]=='w' else f'{D}/producto/audio/{k}.wav' if k[0]=='a' else f'{D}/ads/voz/web/{k}.wav'
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8')
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('ß','ss')).encode('ascii','ignore').decode())
for k,src in sorted(R.items()):
    f=dest(k); os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'wb').write(base64.b64decode(src.split(',',1)[1]))
    e=subprocess.run([os.path.expanduser('~/bin/ffmpeg'),'-hide_banner','-i',f,'-af','silencedetect=noise=-38dB:d=2','-f','null','-'],capture_output=True,text=True).stderr
    dur=re.search(r'Duration: ([\d:.]+)',e)[1]; sil=re.findall(r'silence_duration: ([\d.]+)',e)
    H=[w for s in m.transcribe(f,language='de',condition_on_previous_text=False)[0] for w in s.text.split()]; G=Q[k].split()
    a,b=[x for x in map(n,G) if x],[x for x in map(n,H) if x]; s=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(k,dur,'SIL' if sil else '',sil or '',round(s.ratio(),3),[(' '.join(a[i1:i2]),' '.join(b[j1:j2])) for o,i1,i2,j1,j2 in s.get_opcodes() if o!='equal'],flush=True)
