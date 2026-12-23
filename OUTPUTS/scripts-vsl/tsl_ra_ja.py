# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago de 愛の肖像画 (ja-JP, 23/12/2026). Uso: python3 tsl_ra_ja.py
Igual que tsl_ra_fi.py: UP1-4 con tsl_pospagos_todas.armar (tema bordo); DS1-3 desde los DS italianos, DS4 desde el DS3.
Ruleta = descuento real en US$ de la tabla internacional: 40 / 40 / 28 / 50 %, y el gajo ganador es el más alto.
Propio del japonés: fuentes Noto Serif/Sans JP, lang="ja" en el contenedor (la página es un fragmento sin <html>) y cortes de línea por frase."""
import os, re
import tsl_pospagos_todas as T
from tsl_textos_ra_ja import *
T.UI["ja"] = UI_JA
D = os.path.expanduser('~/Desktop/retrato-del-amor'); SAL = D + '/japones/pospagos/paginas'
src = open(os.path.join(T.AQUI, 'tsl_pl.py')).read()
exec(src[src.index('JS = open'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def usd(x): return 'US$%.2f' % x
CSS_JA = """
/*japones*/
#tsl,#emp,#tsl-intro{line-break:strict;word-break:normal;word-break:auto-phrase;overflow-wrap:anywhere}
#tsl .relato p,#tsl .h1,#tsl .cab b,#tsl .linea div,#tsl .cita,#tsl .btn,#tsl .eyebrow,#tsl .cierre .frase,#emp h1,#emp .yes,#emp .spin{word-break:keep-all;overflow-wrap:anywhere}
#tsl .cab small,#tsl .campo small{letter-spacing:.06em}
#tsl .eyebrow{letter-spacing:.06em}
#tsl .h1{font-size:28px}
#tsl .bajada,#tsl .cierre .frase,#emp p.lead{text-wrap:balance}
"""
def japones(h):
    h = h.replace('family=Playfair+Display:', 'family=Noto+Serif+JP:').replace('family=Poppins:', 'family=Noto+Sans+JP:')
    h = h.replace("'Playfair Display',Georgia,serif", "'Noto Serif JP','Hiragino Mincho ProN','Yu Mincho',serif").replace("'Playfair Display',serif", "'Noto Serif JP','Hiragino Mincho ProN','Yu Mincho',serif")
    h = h.replace('font-family="Poppins,sans-serif"', 'font-family="\'Noto Sans JP\',sans-serif"')
    h = re.sub(r'\bPoppins,', "'Noto Sans JP','Hiragino Sans','Yu Gothic',", h)
    i = h.rindex('</style>'); h = h[:i] + CSS_JA + h[i:]
    h, k = re.subn(r'<div id="(tsl-intro|tsl|emp)"', r'<div lang="ja" id="\1"', h); assert k in (1, 2), k
    h = re.sub(r'<html lang="[a-zA-Z-]+"', '<html lang="ja"', h, count=1)
    assert 'Poppins' not in h and 'Playfair' not in h
    return h
def guardar(nom, h):
    h = japones(h); os.makedirs(SAL, exist_ok=True); open(f'{SAL}/{nom}.html', 'w').write(h); print(nom, len(h))
MARCA = '&#10022; 愛の肖像画 &middot; 川瀬まり'
for n, u in RA_JA.items():
    p, tach = PRECIOS_RA_JA[n]
    h = T.armar("ja", 'bordo', MARCA, '肖像画に加えると、すぐに見られます。', u).replace('%%TACHADO%%', usd(tach))
    h = pares(h, [(UI_JA['cierre'] + ' <span class="mark">', UI_JA['cierre'] + '<span class="mark">'), (f'{u["mark"]}</span>.</p>', f'{u["mark"]}</span>を。</p>'), ('<b>追伸</b> — ', '<b>追伸</b>　')])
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
    h = pares(h, [('IL RITRATTO DELL&rsquo;AMORE &middot; MARTA RICCI', '愛の肖像画 &middot; 川瀬まり'), ('>Gira la ruota<', '>ルーレットを回す<'),
        ('Pagamento unico &middot; solo in questa schermata', '1回払い &middot; この画面だけのご案内'), ('Sì, lo voglio', 'はい、<wbr>受け取ります'),
        ('Addebitato sulla stessa carta, senza reinserire nulla', '同じカードに請求されます。再入力は不要です'),
        ("GANA + '% di sconto'", "GANA + '%オフ'"), ("', il valore più alto della ruota.'", "'。ルーレットでいちばん大きな数字です。'"), ("' Valido solo in questa schermata.'", "'この画面でだけ有効です。'")])
    guardar(f'DS{n}', ruleta(chico(cuerpo(h, *DS_RA_JA[n])), GANA[n]))
# controles
def script(h): return re.findall(r'<script>(.*?)</script>', h, flags=re.S)
assert len(os.listdir(SAL)) == 8, os.listdir(SAL)
for f in sorted(os.listdir(SAL)):
    h = open(f'{SAL}/{f}').read(); tx = re.sub(r'<style.*?</style>', '', h, flags=re.S)
    fi = open(f'{D}/finlandes/pospagos/paginas/{f}').read()
    # mismo JS (salvo textos), mismos ids y mismos botones que la versión finlandesa
    a, b = [[re.sub(r"'[^'\n]*'", "''", re.sub(r'frases=\[.*?\]', '', s)) for s in script(x)] for x in (h, fi)]
    assert a == b, ('JS distinto', f)
    for pat in (r' id="([^"]+)"', r'(data-pp-(?:accept|decline))'): assert re.findall(pat, tx) == re.findall(pat, re.sub(r'<style.*?</style>', '', fi, flags=re.S)), (f, pat)
    if f[0] == 'D':
        g = GANA[int(f[2])]; assert f'GANA = {g}' in h and f'MAX = {g}' in h and h.count('data-pp-accept') == 1 and tx.count('{price}') == 1, f
        assert f'var N = {f[2]}' in h, f
    else:
        assert 'TACHADO' not in h and tx.count('{price}') == 1 and 'US$%.2f' % PRECIOS_RA_JA[int(f[2])][1] in tx, f
    # idioma sobrante: en el texto visible sólo puede quedar latino permitido
    textos_js = ' '.join(re.findall(r"'([^'\n]*[^\x00-\x7f][^'\n]*)'", ' '.join(script(h)))) + ' '.join(re.findall(r'frases=\[(.*?)\]', h))
    vis = re.sub(r'<script.*?</script>', ' ', tx, flags=re.S); vis = re.sub(r'<[^>]+>', '', vis) + textos_js
    lat = set(re.findall(r'[A-Za-zÀ-ɏ]+', re.sub(r'&[#\w]+;|\{[\w-]+\}|US\$', ' ', vis)))
    assert not lat - {'ChatGPT', 'Gemini', 'PDF'}, (f, lat)
    assert '|' not in vis, f
    assert not re.search(r'[぀-ヿ一-鿿] +[぀-ヿ一-鿿]', vis), (f, re.search(r'.{8}[぀-ヿ一-鿿] +[぀-ヿ一-鿿].{8}', vis))
print('OK')
