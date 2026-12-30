import json,glob,re,sys,urllib.parse,collections,time
MIN=int(sys.argv[1]); seen=set(open('vistos.txt').read().split()) if glob.glob('vistos.txt') else set()
burn=[l.strip() for l in open('/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/.ofertas-quemadas.txt') if l.strip() and l[0]!='#']
ads={}
for f in glob.glob('raw/*.json')+glob.glob('viejo/raw/*.json'):
    try:
        for a in json.load(open(f)): ads.setdefault(a['id'],a)
    except Exception: pass
def host(l):
    u=urllib.parse.urlparse(l or '')
    if 'l.facebook.com' in u.netloc: u=urllib.parse.urlparse(urllib.parse.parse_qs(u.query).get('u',[''])[0])
    h=u.netloc.lower().replace('www.',''); 
    return h+u.path.rstrip('/')[:25] if h in('inlead.digital','inlead.cloud','pay.hotmart.com') else h
bad='wa.me whatsapp instagram facebook fb. m.me google.com apple.com hotmart.com mercadolibre shopee'.split()
g=collections.defaultdict(list)
for a in ads.values():
    h=host(a.get('link'))
    if h and not any(b in h for b in bad): g[h].append(a)
now=time.time(); n=0
for h,L in sorted(g.items(),key=lambda x:-len(x[1])):
    if len(L)<MIN or h in seen or any(h==b or h.endswith('.'+b) for b in burn): continue
    old=max((now-a['start'])/86400 for a in L if a.get('start')); P=collections.Counter(str(a.get('page'))for a in L).most_common(2)
    print(len(L),h,f'{old:.0f}d',P,(L[0].get('title') or '')[:55].replace('\n',' '),'|',(L[0].get('body') or L[0].get('text') or '')[:70].replace('\n',' '))
print(len(ads))
