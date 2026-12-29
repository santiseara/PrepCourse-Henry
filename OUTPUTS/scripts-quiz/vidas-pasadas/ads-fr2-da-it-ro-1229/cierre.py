# copia con nombre = hook, y control: duración, volumen, silencios, sincronía de imagen con HeyGen
import os,re,shutil,subprocess,json,sys
from guiones import G
V=['A1','A2','A3','A4','A5','B1','B2','B3','B4','B5']; H={'A1':'hA1','A3':'p','A5':'hA5','B1':'hB1','B2':'hB2','B3':'hB3','B4':'hB4','B5':'hB5','A2':'A2','A4':'A4'}
D={'DA':'danes','IT':'italiano','RO':'rumano'}; M=[]
for L in G:
    o=f'../anuncios/{D[L]}'; os.makedirs(o,exist_ok=True)
    for i,v in enumerate(V):
        s=re.split(r'(?<=[.?!])\s+',G[L][H[v]].replace('\n',' ')); t=' '.join(s[:2]); t=re.sub(r'[?:/\\"*<>|]','',t).rstrip('. ')
        if len(t)>150: t=re.sub(r'[?:/\\"*<>|]','',s[0]).rstrip('. ')
        n=f'VP-{L}-{(1 if L=="IT" else 8)+i:02d} - {t}.mp4'; src=f'build/{L}/{v}.mp4'
        if not os.path.exists(src): print('falta',L,v); continue
        shutil.copy2(src,f'{o}/{n}'); M.append([L,v,f'{o}/{n}'])
        p=subprocess.run(['ffmpeg','-hide_banner','-threads','2','-i',src,'-vn','-af','silencedetect=n=-38dB:d=0.6,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
        d=re.search(r'Duration: 00:(\d+):([\d.]+)',p); lu=re.findall(r'I:\s+(-[\d.]+) LUFS',p)[-1]; si=re.findall(r'silence_duration: ([\d.]+)',p)
        st=[x for x in subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,duration','-of','csv=p=0',src],capture_output=True,text=True).stdout.split()]
        print(L,v,f'{int(d[1])*60+float(d[2]):.1f}s',lu,'sil',si,st,f'{os.path.getsize(src)/1e6:.0f}MB')
json.dump(M,open('manifest.json','w'),ensure_ascii=False)
