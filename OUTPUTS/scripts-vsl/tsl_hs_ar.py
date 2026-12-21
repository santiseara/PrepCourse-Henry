# -*- coding: utf-8 -*-
"""Pospagos AR con el molde Hígado Sano (20/12/2026). Ver WIKI/tsl-pospago.md.
Arma UP1-4 (TSL largo) y DS1-4 (tragamonedas, ruleta, cajas, raspadita, todos al 50 %) para
tu-vida-pasada y retrato-del-amor. Salida: OUTPUTS/scripts-vsl/tsl_hs_ar/<tienda>/{UP,DS}n.html
Tokens de Impul: {price} {compare} {product-image}; botones data-pp-accept / data-pp-decline.
Uso: python3 tsl_hs_ar.py"""
import os, html as H
from tsl_hs_ar_textos import TIENDAS
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, 'tsl_hs_ar')

TEMAS = {
 'vp': dict(bg='#160e0a', bg2='#21150f', card='#2a1b13', line='rgba(242,193,78,.22)', tx='#f5eee6', mu='#bca999',
            ac='#f2c14e', ac2='#ffd97a', rojo='#c8261d', top1='#6d0909', top2='#a8130e', verde='#1fa35a', verde2='#16804a'),
 'ra': dict(bg='#1c060d', bg2='#2a0a15', card='#33101c', line='rgba(233,199,123,.22)', tx='#fff3e6', mu='#e3c3bd',
            ac='#e9c77b', ac2='#f6dfa5', rojo='#d23a5f', top1='#4e0f20', top2='#8f1a37', verde='#1fa35a', verde2='#16804a'),
}

CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700;800&family=Poppins:wght@600;700;800;900&display=swap');
#hsar{--bg:[[bg]];--bg2:[[bg2]];--card:[[card]];--line:[[line]];--tx:[[tx]];--mu:[[mu]];--ac:[[ac]];--ac2:[[ac2]];--rojo:[[rojo]];--verde:[[verde]];--verde2:[[verde2]];
 background:radial-gradient(120% 60% at 50% 0%,var(--bg2),var(--bg) 70%);color:var(--tx);font-family:Inter,system-ui,sans-serif;
 font-size:16px;line-height:1.55;margin:0 auto;min-height:100vh;padding:0 0 90px;box-sizing:border-box;text-align:left}
#hsar *{box-sizing:border-box}
#hsar .w{max-width:520px;margin:0 auto;padding:0 20px}
#hsar .top{position:sticky;top:0;z-index:20;background:linear-gradient(180deg,[[top2]],[[top1]]);text-align:center;padding:10px 16px 12px;
 box-shadow:0 6px 24px rgba(0,0,0,.45);border-bottom:1px solid rgba(255,255,255,.12)}
#hsar .pill{display:inline-block;font:700 10px/1 Inter;letter-spacing:.12em;background:rgba(0,0,0,.35);border:1px solid rgba(255,255,255,.25);
 border-radius:99px;padding:5px 10px;margin-bottom:6px}
#hsar .pill i{display:inline-block;width:6px;height:6px;border-radius:50%;background:#ff5a4e;margin-right:6px;vertical-align:1px;animation:hsbl 1s infinite}
@keyframes hsbl{50%{opacity:.25}}
#hsar .top b{display:block;font:800 16px/1.25 Inter}
#hsar .top em{display:block;font:800 15px/1.3 Inter;font-style:normal;color:var(--ac2)}
#hsar .top small{display:block;font-size:11.5px;opacity:.85;margin-top:3px;line-height:1.35}
#hsar .prog{max-width:520px;margin:14px auto 0;padding:0 20px;font:600 11px Inter;color:var(--mu)}
#hsar .prog div{display:flex;justify-content:space-between;margin-bottom:5px}
#hsar .prog div span:first-child:before{content:'';display:inline-block;width:7px;height:7px;border-radius:50%;background:#2ecc71;margin-right:6px}
#hsar .prog div span:last-child{color:#2ecc71}
#hsar .prog u{display:block;height:7px;border-radius:9px;background:rgba(255,255,255,.08);overflow:hidden;text-decoration:none}
#hsar .prog u i{display:block;height:100%;border-radius:9px;background:linear-gradient(90deg,#1e9e55,#36d07a);width:0;transition:width 1.6s ease}
#hsar .relato{padding:34px 0 8px}
#hsar .relato p{font:700 20px/1.35 Inter;margin:0 0 14px;opacity:0;transform:translateY(8px);transition:all .6s}
#hsar .relato p.on{opacity:1;transform:none}
#hsar .relato em{font-style:normal;color:var(--ac)}
#hsar .flecha{text-align:center;color:var(--ac);font-size:18px;margin:34px 0 6px}
#hsar .eyebrow{text-align:center;font:800 11px Inter;letter-spacing:.16em;text-transform:uppercase;color:#ff8a6a;margin-bottom:8px}
#hsar h1{font:800 30px/1.15 Inter;text-align:center;margin:0 0 12px;letter-spacing:-.01em}
#hsar .bajada{text-align:center;color:var(--mu);margin:0 0 22px}
#hsar .oferta{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;text-align:center;margin:0 0 26px;
 box-shadow:0 18px 40px rgba(0,0,0,.35)}
#hsar .solo{display:inline-block;font:800 10.5px Inter;letter-spacing:.14em;text-transform:uppercase;color:var(--bg);background:var(--ac);
 border-radius:99px;padding:5px 12px;margin-bottom:12px}
