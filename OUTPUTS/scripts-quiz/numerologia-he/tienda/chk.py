import re,datetime,sys
red=lambda n: n if n<10 else red(sum(map(int,str(n))))
def B2(f):
    T={k:[] for k in range(1,10)};d=datetime.date(2027,1,1)
    while d.year==2027: T[red(red(d.day)+red(d.month)+red(2027))].append(d.day);d+=datetime.timedelta(1)
    t=open(f).read();P=re.split(r'\n--(\d+)--\n','\n'+t);pg={int(P[i]):P[i+1] for i in range(1,len(P),2)}
    st=[p for p in pg if re.search(r'מספר גורל :?\d',pg[p]) and 'ק ר פ' in pg[p]];st.append(max(pg)+1)
    for a,b in zip(st,st[1:]):
        s='\n'.join(pg[p] for p in range(a,b) if p in pg);k=int(re.search(r'מספר גורל :?(\d)',s)[1])
        q=[int(m[1]) for l in s.split('\n') if (m:=re.fullmatch(r'(\d{1,2})(?: ב\S+)?[ .,]*',l.strip()))]
        # esperado como subsecuencia
        i=0
        for x in q:
            if i<len(T[k]) and x==T[k][i]: i+=1
        print(k,'ok' if i==len(T[k]) else f'llega a {i}/{len(T[k])}',end=' | ')
    print()
def gen(f):
    v=open(f).read();return len(re.findall(r"(?<![א-ת])[התיא]/[א-ת]{2}",v))
if __name__=='__main__':
    for n in sys.argv[1:]:
        print(n,'genero mezclado:',gen(f'pdf/ni_{n}_d.txt'))
        if n=='B2': B2('pdf/ni_B2_d.txt')
