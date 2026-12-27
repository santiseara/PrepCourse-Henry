# Lector de los PDF de Impul en coreano (sale de libro_ja.py; los renglones se unen con espacio salvo palabra partida).
import fitz,re,html,unicodedata,json,os
ETQ={'KEY TAKEAWAY':'핵심','WATCH OUT':'주의','PRO TIP':'팁','TIP':'팁','NOTE':'메모','EXAMPLE':'예시'}
def n(t): return ''.join(unicodedata.normalize('NFKC',c) if 0x2E80<=ord(c)<=0x2FDF or 0xF900<=ord(c)<=0xFAFF else c for c in t)
U={};FALTA=set()
def une(a,b):
    k=a+'\n'+b
    if k not in U: FALTA.add(k)
    return ' ' if U.get(k,True) else ''
def junta(L):
    r=L[0]
    for a,b in zip(L,L[1:]): r+=une(a,b)+b
    return r
def cap_html(f):
    U.update(json.load(open(os.path.join(os.path.dirname(f),'uniones.json'))))
    caps=[];cur=None
    for p in fitz.open(f):
        L=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                sp=[s for s in l['spans'] if s['text'].strip()]
                if not sp: continue
                s=max(sp,key=lambda s:len(s['text'])); L.append([l['bbox'][1],l['bbox'][0],round(s['size'],1),n(''.join(s['text'] for s in l['spans'])).strip(),l['bbox'][3],l['bbox'][2]])
        t34=sorted(l for l in L if 32<=l[2]<=36 and len(l[3])>1)
        if t34:
            cur={'t':junta([l[3] for l in t34]),'intro':junta([l[3] for l in sorted(L) if 13.2<=l[2]<=13.8]or['']),'b':[]}; caps.append(cur); continue
        if cur is None: continue
        dc=[l for l in L if l[2]>=40 and re.fullmatch(r'\w',l[3])]
        L=[l for l in L if l[2]<26 and l[1]>=0 and not re.fullmatch(r'[“”"◆\-–—\d\s]+',l[3])]
        prev=None; lab=None; L.sort(key=lambda l:(round(l[0]),l[1])); first=True
        for y,x,sz,t,y2,x2 in L:
            if sz<=8.6:
                k=re.sub(r'\s','',t).upper(); m=[v for q,v in ETQ.items() if q.replace(' ','')==k]
                if m: lab=m[0]; prev=None
                continue   # pies de foto y folios
            crudo=t
            tipo='h' if 12.4<=sz<=16.5 else 'q' if sz>16.5 else 'box' if lab else ('li' if x>=70 and not (dc and y<dc[0][4]+4) else 'p')
            t=re.sub(r'^[—–-]\s*','',t) if tipo=='h' else t
            if first and dc and tipo=='p': t=dc[0][3]+t; first=False
            B=cur['b']; last=B[-1] if B else None
            gap=y-prev[0] if prev else None
            sigue=last and last[0]==tipo and gap is not None and gap<= sz*(1.75 if tipo in('p','h','q','box') else 1.75)
            if tipo=='box' and gap is not None and gap>sz*2: lab=None; tipo='p'; sigue=False
            if sigue: last[1]+=une(prev[1],crudo)+t
            else: B.append([tipo,t,lab])
            if tipo!='box': lab=None
            prev=(y,crudo)
    out=[]
    for c in caps:
        h=f'<p class="lead">{html.escape(c["intro"])}</p>'; ul=False
        for t,x,lb in c['b']:
            x=html.escape(x.replace('돌아오요','돌아와요'),quote=False)
            if ul and t!='li': h+='</ul>'; ul=False
            if t=='h': h+=f'<h3>{x}</h3>'
            elif t=='box': h+=f'<div class="box"><b>{lb}</b>{x}</div>'
            elif t=='q': h+=f'<blockquote>{x}</blockquote>'
            elif t=='li':
                if not ul: h+='<ul>'; ul=True
                h+=f'<li>{x}</li>'
            else: h+=f'<p>{x}</p>'
        if ul: h+='</ul>'
        out.append((c['t'],c['intro'],h))
    return out
if __name__=='__main__':
    import sys
    from collections import Counter
    d=fitz.open(sys.argv[1]); c=Counter((round(s['size'],1),) for p in d for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] for _ in s['text'].strip()); print(c.most_common(12))
    C=cap_html(sys.argv[1]); print([(t,len(h)) for t,_,h in C])
    nue=re.sub(r'\W','',re.sub('<[^>]+>','',''.join(t+h for t,_,h in C))); tot=re.sub(r'\W','',n(''.join(p.get_text() for p in d))); print('letras PDF/app',len(tot),len(nue)); print('uniones sin dato',len(FALTA),list(FALTA)[:5]); print(C[1][2])
    lat=Counter(re.findall(r'[A-Za-zА-я]{3,}',''.join(p.get_text() for p in d))); print(lat.most_common(12))
