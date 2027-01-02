# oye.py L k t0 t1 : re-transcribe un tramo dudoso con otra configuracion
import sys,os
from faster_whisper import WhisperModel
from faster_whisper.audio import decode_audio
L,k,a,b=sys.argv[1:];x=decode_audio(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller/voz/b{k}.wav'))[int(float(a)*16000):int(float(b)*16000)]
s,_=WhisperModel('small',compute_type='int8',cpu_threads=3).transcribe(x,language=L,beam_size=5,condition_on_previous_text=False);print(k,a,' '.join(q.text for q in s))
