# Bonos en ÁRABE para la app: usa la lectura por imagen de leer_ar.py (NN.lecA.json). cap_html(pdf) -> [(titulo,'',html)]
# La letra capital de cada capítulo sale suelta en la página: se une acá con CAPITAL. FIX = erratas del propio ebook, vistas a mano.
import json,re,html,os
CAPITAL={'01':{3:'م',7:'أ',11:'ع',15:'ت',19:'ح',24:'أ'},'04':{3:'ف',7:'ت',12:'ل',16:'ت',20:'ع',24:'ت'},'05':{3:'ا',8:'ت',12:'ح',16:'ه',21:'ت',25:'ب'}}
FIX=[('يبتعدكِ الحب','يبعدكِ الحب'),('حماسك الأولى','حماسكِ الأول'),('الرسالة التي تُرسَل','الرسالة التي لا تُرسَل'),('أن تتركن','أن تتركي'),('أن تقومن','أن تقومي'),('وارفهيه','وارفعيه'),('تضمنين فيها الإزعاج','تضمنين فيها عدم الإزعاج'),('تبدء العلاقة','تبدأ العلاقة'),('مارتا نهراً','مارتا نهرا'),('سادسا:','سادسًا:')]
sv=lambda s:re.sub('[\u064b-\u0652]','',s)
def limpia(h):
    h=re.sub(r'<div class="box">\s*<p>\s*<b>(.*?)</b>\s*</p>',r'<div class="box"><b>\1</b>',h,flags=re.S)
    h=re.sub(r'\n+','',h); return re.sub(r'<p>\s*</p>','',h)
def cap_html(f):
    k=os.path.basename(f)[:2]; R=json.load(open(f[:-4]+'.lecA.json')); C=[]; cont=None
    for x in R:
        t,i,h=x['titulo'].strip(),x['intro'].strip(),limpia(x['html'])
        if x['tipo'] in ('portada','indice'): continue
        if x['tipo']=='capitulo': C.append([t,f'<p class="lead">{html.escape(i)}</p>']); continue
        L=CAPITAL.get(k,{}).get(x['n'])
        if L:
            if len(t)==1: h=f'<p>{t}{i}</p>'+h; t=i=''            # la capital quedó como título
            pre=''
            if t: # el título de sección quedó antes del párrafo inicial
                m=re.match(r'<p>.*?</p>',h,re.S); pre=m.group(0); h=h[len(pre):]
            else: pre,h=h,''
            m=re.match(r'((?:<[^>]+>|\s)*)(.)(?:</b>|</p>|\s)*(?:<p>)?\s*',pre)
            cu=re.sub('<[^>]+>','',pre).lstrip()
            suelta=re.match(r'^<(?:b|p)[^>]*>\s*(?:<b>)?\s*(\S)\s*</(?:b|p)>(?:</p>)?',pre)
            if suelta: pre='<p>'+re.sub(r'^(?:<[^>]+>|\s)*','',pre[suelta.end():])
            s=re.sub('<[^>]+>','',pre).lstrip()
            ya=s.startswith(L) and k+str(x['n']) in ('0115','0512','0525')
            if not ya: pre=re.sub(r'^((?:<[^>]+>|\s)*)',lambda m:m.group(1)+L,pre,count=1)
            h=pre+(f'<h3>{t}</h3>' if t else '')+(f'<p>{i}</p>' if i else '')+h
        elif t:
            cita=not re.search('[:؟]',t) and k+str(x['n']) in ('0125','0510','0527')
            h=(f'<blockquote>{t}</blockquote>' if cita else f'<h3>{t}</h3>')+(f'<p>{i}</p>' if i else '')+h
        if x.get('sigue') and C[-1][1].endswith('</p>') and h.startswith('<p>') and not re.search(r'[.؟!:»”"]</p>$',C[-1][1]): C[-1][1]=C[-1][1][:-4]+' '+h[3:]
        else: C[-1][1]+=h
    out=[]
    for t,h in C:
        for a,b in FIX: t=t.replace(a,b); h=h.replace(a,b)
        assert not re.search('[\u0590-\u05ff\u0400-\u04ff]',h+t); out.append((t,'',h))
    return out
if __name__=='__main__':
    import sys
    for f in sys.argv[1:]:
        for t,_,h in cap_html(f): print(t,len(h),'\n   ',re.sub('<[^>]+>','·',h)[:10**3][len(re.match('<p class="lead">.*?</p>',h).group(0))-20:][:150]); print('    latin:',re.findall(r'[A-Za-z]{3,}',re.sub('<[^>]+>','',h))[:6])
