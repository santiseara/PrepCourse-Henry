import subprocess,numpy as np
def ld(p): return np.frombuffer(subprocess.run(['/Users/santiagoseara/bin/ffmpeg','-v','error','-i',p,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def lag(a,b):
    A,B=ld(a),ld(b); R=[]
    for s in(.3,len(B)/8000-6):
        i=int(s*8000); q=B[i:i+32000]; lo=max(0,i-8000); z=A[lo:i+56000]; n=len(z)+len(q); c=np.fft.irfft(np.fft.rfft(z,n)*np.conj(np.fft.rfft(q,n)),n)[:len(z)-len(q)+1]; R.append((lo+int(np.argmax(c))-i)/8000)
    print(R); assert abs(R[0]-R[1])<.04; return R[0]
