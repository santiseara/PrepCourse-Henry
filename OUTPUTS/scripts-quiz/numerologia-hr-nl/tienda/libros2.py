# regalos 2 (fechas 2027) y 3 (hojas) en FR y DA -> ../../../numerologia-L/ebooks ; uso: libros.py L
import datetime,calendar,subprocess,os,sys,tempfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L=sys.argv[1];red=lambda n: n if n<10 else red(sum(map(int,str(n))))
num=lambda d: red(red(d.day)+red(d.month)+red(d.year))
CSS='''@import url('https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;700;900&family=Noto+Sans:wght@400;600;800&display=swap');
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font:400 12.2pt/1.58 "Noto Sans";color:#22201d;-webkit-print-color-adjust:exact}
.p{width:210mm;height:297mm;padding:22mm 20mm 18mm;background:#faf5ef;page-break-after:always;position:relative;overflow:hidden}.p:after{content:attr(data-n);position:absolute;bottom:9mm;left:0;right:0;text-align:center;font-size:9pt;color:#a08a6a}
.tapa{background:radial-gradient(80% 60% at 50% 45%,#5a2a86,#2c0f4d 65%,#190730);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.tapa:after{content:""}.tapa .m{position:absolute;inset:11mm;border:1px solid #d9a648}.tapa h1{font:900 44pt/1.15 "Frank Ruhl Libre";color:#f3cd70;margin:8mm 0}.tapa p{font-size:16pt}.tapa .n{font:700 60pt "Frank Ruhl Libre";color:#f3cd70}
h2{font:900 24pt/1.2 "Frank Ruhl Libre";color:#3b1a63;margin-bottom:5mm;padding-bottom:3mm;border-bottom:2px solid #e0a03a}h3{font:700 15pt/1.3 "Frank Ruhl Libre";color:#a8690a;margin:4.5mm 0 1.5mm}p{margin-bottom:3mm}ol,ul{padding-left:7mm;margin-bottom:4mm}li{margin-bottom:1.6mm}
.c{background:#f3e9d6;border-left:4px solid #c08a2a;padding:4mm 5mm;margin:4mm 0;border-radius:3px}table{border-collapse:collapse;width:100%;margin:3mm 0}td,th{border:1px solid #cdb88f;text-align:center;padding:2mm}th{background:#3b1a63;color:#fff;font-weight:600}
.cal{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm 5mm}.cal div.q{background:#fff;border:1px solid #e4d5b8;border-radius:4px;padding:2mm}.cal b.t{display:block;text-align:center;color:#3b1a63;font-size:10.5pt}.cal .g{display:grid;grid-template-columns:repeat(7,1fr);font-size:8pt;line-height:4.5mm;text-align:center;color:#8c857a}.cal .g u{text-decoration:none;font-weight:600;color:#c08a2a}.cal .s{background:#e0a03a;color:#2a1240;font-weight:800;border-radius:50%}
.l{border-bottom:1px solid #a99b84;height:11mm}.k{display:grid;grid-template-columns:repeat(12,1fr)}.k i{border:1px solid #b9a478;height:11mm;background:#fff}.r{display:flex;align-items:center;gap:3mm;margin:3mm 0;font-size:12.6pt}.r s{text-decoration:none;flex:1;border-bottom:1.5px solid #6e6252;height:9mm}.x{display:inline-block;border:1.5px solid #6e6252;width:12mm;height:11mm;background:#fff;vertical-align:middle}'''
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def libro(nom,sal,P):
    b=''.join(f'<section class="p {"tapa" if i==0 else ""}" data-n="{i+1}">{x}</section>' for i,x in enumerate(P));f=f'mio/{L}_{nom}'
    open(f+'.html','w').write(f'<!doctype html><html lang={L}><meta charset=utf-8><title>{sal}</title><style>{CSS}</style>{b}</html>')
    subprocess.run([CH,'--headless=new','--no-pdf-header-footer','--virtual-time-budget=9000','--user-data-dir='+tempfile.mkdtemp(),'--print-to-pdf='+os.path.abspath(f+'.pdf'),'file://'+os.path.abspath(f+'.html')],stderr=subprocess.DEVNULL,timeout=60)
    import fitz;d=fitz.open(f+'.pdf');print(L,nom,len(d),'paginas, esperadas',len(P));os.makedirs(f'../../../numerologia-{L}/ebooks',exist_ok=True);d.save(f'../../../numerologia-{L}/ebooks/{sal}.pdf',garbage=4,deflate=True)
