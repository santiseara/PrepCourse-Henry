# -*- coding: utf-8 -*-
"""PDF del OTO2: The Pediatric Emergency Dose System (Emergency Medicine: No Guesswork).
Lo que promete el VSL 2, uno a uno:
  1) la tabla por peso: 9 bandas de color de 3 a 36 kg, cada droga en mg y en ml de la ampolla
  2) 60 cards pediatricas en el mismo formato de una pagina
Las dosis de la tabla se CALCULAN aca (dosis/kg x peso medio, tope maximo, ml = mg / concentracion),
no se escriben a mano. Referencias: PALS (AHA) / APLS / ERC. Revisar contra el formulario local.
Uso: python3 pp_em_pdf_pediatria.py salida.pdf
"""
import html, os, subprocess, sys, tempfile
from pp_em_cards_pediatria import CARDS

BANDAS = [  # color, hex, rango kg, peso de calculo, edad aprox, edad en anios para TET
 ('Grey',   '#9aa3a8', '3-5',   4.0, '0-3 months',  0),
 ('Pink',   '#f2a7c3', '6-7',   6.5, '3-6 months',  0.4),
 ('Red',    '#e5533d', '8-9',   8.5, '6-12 months', 0.8),
 ('Purple', '#8e6bbf', '10-11', 10.5,'1-2 years',   1.5),
 ('Yellow', '#f2cf3b', '12-14', 13.0,'2-3 years',   2.5),
 ('White',  '#f4f4f4', '15-18', 16.5,'4-5 years',   4.5),
 ('Blue',   '#3f86d6', '19-23', 21.0,'6-7 years',   6.5),
 ('Orange', '#f08a2c', '24-29', 26.5,'8-9 years',   8.5),
 ('Green',  '#3fae5a', '30-36', 33.0,'10-12 years', 11),
]
TET = {0:('3.5','3.0'), 0.4:('3.5','3.0'), 0.8:('4.0','3.5'), 1.5:('4.0','3.5'), 2.5:('4.5','4.0'),
       4.5:('5.0','4.5'), 6.5:('5.5','5.0'), 8.5:('6.0','5.5'), 11:('6.5','6.0')}

# (grupo, droga, via, dosis por kg, unidad, maximo, concentracion mg/ml o None, nota)
DROGAS = [
 ('Resuscitation', 'Adrenaline (cardiac arrest)', 'IV/IO', 0.01, 'mg', 1, 0.1, '1 mg in 10 ml (0.1 mg/ml) - every 3-5 min'),
 ('Resuscitation', 'Amiodarone (shockable rhythm)', 'IV/IO', 5, 'mg', 300, 50, 'after 3rd and 5th shock'),
 ('Resuscitation', 'Adenosine 1st dose (SVT)', 'rapid IV', 0.1, 'mg', 6, 3, 'fast flush'),
 ('Resuscitation', 'Adenosine 2nd dose', 'rapid IV', 0.2, 'mg', 12, 3, ''),
 ('Resuscitation', 'Atropine (vagal bradycardia)', 'IV/IO', 0.02, 'mg', 0.5, 0.6, '0.6 mg/ml ampoule'),
 ('Resuscitation', 'Defibrillation', '', 4, 'J', 200, None, 'AHA: 2 J/kg first shock, then 4 J/kg'),
 ('Resuscitation', 'Synchronized cardioversion', '', 1, 'J', 100, None, 'then 2 J/kg'),
 ('Anaphylaxis', 'Adrenaline IM (1 mg/ml)', 'IM thigh', 0.01, 'mg', 0.5, 1, 'repeat after 5 min if needed'),
 ('Seizures', 'Midazolam buccal', 'buccal', 0.3, 'mg', 10, 5, '5 mg/ml'),
 ('Seizures', 'Midazolam intranasal', 'IN', 0.2, 'mg', 10, 5, '5 mg/ml, split nostrils'),
 ('Seizures', 'Lorazepam', 'IV/IO', 0.1, 'mg', 4, 2, '2 mg/ml; may repeat once'),
 ('Seizures', 'Levetiracetam', 'IV over 5 min', 40, 'mg', 3000, 100, '100 mg/ml, dilute'),
 ('Fluids & glucose', 'Glucose 10% (hypoglycemia)', 'IV/IO', 2, 'ml', None, None, '0.2 g/kg'),
 ('Fluids & glucose', 'Fluid bolus, crystalloid', 'IV/IO', 10, 'ml', 500, None, 'reassess; repeat up to 40-60 ml/kg in septic shock'),
 ('Fluids & glucose', 'Fluid bolus, hypovolemia', 'IV/IO', 20, 'ml', 1000, None, 'not in DKA or cardiac disease'),
 ('Airway', 'Ketamine (RSI induction)', 'IV', 2, 'mg', 150, 50, '50 mg/ml; 1-2 mg/kg'),
 ('Airway', 'Rocuronium (RSI)', 'IV', 1, 'mg', 100, 10, '10 mg/ml'),
 ('Airway', 'Salbutamol nebulized', 'neb', None, 'mg', None, None, '2.5 mg under 5 years, 5 mg from 5 years'),
 ('Airway', 'Dexamethasone (croup)', 'PO/IV', 0.15, 'mg', 10, None, '0.15 mg/kg mild; up to 0.6 mg/kg (max 16 mg) moderate-severe'),
 ('Analgesia & others', 'Paracetamol', 'PO', 15, 'mg', 1000, None, 'every 6 h, max 60 mg/kg/day'),
 ('Analgesia & others', 'Ibuprofen', 'PO', 10, 'mg', 400, None, 'not under 3 months; every 8 h'),
 ('Analgesia & others', 'Fentanyl intranasal', 'IN', 1.5, 'mcg', 100, 50, '50 mcg/ml'),
 ('Analgesia & others', 'Ondansetron', 'IV/PO', 0.15, 'mg', 4, 2, '2 mg/ml; from 6 months'),
 ('Analgesia & others', 'Ceftriaxone (sepsis, meningitis)', 'IV', 80, 'mg', 4000, None, 'under 1 month: cefotaxime instead'),
]

