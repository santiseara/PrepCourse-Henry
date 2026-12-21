import os,sys,subprocess,tempfile,html
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import datos_fr as D
A=os.path.expanduser('~/Desktop/constelaciones-fr/'); W=A+'.taller/'; I=A+'imagenes/'
os.makedirs(W+'esc',exist_ok=True)
SH={'S1':[3,9,12,25],'S2':[35,41,'arbre','merci'],'S3':[52,57,58,65],'S4':[72,91,51,'seuil'],'S5':[101,104,105,120],'S6':[136,147,'ho','colombe'],'S7':[151,154,157,163],'S8':[171,198,201,245],'S9':[205,206,210,231]}
def cortar():
    for k,v in SH.items():
        f=W+f'arte/cf-{k}.png'
        if not os.path.exists(f): print('falta',k); continue
        im=Image.open(f).convert('RGB'); w,h=im.size
        for i,n in enumerate(v):
            x,y=(i%2)*w//2,(i//2)*h//2
            im.crop((x+7,y+7,x+w//2-7,y+h//2-7)).save(W+f'esc/{n}.jpg',quality=94)
G={D.L:('#2b1a0b','#120a04','#e9c877','#f6e6bd'),D.X:('#2a1440','#10071c','#e5c77b','#f4e4bd'),D.O:('#152a5c','#070f28','#e9cd82','#f5e8c4'),D.F:('#f8efd9','#eadcb9','#6b4a1a','#7a5a2a'),D.P:('#1f2c14','#0b1207','#e2ca7c','#f3e8c2'),
   'ho':('#123048','#061220','#e9cd82','#f5e8c4'),'vert':('#0f3a2e','#051812','#e2ca7c','#f3e8c2'),'or':('#3a2608','#170e02','#efcf7c','#f6e6bd')}
nb=lambda t:t.replace('« ','«\u00a0').replace(' »','\u00a0»').replace(' ?','\u00a0?').replace(' :','\u00a0:')
CSS='''@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=EB+Garamond:ital,wght@0,500;1,500&family=Lato:wght@400;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}body{background:#0d1526}
.c{position:absolute;width:500px;height:750px;border-radius:22px;overflow:hidden;text-align:center;font-family:Cinzel,serif}
.c:before{content:"";position:absolute;inset:14px;border:1.6px solid var(--o);border-radius:13px;opacity:.85}.c:after{content:"";position:absolute;inset:20px;border:.8px solid var(--o);border-radius:9px;opacity:.5}
.c .n{position:absolute;top:36px;left:0;right:0;font-size:29px;font-weight:700;letter-spacing:2px;color:var(--o)}.c .g{position:absolute;top:77px;left:0;right:0;font-size:11.5px;letter-spacing:4px;color:var(--o);text-transform:uppercase}
.c .a{position:absolute;left:42px;top:106px;width:416px;height:462px;border-radius:208px 208px 8px 8px;border:2px solid var(--o);background-size:cover;background-position:50% 30%;box-shadow:0 0 26px rgba(233,200,119,.28)}
.c .t{position:absolute;top:578px;left:36px;right:36px;height:78px;display:flex;align-items:center;justify-content:center;font-weight:700;line-height:1.1;color:var(--o);text-transform:uppercase;letter-spacing:.5px;text-wrap:balance}
.c .d{position:absolute;top:655px;left:0;right:0;font-size:12px;letter-spacing:12px;color:var(--o);padding-left:12px}.c .f{position:absolute;top:674px;left:32px;right:32px;height:44px;display:flex;align-items:center;justify-content:center;font:italic 500 20px/1.05 "EB Garamond",serif;color:var(--p);text-wrap:balance}
'''
def carta(n,g,nom,fr,x,y,esc=None,pal=None):
    a,b,o,p=G[pal or g]; L=len(nom); fs=33 if L<13 else 28 if L<26 else 24
    q=nb(fr) if g==D.F else '«\u00a0'+nb(fr)+'\u00a0»'
    return f'<div class="c" style="left:{x}px;top:{y}px;--o:{o};--p:{p};background:radial-gradient(circle at 50% 40%,{a},{b})"><div class="n">{n}</div><div class="g">{g}</div><div class="a" style="background-image:url(file://{W}esc/{esc or n}.jpg){";background-position:50% 0" if n in (104,58,147) else ""}"></div><div class="t" style="font-size:{fs}px"><span>{nb(nom)}</span></div><div class="d">✦✦✦</div><div class="f" style="font-size:{17.5 if len(fr)>38 else 20.5}px"><span>{q}</span></div></div>'
def shot(body,w,h,out,css='',scale=1):
    f=W+'p_'+os.path.basename(out)+'.html'; open(f,'w').write(f'<meta charset=utf-8><style>{CSS}{css}</style><body>{body}')
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--mute-audio','--user-data-dir='+tempfile.mkdtemp(),f'--force-device-scale-factor={scale}',f'--window-size={w},{h}','--virtual-time-budget=9000','--default-background-color=00000000','--screenshot='+out,'file://'+f],capture_output=True)
    return Image.open(out)
EX=[(51,D.X,"L’Exclu","Lui aussi fait partie des nôtres.",None,None),('0','Carte mère',"Ho’oponopono","Désolé. Pardonne-moi. Je t’aime. Merci.",'ho','ho'),('17','Pardonne-moi',"Le Pardon","Demander pardon allège.",'colombe','vert'),('49','Merci',"La Gratitude","Fermer le cercle.",'merci','or'),('Seuil','Ouverture',"La Question","Une seule question, en vérité.",'seuil',D.X),('Champ','Boussole',"Boussole du Champ","Ton guide de poche.",'arbre',D.O)]
def cartas():
    L=[(n,g,a,b,None,None) for n,g,a,b,_,_ in D.MAZO]+EX; col=9; b=''
    for i,(n,g,a,f,e,p) in enumerate(L): b+=carta(n,g,a,f,(i%col)*510,(i//col)*760,e,p)
    im=shot(b,col*510,-(-len(L)//col)*760,W+'cartas.png')
    names=[f'c{m[0]:03d}' for m in D.MAZO]+['c051','ho0','ho17','ho49','seuil','boussole']
    for i,nm in enumerate(names):
        x,y=(i%col)*510,(i//col)*760; c=im.crop((x,y,x+500,y+750)); c.save(W+f'esc/{nm}.png')
        if nm[0]=='c' and nm!='c051': c.save(I+nm+'.webp',quality=84)
    for g,k in dict(vinculo='c003',excluidos='c051',ordenes='c101',frases='c154',prosperidad='c201').items(): Image.open(W+f'esc/{k}.png').resize((300,450),Image.LANCZOS).save(I+f'g-{g}.webp',quality=84)
if __name__=='__main__': cortar(); cartas()
