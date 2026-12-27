# -*- coding: utf-8 -*-
"""Entregables de los 4 upsells de 당신의 전생 (coreano ko-KR, 27/12/2026): mismo diseño que los PDF AR/FR/JP de Vidas Pasadas.
Entrada: coreano/.taller/pospagos/pdf/upN_ko.md (formato @COVER/@TOC/@CHAP/@IMG/@SEP/##/1./> KEY:).
Fotos: .taller/pospagos-ar/pdf/img/upN/NN_pM.jpg (página M del PDF AR), achicadas a coreano/.taller/pospagos/pdf/img.
Etiquetas (EN): KEY (naranja), CAUTION / TIP / BY THE NUMBERS / NOTE (beige), QUOTE / REMEMBER (centrado), CAPTION / CHECKPOINT (epígrafe).
Uso: python3 pp_vp_pdfs_ko.py up1 [up2 ...]
"""
import fitz
import glob, html, os, re, subprocess, sys
from PIL import Image
BASE = os.path.expanduser('~/Desktop/Vidas Pasadas')
MD = BASE + '/coreano/.taller/pospagos/pdf'
IMG = BASE + '/.taller/pospagos-ar/pdf/img'
CHICAS = MD + '/img'
FONTS = BASE + '/coreano/.taller/fonts'
OUT = BASE + '/coreano/producto/pospagos'
NOMBRE = {'up1': '셀림 스승의 수첩', 'up2': '소중한 사람들의 빚',
          'up3': '가문의 빚 끊기', 'up4': '서정훈과 함께하는 매일'}
