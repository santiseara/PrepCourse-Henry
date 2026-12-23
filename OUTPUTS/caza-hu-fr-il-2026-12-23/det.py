import json,glob,collections,time,urllib.parse,sys
def real(l):
    u=urllib.parse.urlparse(l or '')
    return urllib.parse.parse_qs(u.query).get('u',[''])[0] if 'l.facebook' in u.netloc else (l or '')
for f in sorted(glob.glob(sys.argv[1])):
    A=json.load(open(f)); 
    if not A: print(f,0);continue
    v=sum(1 for a in A if a.get('videos')); s=[a['start'] for a in A if a.get('start')]
    H=collections.Counter(urllib.parse.urlparse(real(a.get('link'))).netloc for a in A).most_common(4)
    B=len(set((a.get('body') or '')[:80] for a in A))
    print(f[4:-5],len(A),'vid',v,'textos',B,'viejo %.0fd'%((time.time()-min(s))/86400),'ult7d',sum(1 for x in s if time.time()-x<7*86400),H)
