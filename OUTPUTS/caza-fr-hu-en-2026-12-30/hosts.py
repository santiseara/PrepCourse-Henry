import json,glob,collections,urllib.parse as U,sys
A={}
for f in glob.glob('raw/*.json'):
  for a in json.load(open(f)):A.setdefault(a['id'],a)
for k in sys.argv[1:]:
  c=collections.Counter();p=collections.defaultdict(collections.Counter)
  for a in A.values():
    h=U.urlparse(a.get('link')or'').netloc.replace('www.','')
    if k in h:c[h]+=1;p[h][(a.get('page'),str(a.get('page_id')))]+=1
  print('##',k)
  for h,n in c.most_common(25):print(' ',n,h,p[h].most_common(2))
