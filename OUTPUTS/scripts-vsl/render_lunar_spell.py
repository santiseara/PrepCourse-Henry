import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FR='/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/scripts-quiz/fonts/Fraunces.ttf'
def font(sz,w):
    f=ImageFont.truetype(FR,sz)
    f.set_variation_by_axes([36,w,0,0]); return f
W,H=720,1280
MAP=sorted(l.split() for l in open('sheet/map.txt'))
idx={int(a):b for a,b,*_ in MAP}
MUS=os.path.expanduser('~/Desktop/lunar-spell/anuncios/musica/nastelbom-advertising-424209.mp3')
ADS=[
 ('V01',13,4.3,8,'Be EXTREMELY careful\nwith this spell','He will become OBSESSED with you','Read the caption.'),
 ('V02',26,0.5,7,"Don't do this love ritual",'Unless you want him to be\nlost in love with you...','Read the caption.'),
 ('V03',7,0.3,7,'Are you SURE you\nwant him back?',"After this 1000-year Japanese ritual,\nthere's NO going back.",'Read the caption.'),
 ('V04',28,6,8,'He asked for "space"','26 hours after this ritual\nhe texted "I miss you"','Read the caption.'),
 ('V05',29,0.5,7,'My friends laughed at the\n"Japanese priestess"','Then I posted the ring','Read the caption.'),
 ('V06',19,2.5,8,'I only sent his name\nand birth date','Hours later he asked to see me','Read the caption.'),
 ('V07',9,2.5,8,"It's not psychological.\nIt's spiritual.",'Why he pulls away\n(and how to untangle it)','Read the caption.'),
 ('V08',24,0.5,8,'Stop the "no contact" rule','Do this 1000-year Japanese ritual instead','Read the caption.'),
 ('V09',8,2.5,6.5,'If your husband is\nemotionally gone','Read this before you give up','Read the caption.'),
 ('V10',20,4.5,8,'Beware of this love ritual',"Only do it if he's truly your soulmate",'Tap the link.'),
]
EMPH={'EXTREMELY','SURE','NO','OBSESSED'}
def draw_words(d,x,y,line,f,fb,fill,shadow=False):
    for wd in line.split(' '):
        ff=fb if wd.strip('?,.!') in EMPH else f
        d.text((x,y),wd,font=ff,fill=fill,stroke_width=(1 if shadow else 0),stroke_fill=(0,0,0,255)); x+=d.textlength(wd+' ',font=ff)
def lw(d,line,f,fb): return sum(d.textlength(w+' ',font=(fb if w.strip('?,.!') in EMPH else f)) for w in line.split(' '))-d.textlength(' ',font=f)
def overlay(top,sub,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    ft,ftb=font(44,600),font(44,900); fs,fsb=font(32,600),font(32,900)
    y=200
    for line in top.split('\n'):
        w=lw(d,line,ft,ftb); x=(W-w)/2
        d.rounded_rectangle((x-14,y-6,x+w+14,y+56),8,fill=(255,255,255,255))
        draw_words(d,x,y,line,ft,ftb,(0,0,0,255)); y+=60
    y+=18
    for i,line in enumerate(sub.split('\n')):
        last=i==len(sub.split('\n'))-1
        w=lw(d,line,fs,fsb)+(44 if last else 0); x=(W-w)/2
        draw_words(d,x,y,line,fs,fsb,(255,255,255,255),shadow=True)
        if last: 
            d.text((x+w-34+2,y+2),'!!',font=font(32,900),fill=(0,0,0,200)); d.text((x+w-34,y),'!!',font=font(32,900),fill=(230,20,30,255))
        y+=40
    a=im.split()[3]; sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(6)).point(lambda v:min(255,int(v*2.2))))
    im=Image.alpha_composite(sh,im); im.save(path)
def endlab(txt,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=font(32,500)
    w=d.textlength(txt,font=f); x=(W-w)/2; y=H*0.70
    d.rectangle((x-16,y-8,x+w+16,y+46),fill=(0,0,0,235)); d.text((x,y),txt,font=f,fill=(255,255,255,255)); im.save(path)
os.makedirs('out',exist_ok=True); os.makedirs('ov',exist_ok=True)
only=sys.argv[1:] 
for i,(n,ci,ss,dur,top,sub,end) in enumerate(ADS):
    if only and n not in only: continue
    overlay(top,sub,f'ov/{n}_t.png'); endlab(end,f'ov/{n}_e.png')
    src=f'pool/{idx[ci]}.mp4'; mstart=[3,15,27,39,51,9,21,33,45,57][i]
    pre="crop=iw/1.2:ih/1.2:(iw-ow)/2:0," if n=="V09" else ""
    fc=(f"[0:v]{pre}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30,eq=saturation=0.92[b];"
        f"[b][1:v]overlay=0:0[c];[c][2:v]overlay=0:0:enable='gte(t,{dur-1.6})'[v];"
        f"[3:a]atrim=0:{dur},asetpts=N/SR/TB,afade=t=in:d=0.3,afade=t=out:st={dur-0.6}:d=0.6,volume=0.8[a]")
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(ss),'-t',str(dur),'-i',src,'-loop','1','-t',str(dur),'-i',f'ov/{n}_t.png','-loop','1','-t',str(dur),'-i',f'ov/{n}_e.png','-ss',str(mstart),'-i',MUS,
        '-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(dur),'-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',f'out/{n}.mp4'],check=True)
    print(n,'ok')
