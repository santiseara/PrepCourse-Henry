# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago checas (cs-CZ) de Vidas Pasadas. Uso: python3 tsl_cs.py"""
import os, re
import tsl_pospagos_todas as T
from tsl_textos_cs import *
T.UI["cs"] = UI_CS
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/checo/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def guardar(nom,h):
    for d in (SAL, os.path.join(T.OUT,'minule-zivoty')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_CS.items():
    p,tach=PRECIOS_CS[n]
    h=T.armar('cs','claro','&#10022; MINULÉ ŽIVOTY &middot; ELIAS VARELA','Odemkne se, jakmile to přidáš ke své objednávce.',u).replace('%%TACHADO%%',usd(tach))
    h=re.sub(r'<html lang="[a-zA-Z-]+"','<html lang="cs"',h,count=1)
    guardar(f'UP{n}',h)
for n in DS_CS:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','MINULÉ <b>ŽIVOTY</b>'),('✓ Purchase','✓ Nákup'),(' of 4</span>',' ze 4</span>'),('>Spin the wheel<','>Roztočit kolo<'),
     ('One payment · only on this screen','Jednorázová platba · jen na této stránce'),('Yes, I want it for {price}','Ano, chci'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 Ze stejné karty, bez nového zadávání údajů'),
     ("', the highest value on the wheel.'","', nejvyšší hodnota na kole.'"),("' Valid only on this screen.'","' Platí jen na této stránce.'"),("GANA + '% off'","'Sleva ' + GANA + ' %'")]).replace('Step ','Krok ').replace('lang="en"','lang="cs"')
    h=chico(cuerpo(h,*DS_CS[n]))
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
    bad=re.findall(r'\b(?:the|your|wheel|Yes|Step|Nie|und|deine?|ich|Sie|vos|tenés|querés|sumarlo|Esperá|Purchase|off|não|Não|quero|Sim|teu|tua|obrigado|dívida|roleta|página|desconto|Passo|para|que)\b',vis); assert not bad and 'TACHADO' not in h,(f,bad)
print('OK')
