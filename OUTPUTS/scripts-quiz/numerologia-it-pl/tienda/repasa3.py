# repasa.py L n : reescribe en su lugar los renglones a corregir de un ebook de Impul (FR vous->tu, DA erratas/ingles). Sale tienda_pdf/n_ok.pdf
import fitz,sys,os,json,re,urllib.request,time,subprocess,tempfile,html,collections,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
L,N=sys.argv[1:3];os.chdir(os.path.dirname(os.path.abspath(__file__)));B=os.path.expanduser(f'~/Desktop/numerologia/numerologia-{L}/.taller/tienda_pdf/')
d=fitz.open(B+N+'.pdf');key=[l.split('=',1)[1].strip().strip('"') for l in open(os.path.expanduser('~/.config/herrero/gemini.env')) if 'KEY' in l][0]
def lineas(p):
    o=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['text'].strip():
                    b=list(s['bbox']);oy=s['origin'][1]
                    b[1]=round(oy,0)-.757*s['size'];b[3]=round(oy,0)+.25*s['size']   # letra de reemplazo: caja mas alta
                    o.append([*b,s['text'],round(s['size'],1)])
    o.sort(key=lambda s:(round(s[3]-.25*s[5]),s[0]));r=[]
    for s in o:   # une spans del mismo renglon
        q=next((q for q in r[::-1][:12] if abs((q[1]+q[3])/2-(s[1]+s[3])/2)<s[5]*.35 and abs(q[5]-s[5])<.6 and -5<s[0]-q[2]<s[5]*(1.1 if s[5]>9 else 1.6)),None)
        if q: q[4]+=('' if q[4].endswith(' ') or s[4].startswith(' ') or s[0]-q[2]<s[5]*.12 else ' ')+s[4];q[2]=max(q[2],s[2]);q[1]=min(q[1],s[1]);q[3]=max(q[3],s[3])
        else: r.append(list(s))
    return r
def parrafos(p):
    P=[]
    for l in sorted(lineas(p),key=lambda l:(l[1],l[0])):
        q=next((q for q in P[::-1] if q['z']==l[5] and abs(q['x']-l[0])<2.5 and 0<l[1]-q['L'][-1][1]<l[5]*1.75 and (q['L'][-1][2]>q['x']+.62*(max(m[2] for m in q['L'])-q['x']) ) and not (q['L'][-1][4].rstrip().endswith((':','…')) and l[5]<12 and q['L'][-1][2]<430)),None)
        if q: q['L'].append(l)
        else: P.append(dict(z=l[5],x=l[0],L=[l]))
    for q in P:
        t=''
        for l in q['L']: t=(t[:-1] if re.search(r'[a-zà-ž]-$',t) and re.match(r'[a-zà-ž]',l[4]) else t+(' ' if t else ''))+l[4].strip()
        q['t']=re.sub(r'\s+',' ',t)
    for c in [c for c in P if len(c['t'])==1 and c['z']>=30 and c['t'].isalpha()]:   # letra capital
        m=[q for q in P if q is not c and 0<q['x']-c['L'][0][2]<14 and abs(q['L'][0][1]-c['L'][0][1])<c['z']*.8 and q['z']<13]
        if m: m[0]['cap']=c;m[0]['t']=c['t']+m[0]['t']
    return P
