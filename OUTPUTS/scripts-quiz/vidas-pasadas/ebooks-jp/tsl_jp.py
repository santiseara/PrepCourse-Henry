# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago japonesas (ja-JP) de Vidas Pasadas. Uso: python3 tsl_jp.py"""
import os, re, sys
VSL = os.path.expanduser('~/PrepCourse-Henry/OUTPUTS/scripts-vsl'); sys.path.insert(0, VSL); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsl_pospagos_todas as T
from tsl_textos_jp import *
T.UI["jp"] = UI_JP
H=os.path.expanduser('~/Desktop/Vidas Pasadas'); SAL=H+'/japones/pospagos/paginas'; os.makedirs(SAL,exist_ok=True)
src=open(os.path.join(T.AQUI,'tsl_pl.py')).read()   # mismo port de pp_precio_chico y mismos ayudantes
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def usd(x): return 'US$%.2f' % x   # en Japón el decimal va con punto
JF="'Hiragino Sans','Hiragino Kaku Gothic ProN','Noto Sans JP','Yu Gothic',Meiryo"
def fuente(h):  # tipografía japonesa del teléfono, sin cursivas ni versalitas espaciadas, cortes de línea por frase
    h=h.replace('Urbanist,system-ui',f'Urbanist,{JF},system-ui').replace("'Urbanist',system-ui",f"'Urbanist',{JF},system-ui").replace('Poppins,system-ui',f'Poppins,{JF},system-ui')
    h=h.replace('Urbanist,sans-serif;',f'Urbanist,{JF},sans-serif;').replace('Poppins,sans-serif;',f'Poppins,{JF},sans-serif;').replace('Urbanist,sans-serif}',f'Urbanist,{JF},sans-serif}}')
    r='#tsl' if 'id="tsl"' in h else '#emp'
    css=f'\n/*jp*/\n{r}{{line-break:strict;overflow-wrap:anywhere}}\n{r} h1,{r} .h1,{r} h2,{r} .relato p,{r} .cita,{r} .frase,{r} .bajada,{r} .btn,{r} .yes,{r} .cab b,{r} .linea div{{word-break:auto-phrase;text-wrap:balance}}\n#tsl .relato p{{font-size:22px;line-height:1.6}}#tsl .h1{{line-height:1.35}}#tsl .cita{{font-size:16.5px;line-height:1.7}}#tsl .btn{{line-height:1.45}}#emp h1{{line-height:1.35}}#tsl .cab small,#tsl .campo small,#tsl .eyebrow{{letter-spacing:.06em}}\n'
    i=h.rindex('</style>'); return h[:i]+css+h[i:]
def guardar(nom,h):
    h=fuente(h)
    for d in (SAL, os.path.join(T.OUT,'anata-no-zensei')): os.makedirs(d,exist_ok=True); open(f'{d}/{nom}.html','w').write(h)
    print(nom,len(h))
for n,u in VP_JP.items():
    p,tach=PRECIOS_JP[n]
    h=T.armar('jp','claro','&#10022; あなたの前世 &middot; 瀬川宗一','ご注文に加えると、開きます。',u).replace('%%TACHADO%%',usd(tach))
    a=f'<p class="frase">{UI_JP["cierre"]} <span class="mark">{u["mark"]}</span>.</p>'; assert a in h
    h=h.replace(a,a.replace('、 <','、<br><').replace('</span>.','</span>。')); assert '</b> — ' in h; h=h.replace('</b> — ','</b>　')
    guardar(f'UP{n}',h)
for n in DS_JP:
    h=open(f'{H}/ingles/pospagos/paginas/DS{n}.html').read()
    h=pares(h,[('PAST <b>LIVES</b>','あなたの<b>前世</b>'),('✓ Purchase','✓ ご購入'),(' of 4</span>','/4</span>'),('>Spin the wheel<','>ルーレットを回す<'),
     ('One payment · only on this screen','お支払いは一回のみ · この画面だけ'),('Yes, I want it for {price}','はい、受け取ります'),
     ('🔒 Charged to the same card, nothing to re-enter','🔒 同じカードに請求されます。再入力は不要です'),
     ("', the highest value on the wheel.'","'。ルーレットの最高の割引です。'"),("' Valid only on this screen.'","'この画面だけで有効です。'"),("GANA + '% off'","GANA + '%割引'"),(": '.')",": '。')")])
    h=re.sub(r'Step (\d)',r'\1/4',h)
    h=chico(cuerpo(h,*DS_JP[n]))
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
