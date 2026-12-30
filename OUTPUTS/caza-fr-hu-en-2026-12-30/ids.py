import json,glob,sys,collections
A={}
for f in glob.glob('raw/*.json'):
  for a in json.load(open(f)): A.setdefault(a['id'],a)
o={}
for h in sys.argv[1:]:
  c=collections.Counter(a.get('page_id') for a in A.values() if h in (a.get('link') or ''))
  for i,(p,_) in enumerate(c.most_common(2)): o[h.split('.')[0]+('_'+str(i) if i else '')]=str(p)
print(json.dumps(o))
