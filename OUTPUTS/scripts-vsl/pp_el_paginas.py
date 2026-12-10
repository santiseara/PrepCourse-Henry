# -*- coding: utf-8 -*-
"""Paginas post-compra de Espalda Libre (10/12/2026), clon de pp_ra_paginas.py (HTML propio de Impultienda).
UNA sola tabla (OFERTAS) -> UP1..3.html y DS1..3.html. Regla del manual: ningun precio se
escribe a mano en dos lugares; el precio que se cobra lo pone la plataforma con {price}.
Botones: data-pp-accept / data-pp-decline (doc de Impultienda).
Uso: python3 pp_em_paginas.py urls.json salida/
"""
import json, os, sys

URLS = json.load(open(sys.argv[1]))      # {'P1': {'video':..., 'poster':...}, ...}
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)

OFERTAS = [
 {'k':'P1', 'precio':34990, 'tachado':89990, 'delay':None,
  'titulo':'No cierres esta página: <em>tu plan ya está en camino.</em>',
  'boton':'Sí, quiero mi kinesióloga por {price}',
  'no':'No, gracias, me arreglo solo los días que duele',
  'linea':'Asistente 24/7 en tu celular + Diario de Dolor de 12 semanas · un solo pago',
  'ds_off':17500, 'ds_rueda':[20, 35, 15, 50, 25, 40, 10, 30], 'ds_gana':50,
  'ds_titulo':'Esperá. Que la plata no sea el motivo.',
  'ds_texto':'Tu Kinesióloga de Bolsillo: le contás cómo amaneciste y te dice qué ejercicio hacer hoy, cuál saltear y cuándo ir al médico. Más el Diario de Dolor de 12 semanas. Girá la rueda una vez.',
  'ds_no':'No, gracias, sigo sin la kinesióloga'},
 {'k':'P2', 'precio':24990, 'tachado':59990, 'delay':None,
  'titulo':'Una cosa más: <em>la espalda casi nunca duele sola.</em>',
  'boton':'Sí, quiero Articulaciones Libres por {price}',
  'no':'No, gracias, solo quiero tratar la espalda',
  'linea':'Cadera, rodillas y hombros · 10 min por día · 28 días · test de 3 minutos',
  'ds_off':13500, 'ds_rueda':[30, 53, 20, 70, 40, 25, 65, 35], 'ds_gana':53,
  'ds_titulo':'Una oportunidad más, solo en esta pantalla.',
  'ds_texto':'Las tres rutinas de 10 minutos para cadera, rodillas y hombros, con el test que te dice por cuál empezar. Girá una vez.',
  'ds_no':'No, gracias, sigo sin Articulaciones Libres'},
 {'k':'P3', 'precio':16990, 'tachado':39990, 'delay':None,
  'titulo':'¿Cuántos ibuprofenos <em>tomaste este mes?</em>',
  'boton':'Sí, quiero la Cocina Desinflamante por {price}',
  'no':'No, gracias, sigo comiendo como siempre',
  'linea':'Menú de 21 días + lista del súper + Botiquín Natural · PDF al mail',
  'ds_off':8000, 'ds_rueda':[25, 60, 30, 47, 75, 20, 35, 40], 'ds_gana':47,
  'ds_titulo':'Antes de seguir: un giro más.',
  'ds_texto':'Veintiún días de menú con comida de todos los días, la lista del súper armada y el Botiquín Natural para los días de más inflamación.',
  'ds_no':'No, gracias, sigo sin el menú'},
 {'k':'P4', 'precio':9990, 'tachado':24990, 'delay':None,
  'titulo':'La última, y es corta: <em>¿cómo estás durmiendo?</em>',
  'boton':'Sí, quiero Espalda sin Tensión por {price}',
  'no':'No, gracias, ir a mi plan',
  'linea':'Rutina de 4 minutos en la cama + plan de 14 noches · PDF al mail',
  'ds_off':5500, 'ds_rueda':[15, 30, 70, 20, 55, 65, 25, 45], 'ds_gana':55,
  'ds_titulo':'Último giro, te lo prometo.',
  'ds_texto':'La rutina de cuatro minutos para soltar la espalda antes de dormir y el plan de catorce noches para volver a dormir de corrido.',
  'ds_no':'No, gracias, ir a mi plan'},
]

