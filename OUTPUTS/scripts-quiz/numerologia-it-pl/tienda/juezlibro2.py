# juezlibro.py L n[,n] : errores reales de los ebooks por tramos
import sys,os,json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor as T
key=[l.split('=',1)[1].strip().strip('"') for l in open(os.path.expanduser('~/.config/herrero/gemini.env')) if 'KEY' in l][0]
L,N=sys.argv[1],sys.argv[2].split(',')
def ask(a):
    n,q,t=a
    p=f"You are a native {dict(fr='French (France)',da='Danish',hr='Croatian (standard Croatian, ijekavian; flag Serbian words)',nl='Dutch (Netherlands, flag Flemish/German/English words)',it='Italian (Italy; flag Spanish/English words)',pl='Polish (Poland; check cases and that the reader is feminine)')[L]} copy editor. Text extracted from an ebook on numerology for one woman reader, informal {dict(fr='tu',da='du',hr='ti',nl='je',it='tu',pl='ty')[L]}; '=== pN' marks pages, layout order may be scrambled (ignore broken order, isolated numbers, captions in capitals, fill-in lines). List ONLY serious errors: wrong language words, clear grammar/spelling mistakes, formal address, wrong arithmetic, contradictions with the rules (letters A-I=1-9, J-R=1-9, S-Z=1-8; master number by last digit 0/5=11,1/6=22,2/7=33,3/8=44,4/9=88), promises of money/health/guaranteed results, invented testimonials or historical claims stated as fact, anything frightening, AI/meta text or instructions left in the book. JSON array of {{page,original,fix,why}}; [] if none. Max 12, most serious first.\n\n{t}"
    b={'contents':[{'parts':[{'text':p}]}],'generationConfig':{'responseMimeType':'application/json','temperature':0}}
    for v in range(3):
        for m in('gemini-3-flash-preview','gemini-3.5-flash-lite'):
            try:
                r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',json.dumps(b).encode(),{'Content-Type':'application/json','x-goog-api-key':key})
                return n,json.loads(json.load(urllib.request.urlopen(r,timeout=70))['candidates'][0]['content']['parts'][0]['text'])
            except Exception as e: x=str(e)
        time.sleep(3)
    return n,['SIN REVISAR '+t[:12].strip()+' '+x]
J=[]
for n in N:
    ps=open(os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller/tienda_pdf/{n}.txt')).read().split('\n=== p')[1:]
    for i in range(0,len(ps),16): J.append((n,i,'\n=== p'.join(['']+ps[i:i+16])))
for n,r in T(14).map(ask,J):
    for x in r: print(n,x if isinstance(x,str) else f"p{x.get('page')} | {str(x.get('original'))[:150]} => {str(x.get('fix'))[:150]} | {str(x.get('why'))[:110]}")
