"""Arma el quiz en un solo archivo. Uso: python3 armar.py <original> <img fr> <salida.html>"""
import sys,re,glob,io,base64,json
from PIL import Image,ImageOps
O,I,S=sys.argv[1:4]; t=open('plantilla.html').read()
css=open(glob.glob(O+'/assets/styles-*.css')[0]).read()
def parse(s,i=0):
    out=[];b=i
    while i<len(s):
        c=s[i]
        if c in '"\'':
            i=s.index(c,i+1)+1;continue
        if c=='\\': i+=2;continue
        if c==';': out.append((s[b:i].strip(),None));i+=1;b=i;continue
        if c=='}': 
            if s[b:i].strip(): out.append((s[b:i].strip(),None))
            return out,i+1
        if c=='{':
            h=s[b:i].strip();
            if h.startswith('@') and not re.match('@(font-face|property)',h): sub,i=parse(s,i+1)
            else:
                j=i+1;n=1
                while n: n+={'{':1,'}':-1}.get(s[j],0);j+=1
                sub,i=s[i+1:j-1],j
            out.append((h,sub));b=i;continue
        i+=1
    return out,i
usadas=set(re.findall(r'[^\s"\'<>+=]+',t))
def split(h):
    r=[];n=0;q=''
    for ch in re.split(r'(\\.|[(),\[\]])',h):
        if ch in('(','['):n+=1
        if ch in(')',']'):n-=1
        if ch==',' and n==0:r.append(q);q=''
        else:q+=ch
    return r+[q]
def viva(sel):
    if '.dark' in sel or 'admin' in sel: return False
    cl=re.findall(r'\.((?:\\.|[\w-])+)',sel); return all(re.sub(r'\\(.)',r'\1',c) in usadas for c in cl)
def emit(rs):
    o=''
    for h,b in rs:
        if b is None:
            if not h.startswith('@layer') and not h.startswith('@import'): o+=h+';'
        elif h.startswith('@layer'): o+=emit(b)      # sin capas: si no, el CSS de la tienda le gana
        elif h.startswith('@keyframes'): o+=h+'{'+''.join(f'{a}{{{c}}}' if isinstance(c,str) else '' for a,c in b)+'}'
        elif isinstance(b,list): x=emit(b); o+=f'{h}{{{x}}}' if x else ''
        elif h.startswith('@'): o+=f'{h}{{{b}}}'
        else:
            k=[x for x in split(h) if viva(x)]
            if k: o+=','.join(k)+'{'+b+'}'
    return o
rs,_=parse(css); css=emit(rs)
css+='#bc-quiz h1,#bc-quiz h2,#bc-quiz h3{margin-bottom:0;color:inherit}#bc-quiz .text-highlight{color:var(--highlight)}[hidden]{display:none!important}'
def im(p,w,q,sq=False):
    x=Image.open(p); x=x.convert('RGBA') if x.mode in('P','RGBA','LA') else x.convert('RGB')
    if sq: x=ImageOps.fit(x,(w,w),Image.LANCZOS,centering=(.5,sq))
    elif x.width>w: x=x.resize((w,round(x.height*w/x.width)),Image.LANCZOS)
    b=io.BytesIO(); x.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
f=lambda n:glob.glob(f'{O}/**/{n}*',recursive=True)[0]
D={'hero':im(I+'/hero.png',720,62),'chats':im(I+'/chats.png',900,64),'garantia':im(I+'/garantia.png',840,75),'seguridad':im(I+'/seguridad.png',1040,75),'manos':im(f('chinese-embroidery'),640,60),'luana':im(f('luana-oferta'),440,64,.001)}
for i in range(1,5):
    D[f'd{i}']=im(f(f'depoimento-a{i}'),448,56); D[f'p{i}']=im(f(f'perfil-a{i}' if i<4 else 'avatar-4'),96,75,.5); D[f'm{i}']=im(f(f'Modelo-{i}'),160,75,.5)
for i in range(1,8): D[f'f{i}']=im(f(f'Foto-{i+1}'),520,56,.5)
t=t.replace('/*CSS*/',css).replace('/*IMG*/{}',json.dumps(D,indent=0))
open(S,'w').write(t); print('CSS',len(css)//1024,'KB; total',len(t.encode())//1024,'KB')
u=[c for c in sorted(usadas) if 0]
