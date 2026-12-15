# -*- coding: utf-8 -*-
"""Arma las 14 páginas de pospago polacas (8 de Vidas Pasadas + 6 de Retrato). Uso: python3 tsl_pl.py"""
import os, re, subprocess, json
import tsl_pospagos_todas as T
from tsl_textos_pl import *
T.UI['pl'] = UI_PL
H = os.path.expanduser('~/Desktop')
SAL = {'poprzednie-wcielenie': H+'/Vidas Pasadas/polaco/pospagos/paginas', 'portret-milosci': H+'/retrato-del-amor/polaco/pospagos'}
def usd(x): return ('US$ %.2f' % x).replace('.', ',')
JS = open(os.path.join(T.AQUI, 'pp_precio_chico.js')).read()
CSS_CH = '\n/*precio-chico*/\n' + ''.join(x.replace('\\n', '\n') for x in re.findall(r"^   '(.*?)'", JS, flags=re.M))
def chico(h):  # port de pp_precio_chico.js (precio chiquito abajo, botón grande)
    if '/*precio-chico*/' in h: return h
    h = h.replace('</style>', CSS_CH + '</style>', 1)
    m = re.search(r'\n?[ \t]*<div class="px">.*?</div>', h, flags=re.S); h = h.replace(m[0], '')
    px = m[0].strip().replace('class="px"', 'class="px low"')
    s = re.search(r'<p class="safe">.*?</p>', h, flags=re.S)
    h = h.replace(s[0], s[0] + '\n  ' + px)
    assert not re.search(r'class="yes"[^>]*>[^<]*\{price\}', h)
    return h
def guardar(slug, nom, h):
    for d in (SAL[slug], os.path.join(T.OUT, slug)):
        os.makedirs(d, exist_ok=True); open(f'{d}/{nom}.html', 'w').write(h)
    print(slug, nom, len(h))
for slug, t in TIENDAS_PL.items():
    for n, u in t['ups'].items():
        p, tach = PRECIOS[slug][n]
        h = T.armar(t['lang'], t['tema'], t['marca'], t['candado'], u).replace('%%TACHADO%%', usd(tach))
        guardar(slug, f'UP{n}', h)
def pares(h, ps):
    for a, b in ps:
        assert a in h, a
        h = h.replace(a, b)
    return h
def cuerpo(h, t1, tl, tn):
    h = re.sub(r'<h1>.*?</h1>', lambda m: f'<h1>{t1}</h1>', h, count=1)
    h = re.sub(r'<p class="lead">.*?</p>', lambda m: f'<p class="lead">{tl}</p>', h, count=1)
    h, k = re.subn(r'(<button class="no" data-pp-decline(?:="")?>).*?(</button>)', lambda m: m[1]+tn+m[2], h, count=1); assert k == 1
    return h
RES = [("', the highest value on the wheel.'", "', najwyższa wartość na kole.'"), ("' Valid only on this screen.'", "' Ważne tylko na tym ekranie.'"), ("GANA + '% off'", "'Zniżka ' + GANA + '%'")]
for n in DS_VP:
    h = open(H+f'/Vidas Pasadas/ingles/pospagos/paginas/DS{n}.html').read()
    h = pares(h, [('PAST <b>LIVES</b>', 'POPRZEDNIE <b>WCIELENIE</b>'), ('✓ Purchase', '✓ Zakup'), (' of 4</span>', ' z 4</span>'), ('>Spin the wheel<', '>Zakręć kołem<'),
        ('One payment · only on this screen', 'Płatność jednorazowa · tylko na tym ekranie'), ('Yes, I want it for {price}', 'Tak, biorę'),
        ('🔒 Charged to the same card, nothing to re-enter', '🔒 Z tej samej karty, bez ponownego podawania danych')] + RES)
    h = h.replace('Step ', 'Krok ')
    guardar('poprzednie-wcielenie', f'DS{n}', chico(cuerpo(h, *DS_VP[n])))
for n in DS_RA:
    h = open(H+f'/retrato-del-amor/italiano/pospagos/DS{n}.html').read()
    h = pares(h, [('IL RITRATTO DELL&rsquo;AMORE &middot; MARTA RICCI', 'PORTRET MIŁOŚCI &middot; MARTA RYBICKA'), ('>Gira la ruota<', '>Zakręć kołem<'),
        ('Pagamento unico &middot; solo in questa schermata', 'Płatność jednorazowa &middot; tylko na tym ekranie'), ('Sì, lo voglio', 'Tak, biorę'),
        ('Addebitato sulla stessa carta, senza reinserire nulla', 'Z tej samej karty, bez ponownego podawania danych'),
        ("GANA + '% di sconto'", "'Zniżka ' + GANA + '%'"), ("', il valore più alto della ruota.'", "', najwyższa wartość na kole.'"), ("' Valido solo in questa schermata.'", "' Ważne tylko na tym ekranie.'")])
    guardar('portret-milosci', f'DS{n}', chico(cuerpo(h, *DS_RA[n])))
# controles
for slug, d in SAL.items():
    for f in sorted(os.listdir(d)):
        if not f.endswith('.html'): continue
        h = open(f'{d}/{f}').read(); tx = re.sub(r'<style.*?</style>', '', h, flags=re.S)
        if f[0] == 'D': assert 'GANA = 50' in h and '>50%<' in h and h.count('data-pp-accept') == 1 and tx.count('{price}') == 1, f
        bad = re.findall(r'\b(?:the|your|wheel|Yes|Step|questa|ruota|grazie|tuo|Guardando|retrato|compra)\b', re.sub(r'<script.*?</script>|<[^>]+>', ' ', tx, flags=re.S))
        assert not bad and 'TACHADO' not in h, (f, bad)
txt = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', json.dumps(x, ensure_ascii=False))) for x in (VP_PL, RA_PL, DS_VP, DS_RA)]
open('/private/tmp/claude-501/s/378755704644/scratchpad/textos_pl.txt', 'w').write('\n\n'.join(txt)); print('OK')
