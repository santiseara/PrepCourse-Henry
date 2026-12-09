# -*- coding: utf-8 -*-
"""Paginas post-compra de Le Portrait de l'Amour (FR, clon de pp_ra_paginas.py) (HTML propio de Impultienda).
UNA sola tabla (OFERTAS) -> UP1..3.html y DS1..3.html. Regla del manual: ningun precio se
escribe a mano en dos lugares; el precio que se cobra lo pone la plataforma con {price}.
Botones: data-pp-accept / data-pp-decline (doc de Impultienda).
Uso: python3 pp_ra_paginas_fr.py urls.json salida/
"""
import json, os, sys

URLS = json.load(open(sys.argv[1]))      # {'P1': {'video':..., 'poster':...}, ...}
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)

OFERTAS = [   # montos en céntimos de euro
 {'k':'P1', 'precio':2890, 'tachado':6990, 'delay':None,
  'titulo':'Attends, ma chérie. Les cartes m’ont montré autre chose.',
  'boton':'Oui, je veux mon rituel pour {price}',
  'no':'Non merci, je préfère passer le 31 comme d’habitude',
  'linea':'Un seul paiement · tu le reçois en PDF par e-mail, avec ton portrait',
  'ds_off':1500, 'ds_rueda':[20, 35, 15, 50, 25, 40, 10, 30], 'ds_gana':50,
  'ds_titulo':'Attends. Que l’argent ne soit pas la raison.',
  'ds_texto':'La purification du 30, le rituel de minuit, ta lettre à l’univers et les douze nouvelles lunes de 2027. Fais tourner la roue une fois et emporte-le avec une réduction.',
  'ds_no':'Non merci, je continue sans le rituel'},
 {'k':'P2', 'precio':2090, 'tachado':5290, 'delay':None,
  'titulo':'Pour ce qui vient après le rituel.',
  'boton':'Oui, je veux l’assistante de Martine pour {price}',
  'no':'Non merci, je me débrouille seule avec mes doutes',
  'linea':'Pour toujours · sans abonnement · fonctionne avec ChatGPT ou Gemini gratuits',
  'ds_off':1100, 'ds_rueda':[30, 52, 20, 70, 40, 25, 65, 35], 'ds_gana':52,
  'ds_titulo':'Une chance de plus, ma chérie.',
  'ds_texto':'Ma façon de lire les cartes dans ton téléphone, 24 h/24, avec les 40 questions de Martine et le tirage de la rencontre. Fais tourner une fois.',
  'ds_no':'Non merci, je continue sans l’assistante'},
 {'k':'P3', 'precio':1390, 'tachado':3490, 'delay':None,
  'titulo':'Dernier écran, je te le promets.',
  'boton':'Oui, je veux le reconnaître pour {price}',
  'no':'Non merci, aller à mon portrait',
  'linea':'Les 7 signes + quoi faire les premières semaines + le test · PDF par e-mail',
  'ds_off':700, 'ds_rueda':[25, 60, 30, 47, 75, 20, 35, 40], 'ds_gana':47,
  'ds_titulo':'Avant de partir : un dernier tour.',
  'ds_texto':'Les sept signes qui apparaissent toujours quand ta flamme jumelle arrive, et un test de 21 questions pour savoir si c’est lui.',
  'ds_no':'Non merci, aller à mon portrait'},
]

def ars(x): return ('%d,%02d' % divmod(x, 100)) + '\u00a0€'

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
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
#emp{--bg:#1c060d;--bg2:#2e0c17;--ink:#fff3e6;--mut:#e3c3bd;--mint:#e9c77b;--mint2:#f6dfa5;--coral:#e9c77b;--line:rgba(233,199,123,.25);
 font-family:Poppins,system-ui,sans-serif;color:var(--ink);background:radial-gradient(120% 60% at 50% 0%,#5a1426 0%,var(--bg) 62%);
 min-height:100vh;margin:0;padding:18px 16px 40px;box-sizing:border-box;text-align:center}
#emp *{box-sizing:border-box}
#emp .brand{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:12px;letter-spacing:.08em;color:#fff;margin:4px 0 18px}
#emp .brand i{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:7px;background:linear-gradient(#f6dfa5,#d4a64a);color:#3a0a17;font-style:normal;font-weight:800;font-size:17px;line-height:1}
#emp h1{font-family:'Playfair Display',serif;font-size:clamp(24px,6vw,32px);line-height:1.18;font-weight:800;margin:0 auto 16px;max-width:560px}
#emp h1 em{font-style:normal;color:var(--mint)}
#emp .vw{position:relative;width:100%;max-width:380px;margin:0 auto;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#000;
 box-shadow:0 0 0 1px var(--line),0 18px 50px rgba(0,0,0,.45)}
