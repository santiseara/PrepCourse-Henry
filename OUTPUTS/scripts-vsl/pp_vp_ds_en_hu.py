# -*- coding: utf-8 -*-
"""Downsells (ruleta al 50 %) de Vidas Pasadas EN y HU (12/12/2026): traducción de las DS FR.
Uso: python3 pp_vp_ds_en_hu.py"""
import os, re
B = os.path.expanduser('~/Desktop/Vidas Pasadas')
SRC = B + '/frances/pospagos/paginas'
COMUN = {
 'en': [('VIES <b>ANTÉRIEURES</b>', 'PAST <b>LIVES</b>'), ('✓ Achat', '✓ Purchase'), (' sur 4</span>', ' of 4</span>'),
        ('Étape ', 'Step '), ('>Tourner la roue<', '>Spin the wheel<'),
        ('Un seul paiement · uniquement sur cet écran', 'One payment · only on this screen'),
        ('Oui, je le veux pour {price}', 'Yes, I want it for {price}'),
        ('🔒 Débité sur la même carte, sans rien ressaisir', '🔒 Charged to the same card, nothing to re-enter'),
        ("' % de réduction'", "'% off'"), ("', la valeur la plus haute de la roue.'", "', the highest value on the wheel.'"),
        ("' Valable uniquement sur cet écran.'", "' Valid only on this screen.'")],
 'hu': [('VIES <b>ANTÉRIEURES</b>', 'ELŐZŐ <b>ÉLETEK</b>'), ('✓ Achat', '✓ Vásárlás'), (' sur 4</span>', '/4</span>'),
        ('Étape ', 'Lépés '), ('>Tourner la roue<', '>Pörgesd meg a kereket<'),
        ('Un seul paiement · uniquement sur cet écran', 'Egyszeri fizetés · csak ezen a képernyőn'),
        ('Oui, je le veux pour {price}', 'Igen, kérem {price} áron'),
        ('🔒 Débité sur la même carte, sans rien ressaisir', '🔒 Ugyanarról a kártyáról, semmit nem kell újra megadni'),
        ("' % de réduction'", "'% kedvezmény'"), ("', la valeur la plus haute de la roue.'", "', a legnagyobb érték a keréken.'"),
        ("' Valable uniquement sur cet écran.'", "' Csak ezen a képernyőn érvényes.'")],
}
DS = {
 'en': {1: ('Wait. Don’t let money be the reason.',
            'Master Salim’s Notebook: twenty-one rituals with what you already have in your kitchen, each one with its day, its place in the house and the sign that it took. Spin the wheel once.',
            'No thanks, I’ll continue without the notebook'),
        2: ('One last chance, only on this screen.',
            'Your Family’s Account: the same twenty-four-hour work, done entirely for the person you choose, with their name and date of birth. Spin once.',
            'No thanks, I won’t close theirs'),
        3: ('Before you go on: one more spin.',
            'The Lineage Cut: what came down to your children and grandchildren, how it shows in them today and where it gets cut so it stops with you. Spin once.',
            'No thanks, I’ll continue without the cut'),
        4: ('Last spin, I promise.',
            'Ninety days with me close at hand: the day something strange happens, you write to me and I tell you if it’s your account moving or just coincidence. Spin once.',
            'No thanks, I’ll watch on my own')},
 'hu': {1: ('Várj. Ne a pénz legyen az oka.',
            'Salim mester füzete: huszonegy szertartás abból, ami már ott van a konyhádban, mindegyik a maga napjával, a helyével a házban és a jellel, hogy megfogant. Pörgesd meg egyszer a kereket.',
            'Köszönöm, nem kérem, továbbmegyek a füzet nélkül'),
        2: ('Egy utolsó esély, csak ezen a képernyőn.',
            'A Tieid Számlája: ugyanaz a huszonnégy órás munka, teljes egészében annak, akit te választasz, a nevével és a születési dátumával. Pörgesd meg egyszer.',
            'Köszönöm, nem kérem, az övét nem zárom le'),
        3: ('Mielőtt továbbmész: még egy pörgetés.',
            'A Vérvonal Elvágása: ami a gyerekeidre és az unokáidra szállt le, hogyan látszik rajtuk ma, és hol vágható el, hogy veled véget érjen. Pörgesd meg egyszer.',
            'Köszönöm, nem kérem, továbbmegyek az elvágás nélkül'),
        4: ('Utolsó pörgetés, ígérem.',
            'Kilencven nap, velem kéznél: amikor valami furcsa történik, írsz nekem, és megmondom, hogy a számlád mozdul, vagy csak véletlen. Pörgesd meg egyszer.',
            'Köszönöm, nem kérem, majd figyelek egyedül')},
}
for lang, carpeta in (('en', 'ingles'), ('hu', 'hungaro')):
    for n in range(1, 5):
        h = open(f'{SRC}/DS{n}.html').read()
        lead = re.search(r'<p class="lead">(.*?)</p>', h).group(1)
        h1 = re.search(r'<h1>(.*?)</h1>', h).group(1)
        no = re.search(r'data-pp-decline="">(.*?)</button>', h).group(1)
        t1, tl, tn = DS[lang][n]
        h = h.replace(f'<h1>{h1}</h1>', f'<h1>{t1}</h1>').replace(f'<p class="lead">{lead}</p>', f'<p class="lead">{tl}</p>')
        h = h.replace(f'data-pp-decline="">{no}</button>', f'data-pp-decline="">{tn}</button>')
        for a, b in COMUN[lang]:
            assert a in h, (lang, n, a); h = h.replace(a, b)
        if lang == 'hu': h = re.sub(r'🎁 (\d)/4', r'🎁 \1/4', h)
        assert 'GANA = 50' in h and '>50%<' in h and h.count('data-pp-accept') == 1
        bad = [w for w in ('Étape', 'merci', 'roue', 'écran', 'Oui') if w in re.sub(r'<style.*?</style>', '', h, flags=re.S)]
        assert not bad, (lang, n, bad)
        open(f'{B}/{carpeta}/pospagos/paginas/DS{n}.html', 'w').write(h); print(lang, n, len(h))
