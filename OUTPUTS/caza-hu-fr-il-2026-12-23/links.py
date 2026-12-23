import json,glob,sys,collections,urllib.parse
pats=sys.argv[1].split(',')
ads={}
for p in pats:
  for f in glob.glob(p):
    try:
      for a in json.load(open(f)): ads.setdefault(a['id'],a)
    except Exception: pass
def real(l):
    u=urllib.parse.urlparse(l or '')
    return urllib.parse.parse_qs(u.query).get('u',[''])[0] if 'l.facebook' in u.netloc else (l or '')
for h in sys.argv[2:]:
    L=[a for a in ads.values() if h in real(a.get('link'))]
    print('##',h,len(L),'video',sum(1 for a in L if a.get('videos')))
    for (x,n) in collections.Counter(real(a['link']).split('?')[0] for a in L).most_common(3): print('  L',n,x)
    for (x,n) in collections.Counter((a.get('page'),a.get('page_id')) for a in L).most_common(4): print('  P',n,x)
    for (x,n) in collections.Counter((a.get('body') or '')[:260].replace('\n',' ') for a in L).most_common(3): print('  T',n,x)
