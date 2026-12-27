# comprime.py aA ... : deja en 1,0 s todo silencio más largo (Gemini 2.5 pone pausas de 3-6 s) y transcribe para controlar contra el texto
import sys,re,subprocess,os,wave,json,difflib,unicodedata
import numpy as np
A=os.path.dirname(os.path.abspath(__file__))+'/audio/'; FF=os.path.expanduser('~/bin/ffmpeg'); SR=24000
Q=json.load(open(A+'../../cola.json')); N=lambda t:re.sub(r'[\W_]','',unicodedata.normalize('NFKC',t))
for k in sys.argv[1:]:
    f=A+k+'.wav'; raw=A+k+'_crudo.wav'
    if not os.path.exists(raw): os.rename(f,raw)
    w=wave.open(raw); assert w.getframerate()==SR; B=np.frombuffer(w.readframes(w.getnframes()),np.int16)
    lg=subprocess.run([FF,'-hide_banner','-i',raw,'-af','silencedetect=noise=-40dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall(r'silence_start: ([-\d.]+)',lg)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',lg)]
    out=[];c=0
    for a,b in zip(ss,se):
        if b-a>1.0: i=int((max(a,0)+.5)*SR); j=int((b-.5)*SR); out.append(B[c:i]); c=j
    out.append(B[c:]); M=np.concatenate(out); o=wave.open(f,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(M.tobytes()); o.close()
    print(k,'crudo',round(len(B)/SR),'comprimido',round(len(M)/SR),flush=True)
    from faster_whisper import WhisperModel
    m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
    s,_=m.transcribe(f,language='ko',beam_size=2,word_timestamps=True,condition_on_previous_text=False)
    W=[[x.word.strip(),float(x.start),float(x.end)] for y in s for x in y.words]; json.dump(W,open(A+k+'.words.json','w'),ensure_ascii=False)
    a,b=N(Q[k]),N(''.join(x[0] for x in W)); S=difflib.SequenceMatcher(None,a,b,autojunk=False); print('%.3f'%S.ratio(),len(a),len(b),[(o,a[p:q],b[r:u]) for o,p,q,r,u in S.get_opcodes() if o!='equal' and max(q-p,u-r)>2],flush=True)
