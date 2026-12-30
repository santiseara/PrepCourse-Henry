import json,glob,sys,collections
A={}
for f in glob.glob('raw/*.json'):
  for a in json.load(open(f)): A.setdefault(a['id'],a)
for h in sys.argv[1:]:
  L=[a for a in A.values() if h in (a.get('link') or '')]
  print('##',h,len(L),collections.Counter((a.get('page'),a.get('page_id')) for a in L).most_common(3),collections.Counter((a.get('link')or'').split('?')[0] for a in L).most_common(3))
  for b in list({(a.get('body') or '')[:260].replace('\n',' ') for a in L})[:3]: print('  -',b)
