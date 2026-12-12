# -*- coding: utf-8 -*-
"""Pages post-achat de Vies Antérieures (FR, 11/12/2026): clon exacto de las 8 páginas AR de Vidas Pasadas.
Uso: python3 pp_vp_paginas_fr.py [panda.json]   (panda.json = {"up1":"<id>",...}; sin él quedan PANDA_UPn)
"""
import json, os, re, sys
SRC = os.path.expanduser('~/Desktop/Vidas Pasadas/.taller/pospagos-ar')
OUT = os.path.expanduser('~/Desktop/Vidas Pasadas/frances/pospagos/paginas')
PANDA = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
AR_VID = {1:'ff14527a-946a-428e-9101-ab69864dbb04', 2:'60140b69-75c7-46e1-95e7-e557d17d3fbd',
          3:'3c211ad9-56dc-4ad9-9fb5-0d898eb82c79', 4:'0962b2e3-48a8-4da8-9d7e-2c0e7960236c'}
DELAY = {1:46, 2:47, 3:42, 4:45}   # se recalcula con los VSL franceses (segundo en que aparece el precio)
TACH_US = {1:'US$ 45,06', 2:'US$ 62,30', 3:'US$ 32,12', 4:'US$ 27,81'}   # la tienda FR cobra en US$ (14,90 € = US$16.06)
DELAY_FR = json.load(open(os.path.join(OUT, 'delays.json'))) if os.path.exists(os.path.join(OUT, 'delays.json')) else {}

COMUN = [
 ('VIDAS <b>PASADAS</b>', 'VIES <b>ANTÉRIEURES</b>'),
 ('✓ Compra', '✓ Achat'), ('✓ Paso ', '✓ Étape '), (' de 4</span>', ' sur 4</span>'),
 ('⚠️ No cierres esta página: estamos preparando tu acceso.', '⚠️ Ne ferme pas cette page : on prépare ton accès.'),
 ('Mirá el video: tu oferta aparece acá abajo.', 'Regarde la vidéo : ton offre apparaît juste en dessous.'),
 ('🔒 Se cobra en la misma tarjeta, sin volver a cargar nada', '🔒 Débité sur la même carte, sans rien ressaisir'),
 ('Un solo pago · solo en esta pantalla', 'Un seul paiement · uniquement sur cet écran'),
 ('Sí, lo quiero por {price}', 'Oui, je le veux pour {price}'),
 ('>Girar la rueda<', '>Tourner la roue<'),
 ("'% de descuento'", "' % de réduction'"),
 ("', el valor más alto de la rueda.'", "', la valeur la plus haute de la roue.'"),
 ("' Vale solo en esta pantalla.'", "' Valable uniquement sur cet écran.'"),
 ('font-size="22" text-anchor', 'font-size="20" text-anchor'),
]
PASO = [(f'<span>Paso {i}</span>', f'<span>Étape {i}</span>') for i in range(1, 5)]

UP = {
 1: dict(h1=('No cierres esta página: <em>tu cuenta se cierra mañana.</em>', 'Ne ferme pas cette page : <em>ton compte se ferme demain.</em>'),
         s=('$47.980', '41,80 €'),
         ln=('21 trabajos con lo que ya tenés en tu cocina · cada uno con su día y su señal', '21 rituels avec ce que tu as déjà dans ta cuisine · chacun avec son jour et son signe'),
         yes=('Sí, quiero el cuaderno por {price}', 'Oui, je veux le cahier pour {price}'),
         no=('No, gracias, con la cuenta cerrada me alcanza', 'Non merci, le compte fermé me suffit')),
 2: dict(h1=None, s=('$65.980', '57,80 €'),
         ln=('El mismo trabajo de 24 horas, hecho para quien vos elijas · con su nombre y su fecha', 'Le même travail de 24 heures, fait pour la personne que tu choisis · avec son prénom et sa date'),
         yes=('Sí, quiero cerrar su cuenta por {price}', 'Oui, je veux fermer son compte pour {price}'),
         no=('No, gracias, con cerrar la mía alcanza', 'Non merci, fermer le mien me suffit')),
 3: dict(h1=('¿Y si tu hija está peleando <em>la misma pelea que vos?</em>', 'Et si ta fille menait <em>le même combat que toi ?</em>'),
         s=('$33.980', '29,80 €'),
         ln=('Qué le bajó a cada uno, cómo se le ve hoy y dónde se corta · PDF al mail', 'Ce qui est descendu sur chacun, comment ça se voit aujourd’hui et où ça se coupe · PDF par e-mail'),
         yes=('Sí, quiero el corte de linaje por {price}', 'Oui, je veux la coupure de lignée pour {price}'),
         no=('No, gracias, que sigan como están', 'Non merci, qu’ils restent comme ça')),
 4: dict(h1=None, s=('$27.980', '25,80 €'),
         ln=('90 días conmigo a mano · me escribís y te digo si es tu cuenta o casualidad', '90 jours avec moi sous la main · tu m’écris et je te dis si c’est ton compte ou un hasard'),
         yes=('Sí, quiero tenerte a mano por {price}', 'Oui, je veux t’avoir sous la main pour {price}'),
         no=('No, gracias, voy a mirar solo', 'Non merci, je vais regarder seule')),
}
H1_FR = {2: 'Encore une chose : il y a un deuxième compte, <em>et il n’est pas à toi.</em>',
         4: 'La dernière : dans sept jours, <em>le premier signe arrive.</em>'}
