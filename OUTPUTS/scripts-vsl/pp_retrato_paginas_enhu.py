# -*- coding: utf-8 -*-
"""Páginas post-compra de Retrato del Amor en inglés y húngaro (12/12/2026): molde de las 8 páginas AR
de Vidas Pasadas, con los textos de los 4 upsells de Retrato (cuaderno de Marta, retrato de alguien que
quieras, corte de linaje, Marta a mano 90 días). Botón a los 30 s de llegar y precio chico abajo.
Uso: python3 pp_retrato_paginas_enhu.py en|hu [panda.json]   (panda.json = {"up1":"<id>",...})
"""
import json, os, re, subprocess, sys
LG = sys.argv[1]
SRC = os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar')
OUT = os.path.expanduser('~/Desktop/retrato-del-amor/' + {'en': 'ingles', 'hu': 'hungaro'}[LG] + '/pospagos/paginas')
os.makedirs(OUT, exist_ok=True)
PANDA = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
AR_VID = {1: 'ff14527a-946a-428e-9101-ab69864dbb04', 2: '60140b69-75c7-46e1-95e7-e557d17d3fbd',
          3: '3c211ad9-56dc-4ad9-9fb5-0d898eb82c79', 4: '0962b2e3-48a8-4da8-9d7e-2c0e7960236c'}
AR_DELAY = {1: 46, 2: 47, 3: 42, 4: 45}
AR_TACH = {1: '$47.980', 2: '$65.980', 3: '$33.980', 4: '$27.980'}
AR_LN = {1: '21 trabajos con lo que ya tenés en tu cocina · cada uno con su día y su señal',
         2: 'El mismo trabajo de 24 horas, hecho para quien vos elijas · con su nombre y su fecha',
         3: 'Qué le bajó a cada uno, cómo se le ve hoy y dónde se corta · PDF al mail',
         4: '90 días conmigo a mano · me escribís y te digo si es tu cuenta o casualidad'}
AR_YES = {1: 'Sí, quiero el cuaderno por {price}', 2: 'Sí, quiero cerrar su cuenta por {price}',
          3: 'Sí, quiero el corte de linaje por {price}', 4: 'Sí, quiero tenerte a mano por {price}'}
AR_NO = {1: 'No, gracias, con la cuenta cerrada me alcanza', 2: 'No, gracias, con cerrar la mía alcanza',
         3: 'No, gracias, que sigan como están', 4: 'No, gracias, voy a mirar solo'}

