# -*- coding: utf-8 -*-
"""Paginas post-compra de Emergency Medicine: No Guesswork (HTML propio de Impultienda).
UNA sola tabla (OFERTAS) -> UP1..3.html y DS1..3.html. Regla del manual: ningun precio se
escribe a mano en dos lugares; el precio que se cobra lo pone la plataforma con {price}.
Botones: data-pp-accept / data-pp-decline (doc de Impultienda).
Uso: python3 pp_em_paginas.py urls.json salida/
"""
import json, os, sys

URLS = json.load(open(sys.argv[1]))      # {'P1': {'video':..., 'poster':...}, ...}
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)

OFERTAS = [
 {'k':'P1', 'precio':37, 'tachado':97, 'delay':None,
  'titulo':'Wait. One thing before your next night shift.',
  'boton':'Yes, add my assistant for {price}',
  'no':'No thanks, I\'ll figure out the hard cases alone',
  'linea':'Lifetime access · one payment · no subscription',
  # downsell
  'ds_off':19, 'ds_rueda':[20, 35, 15, 50, 25, 40, 10, 30], 'ds_gana':50,
  'ds_titulo':'Wait. Don\'t let the price be the reason.',
  'ds_texto':'The assistant that answers the patient who mixes three cards at once, and writes the call to your attending for you. Spin once for a one-time discount.',
  'ds_no':'No thanks, I\'ll skip the assistant'},
 {'k':'P2', 'precio':27, 'tachado':79, 'delay':None,
  'titulo':'And when the patient is a child?',
  'boton':'Yes, add the pediatric system for {price}',
  'no':'No thanks, I\'ll do the pediatric math by hand',
  'linea':'Weight-band chart + 60 pediatric cards · PDF to your inbox',
  'ds_off':15, 'ds_rueda':[30, 53, 20, 70, 40, 25, 65, 35], 'ds_gana':53,
  'ds_titulo':'One more try, because kids aren\'t optional.',
  'ds_texto':'Nine weight bands with every emergency drug already in mg and ml, plus 60 pediatric cards in the format you know. Spin once.',
  'ds_no':'No thanks, I\'ll skip the pediatric system'},
 {'k':'P3', 'precio':18, 'tachado':49, 'delay':None,
  'titulo':'Last screen. Winter is already here.',
  'boton':'Yes, add the winter system for {price}',
  'no':'No thanks, I\'ll take winter as it comes',
  'linea':'25 winter cards + surge triage sheet · PDF to your inbox',
  'ds_off':9, 'ds_rueda':[25, 60, 30, 47, 75, 20, 35, 40], 'ds_gana':47,
  'ds_titulo':'Before you go: one last spin.',
  'ds_texto':'The 25 cards that surge from December to February, plus the one-page sheet for the night the waiting room is full.',
  'ds_no':'No thanks, take me to my guide'},
 {'k':'P4', 'precio':97, 'tachado':297, 'delay':None,
  'titulo':'Now, the part nobody trains you for: <em>the note.</em>',
  'boton':'Yes, add the Bulletproof Chart System for {price}',
  'no':'No thanks, I\'ll keep charting the way I do now',
  'linea':'60 ready-made notes + 12 high-risk discharge scripts · PDF to your inbox',
  'garantia':'30-day guarantee',
  'ds_off':54, 'ds_rueda':[35, 20, 75, 45, 30, 55, 25, 60], 'ds_gana':55,
  'ds_titulo':'Wait. Your next chart will be read by someone.',
  'ds_texto':'The 60 notes for the complaints that end up in court the most, and the 12 discharge scripts, word by word. Spin once for a one-time discount.',
  'ds_no':'No thanks, I\'ll skip the Bulletproof Chart System'},
]

def validar():
    for o in OFERTAS:
        ds = o['precio'] - o['ds_off']
        real = 100 * (1 - ds / o['precio'])
        assert real >= o['ds_gana'] - 0.01, (o['k'], real, o['ds_gana'])   # el real nunca menor que el cantado
        assert o['ds_gana'] in o['ds_rueda']
        o['ds_precio'] = ds
        print('%s  UP $%d (tachado $%d)  DS $%d = %.1f%% real, rueda dice %d%%  delay %ss' % (
            o['k'], o['precio'], o['tachado'], ds, real, o['ds_gana'], o['delay']))

