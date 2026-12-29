#!/usr/bin/env python3
"""Arma ~/Panel-Disputas/panel.html con datos/whop.json + datos/impul.txt (y datos/devoluciones.jsonl si existe).
Uso: python3 armar.py  — si hay un whop.json nuevo en ~/Downloads lo toma; impul.txt sale de 3-sacar.js."""
import json, os, shutil, html, datetime as D
from collections import defaultdict
B = os.path.expanduser('~/Panel-Disputas'); DD = B + '/datos'; DL = os.path.expanduser('~/Downloads')
os.makedirs(DD, exist_ok=True)
if os.path.exists(DL + '/whop.json'): shutil.move(DL + '/whop.json', DD + '/whop.json')
W = json.load(open(DD + '/whop.json')); S = W['series']; L = open(DD + '/impul.txt').read().split('\n')
AR = D.timedelta(hours=-3)
def ts(t): return D.datetime.fromisoformat(t.replace('Z', '+00:00'))
def dia(t): return (ts(t) + AR).strftime('%Y-%m-%d') if t else ''
hoy = dia(W['t'])
def menos(n, d=hoy): return (D.date.fromisoformat(d) - D.timedelta(days=n)).isoformat()
def val(k, d=None):
    v = [p for p in S.get(k, []) if p[1] is not None and (d is None or p[0] <= d)]
    return v[-1][1] if v else None
def fn(x, dec=0): return '—' if x is None else f'{x:,.{dec}f}'.replace(',', '¤').replace('.', ',').replace('¤', '.')
def pc(x, dec=2): return '—' if x is None else fn(x, dec) + ' %'
def pct(a, b): return 100 * a / b if b else None
E = lambda x: html.escape(str(x))
def sem(x, a, r): return 'nd' if x is None else 'rojo' if x >= r else 'ambar' if x >= a else 'verde'
NOM = {'verde': '● Bien', 'ambar': '▲ Atención', 'rojo': '■ Alto', 'nd': '– Sin dato'}
# país en palabras (en la pantalla de Santiago las banderas se ven como siglas)
import re
PAIS = dict(AR='Argentina', US='Estados Unidos', GB='Reino Unido', FR='Francia', DE='Alemania', IT='Italia', ES='España', PT='Portugal', BR='Brasil', NL='Países Bajos', DK='Dinamarca', SE='Suecia', NO='Noruega', FI='Finlandia', PL='Polonia', CZ='Chequia', SK='Eslovaquia', SI='Eslovenia', HR='Croacia', RS='Serbia', RO='Rumania', BG='Bulgaria', GR='Grecia', HU='Hungría', UA='Ucrania', TR='Turquía', IL='Israel', SA='Arabia Saudita', AE='Emiratos', JP='Japón', KR='Corea', MX='México', LT='Lituania', LV='Letonia', EE='Estonia', BE='Bélgica', CH='Suiza', AT='Austria', CA='Canadá', AU='Australia')
def tienda(s):
    if not s: return '(sin tienda)'
    cc = ''.join(chr(ord(c) - 0x1F1E6 + 65) for c in s if 0x1F1E6 <= ord(c) <= 0x1F1FF)[:2]
    r = re.sub('[\U0001F1E6-\U0001F1FF]', '', s).strip()
    of = 'Retrato' if '(RET)' in r or 'Retrato del Amor' in r else 'Vidas Pasadas' if '(V.P)' in r or '(VP)' in r else 'Emergency' if '(EM)' in r or 'Emergency' in r else r
    return f'{PAIS.get(cc, cc)} · {of}' if cc else of

# ---- lo propio por fecha de venta
BASE = D.date(2026, 9, 1)
def dd(n): return '' if n == 'x' else (BASE + D.timedelta(days=int(n))).isoformat()
F = defaultdict(lambda: defaultdict(int)); T = defaultdict(lambda: defaultdict(int)); R = defaultdict(lambda: defaultdict(lambda: [0, defaultdict(int)]))
N = {}; I = {}; CB = 0
for l in L:
    if l.startswith('S '): _, i, n = l.split(' ', 2); N[i] = tienda(n)
    if l.startswith('F '): I['bajado'], I['abiertos'] = l.split()[1], int(l.split()[3])