R={'fr':"Rewrite so EVERYTHING addresses one woman reader as 'tu' (te, toi, ton, ta, tes, imperative 2nd singular: écris, prends). No 'vous/votre/vos/-ez' may remain, unless clearly speaking to several people inside a quoted phrase addressed to a group. Past participles/adjectives about the reader feminine. Also fix real spelling/grammar errors and leftover English words (KEY TAKEAWAY = À RETENIR, WATCH OUT = ATTENTION).",'da':"Fix only real errors: spelling, grammar, invented or non-Danish words (e.g. 'rensningsgiver' -> 'renser', 'ro-body' -> 'krop', 'Dry pres' -> 'Drys'), wrong gender, and leftover English words or labels (KEY TAKEAWAY = VIGTIGST, WATCH OUT = PAS PÅ, 6 KAPITELS = 6 KAPITLER). Keep du-form. Do not restyle correct sentences."}
R.update({'hr':"Rewrite so EVERYTHING addresses one woman reader informally as 'ti' (tebe, ti, tvoj, 2nd person singular verbs and imperatives: napiši, uzmi, izračunaj, možeš, imaš). No 'Vi/Vas/Vam/Vaš' and no 2nd person plural verbs (-ite, -jte, -ete, -ate, ste) may remain, unless clearly speaking to several people inside a quoted phrase. Past participles/adjectives about the reader feminine only, never 'la/o' or 'Spremna/Spreman' pairs. Standard Croatian (ijekavian), no Serbian forms. Also fix real spelling/grammar/case errors, nonsense literal translations, and leftover English words or labels (KEY TAKEAWAY = ZAPAMTI, WATCH OUT = PAZI, NOTE = NAPOMENA, TIP = SAVJET, CHAPTERS = POGLAVLJA).",
'nl':"Rewrite so EVERYTHING addresses one reader informally as 'je/jij/jouw' (never 'u/uw/uzelf'), with matching verb forms. Natural Dutch from the Netherlands. Also fix real spelling/grammar errors (de/het, d/t), nonsense literal translations, and leftover English or German words or labels (KEY TAKEAWAY = ONTHOUD, WATCH OUT = LET OP, NOTE = NOTITIE, CHAPTERS = HOOFDSTUKKEN)."})
R.update({'it':"Rewrite so EVERYTHING addresses one woman reader informally as 'tu' (te, ti, tuo, 2nd person singular verbs and imperatives: scrivi, prendi, calcola). No 'voi/vostro/Lei' and no -ate/-ete/-ite imperatives may remain, unless clearly speaking to several people inside a quoted phrase. Past participles/adjectives about the reader feminine only, never 'o/a' pairs. Natural standard Italian. Also fix real spelling/grammar errors, nonsense literal translations, invented words, and leftover English or Spanish words or labels (KEY TAKEAWAY = DA RICORDARE, WATCH OUT = ATTENZIONE, NOTE = NOTA, TIP = CONSIGLIO, CHAPTERS = CAPITOLI).",
'pl':"Rewrite so EVERYTHING addresses one woman reader informally as 'ty' (ciebie, ci, twój, 2nd person singular verbs and imperatives: napisz, weź, oblicz). No 'Pani/Pan/Państwo/wy/wasz' and no 2nd person plural verbs (-cie) may remain, unless clearly speaking to several people inside a quoted phrase. Past tense and adjectives about the reader feminine only (zrobiłaś, gotowa, sama), never masculine or 'łeś/łaś' pairs. Natural standard Polish with correct cases. Also fix real spelling/grammar/case errors, nonsense literal translations, invented words, and leftover English words or labels (KEY TAKEAWAY = ZAPAMIĘTAJ, WATCH OUT = UWAGA, NOTE = NOTATKA, TIP = WSKAZÓWKA, CHAPTERS = ROZDZIAŁY)."})
R=R[L]
def ask(lote):
    p=f"You are a native {dict(fr='French (France)',da='Danish',hr='Croatian',nl='Dutch (Netherlands)',it='Italian (Italy)',pl='Polish (Poland)')[L]} copy editor for a numerology ebook. {R} Keep meaning, tone, ALL numbers, letters and symbols exactly, similar or shorter length, keep capitals/letter-spaced style as normal text without extra spaces. Input: JSON of paragraphs {{id:text}}. Return a JSON object with ONLY the paragraphs that change, {{id:new text}}; {{}} if none.\n\n"+json.dumps(lote,ensure_ascii=False)
    b={'contents':[{'parts':[{'text':p}]}],'generationConfig':{'responseMimeType':'application/json','temperature':0}}
    MO=['gemini-3-flash-preview','gemini-3.5-flash-lite','gemini-3.1-flash-lite','gemini-flash-lite-latest','gemini-3.1-flash-lite-preview']
    import random;random.shuffle(MO)
    for v in range(6):
        for m in MO:
            try:
                q=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',json.dumps(b).encode(),{'Content-Type':'application/json','x-goog-api-key':key})
                j=json.loads(json.load(urllib.request.urlopen(q,timeout=60))['candidates'][0]['content']['parts'][0]['text'])
                j=j if isinstance(j,dict) else {k:v for x in j for k,v in x.items()}
                return {k:str(j.get(k,lote[k])) for k in lote}
            except Exception as e: x=str(e)
        time.sleep(6+4*v)
    print('FALLO',N,list(lote)[:2],x);return {}