CSS = r"""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
#emp{--bg:#0d1d22;--bg2:#13252b;--ink:#ffffff;--mut:#b9d4d0;--mint:#5fe3c8;--mint2:#9ff0de;--coral:#ff6b4a;--line:rgba(159,240,222,.18);
 font-family:Poppins,system-ui,sans-serif;color:var(--ink);background:radial-gradient(120% 60% at 50% 0%,#174047 0%,var(--bg) 60%);
 min-height:100vh;margin:0;padding:18px 16px 40px;box-sizing:border-box;text-align:center}
#emp *{box-sizing:border-box}
#emp .brand{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:12px;letter-spacing:.08em;color:#fff;margin:4px 0 18px}
#emp .brand i{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:7px;background:linear-gradient(#9ff0de,#5fe3c8);color:#06262b;font-style:normal;font-weight:800;font-size:17px;line-height:1}
#emp h1{font-size:clamp(22px,5.6vw,30px);line-height:1.18;font-weight:800;margin:0 auto 16px;max-width:560px}
#emp h1 em{font-style:normal;color:var(--mint)}
#emp .vw{position:relative;width:100%;max-width:380px;margin:0 auto;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#000;
 box-shadow:0 0 0 1px var(--line),0 18px 50px rgba(0,0,0,.45)}
#emp video{width:100%;height:100%;object-fit:cover;display:block}
#emp .vw iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
#emp .play{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;border:0;cursor:pointer;
 background:linear-gradient(rgba(6,38,43,.15),rgba(6,38,43,.55));color:#fff;font:700 15px Poppins,sans-serif}
#emp .play b{display:grid;place-items:center;width:84px;height:84px;border-radius:50%;background:linear-gradient(#9ff0de,#5fe3c8);color:#06262b;font-size:30px;
 box-shadow:0 0 0 10px rgba(95,227,200,.22);animation:emp-p 1.6s infinite}
@keyframes emp-p{50%{box-shadow:0 0 0 18px rgba(95,227,200,.08)}}
#emp .wait{color:var(--mut);font-size:13px;margin:14px auto 0;max-width:380px}
#emp .wait span{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--mint);margin-right:7px;animation:emp-b 1.2s infinite}
@keyframes emp-b{50%{opacity:.25}}
#emp .cta{display:none;max-width:420px;margin:22px auto 0;background:var(--bg2);border:1px solid var(--line);border-radius:20px;padding:22px 18px 18px;
 animation:emp-in .5s ease both}
#emp .cta.on{display:block}
@keyframes emp-in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
#emp .cta img{width:150px;border-radius:8px;box-shadow:0 10px 30px rgba(0,0,0,.4);margin:0 auto 12px;display:block}
#emp .cta h2{font-size:18px;font-weight:700;margin:0 0 8px;line-height:1.3}
#emp .px{margin:6px 0 4px}
#emp .px s{color:var(--mut);font-size:18px;margin-right:8px}
#emp .px b{font-size:38px;font-weight:800;color:#fff}
#emp .ln{color:var(--mut);font-size:12.5px;margin:0 0 14px}
#emp .yes{display:block;width:100%;border:0;border-radius:16px;padding:17px 14px;font:800 17px Poppins,sans-serif;color:#06262b;cursor:pointer;
 background:linear-gradient(#9ff0de,#5fe3c8);box-shadow:0 10px 26px rgba(95,227,200,.28)}
#emp .no{display:inline-block;margin-top:14px;color:var(--mut);font-size:13px;text-decoration:underline;cursor:pointer;background:none;border:0;font-family:Poppins,sans-serif}
#emp .safe{color:var(--mut);font-size:11.5px;margin-top:12px}
#emp.ds p.lead{color:var(--mut);font-size:15px;max-width:460px;margin:0 auto 18px;line-height:1.55}
#emp .wheel{position:relative;width:300px;height:300px;margin:6px auto 10px}
#emp .wheel svg{width:100%;height:100%;transition:transform 5s cubic-bezier(.12,.75,.12,1)}
#emp .wheel .pin{position:absolute;left:50%;top:-6px;transform:translateX(-50%);width:0;height:0;border-left:15px solid transparent;border-right:15px solid transparent;border-top:28px solid var(--coral);filter:drop-shadow(0 3px 4px rgba(0,0,0,.4));z-index:2}
#emp .spin{border:0;border-radius:14px;padding:14px 26px;font:800 16px Poppins,sans-serif;color:#06262b;background:linear-gradient(#9ff0de,#5fe3c8);cursor:pointer}
#emp .spin[disabled]{opacity:.45;cursor:default}
#emp .res{font-size:16px;font-weight:700;margin:12px 0 0;min-height:24px;color:var(--mint)}
@media (prefers-reduced-motion:reduce){#emp .wheel svg{transition-duration:.3s}#emp .play b{animation:none}}
</style>
"""