#hsar .oferta img{display:block;width:62%;max-width:240px;margin:0 auto 12px;border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.5)}
#hsar .tag{font:700 11px Inter;letter-spacing:.12em;text-transform:uppercase;color:var(--ac)}
#hsar .prod{font:700 16px/1.35 Inter;margin:4px 0 14px}
#hsar .si{display:block;width:100%;border:0;cursor:pointer;border-radius:14px;padding:17px 14px;margin:6px 0 8px;
 font:800 16px/1.2 Inter;text-transform:uppercase;letter-spacing:.02em;color:#fff;
 background:linear-gradient(180deg,#22b463,#158a48);box-shadow:0 8px 0 #0d5f31,0 14px 28px rgba(31,163,90,.35);animation:hspu 2.2s infinite}
@keyframes hspu{0%,100%{transform:scale(1)}50%{transform:scale(1.025)}}
#hsar .leg{font-size:11px;line-height:1.4;color:var(--mu);text-align:center;margin:8px 0 24px;opacity:.85}
#hsar .maq{background:linear-gradient(180deg,var(--card),var(--bg2));border:1px solid var(--line);border-radius:18px;padding:20px;margin:0 0 28px}
#hsar .maq .ic{font-size:30px;text-align:center}
#hsar .maq small{display:block;text-align:center;font:800 11px Inter;letter-spacing:.14em;text-transform:uppercase;color:var(--ac);margin-top:4px}
#hsar .maq h3{text-align:center;font:800 19px Inter;margin:2px 0 16px}
#hsar .pasos{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:16px}
#hsar .pasos div{background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:12px;padding:10px 8px;text-align:center}
#hsar .pasos b{display:block;font:800 10.5px Inter;letter-spacing:.08em;text-transform:uppercase;color:var(--ac)}
#hsar .pasos span{display:block;font:600 13px/1.3 Inter;margin-top:4px}
#hsar .desb div{display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-top:1px dashed var(--line)}
#hsar .desb b{font:800 12px Inter;text-transform:uppercase;letter-spacing:.06em}
#hsar .desb span{font-size:13px;color:var(--mu);filter:blur(4.5px);user-select:none;text-align:right}
#hsar .cand{text-align:center;font-size:13px;color:var(--mu);margin-top:12px}
#hsar .hist p{margin:0 0 16px;font-size:16.5px}
#hsar .hist b{color:var(--ac2)}
#hsar .conf{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 14px;font:600 12.5px Inter;color:var(--mu);margin:0 0 30px}
#hsar h2{font:800 22px/1.2 Inter;text-align:center;margin:0 0 16px}
#hsar .inc{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 16px 14px;margin:0 0 12px}
#hsar .inc small{display:block;font:800 10.5px Inter;letter-spacing:.14em;color:var(--ac);margin-bottom:4px}
#hsar .inc h4{font:800 17px/1.25 Inter;margin:0 0 6px}
#hsar .inc p{margin:0;color:var(--mu);font-size:14.5px}
#hsar .inc p b{color:var(--tx);white-space:nowrap}
#hsar .inc p s{color:var(--tx);font-weight:800;white-space:nowrap;text-decoration-thickness:2px;text-decoration-color:#ff5a4e}
#hsar .inc.foto{padding:0;overflow:hidden;position:relative}
#hsar .inc.foto img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}
#hsar .inc.foto small{position:absolute;top:10px;left:10px;background:rgba(0,0,0,.62);border:1px solid var(--line);border-radius:99px;padding:5px 10px;backdrop-filter:blur(4px)}
#hsar .inc.foto .tx{padding:14px 16px 16px}
#hsar .ancla{text-align:center;font:600 15px/1.5 Inter;margin:22px 0 20px;color:var(--tx)}
#hsar .cita{display:flex;gap:14px;align-items:flex-start;background:rgba(255,255,255,.04);border-left:3px solid var(--ac);border-radius:12px;padding:16px;margin:8px 0 28px}
#hsar .cita i{flex:none;width:44px;height:44px;border-radius:50%;background:var(--ac);color:var(--bg);display:flex;align-items:center;justify-content:center;font:800 20px Poppins;font-style:normal}
#hsar .cita p{margin:0;font:600 16px/1.45 Inter;font-style:italic}
#hsar .cita small{display:block;margin-top:6px;color:var(--mu);font-style:normal;font-size:13px}
#hsar .res{background:var(--card);border:2px solid var(--ac);border-radius:20px;padding:20px;text-align:center;margin:0 0 14px}
#hsar .res ul{list-style:none;padding:0;margin:12px 0 14px;text-align:left}
#hsar .res li{padding:7px 0;border-bottom:1px solid var(--line);font-size:14.5px}
#hsar .res li:before{content:'✓';color:#2ecc71;font-weight:800;margin-right:8px}
#hsar .res .vt{color:var(--mu);font-size:15px}
#hsar .res .vt s{color:var(--mu);text-decoration-thickness:2px;text-decoration-color:#ff5a4e}
#hsar .res .hoy{font:800 12px Inter;letter-spacing:.16em;color:var(--ac);margin-top:10px}
#hsar .res .px{font:400 46px/1.05 Anton,Impact,sans-serif;color:var(--tx);margin:4px 0}
#hsar .res .pu{font:800 11px Inter;letter-spacing:.12em;color:var(--mu)}
#hsar .unica{text-align:center;font-size:13.5px;color:var(--mu);margin:0 0 18px}
#hsar .esc{display:grid;gap:10px;margin:0 0 20px}
#hsar .esc div{border-radius:14px;padding:14px 16px;font-size:15px}
#hsar .esc .ok{background:rgba(46,204,113,.09);border:1px solid rgba(46,204,113,.35)}
#hsar .esc .ko{background:rgba(231,76,60,.08);border:1px solid rgba(231,76,60,.32)}
#hsar .esc b{display:block;margin-bottom:4px}
#hsar .gar{display:flex;gap:14px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;margin:4px 0 22px}
#hsar .sello{flex:none;width:76px;height:76px;border-radius:50%;border:3px solid var(--ac);display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--ac)}
#hsar .sello b{font:400 30px/1 Anton,Impact,sans-serif}
#hsar .sello small{font:800 10px Inter;letter-spacing:.12em}
#hsar .gar h4{margin:0 0 4px;font:800 16px Inter}
#hsar .gar p{margin:0;font-size:14px;color:var(--mu)}
#hsar .frase{text-align:center;font:700 18px/1.4 Inter;margin:6px 0 16px}
#hsar .pd{border-left:3px solid var(--ac);padding:4px 0 4px 14px;margin:6px 0 20px;font-size:15px}
#hsar .legal{font-size:11.5px;line-height:1.45;color:var(--mu);opacity:.8;text-align:center;margin:0 0 14px}
#hsar .no{display:block;margin:0 auto 10px;background:none;border:0;color:var(--mu);font:500 14px Inter;text-decoration:underline;cursor:pointer;padding:10px}
#hsar .stk{position:fixed;left:0;right:0;bottom:0;z-index:30;background:rgba(10,6,4,.94);border-top:1px solid var(--line);padding:10px 14px;
 transform:translateY(110%);transition:transform .35s}
