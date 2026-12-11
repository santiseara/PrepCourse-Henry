import json,glob,re,collections,urllib.parse,os,sys
D='/private/tmp/claude-501/s/203370613590/scratchpad/caza'
H=[l.strip() for l in open(f'{D}/huellas.txt')]
quem=set(l.strip().lower() for l in open(os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/.ofertas-quemadas.txt')) if l.strip() and not l.startswith('#'))
prev=' '.join(open(f).read().lower() for f in glob.glob(os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/*caza*'))+[os.path.expanduser('~/PrepCourse-Henry/WIKI/index.md')])
APPS=re.compile(r'apple\.com|play\.google|apps\.|facebook\.com|instagram|fb\.me|whatsapp|wa\.me|amazon|youtube|tiktok|linktr|bit\.ly',re.I)
dom=collections.defaultdict(lambda:{'n':0,'pages':collections.Counter(),'h':set(),'start':'9999','txt':''})
for f in glob.glob(f'{D}/h*.json'):
    i=int(re.search(r'h(\d+)\.json',f)[1])
    try: ads=json.load(open(f))
    except: continue
    for a in ads:
        l=a.get('link') or ''
        if 'l.facebook.com' in l:
            q=urllib.parse.parse_qs(urllib.parse.urlparse(l).query).get('u',[''])[0]; l=q or l
        h=urllib.parse.urlparse(l).hostname or ''
        h=h.replace('www.','')
        if not h or APPS.search(h): continue
        d=dom[h]; d['n']+=1; d['pages'][a.get('page') or '?']+=1; d['h'].add(H[i-1] if i<=len(H) else '?')
        import datetime
        st=a.get('start')
        if st:
            s=datetime.date.fromtimestamp(int(st)).isoformat()
            if s<d['start']: d['start']=s
        if not d['txt']: d['txt']=(a.get('body') or a.get('title') or '')[:110].replace('\n',' ')
rows=sorted(dom.items(),key=lambda x:-x[1]['n'])
for h,d in rows:
    if d['n']<4: continue
    base='.'.join(h.split('.')[-2:])
    flag='QUEM' if (h in quem or base in quem) else ('VISTO' if (h in prev or base.split('.')[0] in prev) else 'nuevo')
    print(f"{d['n']:>4} {flag:5} {h:40} {d['pages'].most_common(1)[0][0][:28]:28} {d['start']} | {'/'.join(list(d['h'])[:2])} | {d['txt'][:80]}")
