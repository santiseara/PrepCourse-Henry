# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago de Kjærlighetens portrett (nb-NO, 21/12/2026). Uso: python3 tsl_ra_no.py
UP1-4 con tsl_pospagos_todas.armar (tema bordo); DS1-3 desde los DS italianos, DS4 desde el DS3 (como dsNuevo de up4_retrato_1612.js).
Ruleta = descuento real en US$ de la tabla internacional: 40 / 40 / 28 / 50 %, y el gajo ganador es el más alto."""
import os, re
import tsl_pospagos_todas as T
from tsl_textos_ra_no import *
T.UI['no'] = UI_NO
D = os.path.expanduser('~/Desktop/retrato-del-amor'); SAL = D + '/noruego/pospagos/paginas'
src = open(os.path.join(T.AQUI, 'tsl_pl.py')).read()
exec(src[src.index('def usd'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def guardar(nom, h):
    for d in (SAL, os.path.join(T.OUT, 'kjaerlighetens-portrett')):
        os.makedirs(d, exist_ok=True); open(f'{d}/{nom}.html', 'w').write(h)
    print(nom, len(h))
MARCA = '&#10022; KJÆRLIGHETENS PORTRETT &middot; MARTA ELVESTAD'
for n, u in RA_NO.items():
    p, tach = PRECIOS_RA_NO[n]
    h = T.armar('no', 'bordo', MARCA, 'Låses opp så snart du legger det til portrettet ditt.', u).replace('%%TACHADO%%', usd(tach))
    h = re.sub(r'<html lang="[a-zA-Z-]+"', '<html lang="nb"', h, count=1)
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
    h = pares(h, [('IL RITRATTO DELL&rsquo;AMORE &middot; MARTA RICCI', 'KJÆRLIGHETENS PORTRETT &middot; MARTA ELVESTAD'), ('>Gira la ruota<', '>Snurr hjulet<'),
        ('Pagamento unico &middot; solo in questa schermata', 'Engangsbetaling &middot; bare på denne siden'), ('Sì, lo voglio', 'Ja, jeg vil ha det'),
        ('Addebitato sulla stessa carta, senza reinserire nulla', 'Fra det samme kortet, uten å skrive inn noe på nytt'),
        ("GANA + '% di sconto'", "GANA + ' % rabatt'"), ("', il valore più alto della ruota.'", "', den høyeste verdien på hjulet.'"), ("' Valido solo in questa schermata.'", "' Gjelder bare på denne siden.'")])
    h = re.sub(r'<html lang="[a-zA-Z-]+"', '<html lang="nb"', h, count=1)
    guardar(f'DS{n}', ruleta(chico(cuerpo(h, *DS_RA_NO[n])), GANA[n]))
# controles
for f in sorted(os.listdir(SAL)):
    h = open(f'{SAL}/{f}').read(); tx = re.sub(r'<style.*?</style>', '', h, flags=re.S)
    if f[0] == 'D':
        g = GANA[int(f[2])]; assert f'GANA = {g}' in h and f'MAX = {g}' in h and h.count('data-pp-accept') == 1 and tx.count('{price}') == 1, f
        assert f'var N = {f[2]}' in h, f
    else:
        assert 'TACHADO' not in h and tx.count('{price}') == 1, f
    vis = re.sub(r'<script.*?</script>|<[^>]+>', ' ', tx, flags=re.S)
    bad = re.findall(r'\b(?:the|your|wheel|Yes|Step|Sim|Não|obrigada|ruota|Sì|grazie|vos|tenés|querés|sumarlo|Esperá|Retrato del|você|celular|tela|roleta)\b', vis)
    assert not bad, (f, bad)
print('OK')
