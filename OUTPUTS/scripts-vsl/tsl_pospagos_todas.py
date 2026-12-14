# -*- coding: utf-8 -*-
"""TSL de los upsells de 7 tiendas (12/12/2026), con la estructura de Retrato AR (WIKI/tsl-pospago.md).
Mismos productos que ya tenía cada tienda; se reemplaza el VSL por texto. El tachado (valor normal) se
toma en vivo de la página vieja al pegar (marcador %%TACHADO%%), así no se desincroniza.
Salida: OUTPUTS/scripts-vsl/tsl_todas/<tienda>/UPn.html
Uso: python3 tsl_pospagos_todas.py
"""
import os, json, re
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, 'tsl_todas')
src = open(os.path.join(AQUI, 'tsl_retrato_ar.py')).read()
CSS_AR = src.split('CSS = r"""')[1].split('"""')[0]
HTML_AR = src.split('HTML = r"""')[1].split('"""')[0]

# ---------- paletas ----------
CLAVES = ['#1c060d', '#2e0c17', '#3a0a17', '#5a1426', '#b08f8a', '#d4a64a', '#e3c3bd', '#e9c77b', '#f08aa4',
          '#f6dfa5', '#fff3e6', 'rgba(0,0,0,.6)', 'rgba(212,166,74,.55)', 'rgba(233,199,123,.13)',
          'rgba(233,199,123,.15)', 'rgba(233,199,123,.22)', 'rgba(240,138,164,.22)']
TEMAS = {
 'bordo': None,
 'claro': ['#ffffff', '#f6f7f9', '#ffffff', '#fdeceb', '#6b717d', '#c42824', '#3d424d', '#e2312d', '#e2312d',
           '#ef5350', '#111318', 'rgba(17,19,24,.12)', 'rgba(226,49,45,.40)', 'rgba(226,49,45,.09)',
           'rgba(226,49,45,.15)', '#e3e5ea', 'rgba(226,49,45,.14)'],
 'teal':  ['#0d1d22', '#13252b', '#06262b', '#174047', '#8fb0ab', '#5fe3c8', '#b9d4d0', '#5fe3c8', '#ff6b4a',
           '#9ff0de', '#ffffff', 'rgba(0,0,0,.6)', 'rgba(95,227,200,.40)', 'rgba(95,227,200,.12)',
           'rgba(95,227,200,.15)', 'rgba(159,240,222,.18)', 'rgba(255,107,74,.22)'],
}
FUENTE_AR = 'family=Playfair+Display:wght@600;700;800&family=Poppins:wght@400;500;600;700'
def css(tema):
    c = CSS_AR
    if TEMAS[tema]:
        for a, b in zip(CLAVES, TEMAS[tema]):
            assert a in c, a
            c = c.replace(a, b)
    if tema == 'claro':
        c = c.replace(FUENTE_AR, 'family=Urbanist:wght@500;600;700;800;900&family=Poppins:wght@400;500;600;700')
        c = c.replace("--titulo:'Playfair Display',Georgia,serif", "--titulo:'Urbanist',system-ui,sans-serif")
    if tema == 'teal':
        c = c.replace(FUENTE_AR, 'family=Poppins:wght@400;500;600;700;800')
        c = c.replace("--titulo:'Playfair Display',Georgia,serif", "--titulo:'Poppins',system-ui,sans-serif")
    return c

