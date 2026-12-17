# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago alemanas de Vidas Pasadas. Uso: python3 tsl_de.py"""
import os, re
import tsl_pospagos_todas as T
from tsl_textos_de import *
T.UI['de'] = UI_DE
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/aleman/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def guardar(nom,h):
    for d in (SAL, os.path.join(T.OUT,'fruehere-leben')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_DE.items():
    p,tach=PRECIOS_DE[n]
    guardar(f'UP{n}',T.armar('de','claro','&#10022; FRÜHERE LEBEN &middot; ELIAS VARELA','Wird freigeschaltet, sobald du es hinzufügst.',u).replace('%%TACHADO%%',usd(tach)))
for n in DS_DE:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','FRÜHERE <b>LEBEN</b>'),('✓ Purchase','✓ Einkauf'),(' of 4</span>',' von 4</span>'),('>Spin the wheel<','>Rad drehen<'),
     ('One payment · only on this screen','Einmalige Zahlung · nur auf dieser Seite'),('Yes, I want it for {price}','Ja, ich nehme es'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 Von derselben Karte, ohne erneute Eingabe'),
     ("', the highest value on the wheel.'","', der höchste Wert auf dem Rad.'"),("' Valid only on this screen.'","' Gilt nur auf dieser Seite.'"),("GANA + '% off'","GANA + ' % Rabatt'")]).replace('Step ','Schritt ').replace('lang="en"','lang="de"')
    h=chico(cuerpo(h,*DS_DE[n]))
    # el % que canta la ruleta = descuento real en US$ (59,90>35,90 · 39,90>23,90 · 20,90>14,90 · 59,90>29,90)
    g={1:40,2:40,3:28,4:50}[n]; otro={1:'5',2:'50'}.get(n)
    if otro: assert h.count('>40%<')==1; h=h.replace('>40%<',f'>{otro}%<') if n==1 else h.replace('>40%<','>@@%<')
    if g!=50: assert h.count('>50%<')==1; h=h.replace('>50%<',f'>{g}%<').replace('GANA = 50',f'GANA = {g}')
    h=h.replace('>@@%<','>50%<')
    if n==1: h=h.replace('MAX = 50','MAX = 40')
    guardar(f'DS{n}',h)
for f in sorted(os.listdir(SAL)):
    h=open(f'{SAL}/{f}').read(); tx=re.sub(r'<style.*?</style>','',h,flags=re.S)
    if f[0]=='D': g={'1':40,'2':40,'3':28,'4':50}[f[2]]; assert f'GANA = {g}' in h and f'>{g}%<' in h and h.count('data-pp-accept')==1 and tx.count('{price}')==1,f
    vis=re.sub(r'<script.*?</script>|<[^>]+>',' ',tx,flags=re.S)
    bad=re.findall(r'\b(?:the|your|wheel|Yes|Step|Tak|Nie|twoj\w*|się|compra|para|Purchase)\b',vis); assert not bad and 'TACHADO' not in h,(f,bad)
print('OK')