ETIQ = {'KEY': '핵심 열쇠', 'CAUTION': '주의하세요', 'TIP': '도움말', 'BY THE NUMBERS': '숫자로 보면', 'NOTE': '메모'}
e = html.escape
CSS = """
/* instancias estáticas: con la fuente variable Chrome incrusta Type3 y el PDF pesa el doble */
@font-face{font-family:'VP Serif KR';src:url('@@F@@/NotoSerifKR-400.ttf');font-weight:400}
@font-face{font-family:'VP Serif KR';src:url('@@F@@/NotoSerifKR-600.ttf');font-weight:600}
@font-face{font-family:'VP Sans KR';src:url('@@F@@/NotoSansKR-500.ttf');font-weight:500}
@font-face{font-family:'VP Sans KR';src:url('@@F@@/NotoSansKR-700.ttf');font-weight:700}
@page{size:A4;margin:18mm 0 16mm;background:#f7f4ee}
@page full{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:'VP Serif KR','Nanum Myeongjo','AppleMyungjo',serif;color:#2a2622;font-size:11pt;line-height:1.62;background:#f7f4ee}
.cover{page:full;width:210mm;height:297mm;position:relative;background-size:cover;background-position:center;break-after:page}
.cover:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.55))}
.cover .box{position:absolute;left:14mm;bottom:34mm;z-index:2;color:#fff;max-width:150mm}
.cover .lab{font-family:'VP Sans KR','Apple SD Gothic Neo',sans-serif;font-size:8pt;letter-spacing:0;font-weight:600;border-bottom:1px solid rgba(255,255,255,.5);padding-bottom:3mm;margin-bottom:4mm;display:inline-block}
.cover h1{font-size:38pt;line-height:1.05;margin:0;font-weight:600;background:rgba(15,12,10,.72);padding:5mm 7mm 6mm}
.cover .rule{width:12mm;height:2px;background:#fff;margin-top:6mm}
.sheet{padding:22mm 20mm 20mm}
.toc{break-after:page;padding:10mm 24mm}
.toc .hd{display:flex;justify-content:space-between;font-family:'VP Sans KR','Apple SD Gothic Neo',sans-serif;font-size:8.5pt;letter-spacing:0;font-weight:700;border-bottom:1.5px solid #2a2622;padding-bottom:4mm;margin-bottom:8mm}
.toc .hd span:last-child{color:#a18d73;font-weight:500;font-size:7pt}
.toc .it{display:flex;gap:7mm;border-bottom:1px solid #e3dccf;padding:4.2mm 0;font-size:13pt;font-weight:500}
.toc .it b{font-family:'VP Sans KR','Apple SD Gothic Neo',sans-serif;font-size:7.5pt;color:#e8a33a;font-weight:600;padding-top:1.6mm;min-width:4mm}
.chap{page:full;break-before:page;padding-top:0;height:297mm;break-after:page}
.chap .ph{width:100%;height:118mm;background-size:cover;background-position:center}
.chap .ct{padding:16mm 20mm 8mm 24mm}
.chap .n{font-family:'VP Sans KR','Apple SD Gothic Neo',sans-serif;font-size:7.5pt;letter-spacing:0;color:#e8a33a;font-weight:600}
.chap h2{font-size:30pt;line-height:1.08;font-weight:600;margin:5mm 0 6mm;max-width:125mm}
.chap .lead{font-style:normal;color:#6b6157;font-size:11pt;max-width:120mm}
.body{padding:0 20mm 0 24mm}
.chap + .body{padding-top:2mm}
.body p{margin:0 0 3.6mm;text-align:justify;hyphens:none}
h3{font-size:14pt;font-weight:600;margin:7mm 0 3mm;break-after:avoid}
h3:before{content:'';display:inline-block;width:5mm;height:2px;background:#e8a33a;vertical-align:middle;margin-right:3mm}
.call{border-left:3px solid #c98322;padding:4.5mm 6mm;margin:5mm 0;break-inside:avoid;font-size:10pt}
.call.cle{background:#e8a33a;color:#2a1d0a}
.call.alt{background:#f4e7d0;color:#3b3026}
.call .k{font-family:'VP Sans KR','Apple SD Gothic Neo',sans-serif;font-size:6.8pt;letter-spacing:0;font-weight:700;margin-bottom:1.5mm;opacity:.9}
ol.st{list-style:none;padding:0;margin:2mm 0 4mm;counter-reset:s}
ol.st li{counter-increment:s;display:flex;gap:4mm;margin:0 0 3mm;break-inside:avoid}
ol.st li:before{content:counter(s);flex:0 0 6.5mm;height:6.5mm;border:1.2px solid #e8a33a;border-radius:50%;color:#e8a33a;font-size:8.5pt;display:flex;align-items:center;justify-content:center;font-family:'VP Sans KR','Apple SD Gothic Neo',sans-serif}
.sep{text-align:center;color:#e8a33a;margin:7mm 0;font-size:8pt;letter-spacing:0}
.sep:before,.sep:after{content:'';display:inline-block;width:14mm;height:1px;background:#d9cdb9;vertical-align:middle;margin:0 4mm}
.fig{margin:6mm 0;break-inside:avoid}
.fig div{height:95mm;background-size:cover;background-position:center;border-radius:2px}
.call.cit{background:none;border-left:0;text-align:center;font-size:15pt;font-style:normal;color:#7a5a2a;padding:4mm 10mm}
.cap{font-style:normal;font-size:9pt;color:#8a7f73;text-align:center;margin:-3mm 0 5mm}
ul.bl{margin:2mm 0 4mm;padding-left:5mm}ul.bl li{margin-bottom:1.6mm}
h4{font-size:11.5pt;font-weight:600;margin:5mm 0 2mm;color:#7a5a2a;break-after:avoid}
body{line-height:1.8;word-break:keep-all;overflow-wrap:anywhere;font-size:11pt}
.body p{text-align:left}i{font-style:normal;font-weight:600}
p,li,.call{text-wrap:pretty}
h1,h2,h3,h4,.lead,.call.cit,.cap,.toc .it span{text-wrap:balance}
.cover h1{line-height:1.3;font-size:36pt}.chap h2{line-height:1.35;font-size:27pt;max-width:150mm}.chap .lead{max-width:140mm}
.cover .lab,.toc .hd,.chap .n,.call .k{letter-spacing:0}.call .k{font-size:7.6pt}
h3,h4{line-height:1.5}.call.cit{font-size:14pt;line-height:1.75}.toc .it{font-size:12.5pt;line-height:1.55}.toc .it b{padding-top:.9mm}
.body p.cap{text-align:center}.body .body{padding:0}.chap .n{font-size:10pt}.toc .hd{font-size:11pt}.toc .hd span:last-child{font-size:9pt}.cover .lab{font-size:10pt}.call .k{font-size:8.6pt}.toc .it b{font-size:9pt}
.nw{white-space:nowrap}.fig{break-after:avoid}.cap{break-before:avoid}p.in{break-after:avoid}
.legal{font-size:8.5pt;color:#8a7f73;padding:10mm 20mm 0 24mm;break-before:avoid}
"""

RECORTE = {'up1/06_p13.jpg': (0, .16, .57, .69)}   # fracciones (izq, arriba, der, abajo): deja afuera el mate
NIVEL = ['', 'font-size:10.8pt;line-height:1.72', 'font-size:10.6pt;line-height:1.66', 'font-size:10.3pt;line-height:1.6']   # ajuste por capítulo

def chica(f):   # copia liviana de la foto (máx. 1400 px de lado largo, JPEG 80)
    os.makedirs(CHICAS, exist_ok=True)
    d = f'{CHICAS}/' + os.path.relpath(f, IMG).replace('/', '_').rsplit('.', 1)[0] + '.jpg'
    if not os.path.exists(d):
        im = Image.open(f).convert('RGB'); rc = RECORTE.get(os.path.relpath(f, IMG))
        if rc: im = im.crop([round(v * (im.width, im.height)[i % 2]) for i, v in enumerate(rc)])
        im.thumbnail((1400, 1400)); im.save(d, quality=80, optimize=True)
    return 'file://' + d

def imgs(k):
    d = {}
    for f in glob.glob(f'{IMG}/{k}/*'):
        m = re.search(r'_p(\d+)\.', f)
        if m: d[int(m.group(1))] = f
    for (kk, n), f in FOTO.items():
        if kk == k: d[n] = f'{IMG}/{f}'
    return {n: chica(f) for n, f in d.items()}

def curly(s):   # comillas rectas → tipográficas
    s = re.sub(r'"([^"]*)"', r'“\1”', s)
    return re.sub(r"(?<!\w)'([^']*)'", r'‘\1’', s)

