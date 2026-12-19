# -*- coding: utf-8 -*-
"""Entregables de los 4 upsells de Минали животи (ucraniano uk-UA, 18/12/2026): same design as the AR/FR Vidas Pasadas PDFs.
Entrada: ucraniano/.taller/pospagos/pdf/upN_bg.md (formato @COVER/@TOC/@CHAP/@IMG/@SEP/##/1./> KEY:).
Fotos: .taller/pospagos-ar/pdf/img/upN/NN_pM.jpg (sacadas del PDF AR, página M).
Callout labels (EN): KEY (orange), CAUTION / TIP / BY THE NUMBERS / NOTE (beige), QUOTE / REMEMBER (centered italic), CAPTION / CHECKPOINT (caption under photo).
Uso: python3 pp_vp_pdfs_uk.py up1 [up2 ...]
"""
import glob, html, os, re, subprocess, sys
BASE = os.path.expanduser('~/Desktop/Vidas Pasadas')
MD = BASE + '/bulgaro/.taller/pospagos/pdf'
IMG = BASE + '/.taller/pospagos-ar/pdf/img'
OUT = BASE + '/bulgaro/producto/pospagos'
NOMBRE = {'up1': 'Тетрадката на Учителя Салим', 'up2': 'Дългът на твоите близки',
          'up3': 'Прекъсване на родовия дълг', 'up4': 'Илия, всеки ден'}
ETIQ = {'KEY': 'ВАЖНО', 'CAUTION': 'ВНИМАНИЕ', 'TIP': 'СЪВЕТ', 'BY THE NUMBERS': 'В ЧИСЛА', 'NOTE': 'БЕЛЕЖКА'}
e = html.escape
CSS = """
@page{size:A4;margin:18mm 0 16mm;background:#f7f4ee}
@page full{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:'Literata',Georgia,serif;color:#2a2622;font-size:11pt;line-height:1.62;background:#f7f4ee}
.cover{page:full;width:210mm;height:297mm;position:relative;background-size:cover;background-position:center;break-after:page}
.cover:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.55))}
.cover .box{position:absolute;left:14mm;bottom:34mm;z-index:2;color:#fff;max-width:150mm}
.cover .lab{font-family:'Inter',sans-serif;font-size:8pt;letter-spacing:.32em;font-weight:600;border-bottom:1px solid rgba(255,255,255,.5);padding-bottom:3mm;margin-bottom:4mm;display:inline-block}
.cover h1{font-size:38pt;line-height:1.05;margin:0;font-weight:600;background:rgba(15,12,10,.72);padding:5mm 7mm 6mm}
.cover .rule{width:12mm;height:2px;background:#fff;margin-top:6mm}
.sheet{padding:22mm 20mm 20mm}
.toc{break-after:page;padding:10mm 24mm}
.toc .hd{display:flex;justify-content:space-between;font-family:'Inter',sans-serif;font-size:8.5pt;letter-spacing:.3em;font-weight:700;border-bottom:1.5px solid #2a2622;padding-bottom:4mm;margin-bottom:8mm}
.toc .hd span:last-child{color:#a18d73;font-weight:500;font-size:7pt}
.toc .it{display:flex;gap:7mm;border-bottom:1px solid #e3dccf;padding:4.2mm 0;font-size:13pt;font-weight:500}
.toc .it b{font-family:'Inter',sans-serif;font-size:7.5pt;color:#e8a33a;font-weight:600;padding-top:1.6mm;min-width:4mm}
.chap{page:full;break-before:page;padding-top:0;height:297mm;break-after:page}
.chap .ph{width:100%;height:118mm;background-size:cover;background-position:center}
.chap .ct{padding:16mm 20mm 8mm 24mm}
.chap .n{font-family:'Inter',sans-serif;font-size:7.5pt;letter-spacing:.3em;color:#e8a33a;font-weight:600}
.chap h2{font-size:30pt;line-height:1.08;font-weight:600;margin:5mm 0 6mm;max-width:125mm}
.chap .lead{font-style:italic;color:#6b6157;font-size:11pt;max-width:120mm}
.body{padding:0 20mm 0 24mm}
.chap + .body{padding-top:2mm}
.body p{margin:0 0 3.6mm;text-align:justify;hyphens:auto}
.body p.dc:first-letter{float:left;font-size:44pt;line-height:.85;color:#e8a33a;padding:1.5mm 2mm 0 0;font-weight:600}
h3{font-size:14pt;font-weight:600;margin:7mm 0 3mm;break-after:avoid}
h3:before{content:'';display:inline-block;width:5mm;height:2px;background:#e8a33a;vertical-align:middle;margin-right:3mm}
.call{border-left:3px solid #c98322;padding:4.5mm 6mm;margin:5mm 0;break-inside:avoid;font-size:10pt}
.call.cle{background:#e8a33a;color:#fff8ec}
.call.alt{background:#f4e7d0;color:#3b3026}
.call .k{font-family:'Inter',sans-serif;font-size:6.8pt;letter-spacing:.25em;font-weight:700;margin-bottom:1.5mm;opacity:.9}
ol.st{list-style:none;padding:0;margin:2mm 0 4mm;counter-reset:s}
ol.st li{counter-increment:s;display:flex;gap:4mm;margin:0 0 3mm;break-inside:avoid}
ol.st li:before{content:counter(s);flex:0 0 6.5mm;height:6.5mm;border:1.2px solid #e8a33a;border-radius:50%;color:#e8a33a;font-size:8.5pt;display:flex;align-items:center;justify-content:center;font-family:'Inter',sans-serif}
.sep{text-align:center;color:#e8a33a;margin:7mm 0;font-size:8pt;letter-spacing:0}
.sep:before,.sep:after{content:'';display:inline-block;width:14mm;height:1px;background:#d9cdb9;vertical-align:middle;margin:0 4mm}
.fig{margin:6mm 0;break-inside:avoid}
.fig div{height:95mm;background-size:cover;background-position:center;border-radius:2px}
.call.cit{background:none;border-left:0;text-align:center;font-size:15pt;font-style:italic;color:#7a5a2a;padding:4mm 10mm}
.cap{font-style:italic;font-size:9pt;color:#8a7f73;text-align:center;margin:-3mm 0 5mm}
ul.bl{margin:2mm 0 4mm;padding-left:5mm}ul.bl li{margin-bottom:1.6mm}
h4{font-size:11.5pt;font-weight:600;margin:5mm 0 2mm;color:#7a5a2a;break-after:avoid}
.legal{font-size:8.5pt;color:#8a7f73;padding:10mm 20mm 0 24mm;break-before:avoid}
"""