def ars(x): return '$' + format(x, ',').replace(',', '.')

def validar():
    for o in OFERTAS:
        ds = o['precio'] - o['ds_off']
        real = 100 * (1 - ds / o['precio'])
        assert real >= o['ds_gana'] - 0.01, (o['k'], real, o['ds_gana'])   # el real nunca menor que el cantado
        assert o['ds_gana'] in o['ds_rueda']
        o['ds_precio'] = ds
        print('%s  UP %d (tachado %d)  DS %d = %.1f%% real, rueda dice %d%%  delay %ss' % (
            o['k'], o['precio'], o['tachado'], ds, real, o['ds_gana'], o['delay']))

CSS = r"""
<link href="https://fonts.googleapis.com/css2?family=Urbanist:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
#emp{--ink:#111318;--mut:#5d6370;--red:#e2312d;--gray:#f2f3f5;--line:#e3e5ea;
 font-family:Urbanist,system-ui,sans-serif;color:var(--ink);background:#fff;min-height:100vh;margin:0;padding:16px 14px 40px;box-sizing:border-box;text-align:center;overflow-x:hidden;max-width:100vw}
#emp *{box-sizing:border-box}
#emp .brand{font-weight:900;font-size:15px;letter-spacing:.04em;margin:2px 0 12px}
#emp .brand b{color:var(--red)}
#emp .steps{display:flex;justify-content:center;gap:5px;margin:0 auto 14px;max-width:420px;font-size:11px;font-weight:700;color:var(--mut)}
#emp .steps span{flex:1 1 0;min-width:0;white-space:nowrap;overflow:hidden;background:var(--gray);border-radius:20px;padding:6px 2px}
#emp .steps span.ok{background:#e7f6ec;color:#1f8a4c}
#emp .steps span.now{background:var(--ink);color:#fff}
#emp .alert{max-width:420px;margin:0 auto 14px;background:#fdeceb;color:#a3201c;border-radius:12px;padding:9px 12px;font-weight:700;font-size:14px}
#emp h1{font-size:clamp(23px,6vw,30px);line-height:1.15;font-weight:900;margin:0 auto 14px;max-width:520px}
#emp h1 em{font-style:normal;color:var(--red)}
#emp .vw{position:relative;width:100%;max-width:360px;margin:0 auto;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#000;box-shadow:0 14px 40px rgba(17,19,24,.18)}
#emp .vw iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
#emp .wait{color:var(--mut);font-size:14px;margin:14px auto 0;max-width:380px}
#emp .wait span{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--red);margin-right:7px;animation:emp-b 1.2s infinite}
@keyframes emp-b{50%{opacity:.25}}
#emp .cta{display:none;max-width:420px;margin:20px auto 0;background:#fff;border:2px solid var(--ink);border-radius:20px;padding:20px 18px 16px;animation:emp-in .5s ease both}
#emp .cta.on{display:block}
@keyframes emp-in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
#emp .cta img{width:140px;border-radius:8px;box-shadow:0 10px 26px rgba(0,0,0,.18);margin:0 auto 12px;display:block}
#emp .cta h2{font-size:19px;font-weight:800;margin:0 0 6px;line-height:1.25}
#emp .px{margin:4px 0 4px}
#emp .px s{color:var(--mut);font-size:18px;margin-right:8px}
#emp .px b{font-size:40px;font-weight:900;color:var(--ink)}
#emp .ln{color:var(--mut);font-size:13.5px;margin:0 0 14px}
#emp .yes{display:block;width:100%;border:0;border-radius:14px;padding:17px 14px;font:800 17px Urbanist,sans-serif;color:#fff;cursor:pointer;background:var(--red);box-shadow:0 10px 24px rgba(226,49,45,.28)}
#emp .no{display:inline-block;margin-top:14px;color:var(--mut);font-size:13.5px;text-decoration:underline;cursor:pointer;background:none;border:0;font-family:Urbanist,sans-serif}
#emp .safe{color:var(--mut);font-size:12px;margin-top:12px}
#emp.ds p.lead{color:var(--mut);font-size:16px;max-width:460px;margin:0 auto 18px;line-height:1.5}
#emp .wheel{position:relative;width:300px;height:300px;margin:6px auto 10px}
#emp .wheel svg{width:100%;height:100%;transition:transform 5s cubic-bezier(.12,.75,.12,1)}
#emp .wheel .pin{position:absolute;left:50%;top:-6px;transform:translateX(-50%);width:0;height:0;border-left:15px solid transparent;border-right:15px solid transparent;border-top:28px solid var(--red);filter:drop-shadow(0 3px 4px rgba(0,0,0,.3));z-index:2}
#emp .spin{border:0;border-radius:14px;padding:14px 28px;font:800 17px Urbanist,sans-serif;color:#fff;background:var(--ink);cursor:pointer}
#emp .spin[disabled]{opacity:.4;cursor:default}
#emp .res{font-size:17px;font-weight:800;margin:12px 0 0;min-height:24px;color:var(--red)}
@media (prefers-reduced-motion:reduce){#emp .wheel svg{transition-duration:.3s}}
</style>
"""