def fmt(x):
    if x is None: return '-'
    if x >= 100: return '%d' % round(x)
    if x >= 10:  return ('%.1f' % x).rstrip('0').rstrip('.')
    return ('%.2f' % x).rstrip('0').rstrip('.')

def fila(dr, peso, edad):
    g, nom, via, porkg, u, mx, conc, nota = dr
    if porkg is None:   # salbutamol
        d = 2.5 if edad < 5 else 5
        return nom, via, '%s mg' % fmt(d), '-', nota
    d = porkg * peso
    tope = ''
    if mx is not None and d > mx: d = mx; tope = ' (max)'
    if u == 'J':
        # energia: redondeo al escalon mas cercano que tienen los equipos
        return nom, via, '%d J%s' % (round(d), tope), '-', nota
    if u == 'ml':
        return nom, via, '%s ml%s' % (fmt(d), tope), '-', nota
    ml = fmt(d / conc) + ' ml' if conc else '-'
    return nom, via, '%s %s%s' % (fmt(d), u, tope), ml, nota

def mant(peso):
    if peso <= 10: return 4 * peso
    if peso <= 20: return 40 + 2 * (peso - 10)
    return 60 + (peso - 20)

def e(s): return html.escape(s)

def paginas_bandas():
    out = []
    for color, hx, rango, peso, edad_txt, edad in BANDAS:
        tinta = '#13252b' if color in ('White', 'Yellow', 'Pink', 'Grey') else '#ffffff'
        filas, grupo = [], None
        for dr in DROGAS:
            if dr[0] != grupo:
                grupo = dr[0]; filas.append('<tr class="g"><td colspan="5">%s</td></tr>' % e(grupo))
            nom, via, dosis, ml, nota = fila(dr, peso, edad)
            filas.append('<tr><td>%s</td><td>%s</td><td class="d">%s</td><td class="d">%s</td><td class="n">%s</td></tr>' % (e(nom), e(via), e(dosis), e(ml), e(nota)))
        unc, cuf = TET[edad]
        prof = float(cuf) * 3
        out.append(f"""<div class="band"><div class="bh" style="background:{hx};color:{tinta}"><b>{color.upper()} BAND</b><span>{rango} kg &middot; {edad_txt} &middot; calculated for {fmt(peso)} kg</span></div>
<table class="dt"><tr class="hh"><th>Drug</th><th>Route</th><th>Dose</th><th>Volume</th><th>Note</th></tr>{''.join(filas)}</table>
<div class="extra"><div><b>Endotracheal tube</b> uncuffed {unc} &middot; cuffed {cuf} &middot; oral depth ~{fmt(prof)} cm at the lips</div>
<div><b>Maintenance fluids (4-2-1)</b> {fmt(mant(peso))} ml/h</div>
<div><b>Normal values</b> see the vital signs page at the end</div></div></div>""")
    return ''.join(out)

