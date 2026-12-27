# -*- coding: utf-8 -*-
"""Arma los 4 PDF de los pospagos de Yoga por Dentro desde los .txt. python3 pdf.py"""
import re,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.abspath(__file__)); W=os.path.expanduser('~/Desktop/yoga-por-dentro-ar/upsells')
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
P=[('1-colega','El Colega<br>de Anatomía','Tu consulta de cada clase, en el celu y a cualquier hora','s2','#234A59','#E3EEF0'),
('2-grupo-lleno','Grupo<br>Lleno','30 días para sumar alumnos a tus clases, con los mensajes ya escritos','s3','#9A412B','#F8E6DD'),
('3-savasana','Savasana','21 relajaciones guiadas, listas para leer en voz alta','s1','#34305C','#E8E6F3'),
('4-talleres','Taller<br>de Dos Horas','Cuatro talleres armados minuto por minuto','s4','#4F5B28','#ECEFDC')]
def inl(t):
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t); return re.sub(r'\[([^\]]+)\]',r'<i class=v>[\1]</i>',t)
def body(txt):
    o=[];L=txt.split('\n');i=0;lst=None
    def cl():
        nonlocal lst
        if lst:o.append(f'</{lst}>');lst=None
    while i<len(L):
        l=L[i].rstrip()
        m=re.match(r'(\d+)\. (.+)',l)
        if not l: cl()
        elif l.startswith('# '):
            cl();a,b=[x.strip() for x in l[2:].split('|')];o.append(f'<div class=sep><h1>{a.replace(" ","<br>",1)}</h1><p>{b}</p></div>' if a.startswith('Relajaciones') else f'<section class=cap><h1>{a}</h1><p class=sub>{b}</p></section>')
        elif l.startswith('## '): cl();o.append(f'<h2>{l[3:]}</h2>')
        elif l.startswith('> '): cl();o.append(f'<div class=nota>{inl(l[2:])}</div>')
        elif l.startswith('- '):
            if lst!='ul': cl();o.append('<ul>');lst='ul'
            o.append(f'<li>{inl(l[2:])}</li>')
        elif m:
            if lst!='ol': cl();o.append(f'<ol start={m[1]}>');lst='ol'
            o.append(f'<li>{inl(m[2])}</li>')
        elif l.startswith('!! '):
            cl();t=l[3:];q=[];i+=1
            while i<len(L) and L[i].strip():
                x=L[i].strip()
                if x.startswith('SEÑAL:'): q.append(f'<p class=sen><b>Al médico si:</b> {inl(x[6:].strip())}</p>')
                elif x.isupper() or (x.split('(')[0].isupper() and len(x)<90): q.append(f'<p class=k>{x}</p>')
                else: q.append(f'<p>{inl(x)}</p>')
                i+=1
            o.append(f'<div class="box{" lar" if len(q)>12 else ""}"><b class=t>{t}</b>{"".join(q)}</div>')
        elif l.startswith('@@ '):
            cl();a,b,c=[x.strip() for x in l[3:].split('|')];q=[];i+=1
            while i<len(L) and L[i].strip() and not L[i].startswith(('@@','#')):
                x=L[i].strip();big='~pausa larga' in x;z=x.split('~pausa')[0].strip()
                q.append((f'<p>{z}</p>' if z else '')+('<span class="pa">'+('pausa larga' if big else 'pausa')+'</span>' if '~' in x else ''))
                i+=1
            o.append(f'<section class=rel><h3>{a}</h3><p class=me><b>{b}</b> {c}</p>{"".join(q)}</section>');continue
        elif l.startswith('| '):
            cl();R=[]
            while i<len(L) and L[i].startswith('|'): R.append([inl(c.strip()) for c in L[i].strip().strip('|').split('|')]);i+=1
            hd=R[0][0] in('Minutos','Cuándo','Así no','Nombre')
            o.append(f'<table class="c{len(R[0])} {"min" if R[0][0] in("Minutos","Cuándo") else "asi" if R[0][0]=="Así no" else ""}">'+''.join('<tr>'+''.join(f'<{"th" if hd and j==0 else "td"}>{c or "&nbsp;"}</{"th" if hd and j==0 else "td"}>' for c in r)+'</tr>' for j,r in enumerate(R))+'</table>');continue
        else: cl();o.append(f'<p>{inl(l)}</p>')
        i+=1
    cl();return '\n'.join(o)
