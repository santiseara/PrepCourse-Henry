import subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
R=48000
def a(p,ss=0,t=None,ch=2):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p]+(['-t',str(t)] if t else[])+['-ac',str(ch),'-ar',str(R),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,ch).copy()
A=a('biblioteca/hd/096.mp4');B=a('biblioteca/hd/098.mp4')
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
def lag(X,Y,n=2400):
    L=len(X)*2;c=np.fft.irfft(np.fft.rfft(Y,L)*np.conj(np.fft.rfft(X,L)));k=int(np.argmax(np.concatenate([c[:n],c[-n:]])));return k if k<n else k-2*n
s=slice(8*R,50*R);l=lag(A[s].mean(1),B[s].mean(1));print('desfase 098 vs 096',l,'muestras')
B=np.roll(B,-l,0);g=(A[s]*B[s]).sum()/(B[s]**2).sum();res=A[s]-g*B[s];print('ganancia',round(float(g),2),'residuo dB',round(db(res)-db(A[s]),1))
r=[round(db(res[i*R:(i+1)*R])-db(A[s][i*R:(i+1)*R])) for i in range(42)];print('residuo por s',r)
print('nivel por s 096',[round(db(A[i*R:(i+1)*R])) for i in range(len(A)//R)])
# 098 da 3,2-8 s, 096 el resto
x0=int(3.2*R);j=8*R;n=int(.5*R);w=np.linspace(0,1,n)[:,None]
C=np.concatenate([g*B[x0:j],g*B[j:j+n]*(1-w)+A[j:j+n]*w,A[j+n:int(96.3*R)]])
sf.write('../musica/pista-original-096.wav',C/np.abs(C).max()*.9,R);print('pista',round(len(C)/R,1),'s')
# relación voz/música en 000
M=a('biblioteca/hd/000.mp4').mean(1);T=A.mean(1);best=[]
for lo,hi in((40,200),(200,600)):
    f=butter(4,[lo,hi],'band',fs=R,output='sos');m=sosfiltfilt(f,M);t=sosfiltfilt(f,T);q=slice(9*R,95*R);d=lag(t[q],m[q]);t=np.roll(t,d);G=(m[q]*t[q]).sum()/(t[q]**2).sum();print(lo,hi,'desfase',d,'ganancia música en 000: dB',round(20*np.log10(abs(G)+1e-9),1),'nivel música',round(db(T[q])+20*np.log10(abs(G)+1e-9),1),'mezcla',round(db(M[q]),1))
