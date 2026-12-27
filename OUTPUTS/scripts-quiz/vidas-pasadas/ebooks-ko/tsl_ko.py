# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago coreanas (ko-KR) de Vidas Pasadas. Uso: python3 tsl_ko.py"""
import os, re, sys
VSL = os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0, VSL); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsl_pospagos_todas as T
from tsl_textos_ko import *
T.UI["ko"] = UI_KO
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/coreano/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def usd(x): return 'US$%.2f' % x   # en Corea el decimal va con punto
JF="'Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic'"
def fuente(h):  # tipografía coreana del teléfono, cortes de línea sólo entre palabras
    h=h.replace('Urbanist,system-ui',f'Urbanist,{JF},system-ui').replace("'Urbanist',system-ui",f"'Urbanist',{JF},system-ui").replace('Poppins,system-ui',f'Poppins,{JF},system-ui')
    h=h.replace('Urbanist,sans-serif;',f'Urbanist,{JF},sans-serif;').replace('Poppins,sans-serif;',f'Poppins,{JF},sans-serif;').replace('Urbanist,sans-serif}',f'Urbanist,{JF},sans-serif}}')
    r='#tsl' if 'id="tsl"' in h else '#emp'
    css=f'\n/*ko*/\n{r}{{word-break:keep-all;overflow-wrap:anywhere;font-style:normal}}\n{r} h1,{r} .h1,{r} h2,{r} .relato p,{r} .cita,{r} .frase,{r} .bajada,{r} .btn,{r} .yes,{r} .cab b,{r} .linea div,{r} .lead,{r} .no{{text-wrap:balance}}\n{r} em,{r} i{{font-style:normal}}{r} p{{text-wrap:pretty}}{r} .relato p,{r} .cita,{r} .frase,{r} .bajada,{r} .todo,{r} p.lead{{text-wrap:balance}}\n#tsl .relato p{{font-size:22px;line-height:1.5}}#tsl .h1{{line-height:1.3}}#tsl .cita{{line-height:1.65}}#tsl .btn{{line-height:1.4}}#emp h1{{line-height:1.3}}#tsl .cab small,#tsl .campo small,#tsl .eyebrow{{letter-spacing:.02em}}\n'
    i=h.rindex('</style>'); return h[:i]+css+h[i:]
def guardar(nom,h):
    h=fuente(h)
    for d in (SAL, os.path.join(T.OUT,'dangsinui-jeonsaeng')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_KO.items():
    p,tach=PRECIOS_KO[n]
    h=T.armar('ko','claro','&#10022; 당신의 전생 &middot; 서정훈','주문에 더하시면 열립니다.',u).replace('%%TACHADO%%',usd(tach))
    a=f'<p class="frase">{UI_KO["cierre"]} <span class="mark">{u["mark"]}</span>.</p>'; assert a in h
    h=h.replace(a,a.replace(', <',',<br><').replace('</span>.','</span> 고르세요.')); assert '</b> — ' in h; h=h.replace('</b> — ','</b> · ')
    guardar(f'UP{n}',h)
for n in DS_KO:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','당신의 <b>전생</b>'),('✓ Purchase','✓ 구매'),(' of 4</span>','/4</span>'),('>Spin the wheel<','>룰렛 돌리기<'),
     ('One payment · only on this screen','한 번만 결제 · 이 화면에서만'),('Yes, I want it for {price}','네, 받을게요'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 같은 카드로 결제되며, 다시 입력하실 필요가 없습니다'),
     ("', the highest value on the wheel.'","'. 룰렛에서 나올 수 있는 가장 큰 할인입니다.'"),("' Valid only on this screen.'","' 이 화면에서만 유효합니다.'"),("GANA + '% off'","GANA + '% 할인'")])
    h=re.sub(r'Step (\d)',r'\1/4',h)
    h=chico(cuerpo(h,*DS_KO[n]))
    # el % que canta la ruleta = descuento real en US$ (59,90>35,90 · 39,90>23,90 · 20,90>14,90 · 59,90>29,90)
    g={1:40,2:40,3:28,4:50}[n]; otro={1:'5',2:'50'}.get(n)
    if otro: assert h.count('>40%<')==1; h=h.replace('>40%<',f'>{otro}%<') if n==1 else h.replace('>40%<','>@@%<')
    if g!=50: assert h.count('>50%<')==1; h=h.replace('>50%<',f'>{g}%<').replace('GANA = 50',f'GANA = {g}')
    h=h.replace('>@@%<','>50%<')
    if n==1: h=h.replace('MAX = 50','MAX = 40')
    guardar(f'DS{n}',h)
DESC={'1':(59.90,35.90),'2':(39.90,23.90),'3':(20.90,14.90),'4':(59.90,29.90)}
for f in sorted(os.listdir(SAL)):
    h=open(f'{SAL}/{f}').read(); tx=re.sub(r'<style.*?</style>','',h,flags=re.S)
    if f[0]=='D':
        g={'1':40,'2':40,'3':28,'4':50}[f[2]]; a,b=DESC[f[2]]
        assert f'GANA = {g}' in h and f'>{g}%<' in h and h.count('data-pp-accept')==1 and tx.count('{price}')==1,f
        assert g<=(1-b/a)*100+.8,(f,(1-b/a)*100)
        assert ('GANA === MAX' in h),f
    vis=re.sub(r'<script.*?</script>|<[^>]+>',' ',tx,flags=re.S)
    bad=[x for x in re.findall(r'[A-Za-zÀ-ž]{2,}',vis) if x not in ('PDF','US','price','product','title','compare','middot','darr','nbsp')]; assert not bad and 'TACHADO' not in h,(f,bad)
print('OK')