crudo = [m.groups() for l in L if l[:1] == 'V' for m in re.finditer(r'd(\d+)t(\d+)n(\d+)', l)]
piso = min(int(c[0]) for c in crudo)      # el día más viejo suele venir cortado: no se muestra
for d, t, n in crudo:
    n = int(n); v = dd(d); T[N[t]]['cobros'] += n
    if int(d) > piso: F[v]['cobros'] += n
    if v >= menos(29): T[N[t]]['cobros30'] += n
TIPO = dict(a='al', c='cb', q='cl')
for l in L:
    if l[:1] != 'E': continue
    for k, e, v, t in re.findall(r'([acq])(-?\d+)v(x|-?\d+)t(\d+)', l):
        k = TIPO[k]; v = dd(v); s = N[t]; CB += k == 'cb'
        if v: F[v][k] += 1
        T[s][k] += 1
        if v and v >= menos(29): T[s][k + '30'] += 1
        r = R[dd(e)][k]; r[0] += 1; r[1][v or 'venta anterior'] += 1

# ---- programas
v7 = menos(7)
mc = {x['name']: x['value'] for x in S.get('_marca', [])}; mp = {x['name']: x['value'] for x in S.get('_marcaPagos', [])}
ecmM = [p for p in S.get('_ecmMes', []) if p[1] is not None]
prog = [
 ('Visa VAMP', 'fraudes TC40 + contracargos / ventas Visa', '28 días', '1,5 %', 'vamp', 1, 1.5, f"{fn(val('vampTc40'))} TC40 + {fn(val('vampCb'))} contracargos / {fn(val('vampVentas'))} ventas Visa"),
 ('Tasa de disputas', 'contracargos / pagos', '30 días', '1,5 % (margen propio 0,75 %)', 'disp30', .5, .75, f"{fn(val('disp30n'))} contracargos / {fn(val('pagos30'))} pagos"),
 ('Disputas a 28 días de la compra', 'ventas que terminaron en disputa / ventas', 'ventas de 28 días', 'sin límite propio', 'coh28', 1, 1.5, 'mira ventas viejas: anticipa si la tasa sube'),
 ('Mastercard ECM', 'contracargos / pagos Mastercard del período anterior', '28 días', '1,5 % y 100 contracargos en el mes', 'ecm', 1, 1.5, f"mes en curso: {pc(ecmM[-1][1]) if ecmM else '—'}. Con pocos pagos un solo caso mueve mucho el %"),
 ('Mastercard EFM', 'contracargos por fraude / pagos Mastercard', '28 días', '0,5 %, con piso de volumen y de monto', 'efm', .3, .5, 'también exige menos de 10 % de pagos con 3D Secure (50 % en Europa)'),
 ('Amex por fraude', 'USD en fraude / USD vendidos con Amex', '28 días', '0,9 %', 'amex', .6, .9, 'por monto, no por cantidad'),
 ('Reembolsos', 'reembolsos / pagos', '30 días', 'sin límite', 'reemb30', None, None, f"{fn(val('reemb30n'))} reembolsos"),
 ('Reclamos en Whop', 'casos / pagos', '30 días', 'sin límite · 7 días para responder', 'recl30', None, None, f"{fn(val('recl30n'))} reclamos"),
]
fp = ''
for n, q, ven, lim, k, a, r, det in prog:
    x, y = val(k), val(k, v7); s = sem(x, a, r) if a is not None else 'nd'
    est = NOM[s] if a is not None else '–'
    if k in ('ecm', 'efm') and s in ('ambar', 'rojo'): s, est = 'ambar', '▲ Mirar'   # el % solo no alcanza para entrar al programa
    df = '—' if x is None or y is None else 'igual' if abs(x - y) < .005 else ('peor ' if x > y else 'mejor ') + ('+' if x > y else '−') + fn(abs(x - y), 2)
    fp += f'<tr><td><b>{n}</b><small>{q}</small></td><td>{ven}</td><td>{lim}</td><td class=n><b>{pc(x)}</b><small>{det}</small></td><td>{df}</td><td class="e {s}">{est}</td></tr>'

