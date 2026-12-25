import glob,subprocess,os,sys
FF=os.path.expanduser('~/bin/ffmpeg'); P=[]
for n in map(int,sys.argv[1:]):
    f=glob.glob(f'../anuncios/YD{n:02d} *'); f=f and f[0]
    if not f: print('falta',n); continue
    from plan import PLAN; import json,montar
    t=montar.tiempos(n,json.load(open(f'voz/T{n:02d}.json'))); D=json.load(open('dur.json'))[str(n)]; t2=t[1:]+[D]
    sel='+'.join(f'eq(n\\,{round((a+b)/2*25)})' for a,b in zip(t,t2)); k=len(t)
    P.append(subprocess.Popen([FF,'-y','-v','error','-i',f,'-vf',f"select='{sel}',scale=180:-1,tile=12x{-(-k//12)}",'-fps_mode','vfr','-frames:v','1','-q:v','4',f'build/v{n}.jpg']))
[p.wait() for p in P]