def inline(s):
    s = e(curly(s), quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\w)_([^_]+)_(?!\w)', r'<i>\1</i>', s)
    s = re.sub(r'(\d+[~∼]\d+일(?:째|차)?)', r'<span class="nw">\1</span>', s)
    return s

# fotos del PDF AR que no van para Asia (bandera argentina, libreta de rol, afiche ginecológico, dólares) → otra del mismo set
FOTO = {('up2', 8): 'up3/09_p21.jpg', ('up2', 14): 'up4/14_p47.jpg', ('up3', 24): 'up4/07_p19.jpg', ('up4', 39): 'up2/11_p27.jpg',
        ('up1', 17): 'up2/21_p56.jpg'}   # yerba mate → taza de té

def flojos(pdf):   # capítulos cuya última página quedó casi vacía
    d = fitz.open(pdf); caps = [i for i, p in enumerate(d) if re.search(r'^제\d+장$', p.get_text(), re.M)] + [len(d)]
    mal = []
    for n, (a, b) in enumerate(zip(caps, caps[1:]), 1):
        if b - a > 2 and max([x[3] for x in d[b - 1].get_text('blocks')] + [x['bbox'][3] for x in d[b - 1].get_image_info() if x['bbox'][3] < 830] + [0]) < 260: mal.append(n)
    return mal, len(d)

def build(k, niv=None):
    niv = niv or {}
    src = open(f'{MD}/{k}_ko.md').read().splitlines()
    IM = imgs(k); out = []; toc = []; para = []; lst = []; body_open = False; first_p = False; used = set()
    def flush():
        nonlocal first_p
        if para:
            out.append(f'<p class="{"dc" if first_p else ""}{" in" if para[-1].rstrip().endswith((":", "：")) else ""}">' + inline(' '.join(para)) + '</p>'); para.clear(); first_p = False
        if lst:
            out.append('<ol class="st">' + ''.join(f'<li><span>{inline(x)}</span></li>' for x in lst) + '</ol>'); lst.clear()
    def ensure_body():
        nonlocal body_open
        if not body_open: out.append(f'<div class="body" style="{NIVEL[niv.get(len(toc), 0)]}">'); body_open = True
    def close_body():
        nonlocal body_open
        if body_open: out.append('</div>'); body_open = False
    pending_img = None
    for ln in src:
        s = ln.strip()
        if not s: flush(); continue
        if s.startswith('@COVER'):
            t, _, lab = s[6:].strip().partition('|')
            out.append(f'<section class="cover" style="background-image:url(\'{IM.get(1,"")}\')"><div class="box"><div class="lab">{e(lab.strip() or "특별 부록")}</div><h1>{e(curly(t.strip()))}</h1><div class="rule"></div></div></section>'); used.add(1)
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
            out.append(f'<section class="chap">{ph}<div class="ct"><div class="n">제{e(num)}장</div><h2>{inline(tit)}</h2><div class="lead">{inline(lead)}</div></div></section>')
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
    tochtml = (f'<section class="toc"><div class="hd"><span>목차</span><span>총 {len(toc)}장</span></div>' +
               ''.join(f'<div class="it"><b>{e(n)}</b><span>{e(curly(t))}</span></div>' for n, t in toc) + '</section>')
    htm = '\n'.join(res).replace('@@TOC@@', tochtml)
    doc = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{e(curly(NOMBRE[k]))}</title>
<style>{CSS.replace('@@F@@', 'file://' + FONTS)}</style></head><body>{htm}
<p class="legal">이 책은 마음에 힘이 되고 스스로를 돌아보는 시간을 돕기 위한 읽을거리입니다. 의료, 법률, 금융 전문가의 조언을 대신하지 않으며, 결과를 보장하지 않습니다. {e(curly(NOMBRE[k]))}<br>서정훈</p>
</body></html>"""
    os.makedirs(OUT, exist_ok=True)
    tmp = f'{MD}/{k}_ko.html'; open(tmp, 'w').write(doc)
    pdf = f'{OUT}/{NOMBRE[k].replace(",", "")}.pdf'
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    prof = os.environ.get('TMPDIR', '/tmp').rstrip('/') + f'/prof_{k}'
    if os.path.exists(pdf): os.remove(pdf)
    # Chrome a veces sale con código 2 con el PDF ya escrito: se controla el archivo
    r = subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--allow-file-access-from-files',
                    f'--user-data-dir={prof}', '--virtual-time-budget=15000', f'--print-to-pdf={pdf}', 'file://' + tmp], capture_output=True, text=True)
    assert os.path.exists(pdf) and b'%%EOF' in open(pdf, 'rb').read()[-64:], r.stderr[-400:]
    mal, pag = flojos(pdf)
    sube = [n for n in mal if niv.get(n, 0) < len(NIVEL) - 1]
    if sube: return build(k, {**niv, **{n: niv.get(n, 0) + 1 for n in sube}})
    print(k, pdf, len(toc), 'chapters', len(used), 'photos', pag, 'pages', 'ajustes', niv, 'flojos', mal)

for k in sys.argv[1:]: build(k)
