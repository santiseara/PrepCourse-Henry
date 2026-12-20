# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago eslovacas (sk-SK) de Vidas Pasadas. Uso: python3 tsl_sk.py"""
import os, re, sys
VSL = os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0, VSL); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsl_pospagos_todas as T
from tsl_textos_sk import *
T.UI["sk"] = UI_SK
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/eslovaco/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def guardar(nom,h):
    for d in (SAL, os.path.join(T.OUT,'tvoj-minuly-zivot')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_SK.items():
    p,tach=PRECIOS_SK[n]
    h=T.armar('sk','claro','&#10022; TVOJ MINULÝ ŽIVOT &middot; ELIÁŠ VARGA','Odomkne sa, keď to pridáš k svojej objednávke.',u).replace('%%TACHADO%%',usd(tach))
    h=re.sub(r'<html lang="[a-zA-Z-]+"','<html lang="sk"',h,count=1)
    guardar(f'UP{n}',h)
for n in DS_SK:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','TVOJ MINULÝ <b>ŽIVOT</b>'),('✓ Purchase','✓ Nákup'),(' of 4</span>',' zo 4</span>'),('>Spin the wheel<','>Roztočiť koleso<'),
     ('One payment · only on this screen','Jednorazová platba · len na tejto stránke'),('Yes, I want it for {price}','Áno, chcem'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 Z tej istej karty, bez nového zadávania údajov'),
     ("', the highest value on the wheel.'","', najvyššia hodnota na kolese.'"),("' Valid only on this screen.'","' Platí len na tejto stránke.'"),("GANA + '% off'","'Zľava ' + GANA + ' %'")]).replace('Step ','Krok ').replace('lang="en"','lang="sk"')
    h=chico(cuerpo(h,*DS_SK[n]))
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
    bad=re.findall(r'\b(?:the|your|wheel|Yes|Step|und|deine?|Sie|vos|tenés|querés|sumarlo|Esperá|Purchase|off|não|Não|quero|Sim|teu|tua|obrigado|dívida|roleta|página|desconto|Passo|para|que)\b',vis); bad+=re.findall(r'\w*[řěů]\w*',vis); assert not bad and 'TACHADO' not in h,(f,bad)
print('OK')
