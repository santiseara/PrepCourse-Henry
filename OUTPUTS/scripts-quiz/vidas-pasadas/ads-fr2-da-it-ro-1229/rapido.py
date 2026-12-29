# rapido.py L V... : el cuerpo se arma UNA vez por idioma; por video sólo se arma el gancho y se pega
import sys; L=sys.argv[1]; Vs=sys.argv[2:]; sys.argv=['x',L]
from montar import *
def quemar(us,tag):
    ini,T=pista(us); n=round(T*FPS); tramo(us,tag+'_m'); ass(us,ini,f'{B}/{tag}.ass')
    sh([FF,'-v','error','-y','-i',f'{B}/{tag}_m.mp4','-an','-vf',f'ass={B}/{tag}.ass:fontsdir={FONTS}','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-video_track_timescale','30000','-frames:v',str(n),f'{B}/{tag}_v.mp4'])
    o=[]
    for u in us: o+=[uwav(u),np.zeros(int(GAP*SR),np.float32)]
    y=np.concatenate(o); N=n*SR//FPS; y=np.concatenate([y,np.zeros(max(0,N-len(y)),np.float32)])[:N]; save(f'{B}/{tag}_a.wav',y)
if not os.path.exists(f'{B}/cuerpo_a.wav'): quemar(BODY,'cuerpo')
for V in Vs:
    quemar([u for u in SEQ[V] if u not in BODY],V+'g')
    open(f'{B}/{V}.txt','w').write(f"file '{V}g_v.mp4'\nfile 'cuerpo_v.mp4'\n"); save(f'{B}/{V}.wav',np.concatenate([load(f'{B}/{V}g_a.wav'),load(f'{B}/cuerpo_a.wav')]))
    sh([FF,'-v','error','-y','-f','concat','-safe','0','-i',f'{B}/{V}.txt','-i',f'{B}/{V}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aformat=sample_rates=48000:channel_layouts=stereo','-c:a','aac','-b:a','160k','-movflags','+faststart',f'{B}/{V}.mp4']); print(L,V,'ok',flush=True)
