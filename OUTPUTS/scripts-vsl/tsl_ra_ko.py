# -*- coding: utf-8 -*-
"""Arma las 8 páginas de pospago de 사랑의 초상화 (ko-KR, 27/12/2026). Uso: python3 tsl_ra_ko.py
Igual que tsl_ra_ja.py: UP1-4 con tsl_pospagos_todas.armar (tema bordo); DS1-3 desde los DS italianos, DS4 desde el DS3.
Ruleta = descuento real en US$ de la tabla internacional: 40 / 40 / 28 / 50 %, y el gajo ganador es el más alto.
Propio del coreano: fuentes Noto Serif/Sans KR, lang="ko" en el contenedor y word-break:keep-all (corta sólo por espacios)."""
import os, re
import tsl_pospagos_todas as T
from tsl_textos_ra_ko import *
T.UI["ko"] = UI_KO
D = os.path.expanduser('~/Desktop/retrato-del-amor'); SAL = D + '/coreano/pospagos/paginas'
src = open(os.path.join(T.AQUI, 'tsl_pl.py')).read()
exec(src[src.index('JS = open'):src.index('def guardar')]); exec(src[src.index('def pares'):src.index('RES = ')])
def usd(x): return 'US$%.2f' % x
CSS_KO = """
/*coreano*/
#tsl,#emp,#tsl-intro{word-break:keep-all;overflow-wrap:anywhere;line-break:strict}
#tsl .cab small,#tsl .campo small,#tsl .eyebrow{letter-spacing:.03em}
#emp{overflow-x:clip}
#tsl .h1{font-size:28px}
#tsl .relato p,#tsl .bajada,#tsl .cierre .frase,#tsl .cita,#tsl .btn,#tsl .linea small,#emp h1,#emp p.lead,#emp .res{text-wrap:balance}
#tsl .texto p,#tsl .abre p,#tsl .pd{text-wrap:pretty}
"""
def coreano(h):
    h = h.replace('family=Playfair+Display:', 'family=Noto+Serif+KR:').replace('family=Poppins:', 'family=Noto+Sans+KR:')
    h = h.replace("'Playfair Display',Georgia,serif", "'Noto Serif KR','AppleMyungjo','Batang',serif").replace("'Playfair Display',serif", "'Noto Serif KR','AppleMyungjo','Batang',serif")
    h = h.replace('font-family="Poppins,sans-serif"', 'font-family="\'Noto Sans KR\',sans-serif"')
    h = re.sub(r'\bPoppins,', "'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',", h)
    h = re.sub(r'(?<=[’”])(?=[가-힣])', '\u2060', h)  # que no corte entre la comilla de cierre y la partícula (리딩’ / 도)
    i = h.rindex('</style>'); h = h[:i] + CSS_KO + h[i:]
    h, k = re.subn(r'<div id="(tsl-intro|tsl|emp)"', r'<div lang="ko" id="\1"', h); assert k in (1, 2), k
    h = re.sub(r'<html lang="[a-zA-Z-]+"', '<html lang="ko"', h, count=1)
    assert 'Poppins' not in h and 'Playfair' not in h
    return h
def guardar(nom, h):
    h = coreano(h); os.makedirs(SAL, exist_ok=True); open(f'{SAL}/{nom}.html', 'w').write(h); print(nom, len(h))
MARCA = '&#10022; 사랑의 초상화 &middot; 강마리'
for n, u in RA_KO.items():
    p, tach = PRECIOS_RA_KO[n]
    h = T.armar("ko", 'bordo', MARCA, '초상화에 추가하면 바로 볼 수 있어요.', u).replace('%%TACHADO%%', usd(tach))
    h = pares(h, [(f'{u["mark"]}</span>.</p>', f'{u["mark"]}</span>{u["fin"]} 좋겠어요.</p>')])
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
    h = pares(h, [('IL RITRATTO DELL&rsquo;AMORE &middot; MARTA RICCI', '사랑의 초상화 &middot; 강마리'), ('>Gira la ruota<', '>룰렛 돌리기<'),
        ('Pagamento unico &middot; solo in questa schermata', '한 번만 결제 &middot; 이 화면에서만 드리는 제안'), ('Sì, lo voglio', '네, 받을래요'),
        ('Addebitato sulla stessa carta, senza reinserire nulla', '같은 카드로 결제돼요. 다시 입력하지 않아도 돼요'),
        ("GANA + '% di sconto'", "GANA + '% 할인'"), ("', il valore più alto della ruota.'", "', 룰렛에서 가장 큰 숫자예요.'"), ("' Valido solo in questa schermata.'", "' 이 화면에서만 쓸 수 있어요.'")])
    guardar(f'DS{n}', ruleta(chico(cuerpo(h, *DS_RA_KO[n])), GANA[n]))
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
        assert 'TACHADO' not in h and tx.count('{price}') == 1 and 'US$%.2f' % PRECIOS_RA_KO[int(f[2])][1] in tx, f
    # idioma sobrante: en el texto visible sólo puede quedar latino permitido
    textos_js = ' '.join(re.findall(r"'([^'\n]*[^\x00-\x7f][^'\n]*)'", ' '.join(script(h)))) + ' '.join(re.findall(r'frases=\[(.*?)\]', h))
    vis = re.sub(r'<script.*?</script>', ' ', tx, flags=re.S); vis = re.sub(r'<[^>]+>', '', vis) + textos_js
    lat = set(re.findall(r'[A-Za-zÀ-ɏ]+', re.sub(r'&[#\w]+;|\{[\w-]+\}|US\$', ' ', vis)))
    assert not lat - {'ChatGPT', 'Gemini', 'PDF'}, (f, lat)
    assert '|' not in vis and not re.search(r'[぀-ヿ㐀-鿿、。]', vis), (f, re.findall(r'.{0,8}[぀-ヿ㐀-鿿、。].{0,8}', vis))
    assert '"' not in re.sub(r'frases=.*', '', vis.replace(textos_js, '')) and '  ' not in re.sub(r'\s*\n\s*', '\n', vis.replace(textos_js, '')).strip(), f
print('OK')
