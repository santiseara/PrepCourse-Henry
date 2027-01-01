p=lambda t:f'<p>{t}</p>'
ul=lambda l:'<ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul>'
ol=lambda l:'<ol>'+''.join(f'<li>{x}</li>' for x in l)+'</ol>'
note=lambda t:f'<div class="nt">{t}</div>'
cod=lambda t:f'<div class="cd">{t}</div>'
tab=lambda r:'<table>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</table>'
grid=lambda h,r:'<table class="gr"><tr>'+''.join(f'<th>{c}</th>' for c in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</table>'
lig=lambda n:'<div class="lg"></div>'*n
ech=lambda:'<div class="ec">'+''.join(f'<span>{i}</span>' for i in range(11))+'</div>'
cap=lambda t,b:f'<section class="ch"><h1>{t}</h1>{b}</section>'
CSS='''@page{size:148mm 210mm;margin:15mm 14mm 16mm}@page:first{margin:0}*{box-sizing:border-box}body{margin:0;font:12.5pt/1.5 Inter,Arial,sans-serif;color:#1c2f40}
h1,h2,h3{font-family:Fraunces,Georgia,serif;font-weight:600;color:#12293f;line-height:1.2;break-after:avoid}h1{font-size:20pt;margin:0 0 5mm}h2{font-size:15pt;margin:6mm 0 3mm}h3{font-size:12.5pt;margin:5mm 0 2mm}p{margin:0 0 3mm}
.cv{width:148mm;height:210mm;overflow:hidden;break-after:page;display:block}.cv svg{width:100%;height:100%;display:block}
section{break-before:page}ul,ol{margin:0 0 4mm;padding:0 0 0 6mm}li{margin:0 0 2mm;break-inside:avoid}li::marker{color:#a9832f;font-weight:700}
.nt{background:#fbf3e0;border-left:1.2mm solid #c8a24a;padding:3mm 4mm;margin:4mm 0;border-radius:1.5mm;break-inside:avoid}.cd{background:#f2f5f7;border:.3mm solid #d5dde3;border-radius:2mm;padding:3mm 4mm;margin:0 0 3mm;break-inside:avoid}.it{break-inside:avoid}
.num{display:inline-block;min-width:8mm;height:8mm;line-height:8mm;border-radius:4mm;background:#12293f;color:#e3c46f;text-align:center;font:700 10pt/8mm Inter;margin-right:3mm}
table{width:100%;border-collapse:collapse;margin:0 0 4mm}tr{break-inside:avoid}td,th{border-bottom:.3mm solid #e4d9c3;padding:2.4mm 2mm;text-align:left;vertical-align:top}.gr td,.gr th{border:.3mm solid #d9ccb0;height:9mm}.gr th{background:#12293f;color:#fff;font-size:9.5pt}
.lg{border-bottom:.3mm solid #cfc2a5;height:8.5mm}.lb{font-weight:700;margin:4mm 0 1.5mm}.kk{color:#8a6a1e;font-weight:700;margin:0 0 1mm}.ec{display:flex;gap:1.6mm}.ec span{flex:1;height:8mm;line-height:8mm;text-align:center;border:.3mm solid #c8b98f;border-radius:4mm;font-size:9.5pt}
.fg{display:block;width:70mm;margin:0 auto 2mm}.co{columns:2;column-gap:6mm}.co ul{padding:0;list-style:none}.co li{font-size:11pt;margin-bottom:1.6mm}.sm{color:#5b6b78;font-size:10.5pt}'''