def pagina_up(o, n):
    u = URLS[o['k']]
    if u.get('panda'): return pagina_up_panda(o, n, u)
    memo = 'el_up%d_cta' % n
    segs = u['video'] if isinstance(u['video'], list) else [u['video']]
    durs = u.get('durs', [0])
    offs = [round(sum(durs[:i]), 2) for i in range(len(segs))]
    return CSS + f"""
<div id="emp">
 <div class="brand">ESPALDA <b>LIBRE</b></div>
 __STEPS__
 <h1>{o['titulo']}</h1>
 <div class="vw">
  <video id="emp-v{n}" playsinline preload="metadata" poster="{u['poster']}" src="{segs[0]}"></video>
  <button class="play" id="emp-play{n}" type="button"><b>&#9658;</b>Tocá para ver &middot; con sonido</button>
 </div>
 <p class="wait" id="emp-wait{n}"><span></span>Mirá el video: tu oferta aparece acá abajo.</p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>{ars(o['tachado'])}</s><b>{{price}}</b></div>
  <p class="ln">{o['linea']}</p>
  <button class="yes" data-pp-accept>{o['boton']}</button>
  <button class="no" data-pp-decline>{o['no']}</button>
  <p class="safe">&#128274; Se cobra en la misma tarjeta, sin volver a cargar nada</p>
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
    memo = 'el_up%d_cta' % n
    return CSS + f"""