def card_html(n, c):
    li = lambda xs: ''.join('<li>%s</li>' % e(x) for x in xs)
    return f"""<div class="card"><div class="ch"><span class="cn">{n:02d}</span><h3>{e(c['t'])}</h3><span class="vol">{e(c['vol'])}</span></div>
<div class="sec"><h4>YOU RECOGNIZE IT BY</h4><ul>{li(c['rec'])}</ul></div>
<div class="sec"><h4>ORDER FIRST</h4><ul>{li(c['first'])}</ul></div>
<div class="sec"><h4>GIVE IN THIS ORDER</h4><ol>{li(c['give'])}</ol></div>
<div class="sec no"><h4>DO NOT</h4><ul>{li(c['no'])}</ul></div>
<div class="sec pearl"><h4>THE PEARL</h4><p>{e(c['pearl'])}</p></div>
<div class="sec"><h4>TRANSFER OR CALL IF</h4><ul>{li(c['call'])}</ul></div></div>"""

VITALES = [('Under 1 year','110-160','30-40','70-90'),('1-2 years','100-150','25-35','80-95'),('2-5 years','95-140','25-30','80-100'),
           ('5-12 years','80-120','20-25','90-110'),('Over 12 years','60-100','15-20','100-120')]

def build():
    assert len(CARDS) == 60, len(CARDS)
    vols = []
    for c in CARDS:
        if c['vol'] not in vols: vols.append(c['vol'])
    cards = ''.join(card_html(i+1, c) for i, c in enumerate(CARDS))
    indice = ''.join('<li><b>%02d</b> %s <span>%s</span></li>' % (i+1, e(c['t']), e(c['vol'])) for i, c in enumerate(CARDS))
    vit = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % v for v in VITALES)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:13mm 13mm}}
