import json,subprocess,time,sys,os
from concurrent.futures import ThreadPoolExecutor as P
TAGS=sys.argv[1:]; g=lambda u:json.loads(subprocess.run(['curl','-s','-m','20','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout or '{}')
def rt(u):
    for _ in range(5):
        try:
            d=g(u)
            if d.get('code')==0: return d['data']
        except Exception: pass
        time.sleep(1.3)
    return {}
A=json.load(open('tk/idx.json')) if os.path.exists('tk/idx.json') else {}
for t in TAGS:
    c=rt(f'https://www.tikwm.com/api/challenge/info?challenge_name={t}').get('id'); time.sleep(1.1)
    if not c: print(t,'sin id'); continue
    v=rt(f'https://www.tikwm.com/api/challenge/posts?challenge_id={c}&count=30&cursor=0').get('videos',[]); time.sleep(1.1)
    n=0
    for x in v:
        if 4<=x.get('duration',0)<=90 and x['video_id'] not in A: A[x['video_id']]=dict(tag=t,d=x['duration'],play=x.get('play'),cover=x.get('cover') or x.get('origin_cover'),a=x.get('author',{}).get('unique_id'),t=x.get('title','')[:80]); n+=1
    print(t,n,flush=True); json.dump(A,open('tk/idx.json','w'))
