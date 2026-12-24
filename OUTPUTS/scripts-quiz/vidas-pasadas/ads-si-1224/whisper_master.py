# Whisper del master UA por tramo (W0-W8 en paralelo, 1 hilo c/u) y se corre por mapa_tramos.json. faster_whisper small, cs.
# (medium entero tardaba horas con la máquina cargada; el texto de los subs sale del guion, de whisper sólo se usan los tiempos)
import json, os, subprocess, sys
P=os.path.dirname(os.path.abspath(__file__)); os.chdir(P); FF=os.path.expanduser("~/bin/ffmpeg")
if len(sys.argv)>1:   # hijo: un tramo
    k=sys.argv[1]; from faster_whisper import WhisperModel
    subprocess.run([FF,"-v","error","-y","-i",f"tr/{k}c.wav","-ac","1","-ar","16000",f"tr/{k}16.wav"],check=True)
    m=WhisperModel(os.environ.get("WM","small"),device="cpu",compute_type="int8",cpu_threads=1)
    segs,_=m.transcribe(f"tr/{k}16.wav",language="sl",word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
    w=[[x.word.strip(),round(x.start,3),round(x.end,3)] for s in segs for x in s.words]
    json.dump(w,open(f"tr/{k}.words.json","w"),ensure_ascii=False); print(k,len(w),flush=True); sys.exit()
subprocess.run([FF,"-v","error","-y","-i","master_voz.wav","-ac","1","-ar","16000","master16k.wav"],check=True)
M=json.load(open("mapa_tramos.json"))
from concurrent.futures import ThreadPoolExecutor
def cor(k): return subprocess.run([sys.executable,os.path.abspath(__file__),k]).returncode
assert all(r==0 for r in ThreadPoolExecutor(3).map(cor,[k for k in sorted(M) if not os.path.exists(f"tr/{k}.words.json")]))
w=[]
for k in sorted(M):
    w+=[[a,round(b+M[k],3),round(c+M[k],3)] for a,b,c in json.load(open(f"tr/{k}.words.json"))]
json.dump(w,open("words_master.json","w"),ensure_ascii=False); print("palabras",len(w))
