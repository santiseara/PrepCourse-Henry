# saca el subtitulo frances del b-roll: letras blancas/amarillas con borde negro -> cuadro vecino limpio o inpaint. Sale 720x1280 sin audio.
import cv2,numpy as np,subprocess,sys
PL={1:[(3.87,4.3),(4.3,13.1),(13.1,17.6),(19.83,23.77),(34.57,39.9),(42.27,45.57),(45.57,50.87),(59.47,62.8)],
2:[(2.87,6.83),(7.5,9.83),(9.83,13.77),(14.73,15.77),(16.64,17.5),(20.87,23.73),(24.5,26.43)],
3:[(8.33,11.63),(15.2,15.43),(15.43,16.37),(16.37,17.37),(21.6,22.67),(23.4,24.53),(24.53,26.4),(29.27,31.43)],
4:[(2.47,5.27),(6.63,10.27),(12.33,16.0),(16.0,18.73),(20.63,22.33),(22.33,24.83),(26.83,28.37),(31.97,34.5),(35.5,37.4),(38.27,40.6),(40.6,43.1),(43.1,46.1),(49.17,53.6),(62.03,70.07)],
5:[(8.1,12.5),(14.53,17.43),(24.8,26.47),(26.47,28.4),(29.93,31.27)],
6:[(11.57,22.8),(33.6,36.63),(37.63,41.07),(54.9,61.93)]}
V=int(sys.argv[1]); c=cv2.VideoCapture(f'fr/v{V}.mp4'); W,H=720,1280; y0,y1=int(H*(.505 if V==2 else .535)),int(H*.655)
fr=[]
K=np.ones((3,3),np.uint8)
for a,b in PL[V]:
    fa,fb=round(a*30)+1,round(b*30)-1; c.set(1,fa); fr=[]
    for i in range(fa,fb):
        ok,f=c.read()
        if not ok: break
        fr.append(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA))
    M=[]
    for f in fr:
        r=f[y0:y1].astype(int); B,G,R=r[...,0],r[...,1],r[...,2]
        cl=((np.minimum(np.minimum(R,G),B)>200)|((R>190)&(G>170)&(B<110))).astype(np.uint8)
        neg=(r.max(2)<45).astype(np.uint8)
        # nucleo: claro con negro cerca a los dos lados (contorno de 3-4 px)
        cerca=cv2.filter2D(neg,-1,np.ones((11,11),np.float32),borderType=cv2.BORDER_CONSTANT).astype(int) if False else cv2.boxFilter(neg.astype(np.float32),-1,(11,11),normalize=False)
        nuc=((cl>0)&(cerca>12)).astype(np.uint8)
        # solo la franja de renglones con mas texto
        fil=nuc.sum(1); 
        if fil.sum()<120: M.append(np.zeros(nuc.shape,np.uint8)); continue
        ac=np.convolve(fil,np.ones(46),'same'); yc=int(np.argmax(ac)); z=np.zeros_like(nuc); z[max(0,yc-30):yc+30]=1
        M.append(cv2.dilate(nuc*z,np.ones((25,27),np.uint8)))
    out=f'broll/v{V}_{a:.2f}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    # quieto? -> relleno con cuadros vecinos
    for i,f in enumerate(fr):
        m=M[i].copy(); g=f.copy(); reg=g[y0:y1]
        if m.any():
            pend=m.copy()
            for d in range(2,75,4):
                for s in (-1,1):
                    j=i+s*d
                    if not(0<=j<len(fr)) or not pend.any(): continue
                    o=fr[j][y0:y1]; ring=cv2.dilate(m,np.ones((15,15),np.uint8))-m; ring=(ring>0)&(M[j]==0)
                    if ring.sum()<200 or np.abs(o[ring].astype(int)-reg[ring].astype(int)).mean()>4: continue
                    u=(pend>0)&(M[j]==0); reg[u]=o[u]; pend[u]=0
            if pend.any(): reg[:]=cv2.inpaint(reg.copy(),pend,5,cv2.INPAINT_TELEA)
        p.stdin.write(g.tobytes())
    p.stdin.close(); p.wait(); print(out,len(fr),flush=True)