#hsar .stk.on{transform:none}
#hsar .stk .si{max-width:500px;margin:0 auto;padding:13px;font-size:14px;box-shadow:0 5px 0 #0d5f31}
#hsar .fx{opacity:0;transform:translateY(14px);transition:all .6s}
#hsar .fx.on{opacity:1;transform:none}
/* ---------- downsell ---------- */
#hsar.ds{padding-top:26px}
#hsar.ds .caja{background:#0e0806;border-radius:22px;padding:24px 18px 22px;border:1px solid var(--line);box-shadow:0 20px 50px rgba(0,0,0,.5)}
#hsar.ds h1{font:800 27px/1.15 Poppins,Inter;margin:0 0 14px}
#hsar.ds h1 span{display:block;color:var(--ac)}
#hsar.ds hr{border:0;border-top:1px solid var(--line);margin:0 0 14px}
#hsar.ds .caja>p{font-size:14.5px;color:var(--mu);margin:0 0 12px}
#hsar.ds .caja>p b{color:var(--tx)}
#hsar .cons{border:1.5px solid var(--ac);border-radius:14px;padding:12px 14px;text-align:center;margin:16px 0 20px;background:rgba(242,193,78,.05);box-shadow:0 0 22px rgba(242,193,78,.12)}
#hsar .cons b{display:block;font:400 25px/1.15 Anton,Impact,sans-serif;text-transform:uppercase;letter-spacing:.01em}
#hsar .cons span{font-size:13px;color:var(--mu)}
#hsar .juego{position:relative;margin:0 auto 14px}
#hsar .gbtn{display:block;width:88%;margin:16px auto 8px;border:0;border-radius:99px;padding:15px;cursor:pointer;color:#2a1200;
 font:800 14px Poppins,Inter;letter-spacing:.06em;text-transform:uppercase;background:linear-gradient(180deg,#ffd25a,#f08a1c);box-shadow:0 8px 24px rgba(240,138,28,.4)}
#hsar .gbtn[disabled]{opacity:.55;cursor:default}
#hsar .reg{text-align:center;font-size:11.5px;color:var(--mu)}
#hsar .chips{display:flex;justify-content:center;gap:6px;flex-wrap:wrap;margin:10px 0 4px}
#hsar .chips span{font:800 10px Inter;padding:4px 9px;border-radius:99px;background:#1d1410;border:1px solid #3a2a20}
#hsar .chips span:last-child{background:var(--ac);color:#2a1200}
#hsar .msg{text-align:center;font:400 20px Anton,Impact,sans-serif;color:var(--ac);min-height:26px;margin-top:8px;letter-spacing:.02em}
/* tragamonedas */
#hsar .slot{position:relative;width:88%;margin:0 auto;border-radius:18px;padding:12px;background:linear-gradient(180deg,#c0181b,#7d0b0d);border:3px solid #f2c14e;
 box-shadow:0 0 0 4px #5a0708,0 0 30px rgba(242,193,78,.35)}
#hsar .slot .jp{text-align:center;font:800 12px Poppins;color:#ffe08a;letter-spacing:.1em;margin-bottom:8px}
#hsar .ven{position:relative;height:150px;overflow:hidden;border-radius:10px;background:linear-gradient(180deg,#9b9b9b,#fff 30%,#fff 70%,#9b9b9b);border:3px solid #3a0405}
#hsar .ven:before,#hsar .ven:after{content:'';position:absolute;top:50%;width:0;height:0;border:8px solid transparent;margin-top:-8px;z-index:2}
#hsar .ven:before{left:0;border-left-color:#f2c14e}#hsar .ven:after{right:0;border-right-color:#f2c14e}
#hsar .tira{position:absolute;left:0;right:0;top:0;will-change:transform}
#hsar .tira div{height:50px;display:flex;align-items:center;justify-content:center;font:400 30px Anton,Impact,sans-serif;color:#c81d25}
#hsar .tira div.j{color:#c98a00}
#hsar .palanca{position:absolute;right:-26px;top:16px;width:16px;height:110px;cursor:pointer}
#hsar .palanca i{position:absolute;left:5px;top:12px;width:6px;height:96px;border-radius:4px;background:linear-gradient(90deg,#999,#eee,#999);transform-origin:bottom;transition:transform .35s}
#hsar .palanca b{position:absolute;left:-2px;top:0;width:20px;height:20px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ff8a8a,#d00 60%,#800);transition:transform .35s}
#hsar .palanca.on i{transform:scaleY(.25)}#hsar .palanca.on b{transform:translateY(72px)}
#hsar .luces{position:absolute;inset:-14px;pointer-events:none}
#hsar .luces i{position:absolute;width:7px;height:7px;border-radius:50%;background:#ffd86b;box-shadow:0 0 8px #ffd86b;animation:hsbl 1.1s infinite}
/* ruleta */
#hsar .rue{position:relative;width:260px;height:260px;margin:0 auto}
#hsar .rue .disco{position:absolute;inset:0;border-radius:50%;border:8px solid #d9a12c;box-shadow:0 0 0 3px #6b4a0e,0 0 34px rgba(242,193,78,.4);transition:transform 5.2s cubic-bezier(.12,.6,.1,1)}
#hsar .rue .disco span{position:absolute;left:50%;top:50%;width:0;height:0;font:800 13px Poppins;color:#fff}
#hsar .rue .disco span b{position:absolute;left:-22px;top:-108px;width:44px;text-align:center;text-shadow:0 1px 2px rgba(0,0,0,.6)}
#hsar .rue .cen{position:absolute;left:50%;top:50%;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:radial-gradient(#3a2a10,#0e0806);border:3px solid #d9a12c;display:flex;align-items:center;justify-content:center;font-size:20px}
#hsar .rue .pun{position:absolute;left:50%;top:-12px;margin-left:-13px;width:0;height:0;border:13px solid transparent;border-top:24px solid #ffd25a;z-index:3;filter:drop-shadow(0 2px 3px rgba(0,0,0,.6))}
/* cajas */
#hsar .cajas{display:grid;grid-template-columns:repeat(3,1fr);gap:16px 12px;width:92%;margin:0 auto}
#hsar .reg9{position:relative;height:84px;border:0;background:none;cursor:pointer;padding:0}
#hsar .reg9 .tp{position:absolute;left:4%;right:4%;top:14px;height:20px;border-radius:5px;background:linear-gradient(180deg,#ff9a3c,#e2601a);transition:transform .5s}
#hsar .reg9 .bd{position:absolute;left:10%;right:10%;top:32px;bottom:0;border-radius:4px 4px 7px 7px;background:linear-gradient(180deg,#f07a26,#c4480f)}
#hsar .reg9 .bd:before,#hsar .reg9 .tp:before{content:'';position:absolute;left:50%;top:0;bottom:0;width:12px;margin-left:-6px;background:#ffd25a}
#hsar .reg9 .lz{position:absolute;left:50%;top:0;width:34px;height:18px;margin-left:-17px;border:4px solid #ffd25a;border-bottom:0;border-radius:50% 50% 0 0;transition:transform .5s}
#hsar .reg9 .vl{position:absolute;left:0;right:0;top:40px;text-align:center;font:400 22px Anton,Impact,sans-serif;color:#fff;opacity:0;transition:opacity .4s;z-index:2}
#hsar .reg9.ab .tp,#hsar .reg9.ab .lz{transform:translateY(-26px) rotate(-14deg)}
#hsar .reg9.ab .vl{opacity:1}
#hsar .reg9.gris .tp,#hsar .reg9.gris .bd{background:linear-gradient(180deg,#6d625b,#4a403a)}
#hsar .reg9.gris .vl{color:#c8beb6;font-size:18px}
#hsar .reg9.win{transform:scale(1.12)}
#hsar .reg9.win .vl{color:#ffe08a;font-size:30px;text-shadow:0 0 14px rgba(255,210,90,.9);top:-4px}
#hsar .reg9.win:after{content:'';position:absolute;inset:-14px;border-radius:50%;background:radial-gradient(rgba(255,210,90,.45),transparent 65%);z-index:-1}
/* raspadita */
#hsar .ras{position:relative;width:82%;height:176px;margin:0 auto;border-radius:16px;overflow:hidden;border:3px solid #f2c14e;box-shadow:0 0 30px rgba(242,193,78,.3);touch-action:none}
#hsar .ras .deb{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;background:linear-gradient(135deg,#ffcf4a,#f06a1c 60%,#e2362c);color:#2a0a00;text-align:center}
#hsar .ras .deb small{font:800 11px Inter;letter-spacing:.16em}
#hsar .ras .deb b{font:400 58px/1 Anton,Impact,sans-serif}
#hsar .ras .deb span{font:700 12px Inter}
#hsar .ras canvas{position:absolute;inset:0;width:100%;height:100%;cursor:pointer}
/* premio */
#hsar .modal{position:fixed;inset:0;z-index:50;background:rgba(0,0,0,.72);display:none;align-items:center;justify-content:center;padding:24px}
#hsar .modal.on{display:flex}
#hsar .modal div{max-width:340px;width:100%;text-align:center;background:linear-gradient(180deg,#2a1a0a,#120a05);border:2px solid #f2c14e;border-radius:20px;padding:22px 20px;box-shadow:0 0 50px rgba(242,193,78,.45);animation:hspop .45s}
@keyframes hspop{from{transform:scale(.6);opacity:0}}
#hsar .modal small{display:block;font:800 11px Inter;letter-spacing:.16em;color:#ffd25a}
#hsar .modal b{display:block;font:400 64px/1.05 Anton,Impact,sans-serif;color:#ffd25a;margin:6px 0}
#hsar .modal p{margin:0 0 4px;font-size:14px}
#hsar .modal p.c{font-size:12px;color:var(--mu);margin-bottom:14px}
#hsar .modal button{border:0;border-radius:99px;padding:13px 26px;font:800 14px Inter;color:#fff;background:linear-gradient(180deg,#22b463,#158a48);cursor:pointer}
#hsar .card{display:none;margin-top:20px}
#hsar .card.on{display:block;animation:hspop .45s}
#hsar .card .ban{border-radius:16px;padding:16px;text-align:center;color:#1a0700;background:linear-gradient(120deg,#ffcf4a,#f2711c 60%,#e2362c);box-shadow:0 10px 30px rgba(240,113,28,.35)}
#hsar .card .ban small{display:block;font:800 10.5px Inter;letter-spacing:.14em}
#hsar .card .ban b{display:block;font:400 50px/1.05 Anton,Impact,sans-serif}
#hsar .card .ban span{font:700 12px Inter}
#hsar .reloj{text-align:center;margin:14px 0 6px;font-size:13px;color:var(--mu)}
#hsar .reloj b{color:#ffd25a;font:400 20px Anton,Impact,sans-serif;margin-left:6px;letter-spacing:.04em}
#hsar .pxs{display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;margin:4px 0 12px}
#hsar .pxs s{color:var(--mu);font-size:15px}
#hsar .pxs b{font:400 42px/1 Anton,Impact,sans-serif}
#hsar .pxs em{font:800 9.5px Inter;font-style:normal;letter-spacing:.1em;border:1px solid var(--line);border-radius:99px;padding:5px 9px;color:var(--ac)}
#hsar .card .si{animation:hspu 1.8s infinite;text-transform:none;font-size:17px}
#hsar .card .si small{display:block;font:500 12px Inter;opacity:.9;margin-top:3px;text-transform:none}
#hsar .ticks{display:flex;justify-content:center;gap:6px 14px;flex-wrap:wrap;font-size:11.5px;color:var(--mu);margin:6px 0 4px}
#hsar .ticks span:before{content:'✓ ';color:#2ecc71;font-weight:800}
#hsar .moneda{position:fixed;top:-30px;z-index:60;font-size:22px;pointer-events:none;animation:hscae linear forwards}
@keyframes hscae{to{transform:translateY(110vh) rotate(540deg)}}
</style>
"""

def esc(t):  # los textos ya traen HTML propio (<em>, <b>, &middot;)
    return t

def boton(t, si):
    return ('<button class="si" data-pp-accept>%s</button>'
            '<p class="leg">Al tocar el botón aceptás los Términos y Condiciones, incluido el cobro de {price} (pago único) por esta oferta adicional.</p>' % si)

CONF = '<div class="conf"><span>🔒 Sin cargar la tarjeta de nuevo</span><span>🛡️ 30 días de garantía</span><span>⚡ Llega a tu mismo correo</span></div>'

def up(t, n, u):
    B = boton(t, u['si'])
    inc = []
    for i, (ti, tx, va) in enumerate(u['incluye'], 1):
        v = (' <b>Valor:</b> <s>%s</s>' % va) if va else ''
        src = (t.get('fotos') or {}).get((n, i))
        if src:
            inc.append('<div class="inc foto fx"><img src="%s" alt="" loading="lazy"><small>INCLUIDO · %d · DIGITAL</small>'
                       '<div class="tx"><h4>%s</h4><p>%s%s</p></div></div>' % (src, i, ti, tx, v))
        else:
            inc.append('<div class="inc fx"><small>INCLUIDO · %d · DIGITAL</small><h4>%s</h4><p>%s%s</p></div>' % (i, ti, tx, v))
        if i == 2:
            inc.append(B)
    lista = ''.join('<li>%s</li>' % ti for ti, _, _ in u['incluye'])
    h = f"""
<div id="hsar">
<div class="top"><span class="pill"><i></i>PROCESANDO</span><b>⚠ No cierres esta página</b><em>Estamos activando tu acceso</em>
<small>Estamos preparando tu acceso a <b style="display:inline;font-size:inherit">{t['compra']}</b>. Por favor no cierres esta página ni toques «atrás»: falta un último paso.</small></div>
<div class="prog"><div><span>Activando tu acceso</span><span>{u['pct']} %</span></div><u><i data-w="{u['pct']}"></i></u></div>
<div class="w">
<div class="relato">{''.join('<p>%s</p>' % x for x in u['relato'])}</div>
<div class="flecha">↓</div>
<div class="eyebrow">{u['eyebrow']}</div>
<h1>{u['h1']}</h1>
<p class="bajada">{u['bajada']}</p>
<div class="oferta"><span class="solo">Solo en esta página</span>
<img src="{{product-image}}" alt="" onerror="this.style.display='none'">
<div class="tag">{u['tag']}</div><div class="prod">{u['linea_prod']}</div>{B}</div>
<div class="maq fx"><div class="ic">{u['icono']}</div><small>{u['maq_t']}</small><h3>{u['maq_s']}</h3>
<div class="pasos">{''.join('<div><b>%s</b><span>%s</span></div>' % p for p in u['pasos'])}</div>
<div class="desb">{''.join('<div><b>%s</b><span>%s</span></div>' % d for d in u['desbloq'])}</div>
<div class="cand">🔒 Se desbloquea cuando lo sumás a tu acceso.</div></div>
<div class="hist fx">{''.join('<p>%s</p>' % x for x in u['historia'])}</div>
{B}
{CONF}
<h2>Lo que se abre cuando tocás el botón</h2>
{''.join(inc)}
<p class="ancla fx">{u['ancla']}</p>
{B}
<div class="cita fx"><i>{t['inicial']}</i><p>“{u['cita']}”<small>— {t['firma']}</small></p></div>
<div class="res fx"><span class="solo">Solo en esta página</span><ul>{lista}</ul>
<div class="vt">Valor total: <s>{u['valor_total']}</s></div>
<div class="hoy">HOY, SOLO ACÁ</div><div class="px">{{price}}</div><div class="pu">PAGO ÚNICO · SIN SUSCRIPCIÓN</div></div>
<p class="unica">{u['unica']}</p>
{B}
{CONF}
<h2>Imaginá dos escenas</h2>
<div class="esc fx"><div class="ok"><b>✅ Si tocás el botón</b>{u['escena_si']}</div><div class="ko"><b>❌ Si cerrás esta página</b>{u['escena_no']}</div></div>
{B}
<div class="gar fx"><div class="sello"><b>30</b><small>DÍAS</small></div><div><h4>Garantía de 30 días</h4>
<p>Probalo con tranquilidad. Si sentís que no es para vos, respondé el mail de tu compra dentro de los 30 días y te devolvemos lo que pagaste por esta oferta, cada peso y sin preguntas. El riesgo es todo nuestro.</p></div></div>
<p class="frase">{u['frase']}</p>
{B}
{CONF}
<p class="pd"><b>P. D.</b> {u['pd']}</p>
<p class="legal">Precio: {{price}}. Pago único.<br>{t['legal_extra']}</p>
<button class="no" data-pp-decline>{u['no']}</button>
</div>
<div class="stk"><button class="si" data-pp-accept>{u['si']}</button></div>
</div>
<script>
(function(){{
 var R=document.getElementById('hsar'); if(!R) return;
 var ps=R.querySelectorAll('.relato p'); ps.forEach(function(p,i){{setTimeout(function(){{p.classList.add('on')}},250+i*650)}});
 var bar=R.querySelector('.prog u i'); setTimeout(function(){{bar.style.width=bar.getAttribute('data-w')+'%'}},120);
 var fx=R.querySelectorAll('.fx');
 if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('on');io.unobserve(e.target)}}}})}},{{threshold:.12}});fx.forEach(function(e){{io.observe(e)}})}}
 else fx.forEach(function(e){{e.classList.add('on')}});
 var stk=R.querySelector('.stk'), first=R.querySelector('.oferta');
 window.addEventListener('scroll',function(){{var r=first.getBoundingClientRect();stk.classList.toggle('on',r.bottom<0)}},{{passive:true}});
}})();
</script>
"""
    assert h.count('data-pp-decline') == 1 and h.count('data-pp-accept') >= 6
    return CSS_T(t) + h


def CSS_T(t):
    c = CSS
    for k, v in TEMAS[t['tema']].items():
        c = c.replace('[[%s]]' % k, v)
    assert '[[' not in c
    return c

# ---------------- downsells ----------------
JUEGOS = {
 1: dict(btn='Tirar de la palanca', reg='Una sola tirada por cliente. Lo que salga, es tuyo.', ey='¡PREMIO MAYOR!', txt='Te llevaste el jackpot de la máquina.'),
 2: dict(btn='Girar la ruleta', reg='Un solo giro por cliente. Lo que salga, es tuyo.', ey='¡CAYÓ EN VERDE!', txt='Te llevaste el descuento más alto de la ruleta.'),
 3: dict(btn='', reg='Una sola caja por cliente.', ey='¡ABRISTE LA MEJOR!', txt='Te tocó el regalo más grande de las nueve cajas.'),
 4: dict(btn='', reg='Raspá con el dedo toda la tarjeta. Una sola tarjeta por cliente.', ey='¡PREMIO!', txt='Raspaste el descuento más alto de la tarjeta.'),
}

def juego_html(n, d):
    if n == 1:
        items = ['10% OFF', '25% OFF', '5% OFF', '15% OFF', '10% OFF', '25% OFF', '5% OFF', '15% OFF', '10% OFF', '5% OFF', '15% OFF', '25% OFF', '10% OFF', '50% OFF', '5% OFF']
        tira = ''.join('<div class="%s">%s</div>' % ('j' if x.startswith('50') else '', x) for x in items)
        luces = ''.join('<i style="left:%s;top:%s;animation-delay:%.1fs"></i>' % (l, tp, (k % 4) * .25) for k, (l, tp) in enumerate(
            [('%d%%' % x, '0') for x in range(4, 100, 12)] + [('%d%%' % x, '100%') for x in range(4, 100, 12)]))
        return f"""<div class="juego"><div class="luces">{luces}</div><div class="slot"><div class="jp">💎 JACKPOT 💎</div>