A=[11,22,33,44,88];ABC=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ',(list(range(1,10))*3)[:26]))
def suma(n): return sum(ABC.get(c,0) for c in n.upper())
_=list(ABC.items());TL='<table>'+''.join('<tr>'+''.join(f'<td style="font-size:14pt"><b>{a}</b> = {n}</td>' for a,n in _[i:i+6])+'</tr>' for i in range(0,26,6))+'</table>'
R=lambda t:f'<div class="r">{t}<s></s></div>';B='<span class="x"></span>'
exec(open(f'lib_{L}.py').read())
TM=f'<table><tr><th>{TMh[0]}</th><th>{TMh[1]}</th></tr>'+''.join(f'<tr><td style="font-size:14pt">{i} {ou} {i+5}</td><td style="font-size:16pt"><b>{A[i]}</b></td></tr>' for i in range(5))+'</table>'
def cal(k):
    o='';n=0;c=calendar.Calendar(firstweekday=0)
    for m in range(1,13):
        g=''.join(f'<u>{x}</u>' for x in DS)
        for d in c.itermonthdates(2027,m):
            if d.month!=m: g+='<span></span>'
            elif num(d)==k: g+=f'<span class="s">{d.day}</span>';n+=1
            else: g+=f'<span>{d.day}</span>'
        o+=f'<div class="q"><b class="t">{MES[m-1]}</b><div class="g">{g}</div></div>'
    return f'<div class="cal">{o}</div>',n
def b2():
    t=T2;I=list(ACC.items());P=[f'<div class="m"></div>{t["tapa"]}<div class="n">2027</div><p>{marca}</p>',t['p1'],t['p2']]
    for z in(I[:5],I[5:]): P.append(f'<h2>{t["acc"]}</h2>'+''.join(f'<h3>{k} · {a}</h3><p>{b}</p>' for k,(a,b,c) in z))
    P.append(t['p5']);tot=0
    for k in range(1,10):
        c,n=cal(k);tot+=n;a,b,q=ACC[k];P.append(f'<h2>{t["cab"](k,n)}</h2>{c}<p style="margin-top:5mm"><b>{a}.</b> {b}</p><div class="c"><b>{t["q"]}</b> {q}</div>')
    assert tot==365
    for i in range(12): P.append(f'<h2>{t["seg"]} · {MES[i]} 2027</h2>{R(t["mis"])}<table><tr><th style="width:22mm">{t["th"][0]}</th>'+''.join(f'<th>{x}</th>' for x in t['th'][1:])+'</tr>'+'<tr><td style="height:24mm"></td><td></td><td></td><td></td></tr>'*5+f'</table>{R(t["apr"])}{R("")}')
    libro('B2',S[0],P)
def b3():
    t=T3;Q=[f'<div class="m"></div>{t["tapa"]}<p>{marca}</p>',t['p1']]
    for w in t['quien']: Q.append(f'<h2>{t["des"]} · {w}</h2>{R(t["nom"])}{R(t["fn"])}<h3>{t["pas"][0]}</h3><p>{B} + {B} = {B} &nbsp; {t["si"]} {B} + {B} = {B}</p><h3>{t["pas"][1]}</h3><p>{B} + {B} = {B}</p><h3>{t["pas"][2]}</h3><p>{B} + {B} + {B} + {B} = {B} &nbsp; {t["lu"]} {B} + {B} = {B}</p><h3>{t["pas"][3]}</h3><p>{B} + {B} + {B} = {B} &nbsp; {t["lu"]} {B} + {B} = {B}</p><h3>{t["des"]}</h3><p><span class="x" style="width:32mm;height:24mm"></span></p><div class="c">{t["nota"]}</div>')
    K=lambda x:f'<h3>{x}</h3><p style="margin:0">{t["lv"][0]}</p><div class="k">{"<i></i>"*12}</div><p style="margin:0">{t["lv"][1]}</p><div class="k">{"<i></i>"*12}</div>'
    v=[ABC[c] for c in (n1+n2).upper()];s=sum(v);r=f'{" + ".join(str(s))} = {red(s)}' if s%10+s//10<10 else f'{" + ".join(str(s))} = {sum(map(int,str(s)))}, {" + ".join(str(sum(map(int,str(s)))))} = {red(s)}'
    for w in t['quien']: Q.append(f'<h2>{t["nn"]} · {w}</h2>'+''.join(K(x) for x in t['part'])+f'{R(t["sl"])}{R(t["rl"])}<div class="c">{t["ejn"]}{"&nbsp;:" if L=="fr" else ":"} {n1} {n2} = {" + ".join(map(str,v))} = {s}. {t["ej2"]}{"&nbsp;:" if L=="fr" else ":"} {r}.</div>')
    m=t['ml'];Q.append(f'<h2>{t["ma"]}</h2>'+''.join(map(R,m[:5]))+TM+R(m[5])+f'<div class="c">{t["mej"]}</div>')
    for i,(n,z) in enumerate(t['no']): Q.append(f'<h2>{n} · {z}</h2>{R(t["fh"])}<ul>'+''.join(f'<li>{x}</li>' for x in (t['a1'] if i==0 else t['a2']+([t['a3']] if i==2 else [])))+f'</ul><h3>{t["an"]}</h3>'+'<div class="l"></div>'*4+f'<h3>{t["ma2"]}</h3>'+'<div class="l"></div>'*5)
    Q.append(f'<h2>{t["s7"]}</h2><table><tr><th style="width:18mm">{t["th7"][0]}</th><th>{t["th7"][1]}</th><th>{t["th7"][2]}</th></tr>'+''.join(f'<tr><td style="height:26mm"><b>{i}</b></td><td></td><td></td></tr>' for i in range(1,8))+'</table>')
    libro('B3',S[1],Q)
if __name__=='__main__': b2();b3()
