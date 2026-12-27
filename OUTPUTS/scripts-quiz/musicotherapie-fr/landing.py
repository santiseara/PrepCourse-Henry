import re,io,base64,subprocess,os,sys,html
from PIL import Image
S='/private/tmp/claude-501/s/678335130295/scratchpad/orig/fr'; O=os.path.expanduser('~/Desktop/musicotherapie-fr')
t=open(S+'/index.html',encoding='utf8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)>=1,a[:70]; t=t.replace(a,b)
t=re.sub(r'<!-- PURCS META PIXEL START -->.*?<!-- PURCS META PIXEL END -->','',t,flags=re.S)
t=re.sub(r'<!-- PURCS META FALLBACK START -->.*?<!-- PURCS META FALLBACK END -->','',t,flags=re.S)
t=re.sub(r'<script src="https://cdn.utmify[^>]*></script>','',t)
t=re.sub(r'<!-- UTMify[^>]*-->','',t)
t=re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:url"[^>]*>|<meta name="robots"[^>]*>','',t)
t=re.sub(r'<!-- Modal upgrade -->.*?(?=<script>)','',t,flags=re.S)
t=re.sub(r"  // Fenêtre d'upgrade.*?(?=  // Carrousel)",'',t,flags=re.S)
t=re.sub(r'      <!-- Basique -->.*?(?=      <!-- Premium -->)','',t,flags=re.S)
r('grid sm:grid-cols-2 gap-6 max-w-2xl mx-auto items-start','max-w-md mx-auto')
r('Recevez 3 bonus avec le Premium&#8239;!','Recevez 3 bonus offerts avec votre pack&#8239;!')
r('Offerts avec le Premium',"Offerts aujourd'hui"); r('Offert avec le Premium',"Offert aujourd'hui")
r('Choisissez votre plan','Votre pack complet'); r('⭐ Le plus populaire','⭐ Tout est inclus')
r('Plan Premium','Pack complet'); r('27&nbsp;€','16,90&nbsp;€'); r('Vous économisez 70&nbsp;€','Vous économisez 80,10&nbsp;€')
r('https://pay.snappcheckout.com/3ndcwzv6ghova47l','/checkout'); r('Je veux le Premium','Je veux le pack complet')
r('Quelle est la différence entre le Basique et le Premium&#8239;?',"Que comprend le pack complet&#8239;?")
r("Le Premium comprend les 3 bonus exclusifs et l'accès à vie. Le Basique donne accès uniquement au contenu principal.","Les +150 activités de musicothérapie pour enfants, les 3 bonus exclusifs (Protocole musical de relance, Guide d'évaluation rythmico-auditive et Planner hebdomadaire) et l'accès à vie. Un seul paiement, sans abonnement.")
r("Les +150 activités sont toutes dans l'espace membre&#8239;: vous pouvez les utiliser sur téléphone ou tablette, ou imprimer chaque activité. Vous recevez aussi un PDF illustré à imprimer.","Vous recevez les +150 activités et les 3 bonus en PDF&#8239;: vous pouvez les utiliser sur téléphone ou tablette, ou imprimer les activités de votre choix.")
# carruseles: una copia de cada imagen, el resto lo clona el script
def track(m):
    imgs=re.findall(r'<img[^>]+>',m.group(2)); u=[]; seen=set()
    for i in imgs:
        s=re.search(r'src="([^"]+)"',i)[1]
        if s not in seen: seen.add(s); u.append(i)
    return m.group(1)+'\n      '+'\n      '.join(u)+'\n    </div>'
t=re.sub(r'(<div class="carousel-track(?: reverse)?">)(.*?)</div>',track,t,flags=re.S)
parts=t.split('<div class="carousel-track">',1); a,b=parts[0],parts[1]; k=b.index('</div>'); t=a+'<div class="carousel-track" data-copia="1">'+b[k:]
r("  document.querySelectorAll('.carousel-track').forEach(track => {\n","  document.querySelectorAll('.carousel-track').forEach(track => {\n    if (track.dataset.copia) { const o = Array.from(document.querySelectorAll('.carousel-track.reverse img')); [2,0,4,1,3].forEach(i => o[i] && track.appendChild(o[i].cloneNode(true))); }\n    const base = Array.from(track.querySelectorAll('img')); for (let v = 0; v < (base.length > 4 ? 1 : 3); v++) base.forEach(i => track.appendChild(i.cloneNode(true)));\n")
t=t.replace('?v=resultado','')
cdn='<script src="https://cdn.tailwindcss.com"></script>'
os.makedirs(O+'/landing',exist_ok=True)
tmp=S+'/_tw.html'; open(tmp,'w').write(t)
dom=subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--virtual-time-budget=9000','--dump-dom','file://'+tmp],capture_output=True,text=True,timeout=60).stdout
css=[x for x in re.findall(r'<style[^>]*>(.*?)</style>',dom,flags=re.S) if '--tw-' in x][0]; css=html.unescape(css)
t=t.replace(cdn,'<style>'+re.sub(r'\s*\n\s*','',css)+'</style>')
t=t.replace('</style>\n','h1,h2,h3{font-weight:800}h1.font-black-tight,h2.font-black-tight{font-weight:900!important}\n</style>\n',1) if False else t
W={'capa':(760,72),'mockup':(640,74),'bonus':(560,66),'ficha':(640,58),'depo':(600,62)}
def im(m):
    p=m.group(1); w,q=next(v for k,v in W.items() if k in p); x=Image.open(S+'/'+p); x=x.convert('RGBA' if x.mode in('RGBA','P','LA') else 'RGB')
    if x.width>w: x=x.resize((w,round(x.height*w/x.width)),Image.LANCZOS)
    b=io.BytesIO(); x.save(b,'WEBP',quality=q,method=6); return 'src="data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+'"'
t=re.sub(r'src="(images/[^"]+)"',im,t)
f=O+'/landing/PEGAR-EN-IMPULTIENDA.html'; open(f,'w').write(t)
print(len(t)//1024,'KB'); left=re.sub(r'base64,[^"]+','',t); print(re.findall(r'(?i)[^<>]{0,30}(?:premium|basique|basico|snapp|utmify|fbq|espace membre|plan )[^<>]{0,30}',left))