<div class="ven"><div class="tira">{tira}</div></div><div class="palanca" title="Tirar"><i></i><b></b></div></div></div>
<div class="msg"></div><div class="chips"><span>5 %</span><span>10 %</span><span>15 %</span><span>25 %</span><span>JACKPOT 50 %</span></div>
<button class="gbtn" type="button">{JUEGOS[n]['btn']}</button>"""
    if n == 2:
        seg = [5, 50, 10, 20, 50, 15, 30, 25, 50, 12]
        cols = []
        for i, v in enumerate(seg):
            c = '#1f8f4a' if v == 50 else ('#b81d24' if i % 2 else '#141414')
            cols.append('%s %ddeg %ddeg' % (c, i * 36, (i + 1) * 36))
        labs = ''.join('<span style="transform:rotate(%ddeg)"><b>%d %%</b></span>' % (i * 36 + 18, v) for i, v in enumerate(seg))
        return f"""<div class="juego"><div class="rue"><div class="pun"></div><div class="disco" style="background:conic-gradient({','.join(cols)})">{labs}</div><div class="cen">🎰</div></div></div>
<div class="msg"></div><button class="gbtn" type="button">{JUEGOS[n]['btn']}</button>"""
    if n == 3:
        cajas = ''.join('<button class="reg9" type="button" aria-label="Caja %d"><span class="lz"></span><span class="tp"></span><span class="bd"></span><span class="vl"></span></button>' % (i + 1) for i in range(9))
        return f"""<div class="msg" style="margin:0 0 14px">Tocá la caja que quieras</div><div class="juego"><div class="cajas">{cajas}</div></div><div class="msg m2"></div>"""
    if n == 4:
        return f"""<div class="juego"><div class="ras"><div class="deb"><small>TU PREMIO</small><b>50 %</b><span>OFF en {d['corto']}</span></div><canvas></canvas></div></div><div class="msg"></div>"""

JS_DS = r"""
<script>
(function(){
 var R=document.getElementById('hsar'); if(!R) return; var N=+R.getAttribute('data-n'), hecho=false;
 var modal=R.querySelector('.modal'), card=R.querySelector('.card'), msg=R.querySelector('.msg');
 function monedas(){ for(var i=0;i<26;i++){ var m=document.createElement('div'); m.className='moneda'; m.textContent=['🪙','💰','✨'][i%3];
   m.style.left=Math.random()*100+'vw'; m.style.animationDuration=(1.6+Math.random()*1.6)+'s'; m.style.animationDelay=(Math.random()*.5)+'s';
   R.appendChild(m); setTimeout(function(x){return function(){x.remove()}}(m),3800); } }
 function ganar(){ if(hecho) return; hecho=true; monedas(); setTimeout(function(){modal.classList.add('on')},500); }
 R.querySelector('.modal button').addEventListener('click',function(){ modal.classList.remove('on'); card.classList.add('on');
   card.scrollIntoView({behavior:'smooth',block:'center'}); reloj(); });
 function reloj(){ var s=120, el=R.querySelector('.reloj b'); var t=setInterval(function(){ s--; if(s<=0){ s=0; clearInterval(t); }
   el.textContent=('0'+Math.floor(s/60)).slice(-2)+':'+('0'+s%60).slice(-2); },1000); }
 var btn=R.querySelector('.gbtn');
 if(N===1){
   var tira=R.querySelector('.tira'), pal=R.querySelector('.palanca'), items=tira.children, win=13, h=50;
   function tirar(){ if(btn.disabled) return; btn.disabled=true; btn.textContent='Girando…'; pal.classList.add('on'); msg.textContent='¿CAE EN EL 50 %? 😱';
     setTimeout(function(){pal.classList.remove('on')},500);
     var vueltas=0, y=0, total=items.length*h, fin=(win-1)*h; var t0=null, dur=3200;
     function paso(ts){ if(!t0) t0=ts; var p=Math.min(1,(ts-t0)/dur), e=1-Math.pow(1-p,3);
       var dist=total*3+fin; var d=(dist*e)%total; tira.style.transform='translateY('+(-d)+'px)'; if(p<1) requestAnimationFrame(paso);
       else { tira.style.transform='translateY('+(-fin)+'px)'; msg.textContent='¡JACKPOT! 50 % OFF'; btn.textContent='¡JACKPOT!'; ganar(); } }
     // duplicamos la tira para que el giro sea continuo
     if(!tira.getAttribute('data-x')){ tira.innerHTML+=tira.innerHTML; tira.setAttribute('data-x',1); }
     requestAnimationFrame(paso); }
   btn.addEventListener('click',tirar); pal.addEventListener('click',tirar);
 }
 if(N===2){
   var disco=R.querySelector('.disco');
   btn.addEventListener('click',function(){ if(btn.disabled) return; btn.disabled=true; btn.textContent='Girando…';
     var segs=[1,4,8], s=segs[Math.floor(Math.random()*3)], ang=360*6+(360-(s*36+18))+ (Math.random()*16-8);
     disco.style.transform='rotate('+ang+'deg)';
     setTimeout(function(){ msg.textContent='¡50 % EN VERDE!'; btn.textContent='¡Ganaste!'; ganar(); },5400); });
 }
 if(N===3){
   var cs=R.querySelectorAll('.reg9'), otros=['5 %','8 %','10 %','12 %','15 %','10 %','20 %','5 %'], m2=R.querySelector('.m2');
   cs.forEach(function(c){ c.addEventListener('click',function(){ if(hecho||R.getAttribute('data-abierta')) return; R.setAttribute('data-abierta',1);
     c.classList.add('ab','win'); c.querySelector('.vl').textContent='50 %'; msg.textContent='¡50 %! 🎉';
     var k=0; setTimeout(function(){ cs.forEach(function(o){ if(o!==c){ o.classList.add('ab','gris'); o.querySelector('.vl').textContent=otros[k++]; } });
       m2.textContent='🏆 ¡TE TOCÓ EL MEJOR DE LOS 9!'; ganar(); },900); }); });
 }
 if(N===4){
   var cv=R.querySelector('.ras canvas'), box=R.querySelector('.ras'), cx=cv.getContext('2d'), W, Hh, raspando=false, cuenta=0;
   function pintar(){ W=cv.width=box.clientWidth; Hh=cv.height=box.clientHeight; var g=cx.createLinearGradient(0,0,W,Hh);
     g.addColorStop(0,'#b8860b'); g.addColorStop(.45,'#ffe08a'); g.addColorStop(.55,'#f2c14e'); g.addColorStop(1,'#a0730a');
     cx.fillStyle=g; cx.fillRect(0,0,W,Hh); cx.fillStyle='rgba(120,80,0,.25)';
     for(var i=0;i<40;i++){ cx.font='16px serif'; cx.fillText('★',Math.random()*W,Math.random()*Hh); }
     cx.fillStyle='#4a2a00'; cx.font='800 18px Poppins, Inter, sans-serif'; cx.textAlign='center'; cx.fillText('RASPÁ ACÁ 👆',W/2,Hh/2+6); }
   pintar();
   function pos(e){ var r=cv.getBoundingClientRect(), p=e.touches?e.touches[0]:e; return [p.clientX-r.left,p.clientY-r.top]; }
   function rasp(e){ if(!raspando||hecho) return; e.preventDefault(); var p=pos(e); cx.globalCompositeOperation='destination-out';
     cx.beginPath(); cx.arc(p[0],p[1],22,0,7); cx.fill(); if(++cuenta%8===0) medir(); }
   function medir(){ var d=cx.getImageData(0,0,W,Hh).data, v=0, t=0; for(var i=3;i<d.length;i+=64){ t++; if(d[i]===0) v++; }
     var r=v/t; if(r>.25 && !msg.textContent) msg.textContent='¡Seguí, ya se ve algo! 👀';
     if(r>.5){ cx.clearRect(0,0,W,Hh); msg.textContent='¡50 %! 🎉'; ganar(); } }
   ['mousedown','touchstart'].forEach(function(ev){ cv.addEventListener(ev,function(e){ raspando=true; rasp(e); },{passive:false}); });
   ['mousemove','touchmove'].forEach(function(ev){ cv.addEventListener(ev,rasp,{passive:false}); });
   ['mouseup','mouseleave','touchend'].forEach(function(ev){ cv.addEventListener(ev,function(){ raspando=false; if(!hecho) medir(); }); });
 }
})();
</script>
"""

def ds(t, n, d):
    j = JUEGOS[n]
    reg = '<p class="reg">%s</p>' % j['reg']
    h = f"""
