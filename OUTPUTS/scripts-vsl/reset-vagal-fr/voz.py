# voz.py k... : whisper vs guion + tiempos por palabra
import json,re,difflib,sys
from faster_whisper import WhisperModel
M=WhisperModel('small',compute_type='int8',cpu_threads=3);N=lambda s:re.findall(r'\w+',s.lower().replace('œ','oe'))
for k in sys.argv[1:]:
    g=N(open(f'voz/txt/{k}.txt').read());sg,inf=M.transcribe(f'voz/{k}.wav',language='fr',word_timestamps=True,beam_size=1,condition_on_previous_text=False);W=[[x.word.strip(),x.start,x.end] for s in sg for x in s.words]
    h=[z for w in W for z in N(w[0])];r=difflib.SequenceMatcher(None,''.join(g),''.join(h),autojunk=False).ratio();gap=max((round(b[1]-a[2],1),round(a[2],1)) for a,b in zip(W,W[1:]))
    print(k,round(inf.duration,1),'parecido',round(r*100,1),'silencio',gap,'ppm',round(len(g)/inf.duration*60),flush=True)
    for t,a,b,c,d in difflib.SequenceMatcher(None,g,h,autojunk=False).get_opcodes():
        if t!='equal': print('   ',' '.join(g[a:b])[:80],'->',' '.join(h[c:d])[:80])
    json.dump(W,open(f'voz/{k}.json','w'),ensure_ascii=False)
