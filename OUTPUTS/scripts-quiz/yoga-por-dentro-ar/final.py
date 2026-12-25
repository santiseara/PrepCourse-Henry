import sys,glob,subprocess,os,json,re,difflib,unicodedata
FF=os.path.expanduser('~/bin/ffmpeg'); N=lambda s:re.findall(r'\w+',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
from faster_whisper import WhisperModel
M=WhisperModel('small',compute_type='int8',cpu_threads=3); G=json.load(open('guiones.json'))
for n in map(int,sys.argv[1:]):
    f=glob.glob(f'../anuncios/YD{n:02d} *.mp4')[0]
    e=subprocess.run([FF,'-hide_banner','-i',f,'-vf','freezedetect=n=0.0003:d=1.2,blackdetect=d=0.1','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-[\d.]+) LUFS',e)[-1]; V=re.search(r'Duration: ([\d:.]+).*?(\d{3,4}x\d{3,4})',e,re.S)
    a=N(' '.join(s.text for s in M.transcribe(f,language='es')[0])); b=N(G[str(n)]); r=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
    print(n,V[1],V[2],'LUFS',I,'congelados',re.findall(r'freeze_start: ([\d.]+)',e),'negro',e.count('black_start'),'texto',round(r,2),round(os.path.getsize(f)/1048576,2),'MiB',flush=True)