<div id="hsar" class="ds" data-n="{n}"><div class="w"><div class="caja">
<h1>{d['h1a']}<span>{d['h1b']}</span></h1><hr>
<p>Si me dijiste que no porque no te interesa, listo: no te lo vuelvo a ofrecer. Pero si fue <b>por el precio</b>, dejame hacer una cosa.</p>
<p>{d['motivo']}</p>
<div class="cons"><b>{d['consigna_t']}</b><span>{d['consigna_p']}</span></div>
{juego_html(n, d)}
{reg}
<div class="card"><div class="ban"><small>{j['ey']}</small><b>50 % OFF</b><span>en {d['corto']} · solo en esta pantalla</span></div>
<div class="reloj">⏳ Tu premio se guarda por <b>02:00</b></div>
<div class="pxs"><s>{{compare}}</s><b>{{price}}</b><em>PAGO ÚNICO</em></div>
<button class="si" data-pp-accept>Sí, lo quiero por {{price}}<small>Sumar {d['corto']} con el 50 % aplicado</small></button>
<div class="ticks"><span>30 días de garantía</span><span>Pago único, no se renueva</span><span>Acceso inmediato</span></div></div>
</div>
<button class="no" data-pp-decline style="margin-top:14px">No gracias, prefiero perder el premio</button>
</div>
<div class="modal"><div><small>{j['ey']}</small><b>50 %</b><p>{j['txt']}</p><p class="c">Este premio sale una sola vez por cliente.</p><button type="button">Cobrar mi premio</button></div></div>
</div>
"""
    assert h.count('data-pp-decline') == 1 and h.count('data-pp-accept') == 1
    return CSS_T(t) + h + JS_DS


def cargar_fotos():
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tsl_hs_ar_fotos_urls.json')))
    for t in TIENDAS:
        x = d.get(t['tema'])
        if not x: continue
        t['fotos'] = {}
        for k, v in x['ts'].items():
            n, i = map(int, k[2:].split('_'))
            t['fotos'][(n, i)] = 'https://cdn.impultienda.ar/store-resources/%s/%s_%s-up%d-%d.webp' % (x['store'], v, t['tema'], n, i)

if __name__ == '__main__':
    import json
    cargar_fotos()
    for t in TIENDAS:
        d = os.path.join(OUT, t['slug']); os.makedirs(d, exist_ok=True)
        for n, u in t['ups'].items():
            x = up(t, n, u); open(os.path.join(d, 'UP%d.html' % n), 'w').write(x); print(t['slug'], 'UP%d' % n, len(x))
        for n, u in t['dss'].items():
            x = ds(t, n, u); open(os.path.join(d, 'DS%d.html' % n), 'w').write(x); print(t['slug'], 'DS%d' % n, len(x))