PG=[parrafos(p) for p in d];T={f'{i}.{k}':q['t'] for i,P in enumerate(PG) for k,q in enumerate(P) if len(q['t'])>2 and re.search('[a-zA-Zà-ž]{2}',q['t'])}
ch=f'rep/{L}_{N}.json';VO={'hr':re.compile(r"\b(Vi|Vas|Vam|Vama|Vaš\w*|vaš\w*|ste|niste|biste|ćete|nećete)\b|\b(?!Vrite\b|deset|dvanest)\w{2,}(?:[ia]jte|ujte|ijte|ejte|ažite|išite|mite|nite|rite|dite|tite|lite|vite|bite|ožete|mate|elite)\b|\b\w+la/la?o?\b",re.I),'nl':re.compile(r"\b(u|uw|uzelf)\b",re.I),'it':re.compile(r"\b(voi|vostr[oaie]|siete|avete|potete|dovete|volete|sapete|fate|scrivete|prendete|leggete|mettete|ripetete|calcolate|\w+[oe]/a)\b",re.I),'pl':re.compile(r"\b(Pani|Pana|Panią|Państw\w+|Wy|Was|Wam|Wami|wasz\w*|jesteście|macie|możecie|chcecie|\w+(?:jcie|źcie|ńcie|szcie|łeś|liście|łyście)|\w+łaś/\w+|\w+y/a)\b")}[L];dig=lambda s:sorted(re.sub(r'\D','',s))
C=json.load(open(ch)) if os.path.exists(ch) else {}
K=list(T);lot=lambda ks,n:[{k:T[k] for k in ks[i:i+n]} for i in range(0,len(ks),n)]
def corre(ks,n):
    for r in TP(3).map(ask,lot(ks,n)): C.update(r);json.dump(C,open(ch,'w'),ensure_ascii=False,indent=0)
corre([k for k in K if k not in C],40)
if '-c' not in sys.argv:
    for _ in range(2):
        f=[k for k in K if VO.search(C.get(k,T[k]))]
        if f: corre(f,12)
