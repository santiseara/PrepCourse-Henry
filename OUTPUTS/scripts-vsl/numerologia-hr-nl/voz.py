# verifica bloques: voz.py L k... (texto vs whisper) y guarda tiempos por palabra
import wave,json,re,difflib,sys,os,unicodedata
from faster_whisper import WhisperModel
L=sys.argv[1];os.chdir(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller'))
M=WhisperModel('medium' if L in('da','hr') else 'small',compute_type='int8',cpu_threads=4);N=lambda s:re.findall(r'\w+',s.lower().replace('œ','oe'))
for k in sys.argv[2:]:
    g=N(open(f'voz/txt/{k}.txt').read());sg,inf=M.transcribe(f'voz/b{k}.wav',language=L,word_timestamps=True,beam_size=1,condition_on_previous_text=False);W=[[x.word.strip(),x.start,x.end] for s in sg for x in s.words]
    h=[z for w in W for z in N(w[0])];r=difflib.SequenceMatcher(None,''.join(g),''.join(h),autojunk=False).ratio()
    gap=max((round(b[1]-a[2],1),round(a[2],1)) for a,b in zip(W,W[1:]))
    print(L,k,round(inf.duration,1),'parecido',round(r*100,1),'silencio',gap,'ppm',round(len(g)/inf.duration*60),'fin',' '.join(w[0] for w in W[-5:]),'| ini',' '.join(w[0] for w in W[:6]),flush=True)
    # texto inventado: avisa inserciones/faltantes y recorta la cola
    own=[i for i,w in enumerate(W) for z in N(w[0])];op=difflib.SequenceMatcher(None,g,h,autojunk=False).get_opcodes()
    for t,a,b,c,d in op:
        if t!='equal' and abs((b-a)-(d-c))>3: print('   OJO',t,'guion:',' '.join(g[a:b])[:120],'| dicho:',' '.join(h[c:d])[:120])
    if op[-1][0]=='insert' and op[-1][4]-op[-1][3]>3:
        q=own[op[-1][3]];t1=(W[q-1][2]+W[q][1])/2;W=W[:q];w=wave.open(f'voz/b{k}.wav');sr=w.getframerate();x=w.readframes(int(t1*sr));w.close();os.rename(f'voz/b{k}.wav',f'voz/orig_b{k}.wav')
        o=wave.open(f'voz/b{k}.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes(x);o.close();print('   cola recortada en',round(t1,1))
    json.dump(W,open(f'voz/b{k}.json','w'),ensure_ascii=False)