L = {
 'en': dict(
  marca='PORTRAIT <b>OF LOVE</b>',
  comun=[('✓ Compra', '✓ Purchase'), (' de 4</span>', ' of 4</span>'),
         ('⚠️ No cierres esta página: estamos preparando tu acceso.', '⚠️ Don’t close this page: we’re preparing your access.'),
         ('Mirá el video: tu oferta aparece acá abajo.', 'Watch the video: your offer appears right below.'),
         ('🔒 Se cobra en la misma tarjeta, sin volver a cargar nada', '🔒 Charged to the same card, nothing to re-enter'),
         ('Un solo pago · solo en esta pantalla', 'One-time payment · only on this screen'),
         ('Sí, lo quiero por {price}', 'Yes, I want it for {price}'),
         ('>Girar la rueda<', '>Spin the wheel<'),
         ("'% de descuento'", "'% off'"),
         ("', el valor más alto de la rueda.'", "', the highest value on the wheel.'"),
         ("' Vale solo en esta pantalla.'", "' Valid only on this screen.'")],
  paso='Step',
  tach={1: 'US$ 49,80', 2: 'US$ 69,80', 3: 'US$ 35,80', 4: 'US$ 29,80'},
  up={1: dict(h1='Don’t close this page: <em>knowing the date isn’t enough.</em>',
              ln='21 rituals with what’s already in your kitchen · each with its day and its sign',
              yes='Yes, I want the notebook', no='No thanks, the drawing is enough for me'),
      2: dict(h1='One more thing: another woman appeared <em>in your chart.</em>',
              ln='The same complete portrait, made for the woman you choose · with her name and date',
              yes='Yes, I want her portrait', no='No thanks, mine is enough'),
      3: dict(h1='What if your daughter is living <em>the same story as you?</em>',
              ln='What came down to you from the women in your family and where it gets cut · PDF by email',
              yes='Yes, I want the lineage cut', no='No thanks, let it stay as it is'),
      4: dict(h1='The last one: before the 27th, <em>the signs will start.</em>',
              ln='90 days with me close at hand · you write to me and I tell you if it’s him or a coincidence',
              yes='Yes, I want you close at hand', no='No thanks, I’ll watch for them alone')},
  ds={1: dict(h1='Wait. Don’t let money be the reason.',
              lead='Martha’s kitchen notebook: twenty-one rituals with what’s already in your kitchen, each with its day, its place in the house and the sign that it worked. Spin the wheel once.',
              no='No thanks, I’ll go on without the notebook'),
      2: dict(h1='One last chance, only on this screen.',
              lead='The portrait of someone you love: the same complete work, made for the woman you choose, with her name and her date of birth. Spin once.',
              no='No thanks, I won’t make hers'),
      3: dict(h1='Before you go on: one more spin.',
              lead='The lineage cut: what came down to you from the women in your family, how it shows up in your love life today and where it gets cut so it ends with you. Spin once.',
              no='No thanks, I’ll go on without the cut'),
      4: dict(h1='Last spin, I promise.',
              lead='Ninety days with me close at hand: the day something strange happens, you write to me and I tell you if it’s him or just a coincidence. Spin once.',
              no='No thanks, I’ll watch for them alone')},
  es=r'\b(Sí|gracias|tenés|vos|Mirá|Girá|cuenta|tarjeta|pantalla|Paso|Compra|descuento|rueda|cuaderno)\b'),
 'hu': dict(
  marca='A SZERELEM <b>PORTRÉJA</b>',
  comun=[('✓ Compra', '✓ Vásárlás'), (' de 4</span>', ' / 4</span>'),
         ('⚠️ No cierres esta página: estamos preparando tu acceso.', '⚠️ Ne zárd be ezt az oldalt: készítjük a hozzáférésedet.'),
         ('Mirá el video: tu oferta aparece acá abajo.', 'Nézd meg a videót: az ajánlatod itt lent jelenik meg.'),
         ('🔒 Se cobra en la misma tarjeta, sin volver a cargar nada', '🔒 Ugyanarról a kártyáról vonjuk le, semmit nem kell újra megadnod'),
         ('Un solo pago · solo en esta pantalla', 'Egyszeri fizetés · csak ezen az oldalon'),
         ('Sí, lo quiero por {price}', 'Igen, kérem ennyiért: {price}'),
         ('>Girar la rueda<', '>Pörgesd meg a kereket<'),
         ("'% de descuento'", "'% kedvezmény'"),
         ("', el valor más alto de la rueda.'", "', a kerék legnagyobb értéke.'"),
         ("' Vale solo en esta pantalla.'", "' Csak ezen az oldalon érvényes.'")],
  paso='Lépés',
  tach={1: 'US$ 49,80', 2: 'US$ 69,80', 3: 'US$ 35,80', 4: 'US$ 29,80'},
  up={1: dict(h1='Ne zárd be ezt az oldalt: <em>a dátum ismerete nem elég.</em>',
              ln='21 rituálé azzal, ami már ott van a konyhádban · mindegyiknek megvan a napja és a jele',
              yes='Igen, kérem a füzetet', no='Köszönöm, nem, nekem elég a rajz'),
      2: dict(h1='Még valami: egy másik nő is megjelent <em>a horoszkópodban.</em>',
              ln='Ugyanaz a teljes portré annak a nőnek, akit te választasz · a nevével és a dátumával',
              yes='Igen, kérem az ő portréját', no='Köszönöm, nem, nekem elég az enyém'),
      3: dict(h1='És ha a lányod <em>ugyanazt a történetet éli, mint te?</em>',
              ln='Mit örököltél a családod asszonyaitól, és hol lehet elvágni · PDF e-mailben',
              yes='Igen, kérem a minta elvágását', no='Köszönöm, nem, maradjon minden úgy, ahogy van'),
      4: dict(h1='Az utolsó: huszonhetedike előtt <em>elindulnak a jelek.</em>',
              ln='90 nap, amíg kéznél vagyok · írsz nekem, és megmondom, ő-e az, vagy csak véletlen',
              yes='Igen, legyél kéznél', no='Köszönöm, nem, egyedül figyelek')},
  ds={1: dict(h1='Várj. Ne a pénz legyen az ok.',
              lead='Márta konyhai füzete: huszonegy rituálé azzal, ami már ott van a konyhádban, mindegyiknek megvan a napja, a helye a házban és a jel, hogy működött. Pörgesd meg egyszer a kereket.',
              no='Köszönöm, nem, a füzet nélkül megyek tovább'),
      2: dict(h1='Egy utolsó esély, csak ezen az oldalon.',
              lead='Annak a portréja, akit szeretsz: ugyanaz a teljes munka annak a nőnek, akit te választasz, a nevével és a születési dátumával. Pörgess egyszer.',
              no='Köszönöm, nem, az övét nem kérem'),
      3: dict(h1='Mielőtt továbbmész: még egy pörgetés.',
              lead='A családi minta elvágása: mit örököltél a családod asszonyaitól, hogyan látszik ez ma a szerelmi életedben, és hol lehet elvágni, hogy veled véget érjen. Pörgess egyszer.',
              no='Köszönöm, nem, a minta elvágása nélkül megyek tovább'),
      4: dict(h1='Az utolsó pörgetés, ígérem.',
              lead='Kilencven nap, amíg kéznél vagyok: azon a napon, amikor valami furcsa történik, írsz nekem, és megmondom, ő-e az, vagy csak véletlen. Pörgess egyszer.',
              no='Köszönöm, nem, egyedül figyelek')},
  es=r'\b(Sí|gracias|tenés|vos|Mirá|Girá|cuenta|tarjeta|pantalla|Paso|Compra|descuento|rueda|cuaderno)\b'),
}[LG]