# ---------- textos fijos por idioma ----------
UI = {
 'ar': dict(eyebrow='Esperá &middot; todavía no cierres', cierre='Si te quedás con una sola cosa extra, que sea',
            pd='P. D.', h1='Si te llevás algo más,<br>que sea <em>esto</em>.',
            legal='Precio: {price} (valor normal %%TACHADO%%). Pago único, se cobra en la misma tarjeta de tu compra.<br>Al tocar el botón aceptás los Términos y Condiciones, incluido el cobro del monto indicado en esta pantalla por esta oferta adicional.'),
 'neutro': dict(eyebrow='Espera &middot; todavía no cierres', cierre='Si te quedas con una sola cosa extra, que sea',
            pd='P. D.', h1='Si te llevas algo más,<br>que sea <em>esto</em>.',
            legal='Precio: {price} (valor normal %%TACHADO%%). Pago único, se cobra en la misma tarjeta de tu compra.<br>Al tocar el botón aceptas los Términos y Condiciones, incluido el cobro del monto indicado en esta pantalla por esta oferta adicional.'),
 'fr': dict(eyebrow='Attends &middot; ne ferme pas encore', cierre='Si tu ne prends qu’une seule chose en plus, que ce soit',
            pd='P.-S.', h1='Si tu prends une chose de plus,<br>que ce soit <em>celle-ci</em>.',
            legal='Prix : {price} (valeur normale %%TACHADO%%). Paiement unique, prélevé sur la même carte que ton achat.<br>En touchant le bouton, tu acceptes les Conditions générales, y compris le prélèvement du montant indiqué sur cet écran pour cette offre supplémentaire.'),
 'it': dict(eyebrow='Aspetta &middot; non chiudere ancora', cierre='Se prendi una sola cosa in più, che sia',
            pd='P.S.', h1='Se prendi ancora qualcosa,<br>che sia <em>questo</em>.',
            legal='Prezzo: {price} (valore normale %%TACHADO%%). Pagamento unico, addebitato sulla stessa carta del tuo acquisto.<br>Toccando il pulsante accetti i Termini e Condizioni, incluso l’addebito dell’importo indicato in questa schermata per questa offerta aggiuntiva.'),
 'en': dict(eyebrow='Wait &middot; don’t close this yet', cierre='If you take just one more thing, make it',
            pd='P.S.', h1='If you take one more thing,<br>make it <em>this</em>.',
            legal='Price: {price} (regular value %%TACHADO%%). One-time payment, charged to the same card as your purchase.<br>By tapping the button you accept the Terms and Conditions, including the charge of the amount shown on this screen for this additional offer.'),
 'hu': dict(eyebrow='Várj &middot; még ne zárd be', cierre='Ha csak egyetlen dolgot viszel még, az legyen',
            pd='U.i.', h1='Ha még valamit viszel,<br><em>ez</em> legyen az.',
            legal='Ár: {price} (normál ár: %%TACHADO%%). Egyszeri fizetés, ugyanarról a kártyáról, amellyel vásároltál.<br>A gombra koppintva elfogadod az Általános Szerződési Feltételeket, beleértve az ezen a képernyőn feltüntetett összeg terhelését ezért a kiegészítő ajánlatért.'),
}

def P(*xs): return ''.join('<p>%s</p>' % x for x in xs)
def linea(*xs): return ''.join('<div><i></i>%s<small>%s</small></div>' % x for x in xs)
def campos(*xs): return '\n    '.join('<div class="campo"><small>%s</small><span>%s</span></div>' % x for x in xs)
def incluye(*xs): return ''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in xs)
O = lambda t: '<span class="oculto">%s</span>' % t

def armar(lang, tema, marca, candado, u):
    h = HTML_AR
    ui = UI[lang]
    h = h.replace('&#10022; RETRATO DEL AMOR &middot; MARTA R&Iacute;OS', marca)
    h = h.replace('Esperá &middot; todavía no cierres', ui['eyebrow'])
    h = h.replace('Si te quedás con una sola cosa extra, que sea', ui['cierre'])
    h = h.replace('&#128274; Se desbloquea al sumarlo a tu retrato.', '&#128274; ' + candado)
    h = h.replace('<b>P. D.</b>', '<b>%s</b>' % ui['pd'])
    h = re.sub(r'<p class="legal">.*?</p>', '<p class="legal">%s</p>' % ui['legal'].replace('%%', '%%%%'), h, flags=re.S)
    d = dict(u)
    d.setdefault('h1', ui['h1'])
    d['frases'] = json.dumps(u['frases'], ensure_ascii=False)
    d.setdefault('tachado', '')
    out = css(tema) + (h % d)
    assert out.count('data-pp-accept') == 2 and out.count('data-pp-decline') == 1 and out.count('{price}') == 1
    assert out.count('%%TACHADO%%') == 1, 'falta el tachado'
    return out

from tsl_textos import TIENDAS  # los textos van aparte para que este archivo quede corto

if __name__ == '__main__':
    for slug, t in TIENDAS.items():
        os.makedirs(os.path.join(OUT, slug), exist_ok=True)
        for n, u in t['ups'].items():
            html = armar(t['lang'], t['tema'], t['marca'], t['candado'], u)
            open(os.path.join(OUT, slug, f'UP{n}.html'), 'w').write(html)
            print(slug, f'UP{n}', len(html))
