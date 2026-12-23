# control: transcribe 3 ventanas del MP4 final y compara con los subtítulos a esa hora
import json,subprocess,os; from faster_whisper import WhisperModel
S=json.load(open('t.json'))['subs']; m=WhisperModel('base',compute_type='int8',cpu_threads=4)
for a in (60,168,268):
    subprocess.run([os.path.expanduser('~/bin/ffmpeg'),'-v','error','-y','-ss',str(a),'-t','14','-i','../../vsl/VSL-carta-canalizada-AR.mp4','-ar','16000','-ac','1','c.wav'])
    s,_=m.transcribe('c.wav',language='es')
    print('AUDIO',[(round(x.start+a,1),x.text) for x in s]); print('SUBS ',[(round(x[0],1),x[2]) for x in S if a<=x[0]<a+14])