def rep(t, a, b, f):
    if a not in t: sys.exit(f'FALTA en {f}: {a[:70]}')
    return t.replace(a, b)
def sub1(t, pat, new, f):
    t2, n = re.subn(pat, lambda m: new, t, count=1, flags=re.S)
    if n != 1: sys.exit(f'FALTA en {f}: {pat}')
    return t2
def base(t, f):
    t = rep(t, 'VIDAS <b>PASADAS</b>', L['marca'], f)
    for a, b in L['comun']:
        if a in t: t = t.replace(a, b)
    t = t.replace('✓ Paso ', '✓ ' + L['paso'] + ' ')
    for i in range(1, 5): t = t.replace(f'<span>Paso {i}</span>', f'<span>{L["paso"]} {i}</span>')
    return t

def precio_chico(h):
    """Port a Python de pp_precio_chico.js (precio chico abajo, botón grande sin precio)."""
    if '/*precio-chico*/' in h: return h
    css = ('\n/*precio-chico*/\n'
      '#emp .cta .yes{font-size:22px!important;padding:24px 14px!important;border-radius:18px!important;line-height:1.2;animation:emp-pulse 1.6s ease-in-out infinite}\n'
      '@keyframes emp-pulse{50%{transform:scale(1.035)}}\n'
      '#emp .px.low{margin:16px 0 0!important;opacity:.7;line-height:1.3}\n'
      '#emp .px.low s{font-size:10.5px!important;margin-right:5px!important}\n'
      '#emp .px.low b{font-size:11.5px!important;font-weight:600!important;color:var(--mut)!important}\n'
      '@media (prefers-reduced-motion:reduce){#emp .cta .yes{animation:none}}\n')
    i = h.index('</style>'); h = h[:i] + css + h[i:]
    m = re.search(r'\n?[ \t]*<div class="px">[\s\S]*?</div>', h)
    if not m: sys.exit('sin .px')
    h = h.replace(m.group(0), '', 1)
    px = re.sub(r'^\n?[ \t]*', '', m.group(0)).replace('class="px"', 'class="px low"', 1)
    s = re.search(r'<p class="safe">[\s\S]*?</p>', h)
    if not s: sys.exit('sin .safe')
    h = h.replace(s.group(0), s.group(0) + '\n  ' + px, 1)
    h = re.sub(r'(<button class="yes"[^>]*>[^<]*?)\s+(?:por|pour|for)\s+\{price\}', r'\1', h, count=1)
    if re.search(r'class="yes"[^>]*>[^<]*\{price\}', h): sys.exit('precio sigue en el botón')
    return h

