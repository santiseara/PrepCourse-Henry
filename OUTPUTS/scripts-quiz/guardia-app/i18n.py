# i18n.py extract            -> trad/src/NN.tsv (id<TAB>texto, únicos)
# i18n.py check <lang>       -> controla trad/<lang>/NN.tsv: líneas, números, unidades
# i18n.py merge <lang>       -> escribe trad/<lang>/*.json
import json,re,sys,os,glob,collections
from build import FILES,B
SKIP={'id','sp','sev','c','card','base','amtUnit','ref','cat','mg','ml','min','max','start','step'}
ALL=['ui']+[f for k in ('drugs','inf','scores','sheets','nosend','cards') for f in FILES[k]]
def walk(o,fn,key='',f=''):
    if isinstance(o,dict): return {k:(v if (k in SKIP and not(k=='max' and f.startswith('drugs'))) else walk(v,fn,k,f)) for k,v in o.items()}
    if isinstance(o,list):
        if key=='ecg': return [[fn(x[0]),x[1]] for x in o]
        return [walk(v,fn,key,f) for v in o]
    if isinstance(o,str) and re.search(r'[A-Za-z]',o): return fn(o)
    return o
CH=9500
def extract():
    seen=collections.OrderedDict(); corte=0
    for f in ALL:
        if f=='v1a': corte=len(seen)
        if not os.path.exists(B+f'en/{f}.json') or (f[0]=='v' and '--bonos' in sys.argv): continue
        walk(json.load(open(B+f'en/{f}.json')),lambda s:(seen.setdefault(s,len(seen)+1),s)[1],'',f)
    os.makedirs(B+'trad/src',exist_ok=True)
    for x in glob.glob(B+'trad/src/*.tsv'): os.remove(x)
    out=[];n=0;size=0
    def flush():
        nonlocal out,n,size
        if out: n+=1; open(B+'trad/src/%02d.tsv'%n,'w').write('\n'.join(out)+'\n'); out=[];size=0
    for s,i in seen.items():
        assert '\t' not in s and '\n' not in s,s
        out.append(f'{i}\t{s}'); size+=len(s)
        if size>CH*2.4 or i==corte: flush()
    flush(); print(len(seen),'textos',sum(map(len,seen)),'letras',n,'archivos')
def rd(d):
    R={}
    for p in sorted(glob.glob(B+f'trad/{d}/[0-9][0-9].tsv')):
        for l in open(p,encoding='utf8'):
            if '\t' in l: i,t=l.rstrip('\n').split('\t',1); R[int(i)]=t.strip()
    return R
SUP=str.maketrans('₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹','01234567890123456789')
def nums(s):
    s=s.translate(SUP); s=re.sub(r'(?<=\d)[  ](?=\d{3}\b)','',s) if 0 else s
    return collections.Counter(x.replace(',','.').rstrip('.') for x in re.findall(r'\d+(?:[.,]\d+)?',s))
UN={'mg':r'мг|mg|מ"?ג|מ״ג|mg','mcg':r'mcg|µg|μg|мкг|mkg|מק"?ג|מק״ג|mikrog|microg|γ'}
def units(s):
    m=re.findall(r'\d\s*(mcg|µg|μg|мкг|mkg|מק["״]?ג|mikrogramm?|mikrog)(?![a-z])',s,re.I); g=re.findall(r'\d\s*(mg|мг|מ["״]ג)(?![a-zа-я])',s,re.I)
    return len(m),len(g)
def rate(s):
    a=len(re.findall(r'/(?:kg|кг|ק["״]ג|ttkg)?/?(?:min\b|мин|хв|perc|dk\b|דק|λεπτ|λ\b)',s)); b=len(re.findall(r'/(?:h\b|ч\b|час|год|óra|ó\b|sa\b|saat|שעה|ώρα|ω\b|t\b|u\b|uur|godz|oră|oră|Std)',s)); return a,b
def check(l,solo=None):
    S,T=rd('src'),rd(l); bad=[]
    for i,s in S.items():
        t=T.get(i)
        if not t: bad.append((i,'FALTA',s,'')); continue
        if nums(s)!=nums(t): bad.append((i,'NUM',s,t)); continue
        if units(s)!=units(t): bad.append((i,'UNIDAD',s,t)); continue
        if rate(s)[0]!=rate(t)[0]: bad.append((i,'RITMO',s,t))
        elif s==t and len(s.split())>3: bad.append((i,'IGUAL',s,t))
        elif len(t)>2.2*len(s)+25: bad.append((i,'LARGO',s,t))
        for a in re.findall(r'\{[a-z]\}',s):
            if a not in t: bad.append((i,'LLAVE',s,t))
        if s.count('___')!=t.count('___'): bad.append((i,'BLANCOS',s,t))
    print(l,len(T),'de',len(S),'avisos',len(bad),dict(collections.Counter(b[1] for b in bad)))
    return bad
def miles(s,t):
    "25,000 escrito 25000 en la traduccion -> 25 000 (espacio duro)"
    for m in re.findall(r'\d{1,3}(?:,000)+',s):
        p=m.replace(',',''); t=re.sub(r'(?<!\d)'+p+r'(?!\d)',m.replace(',','\u00a0'),t)
    return t
def merge(l):
    S,T=rd('src'),rd(l); M={s:miles(s,T[i]) for i,s in S.items()}
    for f in ALL: json.dump(walk(json.load(open(B+f'en/{f}.json')),lambda s:M[s],'',f),open(B+f'trad/{l}/{f}.json','w'),ensure_ascii=False,indent=0)
    print(l,'ok')
if __name__=='__main__':
    c=sys.argv[1]
    if c=='extract': extract()
    if c=='check':
        for b in check(sys.argv[2]): print(b[0],b[1],'|',b[2],'|',b[3])
    if c=='merge': [merge(x) for x in sys.argv[2:]]

def append(files):
    "suma al final sólo los textos que todavía no están en trad/src (para no renumerar lo ya traducido)"
    S=rd('src'); have={v:k for k,v in S.items()}; n=len(glob.glob(B+'trad/src/*.tsv')); new=[]
    for f in files: walk(json.load(open(B+f'en/{f}.json')),lambda s:((have.setdefault(s,len(have)+1),new.append(s))[0] if s not in have else 0,s)[1],'',f)
    out=[];size=0;made=[]
    for i,s in enumerate(new):
        out.append(f'{have[s]}\t{s}'); size+=len(s)
        if size>CH*2.4 or i==len(new)-1: n+=1; open(B+'trad/src/%02d.tsv'%n,'w').write('\n'.join(out)+'\n'); made.append(n); out=[];size=0
    print(files,len(new),'textos nuevos',sum(map(len,new)),'letras -> archivos',made)
if __name__=='__main__' and sys.argv[1]=='append': append(sys.argv[2:])
