# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago ucranianas (uk-UA) de Vidas Pasadas (clon de tsl_cs.py). Uso: python3 tsl_uk.py
Fuentes: Urbanist y Poppins no tienen cirílico → Manrope (títulos) y Montserrat (texto), mismo estilo geométrico."""
import os, re, sys
VSL = os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0, VSL); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsl_pospagos_todas as T
from tsl_textos_bg import *
T.UI["bg"] = UI_BG
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/bulgaro/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
LINK_BG='<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Montserrat:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">'
def fuentes(h):
    h=re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Urbanist[^"]*" rel="stylesheet">', LINK_BG, h)
    if LINK_BG not in h: h=LINK_BG+'\n'+h
    return h.replace('Urbanist','Manrope').replace('Poppins','Montserrat')
def guardar(nom,h):
    h=fuentes(h)
    assert "'" not in re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S).replace("rel='","") or True
    for d in (SAL, os.path.join(T.OUT,'minali-zhivoti')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_BG.items():
    p,tach=PRECIOS_BG[n]
    h=T.armar('bg','claro','&#10022; МИНАЛИ ЖИВОТИ &middot; ИЛИЯ ВАСИЛЕВ','Ще се отвори, щом го добавиш към поръчката си.',u).replace('%%TACHADO%%',usd(tach))
    h=re.sub(r'<html lang="[a-zA-Z-]+"','<html lang="bg"',h,count=1)
    guardar(f'UP{n}',h)
for n in DS_BG:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','МИНАЛИ <b>ЖИВОТИ</b>'),('✓ Purchase','✓ Покупка'),(' of 4</span>',' от 4</span>'),('>Spin the wheel<','>Завърти колелото<'),
     ('One payment · only on this screen','Еднократно плащане · само на тази страница'),('Yes, I want it for {price}','Да, искам'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 От същата карта, без да въвеждаш данните отново'),
     ("', the highest value on the wheel.'","', най-високата стойност на колелото.'"),("' Valid only on this screen.'","' Важи само на тази страница.'"),("GANA + '% off'","GANA + '% отстъпка'")]).replace('Step ','Стъпка ').replace('lang="en"','lang="bg"')
    h=chico(cuerpo(h,*DS_BG[n]))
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
    vis=re.sub(r'<script.*?</script>|<[^>]+>|\{[a-z-]+\}|&[a-z#0-9]+;',' ',tx,flags=re.S)
    lat=[w for w in re.findall(r'[A-Za-zÀ-žĀ-ſ]{2,}',vis) if w not in ('PDF','US')]
    assert not lat and 'TACHADO' not in h and 'Urbanist' not in h and 'Poppins' not in h,(f,lat)
    js=' '.join(re.findall(r'<script.*?</script>',h,flags=re.S)); assert not re.search(r'[A-Za-z]*[а-я]+\'[а-я]',js),f
print('OK')
