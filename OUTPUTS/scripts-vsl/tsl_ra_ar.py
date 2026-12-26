# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago de بورتريه الحب (ar, RTL, 26/12/2026). Uso: python3 tsl_ra_ar.py
UP1-4 con tsl_pospagos_todas.armar (tema bordo); DS1-3 desde los DS italianos, DS4 desde el DS3 (como dsNuevo de up4_retrato_1612.js).
Ruleta = descuento real en US$ de la tabla internacional: 40 / 40 / 28 / 50 %, y el gajo ganador es el más alto."""
import os, re
import tsl_pospagos_todas as T
from tsl_textos_ra_ar import *
T.UI["ar"] = UI_AR
D = os.path.expanduser('~/Desktop/retrato-del-amor'); SAL = D + '/arabe/pospagos/paginas'
src = open(os.path.join(T.AQUI, 'tsl_pl.py')).read()
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
RTL = '''
/*rtl-ar*/
#tsl,#tsl-intro,#emp{direction:rtl}
#tsl{text-align:right;--titulo:'El Messiri',Tajawal,serif;font-family:Tajawal,system-ui,sans-serif;font-size:17.5px}
#tsl *,#emp *,#tsl-intro p{letter-spacing:0!important;font-style:normal}
#tsl .btn,#tsl .no,#tsl .abre h3,#tsl-intro p,#emp,#emp .yes,#emp .no,#emp .spin{font-family:Tajawal,system-ui,sans-serif}
#emp h1{font-family:'El Messiri',Tajawal,serif;line-height:1.4}
#tsl .h1,#tsl .relato p,#tsl .cab b{line-height:1.45}
#tsl .cab small,#tsl .campo small,#tsl .eyebrow,#tsl .marca{font-size:13px}#tsl .linea small{font-size:12.5px}
#tsl .pd{border-left:0;border-right:3px solid var(--rosa);padding:4px 16px 4px 0}
#emp .wheel{direction:ltr}#emp .brand i{margin:0}#emp .px s{margin:0 0 0 8px}
'''
def guardar(nom, h):
    h = re.sub(r'family=Playfair[^"]*"', 'family=El+Messiri:wght@600;700&family=Tajawal:wght@400;500;700;800&display=swap"', h, count=1)
    assert 'El+Messiri' in h; i = h.index('</style>'); h = h[:i] + RTL + h[i:]
    h = h.replace('&darr; ', '&darr;').replace('<div id="tsl">', '<div id="tsl" dir="rtl" lang="ar">').replace('<div id="emp" class="ds">', '<div id="emp" class="ds" dir="rtl" lang="ar">')
    assert 'dir="rtl"' in h
    for d in (SAL, os.path.join(T.OUT, 'bortreh-alhob')):
        os.makedirs(d, exist_ok=True); open(f'{d}/{nom}.html', 'w').write(h)
    print(nom, len(h))
MARCA = '&#10022; بورتريه الحب &middot; مارتا نهرا'
for n, u in RA_AR.items():
    p, tach = PRECIOS_RA_AR[n]
    h = T.armar("ar", 'bordo', MARCA, 'يُفتح فور إضافته إلى رسمتكِ.', u).replace('%%TACHADO%%', usd(tach))
    h = re.sub(r'<html lang="[a-zA-Z-]+"', '<html lang="ar"', h, count=1)
    guardar(f'UP{n}', h)
GANA = {1: 40, 2: 40, 3: 28, 4: 50}
def ruleta(h, g):
    gaj = [int(x) for x in re.findall(r'>(\d+)%<', h)]
    win = int(re.search(r'WIN = (\d+)', h)[1]); assert gaj[win] == 50, gaj
    libres = [x for x in (5, 10, 12, 15, 18, 20, 22, 25, 8, 3) if x < g and x not in gaj]
    nuevos = []
    for i, v in enumerate(gaj):
        if i == win: nuevos.append(g)
        elif v >= g: nuevos.append(libres.pop(0))
        else: nuevos.append(v)
    it = iter(nuevos)
    h = re.sub(r'>(\d+)%<', lambda m: f'>{next(it)}%<', h)
    h = re.sub(r'GANA = \d+', f'GANA = {g}', h).replace('MAX = 50', f'MAX = {g}')
    assert max(nuevos) == g and nuevos.count(g) == 1
    return h
for n in (1, 2, 3, 4):
    h = open(f'{D}/italiano/pospagos/DS{min(n, 3)}.html').read()
    if n == 4:
        h = re.sub(r'emp-(w|spin|res|cta)3\b', r'emp-\g<1>4', h).replace('var N = 3', 'var N = 4').replace('__empDs3', '__empDs4')
    h = pares(h, [('IL RITRATTO DELL&rsquo;AMORE &middot; MARTA RICCI', 'بورتريه الحب &middot; مارتا نهرا'), ('>Gira la ruota<', '>أديري العجلة<'),
        ('Pagamento unico &middot; solo in questa schermata', 'دفعة واحدة &middot; في هذه الصفحة فقط'), ('Sì, lo voglio', 'نعم، أريد هذا'),
        ('Addebitato sulla stessa carta, senza reinserire nulla', 'تُخصم من البطاقة نفسها دون إدخال البيانات من جديد'),
        ("GANA + '% di sconto'", "'خصم ' + GANA + '%'"), ("', il valore più alto della ruota.'", "'، أعلى قيمة على العجلة.'"), ("' Valido solo in questa schermata.'", "' صالح في هذه الصفحة فقط.'")])
    h = re.sub(r'<html lang="[a-zA-Z-]+"', '<html lang="ar"', h, count=1)
    guardar(f'DS{n}', ruleta(chico(cuerpo(h, *DS_RA_AR[n])), GANA[n]))
# controles
for f in sorted(os.listdir(SAL)):
    h = open(f'{SAL}/{f}').read(); tx = re.sub(r'<style.*?</style>', '', h, flags=re.S)
    if f[0] == 'D':
        g = GANA[int(f[2])]; assert f'GANA = {g}' in h and f'MAX = {g}' in h and h.count('data-pp-accept') == 1 and tx.count('{price}') == 1, f
        assert f'var N = {f[2]}' in h, f
    else:
        assert 'TACHADO' not in h and tx.count('{price}') == 1, f
    vis = re.sub(r'<script.*?</script>|<[^>]+>', ' ', tx, flags=re.S)
    lat = re.findall(r'[A-Za-zÀ-ž]{2,}', re.sub(r'\{[a-z-]+\}|&\w+;', ' ', vis)); assert set(lat) <= {'US', 'PDF', 'ChatGPT', 'Gemini'}, (f, lat)
    bad = re.findall(r'\b(?:the|your|wheel|Yes|Step|Sim|Não|obrigada|ruota|Sì|grazie|vos|tenés|querés|sumarlo|Esperá|Retrato del|você|celular|tela|roleta)\b', vis)
    assert not bad, (f, bad)
print('OK')
