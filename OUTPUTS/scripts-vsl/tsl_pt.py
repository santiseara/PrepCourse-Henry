# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago portuguesas (pt-PT) de Vidas Pasadas. Uso: python3 tsl_pt.py"""
import os, re
import tsl_pospagos_todas as T
from tsl_textos_pt import *
T.UI['pt'] = UI_PT
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/portugues/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def guardar(nom,h):
    for d in (SAL, os.path.join(T.OUT,'vidas-passadas')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_PT.items():
    p,tach=PRECIOS_PT[n]
    h=T.armar('pt','claro','&#10022; VIDAS PASSADAS &middot; ELIAS VARELA','Desbloqueia-se quando o acrescentares.',u).replace('%%TACHADO%%',usd(tach))
    h=re.sub(r'<html lang="[a-zA-Z-]+"','<html lang="pt-PT"',h,count=1)
    guardar(f'UP{n}',h)
for n in DS_PT:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','VIDAS <b>PASSADAS</b>'),('✓ Purchase','✓ Compra'),(' of 4</span>',' de 4</span>'),('>Spin the wheel<','>Rodar a roleta<'),
     ('One payment · only on this screen','Pagamento único · só nesta página'),('Yes, I want it for {price}','Sim, quero'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 No mesmo cartão, sem voltares a pôr os dados'),
     ("', the highest value on the wheel.'","', o valor mais alto da roleta.'"),("' Valid only on this screen.'","' Válido só nesta página.'"),("GANA + '% off'","GANA + '% de desconto'")]).replace('Step ','Passo ').replace('lang="en"','lang="pt-PT"')
    h=chico(cuerpo(h,*DS_PT[n]))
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
    bad=re.findall(r'\b(?:the|your|wheel|Yes|Step|Tak|Nie|und|deine?|ich|Sie|vos|tenés|querés|sumarlo|Esperá|Purchase|off)\b',vis); assert not bad and 'TACHADO' not in h,(f,bad)
print('OK')