<div id="emp">
 <div class="brand">ESPALDA <b>LIBRE</b></div>
 __STEPS__
 <h1>{o['titulo']}</h1>
 <div class="vw">
  <iframe id="panda-{u['panda']}" src="{u['host']}/embed/?v={u['panda']}" allow="accelerometer;gyroscope;autoplay;encrypted-media;picture-in-picture" allowfullscreen="true" fetchpriority="high"></iframe>
 </div>
 <p class="wait" id="emp-wait{n}"><span></span>Mirá el video: tu oferta aparece acá abajo.</p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>{ars(o['tachado'])}</s><b>{{price}}</b></div>
  <p class="ln">{o['linea']}</p>
  <button class="yes" data-pp-accept>{o['boton']}</button>
  <button class="no" data-pp-decline>{o['no']}</button>
  <p class="safe">&#128274; Se cobra en la misma tarjeta, sin volver a cargar nada</p>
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
    cols = ['#111318', '#e2312d', '#2b2f38', '#c42824']
    seg = 360 / len(vals); out = []
    for i, v in enumerate(vals):
        a0, a1 = math.radians(i*seg - 90), math.radians((i+1)*seg - 90)
        x0, y0, x1, y1 = 150+148*math.cos(a0), 150+148*math.sin(a0), 150+148*math.cos(a1), 150+148*math.sin(a1)
        out.append('<path d="M150,150 L%.2f,%.2f A148,148 0 0,1 %.2f,%.2f Z" fill="%s" stroke="#ffffff" stroke-width="1.5"/>' % (x0,y0,x1,y1, cols[i % 4]))
        am = math.radians((i+.5)*seg - 90); tx, ty = 150+100*math.cos(am), 150+100*math.sin(am)
        out.append('<text x="%.1f" y="%.1f" fill="#ffffff" font-family="Urbanist,sans-serif" font-weight="800" font-size="22" text-anchor="middle" dominant-baseline="middle" transform="rotate(%.1f %.1f %.1f)">%d%%</text>' % (tx, ty, (i+.5)*seg, tx, ty, v))
    out.append('<circle cx="150" cy="150" r="26" fill="#ffffff"/><circle cx="150" cy="150" r="10" fill="#111318"/>')
    return '<svg id="emp-w%d" viewBox="0 0 300 300">%s</svg>' % (n, ''.join(out))

def pagina_ds(o, n):
    win = o['ds_rueda'].index(o['ds_gana']); seg = len(o['ds_rueda'])
    return CSS + f"""
<div id="emp" class="ds">
 <div class="brand">ESPALDA <b>LIBRE</b></div>
 __STEPS__
 <h1>{o['ds_titulo']}</h1>
 <p class="lead">{o['ds_texto']}</p>
 <div class="wheel"><div class="pin"></div>{rueda_svg(o['ds_rueda'], n)}</div>
 <button class="spin" id="emp-spin{n}" type="button">Girar la rueda</button>
 <p class="res" id="emp-res{n}"></p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>{{compare}}</s><b>{{price}}</b></div>
  <p class="ln">Un solo pago &middot; solo en esta pantalla</p>
  <button class="yes" data-pp-accept>Sí, lo quiero por {{price}}</button>
  <button class="no" data-pp-decline>{o['ds_no']}</button>
  <p class="safe">&#128274; Se cobra en la misma tarjeta, sin volver a cargar nada</p>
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
  if (r && !r.textContent) r.textContent = GANA + '% de descuento' + (GANA === MAX ? ', el valor más alto de la rueda.' : '.') + ' Vale solo en esta pantalla.';
  if (c && !c.classList.contains('on')) {{ c.classList.add('on'); try {{ c.scrollIntoView({{behavior:'smooth', block:'center'}}); }} catch(e) {{}} }}
 }}, 300);
}})();
</script>
"""

if __name__ == '__main__':
    for o in OFERTAS: o['delay'] = URLS[o['k']]['delay']
    validar()
    def steps(n, alerta):
        h = '<div class="steps"><span class="ok">&#10003; Compra</span>'
        h += ''.join('<span class="now">&#127873; %d de 4</span>' % k if k == n else ('<span class="ok">&#10003; Paso %d</span>' % k if k < n else '<span>Paso %d</span>' % k) for k in range(1, 5)) + '</div>'
        if alerta: h += '<div class="alert">&#9888;&#65039; No cierres esta página: estamos preparando tu acceso.</div>'
        return h
    for i, o in enumerate(OFERTAS, 1):
        if URLS[o['k']].get('panda'):
            open(os.path.join(OUT, 'UP%d.html' % i), 'w').write(pagina_up(o, i).replace('__STEPS__', steps(i, True)))
        open(os.path.join(OUT, 'DS%d.html' % i), 'w').write(pagina_ds(o, i).replace('__STEPS__', steps(i, False)))
    json.dump([{k: o[k] for k in ('k','precio','tachado','ds_off','ds_precio','ds_gana','delay')} for o in OFERTAS],
              open(os.path.join(OUT, 'tabla.json'), 'w'), indent=1)
    print('paginas en', OUT)
