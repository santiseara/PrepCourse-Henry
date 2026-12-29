# montar.py L V... : arma los videos (mismos cortes y b-roll que FR2). 720x1280, 30 fps, -14 LUFS
import sys,json,os,re,subprocess,numpy as np
from prep import load,save,SR
from guiones import G
FF='/Users/santiagoseara/bin/ffmpeg'; FONTS='/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-vsl/fonts'
FONTS='fonts'; W,H,FPS=720,1280,30; GAP=.12
KV={'DA':1.10,'IT':1.14,'RO':1.15}
L=sys.argv[1]; AL=json.load(open(f'al/{L}.json')); B=f'build/{L}'; os.makedirs(B,exist_ok=True); K=KV[L]
for u_,a_ in AL.items():
    if u_ not in('A2','A4'): a_['t0']=[x/K for x in a_['t0']]; a_['t1']=[x/K for x in a_['t1']]; a_['d']/=K
def uwav(u):
    p=f'unid/{L}_{u}_k.wav'
    if not os.path.exists(p):
        from prep import tempo
        y=tempo(load(f'unid/{L}_{u}.wav'),K); n=int(AL[u]['d']*SR); y=np.concatenate([y,np.zeros(max(0,n-len(y)),np.float32)])[:n]; save(p,y)
    return load(p)
