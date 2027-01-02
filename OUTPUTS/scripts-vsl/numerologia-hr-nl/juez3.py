import sys,os,json,urllib.request
from concurrent.futures import ThreadPoolExecutor as T
key=[l.split('=',1)[1].strip().strip('"') for l in open(os.path.expanduser('~/.config/herrero/gemini.env')) if 'KEY' in l][0]
def ask(a):
    L,q=a;ls=open(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller/guion.txt')).read().split('\n')[q*68:(q+1)*68]
    p=f"You are a native {dict(hr='Croatian (Croatia)',nl='Dutch (Netherlands)')[L]} copy editor. Spoken video script, informal 'ti/je', female speaker; wording deliberately avoids revealing the viewer's gender, numbered lines (some sentences continue in the next line). List ONLY real errors: grammar, spelling, unidiomatic phrases a native would notice, awkward spoken phrasing. Do not suggest stylistic preferences. JSON array of {{line, original, fix, why}} (why max 8 words).\n\n"+'\n'.join(ls)
    b={'contents':[{'parts':[{'text':p}]}],'generationConfig':{'responseMimeType':'application/json','temperature':0}}
    for m in('gemini-3.5-flash','gemini-3.5-flash','gemini-3.5-flash-lite'):
        try:
            r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',json.dumps(b).encode(),{'Content-Type':'application/json','x-goog-api-key':key})
            return L,json.loads(json.load(urllib.request.urlopen(r,timeout=100))['candidates'][0]['content']['parts'][0]['text'])
        except Exception as e: x=str(e);import time;time.sleep(12)
    return L,[x]
for L,r in T(6).map(ask,[(L,q) for L in('hr','nl') for q in range(3)]):
    for x in r: print(L,x if isinstance(x,str) else f"{x['line']} | {x['original']} => {x['fix']} | {x['why']}")