for n in range(1, 5):
    f = f'UP{n}.html'; t = base(open(os.path.join(SRC, f)).read(), f); u = L['up'][n]
    t = sub1(t, r'<h1>.*?</h1>', '<h1>' + u['h1'] + '</h1>', f)
    t = rep(t, AR_LN[n], u['ln'], f)
    t = rep(t, AR_YES[n], u['yes'] + ' {price}', f)     # «por {price}» lo saca precio_chico
    t = rep(t, AR_NO[n], u['no'], f)
    t = rep(t, AR_TACH[n], L['tach'][n], f)
    t = t.replace(AR_VID[n], PANDA.get(f'up{n}', f'PANDA_UP{n}'))
    t = rep(t, f'CTA_DELAY_SEC = {AR_DELAY[n]}', 'CTA_DELAY_SEC = 30', f)
    t = rep(t, f"MEMO = 'vp_up{n}_cta'", f"MEMO = 'ra{LG}_up{n}_cta'", f)
    t = t.replace(f'__empUp{n}', f'__ra{LG}Up{n}')
    t = rep(t, """ function tick(){
  if (S.got) { if (S.t >= CTA_DELAY_SEC) show(); }
  else if (S.play0) { if (Date.now() - S.play0 >= CTA_DELAY_SEC * 1000) show(); }
  if (!S.play0 && Date.now() - S.t0 > (CTA_DELAY_SEC + 20) * 1000) show();""",
            """ function tick(){
  if (Date.now() - S.t0 >= CTA_DELAY_SEC * 1000) show();""", f)
    # el botón no lleva precio: lo dejamos con «{price}» pegado para que precio_chico lo saque
    t = t.replace(u['yes'] + ' {price}', u['yes'] + ' for {price}')
    t = precio_chico(t)
    open(os.path.join(OUT, f), 'w').write(t)
    d = L['ds'][n]; f = f'DS{n}.html'; t = base(open(os.path.join(SRC, f)).read(), f)
    t = sub1(t, r'<h1>.*?</h1>', '<h1>' + d['h1'] + '</h1>', f)
    t = sub1(t, r'<p class="lead">.*?</p>', '<p class="lead">' + d['lead'] + '</p>', f)
    t = sub1(t, r'(<button class="no" data-pp-decline="">).*?(</button>)', '<button class="no" data-pp-decline="">' + d['no'] + '</button>', f)
    t = t.replace(f'__empDs{n}', f'__ra{LG}Ds{n}')
    yes_ds = {'en': 'Yes, I want it', 'hu': 'Igen, kérem'}[LG]
    t = t.replace({'en': 'Yes, I want it for {price}', 'hu': 'Igen, kérem ennyiért: {price}'}[LG], yes_ds + ' for {price}')
    t = precio_chico(t)
    open(os.path.join(OUT, f), 'w').write(t)

ES = re.compile(L['es'])
for f in sorted(os.listdir(OUT)):
    if f.endswith('.html'):
        t = open(os.path.join(OUT, f)).read(); vis = re.sub(r'<script>.*?</script>|<style>.*?</style>', '', t, flags=re.S)
        txt = re.sub(r'<[^>]+>', ' ', vis); m = ES.findall(txt)
        print(f, len(t), 'OK' if not m else f'ESPAÑOL: {m}', '| precio en botón' if re.search(r'class="yes"[^>]*>[^<]*\{price\}', t) else '')