# ---- semanas
sem_ = defaultdict(lambda: defaultdict(float))
def lunes(d): x = D.date.fromisoformat(d); return (x - D.timedelta(days=x.weekday())).isoformat()
for k in ('pagosDia', 'cbDia', 'cbTc40Dia', 'alertas', 'cargos'):
    for d, v in S.get(k, []): sem_[lunes(d)][k] += v or 0
fs = ''
for i, w in enumerate(sorted(sem_, reverse=True)[:10]):
    x = sem_[w]; fin = (D.date.fromisoformat(w) + D.timedelta(days=6)).isoformat()
    fs += f"<tr><td>{w[8:]}/{w[5:7]} al {fin[8:]}/{fin[5:7]}{' (en curso)' if i == 0 else ''}</td>" + ''.join(f'<td class=n>{fn(x[k])}</td>' for k in ('pagosDia', 'cbDia', 'cbTc40Dia', 'alertas')) + f"<td class=n>{fn(x['cargos'])}</td>" + ''.join(f'<td class=n>{pc(val(k, fin))}</td>' for k in ('vamp', 'disp30', 'reemb30', 'recl30')) + '</tr>'

# ---- por tienda y por día de venta
orden = sorted((t for t in T if T[t]['al'] + T[t]['cb'] + T[t]['cl']), key=lambda t: -(T[t]['al30'] + T[t]['cb30'] + T[t]['cl30']) * 1000 - T[t]['al'] - T[t]['cb'] - T[t]['cl'])
ft = ''
for t in orden:
    x = T[t]; p30 = pct(x['al30'] + x['cb30'], x['cobros30'])
    pocos = 0 < x['cobros30'] < 50
    ft += f"<tr><td><b>{E(t)}</b></td><td class=n>{fn(x['cobros30'])}</td><td class=n>{x['al30']}</td><td class=n>{x['cb30']}</td><td class=n>{x['cl30']}</td><td class='n e {sem(p30, 1, 1.5) if p30 is not None and not pocos else 'nd'}'>{pc(p30)}{' *' if pocos else ''}</td><td class=n>{x['al']}</td><td class=n>{x['cb']}</td><td class=n>{x['cl']}</td></tr>"
def fila(n, L):
    s = lambda k: sum(F[d][k] for d in L); pa = pct(s('cb') + s('al'), s('cobros'))
    return f"<td>{n}</td><td class=n>{fn(s('cobros'))}</td><td class=n>{s('al')}</td><td class=n>{s('cb')}</td><td class=n>{s('cl')}</td><td class='n e {sem(pa, 1, 1.5)}'>{pc(pa)}</td>"
dias = sorted((d for d in F if F[d]['cobros']), reverse=True)
fd = ''.join(f'<tr class=tot>{fila(n, L)}</tr>' for n, L in (('Últimos 7 días', [d for d in dias if d >= menos(6)]), ('Últimos 30 días', [d for d in dias if d >= menos(29)]), (f'Todo (desde {dias[-1][8:]}/{dias[-1][5:7]})', dias)))
fd += ''.join(f"<tr{' class=prov' if d >= menos(9) else ''}>{fila(d[8:] + '/' + d[5:7] + (' · provisorio' if d >= menos(9) else ''), [d])}</tr>" for d in dias[:45])
NT = dict(cb='contracargos', al='alertas del banco', cl='reclamos'); fr = ''
for d in sorted(R, reverse=True)[:30]:
    if not d: continue
    l = []
    for k in ('cb', 'al', 'cl'):
        if k in R[d]:
            n, o = R[d][k]; q = sorted(o.items(), key=lambda z: z[0], reverse=True)[:6]
            l.append(f"<b>+{n} {NT[k]}</b> de ventas del " + ', '.join(f"{a[8:]}/{a[5:7]} ({m})" if a[0] == '2' else f'{a} ({m})' for a, m in q) + ('…' if len(o) > 6 else ''))
    fr += f"<tr><td>{d[8:]}/{d[5:7]}</td><td>{'<br>'.join(l)}</td></tr>"