def pagina_up(o, n):
    u = URLS[o['k']]
    if u.get('panda'): return pagina_up_panda(o, n, u)
    memo = 'emng_up%d_cta' % n
    segs = u['video'] if isinstance(u['video'], list) else [u['video']]
    durs = u.get('durs', [0])
    offs = [round(sum(durs[:i]), 2) for i in range(len(segs))]
    return CSS + f"""
<div id="emp">
 <div class="brand"><i>+</i>EMERGENCY MEDICINE: NO GUESSWORK</div>
 <h1>{o['titulo']}</h1>
 <div class="vw">
  <video id="emp-v{n}" playsinline preload="metadata" poster="{u['poster']}" src="{segs[0]}"></video>
  <button class="play" id="emp-play{n}" type="button"><b>&#9658;</b>Tap to watch &middot; sound on</button>
 </div>
 <p class="wait" id="emp-wait{n}"><span></span>Your offer appears right here while you watch.</p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>${o['tachado']}</s><b>{{price}}</b></div>
  <p class="ln">{o['linea']}</p>
  <button class="yes" data-pp-accept>{o['boton']}</button>
  <button class="no" data-pp-decline>{o['no']}</button>
  <p class="safe">&#128274; Charged to the same card, no need to type it again &middot; {o.get('garantia','7-day guarantee')}</p>
 </div>
</div>
<script>
(function(){{
 var CTA_DELAY_SEC = {o['delay']}, N = {n}, MEMO = '{memo}';
 var SEGS = {json.dumps(segs)}, OFF = {json.dumps(offs)};
 var S = window.__empUp{n} || (window.__empUp{n} = {{shown:false, vivo:false, t0:Date.now(), on:false, i:0}});
 try {{ if (localStorage.getItem(MEMO) === '1') S.shown = true; }} catch(e) {{}}
 if (S.on) return; S.on = true;
 document.addEventListener('click', function(ev){{
  var b = ev.target.closest && ev.target.closest('#emp-play' + N); if (!b) return;
  var v = document.getElementById('emp-v' + N); if (!v) return;
  v.muted = false; v.controls = true; var p = v.play(); if (p && p.catch) p.catch(function(){{}});
  b.style.display = 'none';
 }}, true);
 document.addEventListener('ended', function(ev){{
  var v = ev.target; if (!v || v.id !== 'emp-v' + N) return;
  if (S.i < SEGS.length - 1) {{ S.i++; v.src = SEGS[S.i]; var p = v.play(); if (p && p.catch) p.catch(function(){{}}); }}
 }}, true);
 function show(){{ if (!S.shown) {{ S.shown = true; try {{ localStorage.setItem(MEMO, '1'); }} catch(e) {{}} }} }}
 function apply(){{
  var c = document.getElementById('emp-cta' + N), w = document.getElementById('emp-wait' + N);
  if (S.shown) {{ if (c && !c.classList.contains('on')) c.classList.add('on'); if (w) w.style.display = 'none'; }}
 }}
 function tick(){{
  var v = document.getElementById('emp-v' + N);
  if (v) {{ var t = (OFF[S.i] || 0) + (typeof v.currentTime === 'number' ? v.currentTime : 0);
           if (t > 0.5) S.vivo = true; if (t >= CTA_DELAY_SEC) show(); }}
  if (!S.vivo && Date.now() - S.t0 > (CTA_DELAY_SEC + 20) * 1000) show();
  apply();
 }}
 setInterval(tick, 500); tick();
}})();
</script>
"""

