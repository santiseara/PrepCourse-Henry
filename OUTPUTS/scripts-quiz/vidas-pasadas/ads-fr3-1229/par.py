# foto -> plano con profundidad: fondo y sujeto se mueven distinto, luz de vela, polvo, grano. uso: par.py n dur dirx [cx cy]
import cv2,numpy as np,sys,subprocess,math
n,dur,dx=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); cv2.setNumThreads(2); W,H=720,1280
I=cv2.imread(f'par/{n}.png').astype(np.float32); O=cv2.imread(f'par/{n}_o.png',-1).astype(np.float32); a=O[...,3]/255; h,w=a.shape
a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),1.1)
s=8; m=(cv2.dilate(a,np.ones((25,25)))>.03).astype(np.uint8)*255
lo=cv2.inpaint(cv2.resize(I,(w//s,h//s),interpolation=cv2.INTER_AREA).astype(np.uint8),cv2.resize(m,(w//s,h//s),interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA); lo=cv2.GaussianBlur(cv2.resize(lo,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),7).astype(np.float32)
mm=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),7)[...,None]; mm=np.maximum(mm,cv2.dilate(a,np.ones((9,9)))[...,None]); B=I*(1-mm)+lo*mm
warm=np.clip((I[...,2]-I[...,0]-70)/110,0,1)*np.clip((I[...,2]-150)/90,0,1); warm=cv2.GaussianBlur(warm,(0,0),26); warm/=max(warm.max(),.01)
rng=np.random.default_rng(int(n)); D=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(5,20),rng.uniform(.7,2.2),rng.uniform(0,6)) for _ in range(34)]
G=[rng.standard_normal((H,W)).astype(np.float32)*3.2 for _ in range(6)]
def wp(X,sc,tx,ty): M=np.float32([[sc,0,W/2-w/2*sc+tx],[0,sc,H/2-h/2*sc+ty]]); return cv2.warpAffine(X,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
p=subprocess.Popen(['/Users/santiagoseara/bin/ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','30','-i','-','-threads','2','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'par/{n}.mp4'],stdin=subprocess.PIPE); N=round(dur*30)
for i in range(N):
    t=i/30; u=i/N; f=1+.05*math.sin(t*9.1)+.045*math.sin(t*14.7+1)+.03*math.sin(t*23)
    sb=1.03+.035*u; sf=1.045+.10*u; x=dx*(u-.5)
    fr=wp(B,sb,-x*10,0); A=np.clip(wp(a,sf,x*30,14*u),0,1)[...,None]; fr=fr*(1-A)+np.clip(wp(I,sf,x*30,14*u),0,255)*A
    fr*=1+(f-1)*2.4*wp(warm,sb,-x*10,0)[...,None]
    o=np.zeros((H//2,W//2),np.float32)
    for X,Y,v,r,ph in D: cv2.circle(o,(int(((X+12*math.sin(t*.8+ph))/2)*8),int((((Y-v*t)%H)/2)*8)),int(r*5),float(.3+.3*math.sin(t*2+ph)),-1,cv2.LINE_AA,3)
    fr+=cv2.resize(cv2.GaussianBlur(o,(0,0),.8),(W,H))[...,None]*np.array([70,120,160],np.float32)+G[i%6][...,None]
    p.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
