import json,glob,re,sys,urllib.parse,collections,time
MIN=int(sys.argv[1]); pat=sys.argv[2:]
R='/Users/santiagoseara/PrepCourse-Henry/OUTPUTS/'
burn=[l.strip() for l in open(R+'.ofertas-quemadas.txt') if l.strip() and l[0]!='#']
caz=' '.join(open(f,errors='ignore').read().lower() for f in glob.glob(R+'*caza*.*') if f.endswith(('.md','.txt')))
ads={}
for p in pat:
  for f in glob.glob(p):
    try:
      for a in json.load(open(f)): ads.setdefault(a['id'],a)
    except Exception: pass
def host(l):
    u=urllib.parse.urlparse(l or '')
    if 'l.facebook.com' in u.netloc: u=urllib.parse.urlparse(urllib.parse.parse_qs(u.query).get('u',[''])[0])
    h=u.netloc.lower().replace('www.','')
    return h+u.path.rstrip('/')[:25] if h in('inlead.digital','inlead.cloud','pay.hotmart.com') else h
bad='wa.me whatsapp instagram facebook fb. m.me google.com apple.com mercadolibre shopee temu. amazon. booking. aliexpress'.split()
g=collections.defaultdict(list)
for a in ads.values():
    h=host(a.get('link'))
    if h and not any(b in h for b in bad): g[h].append(a)
now=time.time()
for h,L in sorted(g.items(),key=lambda x:-len(x[1])):
    if len(L)<MIN or any(h==b or h.endswith('.'+b) for b in burn): continue
    m='*YA*' if h in caz else ''
    old=max([(now-a['start'])/86400 for a in L if a.get('start')] or [0]); P=collections.Counter(str(a.get('page'))for a in L).most_common(1)[0][0]
    print(len(L),h,m,f'{old:.0f}d',P[:25],'|',(L[0].get('title') or '')[:50].replace('\n',' '),'|',(L[0].get('body') or '')[:80].replace('\n',' '))
print(len(ads))
