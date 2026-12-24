# un solo proceso, un solo modelo: deja build/aNN/palabras.json para montar_sl.py (mismo código de alineado)
import sys,os,time,faster_whisper
_M=faster_whisper.WhisperModel; mod=_M('medium',device='cpu',compute_type='int8',cpu_threads=4)
faster_whisper.WhisperModel=lambda *a,**k:mod
src=open('montar_sl.py').read(); src=src[:src.index('def occ(word, k):')]
for n in sys.argv[1:]:
    t=time.time(); 
    while not os.path.exists(f'heygen/a{int(n):02d}_cortes.json'): time.sleep(1)
    sys.argv=['montar_sl.py',n]
    try: exec(compile(src,os.path.abspath('montar_sl.py'),'exec'),{'__name__':'x','__file__':os.path.abspath('montar_sl.py')}); print('OK',n,round(time.time()-t),'s',flush=True)
    except Exception as e: print('ERROR',n,repr(e),flush=True); open(f'build/a{int(n):02d}/error','w').write(repr(e))
