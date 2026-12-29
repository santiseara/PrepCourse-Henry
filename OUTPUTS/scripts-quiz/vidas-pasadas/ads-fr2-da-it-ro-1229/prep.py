# prep.py L_BLOQUE... : corta cada toma en unidades (por el guion), saca silencios y acelera. Sale unid/<L>_<u>.wav
import sys,json,difflib,subprocess,wave,numpy as np
from guiones import G,VOZ
from chk import n
SR=48000
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
def save(p,x):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le',p],input=x.astype(np.float32).tobytes(),check=True)
def voz(x,db=-40):
    h=SR//100; e=np.array([np.sqrt(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)]); ref=np.percentile(e,95); return e>ref*10**((db+10)/20)
def apretar(x,mx=.26):
    v=voz(x); h=SR//100; idx=np.where(v)[0]; a,b=max(0,idx[0]-4),min(len(v),idx[-1]+10); out=[];i=a
    while i<b:
        j=i
        while j<b and v[j]==v[i]: j+=1
        if v[i] or j-i<=mx*100: out.append(x[i*h:j*h])
        else:
            k=int(mx*50)*h; s1=x[i*h:i*h+k].copy(); s2=x[j*h-k:j*h].copy(); f=min(480,k); r=np.linspace(0,1,f); s2[:f]=s2[:f]*r+x[i*h+k:i*h+k+f]*(1-r); out+= [s1,s2]
        i=j
    return np.concatenate(out)
def tempo(x,f):
    if f==1: return x
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={f}:formant=preserved','-f','f32le','-'],input=x.tobytes(),capture_output=True)
    if r.returncode: r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={f}','-f','f32le','-'],input=x.tobytes(),capture_output=True)
    return np.frombuffer(r.stdout,np.float32).copy()
if __name__=='__main__':
    F=float(sys.argv[1])
    for k in sys.argv[2:]:
        L,b=k.split('_'); us=VOZ[b][1]; x=load(f'voz/web/{k}.wav'); w=json.load(open(f'voz/t/{k}.json'))
        T=[];U=[]
        for u in us:
            for p in G[L][u].split(): T.append(n(p));U.append(u)
        c=[n(q[2]) for q in w]; m={}
        for a,bb,s in difflib.SequenceMatcher(None,T,c,autojunk=False).get_matching_blocks():
            for i in range(s): m[a+i]=bb+i
        v=voz(x); cortes=[0.]
        for q in range(1,len(us)):
            i0=U.index(us[q]); ant=max(i for i in m if i<i0); pos=min(i for i in m if i>=i0)
            a=w[m[ant]][0]; z=w[m[pos]][1]; a=int(a*100); z=int(z*100)
            best=(0,(a+z)//2); i=a
            while i<z:
                j=i
                while j<z and not v[j]: j+=1
                if j-i>best[0]: best=(j-i,(i+j)//2)
                i=max(j,i+1)
            cortes.append(best[1]/100)
            if best[0]<15: print('  ojo pausa corta',k,us[q],best)
        cortes.append(len(x)/SR)
        for q,u in enumerate(us):
            y=tempo(apretar(x[int(cortes[q]*SR):int(cortes[q+1]*SR)]),F); y=y/np.abs(y).max()*.89; save(f'unid/{L}_{u}.wav',y); print(k,u,f'{len(y)/SR:.2f}',end=' | ')
        print()