# ---- soporte
sop = '<p class=nota>Todavía sin datos: se llena con el registro de devoluciones del bot (<code>datos/devoluciones.jsonl</code>).</p>'
car = [p for p in S.get('cargos', [])]; c30 = sum(v or 0 for d, v in car if d >= menos(29)); a30 = sum(v or 0 for d, v in S.get('alertas', []) if d >= menos(29)); a7 = sum(v or 0 for d, v in S.get('alertas', []) if d >= menos(6)); c7 = sum(v or 0 for d, v in car if d >= menos(6))
res = {x['name']: x['value'] for x in S.get('_resultado', [])}
def tile(n, v, det, s=None): return f'<div class=tile><span>{n}</span><strong>{v}</strong><small>{det}</small>' + (f'<em class="e {s}">{NOM[s]}</em>' if s else '') + '</div>'
tiles = tile('Visa VAMP · 28 días', pc(val('vamp')), prog[0][7] + ' · límite 1,5 %', sem(val('vamp'), 1, 1.5)) + tile('Tasa de disputas · 30 días', pc(val('disp30')), prog[1][7], sem(val('disp30'), .5, .75)) + \
 tile('Alertas del banco · 30 días', fn(a30), f'{fn(a7)} en los últimos 7 días') + tile('Cargos por alertas y disputas · 30 días', 'US$ ' + fn(c30), f'US$ {fn(c7)} en los últimos 7 días') + \
 tile('Reclamos en Whop · 30 días', fn(val('recl30n')), f"{pc(val('recl30'))} de los pagos · {I.get('abiertos') or 0} casos abiertos hoy") + tile('Contracargos históricos', fn(CB), f"{res.get('won', 0)} ganados · {res.get('lost', 0)} perdidos · {res.get('under_review', 0)} en revisión")