print(N,'SIN REVISAR',len([k for k in K if k not in C]))
nor=lambda s:re.sub(r'\s','',s).upper()
C0=dict(C)   # para el polaco: conserva las correcciones que solo juntan letras separadas
C={k:v for k,v in C.items() if k in T and nor(v)!=nor(T[k])}
fz=f'rep/forz_{L}_{N}.json';FZ=json.load(open(fz)) if os.path.exists(fz) else {}
C.update(FZ);C={k:v for k,v in C.items() if not k.startswith('0.')}   # la tapa no se toca
LB={'hr':dict(KEYTAKEAWAY='ZAPAMTI',WATCHOUT='PAZI',NOTE='NAPOMENA',TIP='SAVJET'),'nl':dict(KEYTAKEAWAY='ONTHOUD',WATCHOUT='LET OP',NOTE='NOTITIE'),'it':dict(KEYTAKEAWAY='DA RICORDARE',WATCHOUT='ATTENZIONE',NOTE='NOTA',TIP='CONSIGLIO'),'pl':dict(KEYTAKEAWAY='ZAPAMIĘTAJ',WATCHOUT='UWAGA',NOTE='NOTATKA',TIP='WSKAZÓWKA')}[L]
T.update({f'{i}.{k}':q['t'] for i,P in enumerate(PG) for k,q in enumerate(P) if re.sub(r'\s','',q['t']).upper() in LB})   # T I P, N O T E
C.update({k:LB[re.sub(r'\s','',t).upper()] for k,t in T.items() if re.sub(r'\s','',t).upper() in LB})
rej=[k for k,v in C.items() if k in T and dig(str(v))!=dig(T[k]) and k not in FZ];C={k:str(v) for k,v in C.items() if k in T and str(v)!=T[k] and k not in rej}
if L=='pl': C={**{k:(str(C0[k]) if k in C0 and nor(str(C0[k]))==nor(t) else t) for k,t in T.items() if re.search('[ąćęłńóśźż]',t,re.I) and not k.startswith('0.')},**C}   # el generador corre las tildes polacas: se recompone todo
F="<!doctype html><html lang=%s><meta charset=utf-8><style>@import url('https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..700&family=Archivo:wdth,wght@100..125,400..800&display=swap');@page{size:595.92pt 841.92pt;margin:0}*{box-sizing:border-box;margin:0;padding:0}.g{position:relative;width:595.92pt;height:841.9pt;overflow:hidden;page-break-after:always}.t{position:absolute;font-optical-sizing:auto;-webkit-hyphens:auto;hyphens:auto}</style>"%L
h=F;pgs=[]
for i,P in enumerate(PG):
    E=[(q,C[f'{i}.{k}']) for k,q in enumerate(P) if f'{i}.{k}' in C]
    if not E: continue
    for q,t in list(E):
        if 'cap' in q:
            E.remove((q,t));E.append((q,t[1:].lstrip()))
            if t[0].upper()!=q['cap']['t'].upper(): E.append((q['cap'],t[0].upper()))
    pg=d[i];pgs.append(i);h+='<div class=g>';px=pg.get_pixmap(dpi=144);A=np.frombuffer(px.samples,np.uint8).reshape(px.h,px.w,px.n)[...,:3]
    cols=sorted({round(q['x']) for q in P})
    for q,t in E:
        x0=q['x'];y0=min(l[1] for l in q['L']);y1=max(l[3] for l in q['L']);x1=max(l[2] for l in q['L']);z=q['z'];n=len(q['L'])
        a=A[int(y0*2):int(y1*2),int(x0*2):int(x1*2)].reshape(-1,3).astype(int);v,c=np.unique(a//4,axis=0,return_counts=True);bg=v[c.argmax()]*4;df=np.abs(a-bg).sum(1);col=np.median(a[df>=np.percentile(df,98.5)],axis=0).astype(int)
        gen=[m['x'] for m in P if m is not q and m['x']>x0+15 and min(l[1] for l in m['L'])<y1-1 and max(l[3] for l in m['L'])>y0+1]
        der=(min(gen)-6) if gen else (x1+30 if z>=30 and len(t)==1 else 539 if x0<300 or x1>430 else max(x1+4,539))
        fondo=A[int((y0+y1))][int(min(der,560)*2)-1]
        if x0>=70 and not gen and x1<=519 and np.abs(A[int(y0+y1)][int(530*2)].astype(int)-A[int(y0+y1)][int(562*2)].astype(int)).sum()>12: der=519   # recuadro
        if x0+x1>590 and x0>300 and x1>530: al='right'
        else: al='justify' if n>1 and z in(10.8,) else 'left'
        pit=(q['L'][-1][1]-q['L'][0][1])/(n-1) if n>1 else z*1.62;fam='Archivo' if z<=9.5 else 'Fraunces' if z>=12.5 else 'Newsreader';ital=z==19.0
        sub=L=='pl' and z==13.5 and any(m['z']>=25 for m in P);ital=ital or sub   # bajada de capitulo en italica y titulos sin cortar palabras
        if sub: fam='Newsreader'
        up=q['t'].upper()==q['t'] and z<=11 and len(q['t'])>2;w={'Archivo':650,'Fraunces':600,'Newsreader':400}[fam] if not ital else 400 if sub else 500
        ls=0
        if up:
            f0=sum(len(l[4]) for l in q['L']);ls=.13
        st=f"left:{x0 if al!='right' else 57}pt;width:{(der-x0) if al!='right' else x1-57}pt;top:{(q['L'][0][1]+q['L'][0][3])/2-pit/2:.2f}pt;font:{'italic ' if ital else ''}{w} {z}pt/{pit:.2f}pt {fam};{'font-stretch:112%;' if fam=='Archivo' else ''}color:rgb({col[0]},{col[1]},{col[2]});text-align:{al};letter-spacing:{ls}em;{'hyphens:none;-webkit-hyphens:none;' if L=='pl' and z>=12.5 else ''}{'text-align:left;' if L=='pl' and z>=12.5 and al!='right' else ''}{'text-transform:uppercase;' if up else ''}"
        h+=f'<div class=t data-n={n} data-p={pit} style="{st}">{html.escape(t)}</div>'
        for l in q['L']: pg.add_redact_annot(fitz.Rect(l[0]-.5,l[1]+(l[3]-l[1])*.12,l[2]+(.6*z if L=='pl' and z>=13 else .5),l[3]-(l[3]-l[1])*.12),fill=False)
    pg.apply_redactions(images=0,graphics=0);h+='</div>'
h+="<script>document.fonts.ready.then(()=>document.querySelectorAll('.t').forEach(e=>{let s=parseFloat(e.style.fontSize),s0=s;const H=e.dataset.n*e.dataset.p*4/3+2;while((e.scrollHeight>H||e.scrollWidth>e.clientWidth+1)&&s>s0*.78){s-=.1;e.style.fontSize=s+'pt'}if(e.scrollHeight>H)document.title+=' DESB:'+e.textContent.slice(0,40)}))</script>"
if pgs:
    f=os.path.abspath(f'rep/{L}_{N}');open(f+'.html','w').write(h);CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';u=tempfile.mkdtemp()
    subprocess.run([CH,'--headless=new','--no-pdf-header-footer','--virtual-time-budget=15000','--user-data-dir='+u,'--print-to-pdf='+f+'.pdf','file://'+f+'.html'],capture_output=True,timeout=120)
    o=fitz.open(f+'.pdf');assert len(o)==len(pgs),(len(o),len(pgs))
    for k,i in enumerate(pgs): d[i].show_pdf_page(d[i].rect,o,k)
    print(N,'desbordes',re.findall('DESB:[^D]*',(o.metadata or {}).get('title') or ''))
json.dump({k:[T[k],json.load(open(ch)).get(k)] for k in rej},open(f'rep/rej_{L}_{N}.json','w'),ensure_ascii=False,indent=0)
for f,pg_,xo in json.load(open('fotos.json')).get(L+'_'+N,[]):   # fotos que no van con el tema
    im_=max(d[pg_].get_images(full=True),key=lambda m:m[2]*m[3]);d[pg_].replace_image(im_[0],filename=f)
d.save(B+N+'_ok.pdf',garbage=4,deflate=True)
t='\n'.join(p.get_text() for p in fitz.open(B+N+'_ok.pdf'));q=[k for k in T if VO.search(C.get(k,T[k]))]
print(N,len(d),'pags, parrafos',len(T),'cambiados',len(C),'rechazados por numeros',[(k,T[k][:60]) for k in rej][:3],'formal que queda',[(k,C.get(k,T[k])[:80]) for k in q][:6],os.path.getsize(B+N+'_ok.pdf')//1024,'KB')
