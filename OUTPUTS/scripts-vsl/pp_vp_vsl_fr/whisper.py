import json,subprocess,sys
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
for k in sys.argv[1:]:
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'../voz/{k}_master.wav','-ar','16000','-ac','1',f'{k}_16k.wav'],check=True)
    segs,_=m.transcribe(f"{k}_16k.wav",language="fr",word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
    w=[[x.word.strip(),round(x.start,3),round(x.end,3)] for s in segs for x in s.words]
    json.dump(w,open(f"{k}_whisper.json","w"),ensure_ascii=False); print(k,len(w),flush=True)
