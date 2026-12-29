"""limpiar.py nombre fuente ini fin — borra los subtítulos quemados (blanco/amarillo con borde negro) de la franja y deja limpio/<nombre>.mp4"""
import sys,cv2,numpy as np,subprocess
n,src,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
W,H=1080,1920; Y0,Y1=1090,1240
r=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'orig/{src}.mp4','-f','rawvideo','-pix_fmt','bgr24','-r','30','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'limpio/{n}.mp4'],stdin=subprocess.PIPE)
sz=W*H*3; prev=None
def mask(z):
    z=z.astype(np.int16); B,G,R=z[...,0],z[...,1],z[...,2]
    bl=(np.minimum(np.minimum(B,G),R)>205); am=(R>200)&(G>185)&(B<110)
    m=((bl|am)*255).astype(np.uint8)
    k,l,s,_=cv2.connectedComponentsWithStats(m,connectivity=8)
    neg=(z.max(2)<55).astype(np.uint8)
    out=np.zeros_like(m)
    for i in range(1,k):
        x,y,ww,hh,ar=s[i]
        cy=y+Y0
        if not(1118<=cy and cy+hh<=1212 and 6<=hh<=75 and ww<=75 and ar>=25): continue
        # el borde negro: el anillo alrededor tiene que ser casi todo negro
        c=(l[max(0,y-6):y+hh+6,max(0,x-6):x+ww+6]==i).astype(np.uint8)
        ring=cv2.dilate(c,np.ones((9,9),np.uint8))-cv2.dilate(c,np.ones((3,3),np.uint8))
        nn=neg[max(0,y-6):y+hh+6,max(0,x-6):x+ww+6]
        if ring.sum() and (nn[ring>0].mean()>0.45): out[l==i]=255
    return cv2.dilate(out,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)))
while True:
    d=r.stdout.read(sz)
    if len(d)<sz: break
    f=np.frombuffer(d,np.uint8).reshape(H,W,3).copy(); z=f[Y0:Y1]
    m=mask(z)
    if m.any():
        # inpaint a media resolución (rápido) y mezcla suave
        zs=cv2.resize(z,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); ms=cv2.resize(m,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST)
        p=cv2.resize(cv2.inpaint(zs,ms,5,cv2.INPAINT_TELEA),(W,Y1-Y0),interpolation=cv2.INTER_CUBIC)
        al=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.; al=np.maximum(al,(m>0)[...,None]*1.)
        f[Y0:Y1]=(z*(1-al)+p*al).astype(np.uint8)
    w.stdin.write(f.tobytes())
w.stdin.close(); w.wait(); print(n,'ok',flush=True)