def pagina_up_panda(o, n, u):
    memo = 'emng_up%d_cta' % n
    return CSS + f"""
<div id="emp">
 <div class="brand"><i>+</i>EMERGENCY MEDICINE: NO GUESSWORK</div>
 <h1>{o['titulo']}</h1>
 <div class="vw">
  <iframe id="panda-{u['panda']}" src="{u['host']}/embed/?v={u['panda']}" allow="accelerometer;gyroscope;autoplay;encrypted-media;picture-in-picture" allowfullscreen="true" fetchpriority="high"></iframe>
 </div>
 <p class="wait" id="emp-wait{n}"><span></span>Your offer appears right here while you watch.</p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>${o['tachado']}</s><b>{{price}}</b></div>
  <p class="ln">{o['linea']}</p>
  <button class="yes" data-pp-accept>{o['boton']}</button>
  <button class="no" data-pp-decline>{o['no']}</button>
  <p class="safe">&#128274; Charged to the same card, no need to type it again &middot; {o.get('garantia','7-day guarantee')}</p>
 </div>
</div>
<script>
(function(){{
 var CTA_DELAY_SEC = {o['delay']}, N = {n}, MEMO = '{memo}', VID = 'panda-{u['panda']}';
 var S = window.__empUp{n} || (window.__empUp{n} = {{shown:false, t:0, got:false, play0:0, t0:Date.now(), on:false}});
 try {{ if (localStorage.getItem(MEMO) === '1') S.shown = true; }} catch(e) {{}}
 if (S.on) return; S.on = true;
 function show(){{ if (!S.shown) {{ S.shown = true; try {{ localStorage.setItem(MEMO, '1'); }} catch(e) {{}} }} }}
 window.addEventListener('message', function(e){{
  if (!/pandavideo/.test(e.origin || '')) return;
  var d = e.data; if (typeof d === 'string') {{ try {{ d = JSON.parse(d); }} catch(x) {{ return; }} }}
  if (!d) return; var m = String(d.message || d.event || d.type || '');
  if (typeof d.currentTime === 'number' && /time/i.test(m)) {{ S.got = true; S.t = d.currentTime; if (!S.play0) S.play0 = Date.now() - d.currentTime * 1000; }}
  if (/play/i.test(m) && !S.play0) S.play0 = Date.now();
  if (/ended/i.test(m)) show();
 }});
 window.addEventListener('blur', function(){{ setTimeout(function(){{
  var a = document.activeElement; if (a && a.id === VID && !S.play0) S.play0 = Date.now(); }}, 0); }});
 function apply(){{
  var c = document.getElementById('emp-cta' + N), w = document.getElementById('emp-wait' + N);
  if (S.shown) {{ if (c && !c.classList.contains('on')) c.classList.add('on'); if (w) w.style.display = 'none'; }}
 }}
 function tick(){{
  if (S.got) {{ if (S.t >= CTA_DELAY_SEC) show(); }}
  else if (S.play0) {{ if (Date.now() - S.play0 >= CTA_DELAY_SEC * 1000) show(); }}
  if (!S.play0 && Date.now() - S.t0 > (CTA_DELAY_SEC + 20) * 1000) show();
  apply();
 }}
 setInterval(tick, 500); tick();
}})();
</script>
"""

def rueda_svg(vals, n):
    import math
    cols = ['#13252b', '#1d4a4f', '#0b5f63', '#164046']
    seg = 360 / len(vals); out = []
    for i, v in enumerate(vals):
        a0, a1 = math.radians(i*seg - 90), math.radians((i+1)*seg - 90)
        x0, y0, x1, y1 = 150+148*math.cos(a0), 150+148*math.sin(a0), 150+148*math.cos(a1), 150+148*math.sin(a1)
        out.append('<path d="M150,150 L%.2f,%.2f A148,148 0 0,1 %.2f,%.2f Z" fill="%s" stroke="#5fe3c8" stroke-width="1.5"/>' % (x0,y0,x1,y1, cols[i % 4]))
        am = math.radians((i+.5)*seg - 90); tx, ty = 150+100*math.cos(am), 150+100*math.sin(am)
        out.append('<text x="%.1f" y="%.1f" fill="#ffffff" font-family="Poppins,sans-serif" font-weight="800" font-size="22" text-anchor="middle" dominant-baseline="middle" transform="rotate(%.1f %.1f %.1f)">%d%%</text>' % (tx, ty, (i+.5)*seg, tx, ty, v))
    out.append('<circle cx="150" cy="150" r="26" fill="#9ff0de"/><circle cx="150" cy="150" r="10" fill="#06262b"/>')
    return '<svg id="emp-w%d" viewBox="0 0 300 300">%s</svg>' % (n, ''.join(out))