DS = {
 1: dict(h1='Attends. Que l’argent ne soit pas la raison.',
         lead='Le cahier de maître Salim : vingt et un rituels avec ce qu’il y a déjà dans ta cuisine, chacun avec son jour, son endroit de la maison et le signe que ça a pris. Tourne la roue une fois.',
         no='Non merci, je continue sans le cahier'),
 2: dict(h1='Une dernière chance, uniquement sur cet écran.',
         lead='Le compte des tiens : le même travail de vingt-quatre heures, fait en entier pour la personne que tu choisis, avec son prénom et sa date. Tourne une fois.',
         no='Non merci, je ne ferme pas le sien'),
 3: dict(h1='Avant de continuer : encore un tour.',
         lead='La coupure de lignée : ce qui est descendu sur tes enfants et tes petits-enfants, comment ça se voit chez eux aujourd’hui et où ça se coupe pour que ça s’arrête avec toi. Tourne une fois.',
         no='Non merci, je continue sans la coupure'),
 4: dict(h1='Dernier tour, promis.',
         lead='Quatre-vingt-dix jours avec moi sous la main : le jour où il se passe quelque chose de bizarre, tu m’écris et je te dis si c’est ton compte qui bouge ou si c’est un hasard. Tourne une fois.',
         no='Non merci, je vais regarder seule'),
}

def rep(t, a, b, f):
    if t.count(a) < 1: sys.exit(f'FALTA en {f}: {a[:70]}')
    return t.replace(a, b)

def sub1(t, pat, new, f):
    t2, n = re.subn(pat, lambda m: new, t, count=1)
    if n != 1: sys.exit(f'FALTA en {f}: {pat}')
    return t2

for n in range(1, 5):
    f = f'UP{n}.html'; t = open(os.path.join(SRC, f)).read(); u = UP[n]
    for a, b in COMUN + PASO:
        if a in t: t = t.replace(a, b)
    t = sub1(t, r'<h1>.*?</h1>', '<h1>' + (H1_FR.get(n) or u['h1'][1]) + '</h1>', f)
    for k in ('s', 'ln', 'yes', 'no'): t = rep(t, u[k][0], u[k][1], f)
    t = t.replace(u['s'][1], TACH_US[n])   # la tienda cobra en US$: el tachado sale de la tienda
    vid = PANDA.get(f'up{n}', f'PANDA_UP{n}')
    t = t.replace(AR_VID[n], vid)
    t = rep(t, f'CTA_DELAY_SEC = {DELAY[n]}', f'CTA_DELAY_SEC = {DELAY_FR.get(f"up{n}", DELAY[n])}', f)
    t = rep(t, f"MEMO = 'vp_up{n}_cta'", f"MEMO = 'va_up{n}_cta'", f)
    t = t.replace(f'__empUp{n}', f'__vaUp{n}')
    # Santiago 12/12: botón e info a los 30 s de llegar a la página, mire o no el video
    t = rep(t, """ function tick(){
  if (S.got) { if (S.t >= CTA_DELAY_SEC) show(); }
  else if (S.play0) { if (Date.now() - S.play0 >= CTA_DELAY_SEC * 1000) show(); }
  if (!S.play0 && Date.now() - S.t0 > (CTA_DELAY_SEC + 20) * 1000) show();""",
           """ function tick(){
  if (Date.now() - S.t0 >= CTA_DELAY_SEC * 1000) show();""", f)
    open(os.path.join(OUT, f), 'w').write(t)
    d = DS[n]; f = f'DS{n}.html'; t = open(os.path.join(SRC, f)).read()
    for a, b in COMUN + PASO:
        if a in t: t = t.replace(a, b)
    t = sub1(t, r'<h1>.*?</h1>', '<h1>' + d['h1'] + '</h1>', f)
    t = sub1(t, r'<p class="lead">.*?</p>', '<p class="lead">' + d['lead'] + '</p>', f)
    t = sub1(t, r'(<button class="no" data-pp-decline="">).*?(</button>)', '<button class="no" data-pp-decline="">' + d['no'] + '</button>', f)
    t = t.replace(f'__empDs{n}', f'__vaDs{n}')
    open(os.path.join(OUT, f), 'w').write(t)

# control: nada en español
ES = re.compile(r'\b(Sí|gracias|tenés|vos|Mirá|Girá|cuenta|tarjeta|pantalla|Paso|Compra|descuento|rueda|cuaderno)\b')
for f in sorted(os.listdir(OUT)):
    if f.endswith('.html'):
        t = open(os.path.join(OUT, f)).read(); vis = re.sub(r'<script>.*?</script>|<style>.*?</style>', '', t, flags=re.S)
        m = ES.findall(re.sub(r'<[^>]+>', ' ', vis)) + ES.findall(re.search(r'<script>(.*)</script>', t, re.S).group(1).split('textContent =')[-1][:200])
        print(f, len(t), 'OK' if not m else f'ESPAÑOL: {m}')