MAR = dict(visa='Visa', mastercard='Mastercard', amex='Amex', discover='Discover', jcb='JCB', maestro='Maestro', unknown='Sin marca')
fm = ''.join(f"<tr><td>{MAR.get(k, k)}</td><td class=n>{fn(mp[k])}</td><td class=n>{fn(mc.get(k, 0))}</td><td class=n>{pc(pct(mc.get(k, 0), mp[k]))}</td></tr>" for k in sorted(mp, key=lambda z: -mp[z]) if mp[k])
MOT = dict(fraudulent='Dice que no lo autorizó', unrecognized='No reconoce el cobro', product_not_received='No recibió el producto', product_unacceptable='Producto no aceptable', other='Otro', duplicate='Cobro duplicado')
fo = ''.join(f"<tr><td>{MOT.get(x['name'], x['name'])}</td><td class=n>{fn(x['value'])}</td></tr>" for x in sorted(S.get('_motivo', []), key=lambda z: -z['value']))
G = [('vamp', 'Visa VAMP, 28 días (%)', 1.5), ('alertas', 'Alertas del banco por día', None), ('cargos', 'Cargos de Whop por día (US$)', None), ('disp30', 'Tasa de disputas, 30 días (%)', .75), ('coh28', 'Disputas a 28 días de la compra (%)', None), ('recl30', 'Reclamos, 30 días (%)', None), ('reemb30', 'Reembolsos, 30 días (%)', None), ('pagosDia', 'Pagos por día', None)]
gd = {k: {'t': t, 'l': l, 'p': S.get(k, [])} for k, t, l in G}
hora = lambda t: (ts(t) + AR).strftime('%d/%m %H:%M')
H = f'''<!doctype html><html lang=es><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Panel de disputas · Impul Pay</title><style>
:root{{color-scheme:light;--bg:#f9f9f9;--s:#fff;--t:#191919;--t2:#666;--g:#e7e7e7;--ax:#c2c2c2;--c:#257de0;--ok:#006c10;--am:#8a5a00;--ro:#b92526}}
@media(prefers-color-scheme:dark){{:root{{color-scheme:dark;--bg:#0b0b0b;--s:#191919;--t:#efefef;--t2:#9c9c9c;--g:#303030;--ax:#474747;--c:#338ced;--ok:#53c556;--am:#fbb315;--ro:#ff8080}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--t);font:15px/1.45 system-ui,-apple-system,sans-serif}}main{{max-width:1120px;margin:auto;padding:24px 16px 60px}}h1{{font-size:24px;margin:0}}h2{{font-size:18px;margin:36px 0 10px}}
p.nota,.sub{{color:var(--t2);font-size:13px;margin:6px 0 12px}}small{{display:block;color:var(--t2);font-size:12px;font-weight:400}}.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin-top:18px}}.tile{{background:var(--s);border:1px solid var(--g);border-radius:10px;padding:14px}}.tile span{{color:var(--t2);font-size:13px}}.tile strong{{display:block;font-size:28px;font-weight:650}}.tile em{{display:inline-block;margin-top:6px}}
.e{{font-style:normal;font-weight:600;font-size:13px;white-space:nowrap}}.verde{{color:var(--ok)}}.ambar{{color:var(--am)}}.rojo{{color:var(--ro)}}.nd{{color:var(--t2)}}.caja{{background:var(--s);border:1px solid var(--g);border-radius:10px;overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;padding:8px 12px;border-bottom:1px solid var(--g);vertical-align:top}}th{{color:var(--t2);font-weight:500;font-size:12px}}tr:last-child td{{border:0}}.n{{text-align:right;font-variant-numeric:tabular-nums}}th.n{{text-align:right}}.tot td{{font-weight:650}}.prov td{{color:var(--t2)}}
.dos{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px}}select{{font:inherit;padding:6px 10px;border-radius:8px;border:1px solid var(--ax);background:var(--s);color:var(--t);margin-bottom:10px}}#g{{position:relative;padding:12px}}svg{{display:block;width:100%;height:280px}}svg text{{fill:var(--t2);font-size:12px}}#tip{{position:absolute;pointer-events:none;background:var(--t);color:var(--bg);padding:4px 8px;border-radius:6px;font-size:12px;display:none;white-space:nowrap}}</style><main>
<h1>Panel de disputas · Impul Pay</h1><div class=sub>Whop: {hora(W['t'])} · Impul Pay: {hora(I['bajado'])} (hora argentina). Se actualiza cuando se lo pedís a Claude. <span id=viejo></span></div>
<div class=tiles>{tiles}</div>
<h2>Los programas que miden la cuenta</h2><div class=caja><table><tr><th>Programa<th>Ventana<th>Límite<th class=n>Hoy<th>Contra hace 7 días<th>Estado</tr>{fp}</table></div>
<h2>Día a día (dato oficial de Whop)</h2><select id=sel>{''.join(f'<option value={k}>{t}</option>' for k, t, _ in G)}</select><div class=caja id=g><svg id=v role=img></svg><div id=tip></div></div>
<h2>Semana a semana (dato oficial de Whop)</h2><div class=caja><table><tr><th>Semana<th class=n>Pagos<th class=n>Contracargos<th class=n>Con TC40<th class=n>Alertas<th class=n>Cargos US$<th class=n>VAMP al cierre<th class=n>Disputas 30 d<th class=n>Reembolsos 30 d<th class=n>Reclamos 30 d</tr>{fs}</table></div>
<h2>De qué tienda vienen (cuenta nuestra, por fecha de venta)</h2><div class=caja><table><tr><th>Tienda<th class=n>Cobros 30 d<th class=n>Alertas 30 d<th class=n>Contrac. 30 d<th class=n>Reclamos 30 d<th class=n>Van al banco<th class=n>Alertas total<th class=n>Contrac. total<th class=n>Reclamos total</tr>{ft}</table></div><p class=nota>«Van al banco» = (alertas + contracargos) / cobros de los últimos 30 días. Es un indicador nuestro, no la tasa de Whop. * Menos de 50 cobros: el % todavía no dice nada.</p>
<div class=dos><div><h2>Por tarjeta, 70 días</h2><div class=caja><table><tr><th>Tarjeta<th class=n>Pagos<th class=n>Contrac. + TC40<th class=n>%</tr>{fm}</table></div></div><div><h2>Motivos de contracargo, 70 días</h2><div class=caja><table><tr><th>Motivo<th class=n>Casos</tr>{fo}</table></div></div></div>
<h2>Disputas atajadas por el soporte</h2>{sop}
<h2>Por día de venta (cuenta nuestra)</h2><div class=caja><table><tr><th>Día de venta<th class=n>Cobros<th class=n>Alertas<th class=n>Contracargos<th class=n>Reclamos<th class=n>Van al banco</tr>{fd}</table></div><p class=nota>Los últimos 10 días son provisorios: los casos llegan con atraso.</p>
<h2>Registro diario</h2><div class=caja><table>{fr}</table></div>
<p class=nota>Una disputa cuenta aunque se gane o el pago ya esté devuelto. Las alertas previas devueltas no entran en ninguna tasa, pero cada una cobra un cargo.</p></main>
<script>const G={json.dumps(gd)},v=document.getElementById('v'),sel=document.getElementById('sel'),tip=document.getElementById('tip');
if(Date.now()-new Date('{W['t']}')>864e5)document.getElementById('viejo').textContent='⚠ Datos de hace más de un día.';
const nf=x=>x.toLocaleString('es-AR',{{maximumFractionDigits:2}});
function dib(){{const s=G[sel.value],W=v.clientWidth||900,H=280,L=46,R=16,T=16,B=26,p=s.p.filter(d=>d[1]!=null);if(!p.length){{v.innerHTML='<text x=20 y=40>Sin datos</text>';return}}
let mx=Math.max(...p.map(d=>d[1]),s.l||0)*1.12||1;const paso=[.1,.2,.25,.5,1,2,5,10,20,25,50,100,200,500].find(q=>mx/q<=5)||1000;const X=i=>L+i*(W-L-R)/Math.max(1,p.length-1),Y=y=>H-B-y/mx*(H-T-B);let h='';
for(let y=0;y<=mx;y+=paso)h+=`<line x1=${{L}} x2=${{W-R}} y1=${{Y(y)}} y2=${{Y(y)}} stroke="var(--${{y?'g':'ax'}})"/><text x=${{L-8}} y=${{Y(y)+4}} text-anchor=end>${{nf(y)}}</text>`;
const c=Math.max(1,Math.ceil(p.length/(W/110)));p.forEach((d,i)=>{{if(i%c==0)h+=`<text x=${{X(i)}} y=${{H-6}} text-anchor=middle>${{d[0].slice(8)}}/${{d[0].slice(5,7)}}</text>`}});
if(s.l)h+=`<line x1=${{L}} x2=${{W-R}} y1=${{Y(s.l)}} y2=${{Y(s.l)}} stroke="var(--ro)" stroke-dasharray="5 4"/><text x=${{L+6}} y=${{Y(s.l)-6}}>${{sel.value=='vamp'?'límite':'margen propio'}} ${{nf(s.l)}} %</text>`;
h+=`<polyline fill=none stroke="var(--c)" stroke-width=2 stroke-linejoin=round points="${{p.map((d,i)=>X(i)+','+Y(d[1])).join(' ')}}"/><circle id=pt r=5 fill="var(--c)" stroke="var(--s)" stroke-width=2 cx=${{X(p.length-1)}} cy=${{Y(p.at(-1)[1])}} />`;
v.setAttribute('viewBox',`0 0 ${{W}} ${{H}}`);v.setAttribute('aria-label',s.t);v.innerHTML=h;
v.onmousemove=e=>{{const r=v.getBoundingClientRect(),i=Math.max(0,Math.min(p.length-1,Math.round((e.clientX-r.left-L)/(W-L-R)*(p.length-1)))),q=document.getElementById('pt');q.setAttribute('cx',X(i));q.setAttribute('cy',Y(p[i][1]));tip.style.display='block';tip.textContent=p[i][0].slice(8)+'/'+p[i][0].slice(5,7)+': '+nf(p[i][1]);tip.style.left=Math.min(X(i)+20,W-90)+'px';tip.style.top=Math.max(4,Y(p[i][1])-22)+'px'}};v.onmouseleave=()=>tip.style.display='none'}}
sel.onchange=dib;addEventListener('resize',dib);dib()</script></html>'''
open(B + '/panel.html', 'w').write(H); print('ok', B + '/panel.html', '| pagos', sum(F[d]['cobros'] for d in dias), '| desde', dias[-1])
print('30d alertas', a30, 'cargos', round(c30), '| 7d', a7, round(c7))
for t in orden[:14]: print(t, dict(T[t]))