def pagina_ds(o, n):
    win = o['ds_rueda'].index(o['ds_gana']); seg = len(o['ds_rueda'])
    return CSS + f"""
<div id="emp" class="ds">
 <div class="brand"><i>+</i>EMERGENCY MEDICINE: NO GUESSWORK</div>
 <h1>{o['ds_titulo']}</h1>
 <p class="lead">{o['ds_texto']}</p>
 <div class="wheel"><div class="pin"></div>{rueda_svg(o['ds_rueda'], n)}</div>
 <button class="spin" id="emp-spin{n}" type="button">Spin the wheel</button>
 <p class="res" id="emp-res{n}"></p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>{{compare}}</s><b>{{price}}</b></div>
  <p class="ln">One payment &middot; only on this screen</p>
  <button class="yes" data-pp-accept>Yes, add it for {{price}}</button>
  <button class="no" data-pp-decline>{o['ds_no']}</button>
  <p class="safe">&#128274; Charged to the same card &middot; {o.get('garantia','7-day guarantee')}</p>
 </div>
</div>
<script>
(function(){{
 var N = {n}, SEG = {seg}, WIN = {win}, GANA = {o['ds_gana']}, MAX = {max(o['ds_rueda'])};
 var S = window.__empDs{n} || (window.__empDs{n} = {{on:false, girada:false, listo:false}});
 if (S.on) return; S.on = true;
 document.addEventListener('click', function(ev){{
  var b = ev.target.closest && ev.target.closest('#emp-spin' + N); if (!b || S.girada) return;
  S.girada = true; b.disabled = true;
  var paso = 360 / SEG, centro = WIN * paso + paso / 2;
  var jitter = (Math.random() * 2 - 1) * (paso / 2 - 9);
  var giro = 6 * 360 - centro + jitter;
  var w = document.getElementById('emp-w' + N); if (w) w.style.transform = 'rotate(' + giro + 'deg)';
  var red = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  setTimeout(function(){{ S.listo = true; }}, red ? 400 : 5200);
 }}, true);
 setInterval(function(){{
  if (!S.listo) return;
  var r = document.getElementById('emp-res' + N), c = document.getElementById('emp-cta' + N), b = document.getElementById('emp-spin' + N);
  if (b) b.disabled = true;
  if (r && !r.textContent) r.textContent = GANA + '% off' + (GANA === MAX ? ' \\u2014 the highest value on the wheel.' : '.') + ' Valid on this screen only.';
  if (c && !c.classList.contains('on')) {{ c.classList.add('on'); try {{ c.scrollIntoView({{behavior:'smooth', block:'center'}}); }} catch(e) {{}} }}
 }}, 300);
}})();
</script>
"""

if __name__ == '__main__':
    OFERTAS[:] = [o for o in OFERTAS if o['k'] in URLS]
    for o in OFERTAS: o['delay'] = URLS[o['k']]['delay']
    validar()
    for o in OFERTAS:
        i = int(o['k'][1:])
        open(os.path.join(OUT, 'UP%d.html' % i), 'w').write(pagina_up(o, i))
        open(os.path.join(OUT, 'DS%d.html' % i), 'w').write(pagina_ds(o, i))
    json.dump([{k: o[k] for k in ('k','precio','tachado','ds_off','ds_precio','ds_gana','delay')} for o in OFERTAS],
              open(os.path.join(OUT, 'tabla.json'), 'w'), indent=1)
    print(2*len(OFERTAS), 'paginas en', OUT)