#emp video{width:100%;height:100%;object-fit:cover;display:block}
#emp .vw iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
#emp .play{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;border:0;cursor:pointer;
 background:linear-gradient(rgba(6,38,43,.15),rgba(6,38,43,.55));color:#fff;font:700 15px Poppins,sans-serif}
#emp .play b{display:grid;place-items:center;width:84px;height:84px;border-radius:50%;background:linear-gradient(#f6dfa5,#d4a64a);color:#3a0a17;font-size:30px;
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
#emp .yes{display:block;width:100%;border:0;border-radius:16px;padding:17px 14px;font:800 17px Poppins,sans-serif;color:#3a0a17;cursor:pointer;
 background:linear-gradient(#f6dfa5,#d4a64a);box-shadow:0 10px 26px rgba(212,166,74,.30)}
#emp .no{display:inline-block;margin-top:14px;color:var(--mut);font-size:13px;text-decoration:underline;cursor:pointer;background:none;border:0;font-family:Poppins,sans-serif}
#emp .safe{color:var(--mut);font-size:11.5px;margin-top:12px}
#emp.ds p.lead{color:var(--mut);font-size:15px;max-width:460px;margin:0 auto 18px;line-height:1.55}
#emp .wheel{position:relative;width:300px;height:300px;margin:6px auto 10px}
#emp .wheel svg{width:100%;height:100%;transition:transform 5s cubic-bezier(.12,.75,.12,1)}
#emp .wheel .pin{position:absolute;left:50%;top:-6px;transform:translateX(-50%);width:0;height:0;border-left:15px solid transparent;border-right:15px solid transparent;border-top:28px solid var(--coral);filter:drop-shadow(0 3px 4px rgba(0,0,0,.4));z-index:2}
#emp .spin{border:0;border-radius:14px;padding:14px 26px;font:800 16px Poppins,sans-serif;color:#3a0a17;background:linear-gradient(#f6dfa5,#d4a64a);cursor:pointer}
#emp .spin[disabled]{opacity:.45;cursor:default}
#emp .res{font-size:16px;font-weight:700;margin:12px 0 0;min-height:24px;color:var(--mint)}
@media (prefers-reduced-motion:reduce){#emp .wheel svg{transition-duration:.3s}#emp .play b{animation:none}}
</style>
"""

def pagina_up(o, n):
    u = URLS[o['k']]
    if u.get('panda'): return pagina_up_panda(o, n, u)
    memo = 'raf_up%d_cta' % n
    segs = u['video'] if isinstance(u['video'], list) else [u['video']]
    durs = u.get('durs', [0])
    offs = [round(sum(durs[:i]), 2) for i in range(len(segs))]
    return CSS + f"""
<div id="emp">
 <div class="brand"><i>&#10022;</i>LE PORTRAIT DE L&rsquo;AMOUR &middot; MARTINE RIVI&Egrave;RE</div>
 <h1>{o['titulo']}</h1>
 <div class="vw">
  <video id="emp-v{n}" playsinline preload="metadata" poster="{u['poster']}" src="{segs[0]}"></video>
  <button class="play" id="emp-play{n}" type="button"><b>&#9658;</b>Touche pour regarder &middot; avec le son</button>
 </div>
 <p class="wait" id="emp-wait{n}"><span></span>Regarde la vidéo : ton offre apparaît juste en dessous.</p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>{ars(o['tachado'])}</s><b>{{price}}</b></div>
  <p class="ln">{o['linea']}</p>
  <button class="yes" data-pp-accept>{o['boton']}</button>
  <button class="no" data-pp-decline>{o['no']}</button>
  <p class="safe">&#128274; Débité sur la même carte, sans rien ressaisir</p>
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
    memo = 'raf_up%d_cta' % n
    return CSS + f"""
<div id="emp">
 <div class="brand"><i>&#10022;</i>LE PORTRAIT DE L&rsquo;AMOUR &middot; MARTINE RIVI&Egrave;RE</div>
 <h1>{o['titulo']}</h1>
 <div class="vw">
  <iframe id="panda-{u['panda']}" src="{u['host']}/embed/?v={u['panda']}" allow="accelerometer;gyroscope;autoplay;encrypted-media;picture-in-picture" allowfullscreen="true" fetchpriority="high"></iframe>
 </div>
 <p class="wait" id="emp-wait{n}"><span></span>Regarde la vidéo : ton offre apparaît juste en dessous.</p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>{ars(o['tachado'])}</s><b>{{price}}</b></div>
  <p class="ln">{o['linea']}</p>
  <button class="yes" data-pp-accept>{o['boton']}</button>
  <button class="no" data-pp-decline>{o['no']}</button>
  <p class="safe">&#128274; Débité sur la même carte, sans rien ressaisir</p>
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
    cols = ['#3a0a17', '#5a1426', '#7a1f35', '#4a0f22']
    seg = 360 / len(vals); out = []
    for i, v in enumerate(vals):
        a0, a1 = math.radians(i*seg - 90), math.radians((i+1)*seg - 90)
        x0, y0, x1, y1 = 150+148*math.cos(a0), 150+148*math.sin(a0), 150+148*math.cos(a1), 150+148*math.sin(a1)
        out.append('<path d="M150,150 L%.2f,%.2f A148,148 0 0,1 %.2f,%.2f Z" fill="%s" stroke="#e9c77b" stroke-width="1.5"/>' % (x0,y0,x1,y1, cols[i % 4]))
        am = math.radians((i+.5)*seg - 90); tx, ty = 150+100*math.cos(am), 150+100*math.sin(am)
        out.append('<text x="%.1f" y="%.1f" fill="#ffffff" font-family="Poppins,sans-serif" font-weight="800" font-size="22" text-anchor="middle" dominant-baseline="middle" transform="rotate(%.1f %.1f %.1f)">%d%%</text>' % (tx, ty, (i+.5)*seg, tx, ty, v))
    out.append('<circle cx="150" cy="150" r="26" fill="#f6dfa5"/><circle cx="150" cy="150" r="10" fill="#3a0a17"/>')
    return '<svg id="emp-w%d" viewBox="0 0 300 300">%s</svg>' % (n, ''.join(out))

def pagina_ds(o, n):
    win = o['ds_rueda'].index(o['ds_gana']); seg = len(o['ds_rueda'])
    return CSS + f"""
<div id="emp" class="ds">
 <div class="brand"><i>&#10022;</i>LE PORTRAIT DE L&rsquo;AMOUR &middot; MARTINE RIVI&Egrave;RE</div>
 <h1>{o['ds_titulo']}</h1>
 <p class="lead">{o['ds_texto']}</p>
 <div class="wheel"><div class="pin"></div>{rueda_svg(o['ds_rueda'], n)}</div>
 <button class="spin" id="emp-spin{n}" type="button">Faire tourner la roue</button>
 <p class="res" id="emp-res{n}"></p>
 <div class="cta" id="emp-cta{n}">
  <img src="{{product-image}}" alt="">
  <h2>{{product-title}}</h2>
  <div class="px"><s>{{compare}}</s><b>{{price}}</b></div>
  <p class="ln">Un seul paiement &middot; uniquement sur cet écran</p>
  <button class="yes" data-pp-accept>Oui, je le veux pour {{price}}</button>
  <button class="no" data-pp-decline>{o['ds_no']}</button>
  <p class="safe">&#128274; Débité sur la même carte, sans rien ressaisir</p>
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
  if (r && !r.textContent) r.textContent = GANA + '\u00a0% de réduction' + (GANA === MAX ? ', la valeur la plus haute de la roue.' : '.') + ' Valable uniquement sur cet écran.';
  if (c && !c.classList.contains('on')) {{ c.classList.add('on'); try {{ c.scrollIntoView({{behavior:'smooth', block:'center'}}); }} catch(e) {{}} }}
 }}, 300);
}})();
</script>
"""

if __name__ == '__main__':
    for o in OFERTAS: o['delay'] = URLS[o['k']]['delay']
    validar()
    for i, o in enumerate(OFERTAS, 1):
        open(os.path.join(OUT, 'UP%d.html' % i), 'w').write(pagina_up(o, i))
        open(os.path.join(OUT, 'DS%d.html' % i), 'w').write(pagina_ds(o, i))
    json.dump([{k: o[k] for k in ('k','precio','tachado','ds_off','ds_precio','ds_gana','delay')} for o in OFERTAS],
              open(os.path.join(OUT, 'tabla.json'), 'w'), indent=1)
    print('6 paginas en', OUT)