body{{font-family:Poppins,sans-serif;color:#13252b;font-size:9.6pt;line-height:1.45;margin:0}}
.cover{{height:262mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(160deg,#174047,#0d1d22);color:#fff;border-radius:14px;padding:22mm;break-after:page}}
.cover .b{{font-weight:700;letter-spacing:.12em;font-size:9pt;color:#9ff0de}}
.cover h1{{font-size:32pt;line-height:1.1;margin:10mm 0 6mm}}
.cover p{{color:#b9d4d0;font-size:12pt;max-width:140mm}}
.strip{{display:flex;gap:2mm;margin-top:10mm}}.strip i{{flex:1;height:7mm;border-radius:3px}}
h2{{font-size:16pt;color:#0b5f63;margin:0 0 3mm}}
.page{{break-after:page}}
.box{{background:#f4f8f7;border:1px solid #bfe9df;border-radius:9px;padding:4mm 5mm;margin:3mm 0}}
.warn{{color:#c2412a;font-weight:600}}
.band{{break-before:page}}
.bh{{border-radius:9px;padding:2.5mm 5mm;display:flex;justify-content:space-between;align-items:center;font-size:10pt;border:1px solid #d5ebe7}}
.bh b{{font-size:15pt;letter-spacing:.04em}}
.dt{{width:100%;border-collapse:collapse;margin-top:2mm;font-size:8pt;line-height:1.3}}
.dt th{{text-align:left;background:#13252b;color:#fff;padding:1.6mm 2mm;font-weight:600}}
.dt td{{padding:.8mm 2mm;border-bottom:1px solid #e3efec;vertical-align:top}}
.dt .g td{{background:#e3f4f0;font-weight:700;color:#0b5f63;padding:1mm 2mm}}
.dt .d{{font-weight:700;white-space:nowrap}}
.dt .n{{color:#5a6a70;font-size:7.2pt}}
.extra{{margin-top:3mm;font-size:8.8pt}}.extra div{{padding:1mm 0;border-bottom:1px dashed #d5ebe7}}
.idx{{columns:2;font-size:7.6pt;line-height:1.3;padding-left:0;list-style:none}}.idx li{{break-inside:avoid;margin-bottom:.4mm}}.idx span{{color:#5a6a70;font-size:7.6pt}}
.card{{break-before:page}}
.ch{{display:flex;align-items:center;gap:4mm;border-bottom:3px solid #5fe3c8;padding-bottom:2.5mm;margin-bottom:3mm}}
.cn{{font-weight:800;font-size:20pt;color:#5fe3c8}}.ch h3{{flex:1;margin:0;font-size:17pt;line-height:1.15}}.vol{{font-size:8pt;color:#5a6a70;text-align:right;max-width:45mm}}
.sec{{margin:0 0 3mm;break-inside:avoid}}.sec h4{{margin:0 0 1mm;font-size:8.4pt;letter-spacing:.08em;color:#0b5f63}}
.sec ul,.sec ol{{margin:0;padding-left:5.5mm}}.sec li{{margin-bottom:.8mm}}.sec p{{margin:0}}
.no{{background:#fff1ee;border-left:3px solid #e5533d;padding:2.5mm 4mm;border-radius:6px}}.no h4{{color:#c2412a}}.no li{{color:#9c2f1b}}
.pearl{{background:#f4f8f7;border-left:3px solid #5fe3c8;padding:2.5mm 4mm;border-radius:6px}}
.vt{{width:100%;border-collapse:collapse;font-size:9pt}}.vt th,.vt td{{border:1px solid #d5ebe7;padding:1.8mm 2.5mm;text-align:left}}.vt th{{background:#13252b;color:#fff}}
</style></head><body>
<div class="cover"><div class="b">EMERGENCY MEDICINE: NO GUESSWORK</div><h1>The Pediatric<br>Emergency Dose System</h1>
<p>Part 1: the weight-band dose chart. Nine color bands from 3 to 36 kg, every emergency drug already worked out in mg and in ml.<br>Part 2: 60 pediatric emergency cards, one page each, in the format you already know.</p>
<div class="strip">{''.join('<i style="background:%s"></i>' % b[1] for b in BANDAS)}</div></div>

<div class="page"><h2>How to use the weight bands</h2>
<ol><li><b>Get a weight.</b> A measured weight wins. No scale: use a length-based tape, the parent's recent weight, or the age estimate (1-12 months: 0.5 x age in months + 4 · 1-5 years: 2 x age + 8 · 6-12 years: 3 x age + 7).</li>
<li><b>Pick the band</b> whose range contains that weight. Between two bands, choose the one closest to the real weight and stay in it for the whole resuscitation.</li>
<li><b>Read across one row.</b> Every dose is calculated for the weight printed on the band, already capped at the adult maximum. The volume column assumes the concentration written in the note.</li>
<li><b>Check the concentration in your hand</b> before drawing up. If your ampoule is different, the mg dose stands and the ml change.</li></ol>
<div class="box"><b>Formulas behind the chart.</b> Dose = dose per kg x band weight, capped at the maximum. Volume (ml) = dose (mg) / concentration (mg/ml). Tube size (uncuffed) = age/4 + 4; cuffed = age/4 + 3.5; oral depth ≈ 3 x tube size. Maintenance (4-2-1): 4 ml/kg/h for the first 10 kg, 2 ml/kg/h for the next 10, 1 ml/kg/h after that.</div>
<p class="warn">Reference for healthcare professionals. Doses follow PALS, APLS and ERC guidance as published; verify every dose against your local pediatric formulary and protocol. Your protocol and your judgment win.</p>
<h2 style="margin-top:6mm">The 60 cards</h2><ul class="idx">{indice}</ul></div>

{paginas_bandas()}
{cards}
<div class="card"><h2>Normal vital signs by age</h2>
<table class="vt"><tr><th>Age</th><th>Heart rate</th><th>Resp. rate</th><th>Systolic BP</th></tr>{vit}</table>
<div class="box"><b>Minimum systolic BP</b> (hypotension below): term neonate 60 · infant 70 · 1-10 years 70 + 2 x age · over 10 years 90.</div>
<h2 style="margin-top:6mm">Pediatric Glasgow Coma Scale</h2>
<table class="vt"><tr><th></th><th>Child</th><th>Infant / pre-verbal</th></tr>
<tr><td>Eyes 4-1</td><td>Spontaneous · to voice · to pain · none</td><td>Same</td></tr>
<tr><td>Verbal 5-1</td><td>Oriented · confused · words · sounds · none</td><td>Coos, babbles · irritable cry · cries to pain · moans to pain · none</td></tr>
<tr><td>Motor 6-1</td><td>Obeys · localizes · withdraws · flexion · extension · none</td><td>Normal movement · withdraws to touch · withdraws to pain · flexion · extension · none</td></tr></table>
<h2 style="margin-top:6mm">Pain scales by age</h2>
<div class="box"><b>Under 3 years / non-verbal:</b> FLACC (face, legs, activity, cry, consolability, 0-10). <b>3-7 years:</b> Wong-Baker faces. <b>Over 7 years:</b> numeric 0-10.</div>
<p style="font-size:8.6pt;color:#5a6a70;margin-top:8mm">The Pediatric Emergency Dose System is a reference for healthcare professionals. It does not replace clinical judgment or your institution's protocols.</p></div>
</body></html>"""

if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1])
    tmp = tempfile.mkdtemp(dir='/private/tmp/claude-501/s/908233039757/scratchpad')
    h = os.path.join(tmp, 'p.html'); open(h, 'w').write(build())
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('OK', out, os.path.getsize(out))
