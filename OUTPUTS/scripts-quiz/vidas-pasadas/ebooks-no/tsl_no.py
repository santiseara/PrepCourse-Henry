# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago noruegas (nb-NO) de Vidas Pasadas. Uso: python3 tsl_no.py"""
import os, re, sys
VSL = os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0, VSL); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsl_pospagos_todas as T
from tsl_textos_no import *
T.UI["no"] = UI_NO
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/noruego/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def guardar(nom,h):
    for d in (SAL, os.path.join(T.OUT,'ditt-tidligere-liv')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_NO.items():
    p,tach=PRECIOS_NO[n]
    h=T.armar('no','claro','&#10022; DITT TIDLIGERE LIV &middot; ELIAS VARDAL','Låses opp når du legger det til bestillingen din.',u).replace('%%TACHADO%%',usd(tach))
    h=re.sub(r'<html lang="[a-zA-Z-]+"','<html lang="nb"',h,count=1)
    guardar(f'UP{n}',h)
for n in DS_NO:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','DITT TIDLIGERE <b>LIV</b>'),('✓ Purchase','✓ Kjøp'),(' of 4</span>',' av 4</span>'),('>Spin the wheel<','>Snurr hjulet<'),
     ('One payment · only on this screen','Engangsbetaling · bare på denne siden'),('Yes, I want it for {price}','Ja, jeg vil ha det'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 Fra det samme kortet, ingenting å fylle ut på nytt'),
     ("', the highest value on the wheel.'","', den høyeste verdien på hjulet.'"),("' Valid only on this screen.'","' Gjelder bare på denne siden.'"),("GANA + '% off'","GANA + ' % rabatt'")]).replace('Step ','Steg ').replace('lang="en"','lang="nb"')
    h=chico(cuerpo(h,*DS_NO[n]))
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
    bad=re.findall(r'\b(?:the|your|wheel|Yes|Step|und|deine|vos|tenés|querés|Esperá|Purchase|não|dívida|para|que|och|inte|tvoj|koleso)\b',vis); bad+=re.findall(r'\w*[čďěľĺňřšťůž]\w*',vis); assert not bad and 'TACHADO' not in h,(f,bad)
print('OK')
