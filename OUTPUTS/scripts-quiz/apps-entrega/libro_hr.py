# Copia de libro_sl.py para croata (č ć đ š ž): pypdf separa esas letras. 26/12/2026
import fitz,re,html,unicodedata
ETQ={'KEY TAKEAWAY':'Najvažnije','WATCH OUT':'Pozor','PRO TIP':'Savjet','TIP':'Savjet','NOTE':'Napomena','EXAMPLE':'Primjer'}
def une(a,b): return a[:-1]+b if re.search(r'[a-zčćđšž][-\u00ad]$',a) else a+' '+b
def n(t): return ''.join(unicodedata.normalize('NFKC',c) if 0x2E80<=ord(c)<=0x2FDF or 0xF900<=ord(c)<=0xFAFF else c for c in t)
def cap_html(f):
    caps=[];cur=None
    for p in fitz.open(f):
        L=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                sp=[s for s in l['spans'] if s['text'].strip()]
                if not sp: continue
                s=max(sp,key=lambda s:len(s['text'])); L.append([l['bbox'][1],l['bbox'][0],round(s['size'],1),n(''.join(s['text'] for s in l['spans'])).strip(),l['bbox'][3],l['bbox'][2],s['origin'][1]])
        t34=sorted(l for l in L if 32<=l[2]<=36 and len(l[3])>1)
        if t34:
            cur={'t':' '.join(l[3] for l in t34),'intro':' '.join(l[3] for l in sorted(L) if 13.2<=l[2]<=13.8),'b':[]}; caps.append(cur); continue
        if cur is None: continue
        dc=[l for l in L if l[2]>=40 and len(l[3])==1]
        L=[l for l in L if l[2]<26 and l[1]>=0 and not re.fullmatch(r'[“”"◆\-–—\d\s]+',l[3])]
        prev=None; lab=None; L.sort(key=lambda l:(round(l[0]),l[1])); first=True
        for y,x,sz,t,y2,x2,yb in L:   # interlineado por línea de base: las tildes corren el bbox
            if sz<=8.6:
                k=re.sub(r'\s','',t).upper(); m=[v for q,v in ETQ.items() if q.replace(' ','')==k]
                if m: lab=m[0]; prev=None
                continue   # pies de foto y folios
            tipo='h' if 12.4<=sz<=16.5 else 'q' if sz>16.5 else 'box' if lab else ('li' if x>=70 and not (dc and y<dc[0][4]+4) else 'p')
            t=re.sub(r'^[—–-]\s*','',t) if tipo=='h' else t
            if first and dc and tipo=='p': t=dc[0][3]+t; first=False
            B=cur['b']; last=B[-1] if B else None
            gap=yb-prev[0] if prev else None
            sigue=last and last[0]==tipo and gap is not None and gap<= sz*(1.75 if tipo in('p','h','q','box') else 1.75)
            if tipo=='box' and gap is not None and gap>sz*2: lab=None; tipo='p'; sigue=False
            if not sigue and gap is None and last and last[0]==tipo and tipo in('p','li','box') and not re.search(r'[.:?!”"«)]$',last[1]): sigue=True
            if tipo=='li' and last and last[0]=='li' and t[:1].islower() and not re.search(r'[.:;?!,]$',last[1]): sigue=True
            if sigue: last[1]=une(last[1],t)
            else: B.append([tipo,t,lab])
            if tipo!='box': lab=None
            prev=(yb,)
    out=[]
    for c in caps:
        h=f'<p class="lead">{html.escape(c["intro"])}</p>'; ul=False
        for t,x,lb in c['b']:
            x=html.escape(x,quote=False)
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
    nue=re.sub(r'\W','',re.sub('<[^>]+>','',''.join(t+h for t,_,h in C))); tot=re.sub(r'\W','',n(''.join(p.get_text() for p in d))); print('letras PDF/app',len(tot),len(nue)); print(C[1][2])
    print(re.findall(r'.{15} [čćđšž] .{10}',''.join(h for _,_,h in C))[:5])