VF=f'scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1'
IN=['-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-video_track_timescale','30000']
def sh(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: raise SystemExit(' '.join(c)+'\n'+r.stderr[-1500:])
BODY=['w1','m1','w2','m2','w3','m3','w4','m4','w5']
SEQ={'A1':['hA1']+BODY,'A3':['p','nac']+BODY,'A5':['hA5']+BODY,'B1':['hB1']+BODY,'B2':['hB2']+BODY,'B3':['hB3','nac']+BODY,'B4':['hB4']+BODY,'B5':['hB5','nac']+BODY}
# desfase HeyGen vs audio enviado (correlación al principio y al final)
def lag(X):
    f=f'hg/{X}.lag.json'
    if os.path.exists(f): return json.load(open(f))
    a=load(f'hg/{X}.mp4')[::6]; v=load(f'hg_in/{X}.wav')[::6]; r=8000; res=[]
    for s in (0.3,len(v)/r-6):
        i=int(s*r); q=v[i:i+4*r]; lo=max(0,i-r); z=a[lo:i+4*r+3*r]; n=len(z)+len(q); c=np.fft.irfft(np.fft.rfft(z,n)*np.conj(np.fft.rfft(q,n)),n)[:len(z)-len(q)+1]; res.append((lo+int(np.argmax(c))-i)/r)
    print(X,'desfase',res); assert abs(res[0]-res[1])<.03,res
    json.dump(res[0],open(f,'w')); return res[0]
def base(u):
    X,k=(f'{L}_W',u) if u[0] in 'hwn' else ('TODO_M',f'{L}_{u}') if u[0]=='m' else ('TODO_P',f'{L}_{u}')
    return f'hg/{X}.mp4', json.load(open(f'hg_in/{X}.json'))[k][0]+lag(X)
def at(u,word,which=0,end=False):
    g=AL[u]['g']; idx=[i for i,x in enumerate(g) if re.sub(r'[^\w\']','',x.lower())==word]
    i=idx[which]; return AL[u]['t1'][i] if end else AL[u]['t0'][i]
A={'DA':dict(age=('det',0),owl=('den',0),eagle=('den',1),wolf=('den',2),dyr=('og',0),aldrig=('aldrig',0),pens=('hun',0),work=('hun',1),which=('hvilket',0),no=('nej',0)),
   'IT':dict(age=('che',0),owl=('una',0),eagle=("un'altra",0),wolf=("un'altra",1),dyr=('e',0),aldrig=('aperta',0),pens=('è',0),work=('è',1),which=('qual',0),no=('no',0)),
   'RO':dict(age=('că',0),owl=('unul',0),eagle=('altul',0),wolf=('altul',1),dyr=('și',0),aldrig=('niciodată',0),pens=('sa',0),work=('sa',1),which=('care',0),no=('nu',0))}[L]
A={k:v for k,v in A.items()}
def an(u,k,**q): return at(u,*A[k],**q)
def anchors():
    if L=='RO':  # «S-a», «s-a»
        A['pens']=("sa",0)
    d1=AL['w1']['d'];d3=AL['w3']['d'];d4=AL['w4']['d']
    # (unidad, ini, fin, archivo, t en archivo, largo disponible)
    bo='limpio/body.mp4'; a2='limpio/A2.mp4'; o=-4.6
    return [('w1',an('w1','age'),an('w1','no')-.06,bo,5.63+o,3.2),
     ('w2',an('w2','owl'),an('w2','eagle'),a2,13.25,2.0),('w2',an('w2','eagle'),an('w2','wolf'),a2,19.85,2.0),('w2',an('w2','wolf'),an('w2','dyr'),bo,13.65+o,1.0),
     ('w3',0,an('w3','aldrig',end=True)-.3,bo,18.95+o,1.1),('w3',an('w3','pens'),an('w3','work'),a2,2.25,2.0),('w3',an('w3','work'),an('w3','which'),bo,21.85+o,1.8),
     ('w4',0,d4+GAP,bo,26.55+o,2.1)]
def pista(us):
    ini={};t=0
    for u in us: ini[u]=t; t+=AL[u]['d']+GAP
    return ini,t
def tramo(us,tag,ini0=0):
    """video mudo de las unidades us, con cortes en cuadros exactos"""
    ini,T=pista(us); BR=[b for b in anchors() if b[0] in us] if 'w1' in us else []; S=[]
    for u in us:
        f,tb=base(u); c=0; fin=AL[u]['d']+GAP
        for b in sorted([b for b in BR if b[0]==u],key=lambda b:b[1]):
            if b[1]-c>.05: S.append((ini[u]+c,f,tb+c*K,None))
            S.append((ini[u]+b[1],b[3],b[4],b[5])); c=b[2]
        if fin-c>.05: S.append((ini[u]+c,f,tb+c*K,None))
    fr=[round(s[0]*FPS) for s in S]+[round(T*FPS)]; L_=[]
    for i,(t,f,ts,disp) in enumerate(S):
        n=fr[i+1]-fr[i]; d=n/FPS; o=f'{B}/{tag}_{i:02d}.mp4'; k=1.0
        if disp and d>disp: k=d/disp
        vf=(f'setpts={k:.4f}*PTS,' if k>1 else f'setpts=PTS/{K},' if disp is None else '')+VF+f',tpad=stop_mode=clone:stop=30'
        sh([FF,'-v','error','-y','-threads','3','-ss',f'{max(0,ts):.3f}','-i',f,'-an','-vf',vf,'-frames:v',str(n),*IN,o]); L_.append(o)
        if k>1.45: print('  lento',tag,i,f'{k:.2f}')
    open(f'{B}/{tag}.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in L_))
    sh([FF,'-v','error','-y','-f','concat','-safe','0','-i',f'{B}/{tag}.txt','-c','copy',f'{B}/{tag}.mp4']); return T
def ass(us,ini,path,y=777):
    X=[]
    for u in us:
        a=AL[u]; X+= [(g,ini[u]+x,ini[u]+z,u) for g,x,z in zip(a['g'],a['t0'],a['t1'])]
    gr=[];cur=[]
    for i,x in enumerate(X):
        cur.append(i); tx=' '.join(X[j][0] for j in cur)
        if len(cur)==3 or len(tx)>=16 or re.search(r'[.?!:]$',x[0]) or i+1==len(X) or X[i+1][3]!=x[3] or len(tx+' '+X[i+1][0])>21: gr.append(cur);cur=[]
    tc=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'; q=lambda s:s.upper().strip('.,:;?!')
    o=['[Script Info]','ScriptType: v4.00+',f'PlayResX: {W}',f'PlayResY: {H}','WrapStyle: 2','','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
     'Style: S,Arial Black,47,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,4.6,0,5,20,20,0,1','','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for k,g in enumerate(gr):
        sig=X[gr[k+1][0]][1] if k+1<len(gr) else 1e9; fg=min(sig,X[g[-1]][2]+.45)
        for m,i in enumerate(g):
            a=X[i][1]; b=X[g[m+1]][1] if m+1<len(g) else fg
            if b-a<.02: continue
            o.append(f'Dialogue: 0,{tc(a)},{tc(b)},S,,0,0,0,,{{\\pos({W//2},{y})}}'+' '.join('{\\c&H00F0FF&}'+q(X[j][0])+'{\\c&HFFFFFF&}' if j==i else q(X[j][0]) for j in g))
    open(path,'w').write('\n'.join(o)+'\n')
def final(V,mudo,wav,T):
    out=f'{B}/{V}.mp4'
    sh([FF,'-v','error','-y','-i',mudo,'-i',wav,'-vf',f'ass={B}/{V}.ass:fontsdir={FONTS}','-map','0:v','-map','1:a','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aformat=sample_rates=48000:channel_layouts=stereo','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',f'{T:.3f}','-movflags','+faststart',out]); print(L,V,f'{T:.1f}s',flush=True)
if __name__=='__main__':
    for V in sys.argv[2:]:
        if V in('A2','A4'):
            y=load(f'unid/{L}_{V}.wav'); T=len(y)/SR+.25; lim={'A2':66.7,'A4':61.8}[V]
            if T>lim: # apenas más rápido para entrar en el b-roll original
                k=(T-.25)/(lim-.25); from prep import tempo; y=tempo(y,round(k,4)); a=AL[V]; a['t0']=[x/k for x in a['t0']]; a['t1']=[x/k for x in a['t1']]; T=len(y)/SR+.25; print(' tempo',V,f'{k:.3f}')
            save(f'{B}/{V}.wav',np.concatenate([y,np.zeros(int(.25*SR),np.float32)])); ass([V],{V:0},f'{B}/{V}.ass')
            sh([FF,'-v','error','-y','-i',f'limpio/{V}.mp4','-an','-vf',VF,'-t',f'{T:.3f}',*IN,f'{B}/{V}_m.mp4']); final(V,f'{B}/{V}_m.mp4',f'{B}/{V}.wav',T); continue
        us=SEQ[V]; ini,T=pista(us); tramo(us,V+'_m'); o=[]
        for u in us: o+=[uwav(u),np.zeros(int(GAP*SR),np.float32)]
        save(f'{B}/{V}.wav',np.concatenate(o)); ass(us,ini,f'{B}/{V}.ass'); final(V,f'{B}/{V}_m.mp4',f'{B}/{V}.wav',T)