def css(c,s): return f'''@font-face{{font-family:Fr;src:url(img/Fraunces.ttf);font-weight:100 900}}@font-face{{font-family:In;src:url(img/Inter.ttf);font-weight:100 900}}
@page{{size:150mm 224mm;margin:15mm 14mm 16mm;background:#FBF8F1}}@page tapa{{margin:0;background:{c}}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact}}body{{margin:0;font:400 10.7pt/1.5 In;color:#2b2622}}
.tapa{{page:tapa;width:150mm;height:223.8mm;background:{c};color:#FBF3E4;position:relative;overflow:hidden;break-after:page}}.tapa .m{{padding:13mm 13mm 0;font:600 10pt In;opacity:.85}}.tapa h1{{font:600 45pt/.95 Fr;margin:5mm 13mm 0}}.tapa p{{font-size:13.5pt;line-height:1.35;margin:5mm 13mm 0;max-width:105mm}}.tapa .d{{position:absolute;left:0;right:0;bottom:0;height:124mm;background:#FBF8F1}}.tapa .d div{{position:absolute;inset:6mm 8mm;background:center/contain no-repeat;mix-blend-mode:multiply}}
.ind{{break-after:page}}.ind h1,.cap h1{{font:600 28pt/1.02 Fr;color:{c};margin:0;text-wrap:balance}}.ind ol{{list-style:none;padding:0;margin:6mm 0 0}}.ind li{{margin:0;padding:2.5mm 0;border-top:.3mm solid #dccfb9;font:500 11.5pt/1.3 In}}.ind li span{{display:block;font-weight:400;font-size:10pt;color:#6d6158}}
.cap{{break-before:page;border-bottom:.8mm solid {c};padding-bottom:4mm;margin-bottom:6mm;break-after:avoid}}.cap .sub{{font:italic 400 13.5pt/1.3 Fr;color:#6d6158;margin:2.5mm 0 0}}
h2{{font:600 15pt/1.15 Fr;color:{c};margin:5.5mm 0 2mm;break-after:avoid}}p{{margin:0 0 3mm;orphans:3;widows:3}}ul,ol{{margin:0 0 4mm;padding-left:8mm}}li{{margin-bottom:1.5mm;break-inside:avoid}}li::marker{{color:{c};font-weight:700}}
.v{{font-style:normal;color:{c};font-weight:600}}.nota{{background:{s};border-radius:3mm;padding:4mm 5mm;margin:4mm 0;break-inside:avoid;font-weight:500}}
.box{{border:.35mm solid #dccfb9;background:#fff;border-radius:3mm;padding:4mm 5mm;margin:0 0 4mm;break-inside:avoid}}.box.lar{{break-inside:auto;box-decoration-break:clone;-webkit-box-decoration-break:clone}}.box .t{{display:block;color:{c};font:600 12.5pt/1.2 Fr;margin-bottom:2mm}}.box p{{margin:0 0 1.6mm;font-size:10.8pt;line-height:1.48}}.box p:last-child{{margin:0}}.box .k{{font-weight:700;margin-top:2.5mm;break-after:avoid}}.sen{{color:#8f2a22;font-size:10.2pt!important;border-top:.3mm solid #eadfcd;padding-top:1.8mm;margin-top:2.2mm!important}}
tr:first-child{{break-after:avoid}}table{{width:100%;border-collapse:collapse;margin:3mm 0 5mm;font-size:10.4pt;line-height:1.4}}td,th{{text-align:left;vertical-align:top;padding:1.9mm 2.3mm;border-bottom:.3mm solid #dccfb9}}th{{background:{c};color:#fff;font-weight:600}}tr{{break-inside:avoid}}.c2 td:first-child{{width:46%;font-weight:600}}.min td:first-child{{width:23%;white-space:nowrap}}.asi td{{width:50%!important;font-weight:400!important}}
.rel{{break-before:page}}.rel h3{{font:600 23pt/1.05 Fr;color:{c};margin:0 0 1.5mm}}.me{{color:#6d6158;border-bottom:.3mm solid #dccfb9;padding-bottom:3mm;margin-bottom:5mm}}.me b{{background:{c};color:#fff;border-radius:9mm;padding:.8mm 3mm;font-size:9.5pt;margin-right:2mm}}.rel p:not(.me){{font:400 12.7pt/1.4 Fr;margin:0 0 .6mm;break-after:avoid}}.pa{{display:block;font:600 8.6pt In;color:{c};opacity:.75;margin:0 0 2.5mm}}.sep{{page:tapa;break-before:page;break-after:page;width:150mm;height:223.8mm;background:{c};color:#FBF3E4;padding:70mm 14mm 0}}.sep h1{{font:600 42pt/1 Fr;margin:0}}.sep p{{font:italic 400 17pt/1.3 Fr;margin:5mm 0 0;opacity:.9}}'''
def uno(p):
    k,t,sub,im,c,s=p;tx=open(f'{A}/{k}.txt').read()
    caps=[[x.strip() for x in l[2:].split('|')] for l in tx.split('\n') if l.startswith('# ')]
    h=f'<!DOCTYPE html><html lang=es><meta charset=utf8><title>{t.replace("<br>"," ")}</title><style>{css(c,s)}</style><div class=tapa><div class=m>Yoga por Dentro</div><h1>{t}</h1><p>{sub}</p><div class=d><div style="background-image:url(img/{im}.png)"></div></div></div><div class=ind><h1>Qué hay adentro</h1><ol>'+''.join(f'<li>{a}<span>{b}</span></li>' for a,b in caps)+'</ol></div>'+body(tx)
    # sin salto doble después del índice
    h=h.replace('</ol></div><section class=cap>','</ol></div><section class=cap style="break-before:auto">',1)
    open(f'{W}/{k}.html','w').write(h)
    subprocess.run([CH,'--headless=new','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--user-data-dir=/tmp/ch-{k}',f'--print-to-pdf={W}/pdf/{k}-crudo.pdf',f'file://{W}/{k}.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=55)
    import fitz
    d=fitz.open(f'{W}/pdf/{k}-crudo.pdf');col=tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
    for n,g in enumerate(d):
        if n and len(g.get_text())>70 and 'CÓMO CONTESTÁS' not in g.get_text() and 'LO QUE NO HACÉS' not in g.get_text(): g.insert_text((42,g.rect.height-24),'Yoga por Dentro',fontsize=8,color=(.5,.45,.4)); g.insert_text((g.rect.width-54,g.rect.height-24),str(n+1),fontsize=8.5,color=col)
    d.set_metadata({'title':t.replace('<br>',' '),'author':'Yoga por Dentro'});d.save(f'{W}/pdf/{k}.pdf',garbage=4,deflate=True);os.remove(f'{W}/pdf/{k}-crudo.pdf')
    vac=[n+1 for n,g in enumerate(d) if n and len(g.get_text())<180]
    return k,len(d),os.path.getsize(f'{W}/pdf/{k}.pdf')//1024,'poco texto:',vac
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:
        for r in e.map(uno,P): print(*r)