def imgs(k):
    d = {}
    for f in glob.glob(f'{IMG}/{k}/*'):
        m = re.search(r'_p(\d+)\.', f)
        if m: d[int(m.group(1))] = 'file://' + f
    return d

def curly(s):
    s = re.sub(r'(^|[\s(\[—–-])"', r'\1„', s); s = s.replace('"', '“').replace("'", '’')
    s = re.sub(r'(\d)–(\d)', '\\1\u2060–\u2060\\2', s)
    return s

def inline(s):
    s = e(curly(s), quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\w)_(.+?)_(?!\w)', r'<i>\1</i>', s)
    return s

def build(k):
    src = open(f'{MD}/{k}_bg.md').read().splitlines()
    IM = imgs(k); out = []; toc = []; para = []; lst = []; body_open = False; first_p = False; used = set()
    def flush():
        nonlocal first_p
        if para:
            out.append(f'<p class="{"dc" if first_p else ""}">' + inline(' '.join(para)) + '</p>'); para.clear(); first_p = False
        if lst:
            out.append('<ol class="st">' + ''.join(f'<li><span>{inline(x)}</span></li>' for x in lst) + '</ol>'); lst.clear()
    def ensure_body():
        nonlocal body_open
        if not body_open: out.append('<div class="body">'); body_open = True
    def close_body():
        nonlocal body_open
        if body_open: out.append('</div>'); body_open = False
    pending_img = None
    for ln in src:
        s = ln.strip()
        if not s: flush(); continue
        if s.startswith('@COVER'):
            t, _, lab = s[6:].strip().partition('|')
            out.append(f'<section class="cover" style="background-image:url(\'{IM.get(1,"")}\')"><div class="box"><div class="lab">{e(lab.strip() or "БОНУС МАТЕРИАЛ")}</div><h1>{e(curly(t.strip()))}</h1><div class="rule"></div></div></section>'); used.add(1)
        elif s.startswith('@TOC'):
            out.append('@@TOC@@')
        elif s.startswith('@IMG'):
            flush(); n = int(re.sub(r'\D', '', s[4:]) or 0)
            if n in IM and n not in used:
                used.add(n)
                if out and out[-1].startswith('<section class="chap"><div class="ct">'):
                    out[-1] = out[-1].replace('<section class="chap">', f'<section class="chap"><div class="ph" style="background-image:url(\'{IM[n]}\')"></div>', 1)
                    continue
                if out and out[-1] == '@@CHAPIMG@@': pass
                pending_img = n
                # si viene justo antes de un @CHAP, se usa como foto de apertura
                out.append(f'@@IMG{n}@@')
        elif s.startswith('@CHAP'):
            flush(); close_body()
            parts = [x.strip() for x in s[5:].split('|')] + ['', '']
            num, tit, lead = parts[0], parts[1], parts[2]
            toc.append((num, tit))
            ph = ''
            if out and out[-1].startswith('@@IMG'):
                n = int(out.pop()[5:-2]); ph = f'<div class="ph" style="background-image:url(\'{IM[n]}\')"></div>'
            out.append(f'<section class="chap">{ph}<div class="ct"><div class="n">ГЛАВА {e(num)}</div><h2>{e(curly(tit))}</h2><div class="lead">{inline(lead)}</div></div></section>')
            first_p = True
        elif s.startswith('@SEP'):
            flush(); ensure_body(); out.append('<div class="sep">◆</div>')
        elif s.startswith('### '):
            flush(); ensure_body(); out.append(f'<h4>{inline(s[4:])}</h4>')
        elif s.startswith('## '):
            flush(); ensure_body(); out.append(f'<h3>{inline(s[3:])}</h3>')
        elif s.startswith('> '):
            flush(); ensure_body()
            lab, _, txt = s[2:].partition(':')
            L = lab.strip().upper()
            if L in ('CAPTION', 'CHECKPOINT', 'LÉGENDE', 'LEGENDE', 'REPÈRE', 'REPERE'):
                out.append(f'<p class="cap">{inline(txt.strip())}</p>'); continue
            if L in ('QUOTE', 'REMEMBER', 'CITATION', 'À RETENIR', 'A RETENIR'):
                out.append(f'<div class="call cit">{inline(txt.strip())}</div>'); continue
            cls = 'cle' if L in ('KEY', 'CLÉ', 'CLE') else 'alt'
            out.append(f'<div class="call {cls}"><div class="k">{e(ETIQ[L])}</div>{inline(txt.strip())}</div>')
        elif s.startswith('- '):
            flush(); ensure_body(); out.append('<ul class="bl"><li>' + inline(s[2:]) + '</li></ul>')
        elif re.match(r'^\d+[.)] ', s):
            if para: flush()
            ensure_body(); lst.append(re.sub(r'^\d+[.)] ', '', s))
        else:
            if lst: flush()
            ensure_body(); para.append(s)
    flush()
    # imágenes sueltas que no abrieron capítulo → figura en el flujo
    res = []
    for x in out:
        if x.startswith('@@IMG'):
            n = int(x[5:-2]); res.append(f'<div class="body"><div class="fig"><div style="background-image:url(\'{IM[n]}\')"></div></div></div>')
        else: res.append(x)
    close_body(); res += ['</div>'] if body_open else []
    tochtml = (f'<section class="toc"><div class="hd"><span>СЪДЪРЖАНИЕ</span><span>ГЛАВИ: {len(toc)}</span></div>' +
               ''.join(f'<div class="it"><b>{e(n)}</b><span>{e(curly(t))}</span></div>' for n, t in toc) + '</section>')
    htm = '\n'.join(res).replace('@@TOC@@', tochtml)
    doc = f"""<!DOCTYPE html><html lang="bg"><head><meta charset="utf-8"><title>{e(curly(NOMBRE[k]))}</title>
<link href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,500;0,7..72,600;1,7..72,400&family=Inter:wght@500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{htm}
<p class="legal">Този материал е духовна подкрепа и покана за лични размисли. Той не замества медицинска, правна или финансова консултация и не гарантира резултати. {e(curly(NOMBRE[k]))} · Илия Василев.</p>
</body></html>"""
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(f'{OUT}/{NOMBRE[k].replace(",", "")}.pdf'): os.remove(f'{OUT}/{NOMBRE[k].replace(",", "")}.pdf')
    tmp = f'{MD}/{k}_bg.html'; open(tmp, 'w').write(doc)
    pdf = f'{OUT}/{NOMBRE[k].replace(",", "")}.pdf'
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--allow-file-access-from-files',
                    f'--user-data-dir={MD}/.prof_{k}', '--virtual-time-budget=15000', f'--print-to-pdf={pdf}', 'file://' + tmp],
                   check=False, capture_output=True)   # Chrome a veces sale con 2 al cerrar aunque el PDF quedó escrito
    assert os.path.getsize(pdf) > 100000, pdf
    print(k, pdf, len(toc), 'chapters', len(used), 'photos')

for k in sys.argv[1:]: build(k)
