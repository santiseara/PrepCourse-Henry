# -*- coding: utf-8 -*-
"""Entregables de los pospagos de Rakkauden muotokuva (FI, 22/12/2026): versión finesa de pp_ra_pdfs_no.py.
UP1 Uudenvuoden rakkausrituaali · UP2 Martan henkilökohtainen avustaja · UP3 Kaksoisliekkisi 7 merkkiä.
Uso: python3 pp_ra_pdfs_fi.py carpeta_salida/
"""
import html, os, re, subprocess, sys, tempfile, importlib.util

def e(s): return html.escape(s)
_sp = importlib.util.spec_from_file_location('cs', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pp_ra_pdfs_cs.py'))
_cs = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_cs)
CSS = _cs.CSS

def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html lang="fi"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Tämä aineisto on tarkoitettu henkiseksi tueksi ja oman pohdinnan avuksi. Se ei korvaa lääkärin tai psykologin apua eikä takaa mitään tulosta. Rakkauden muotokuva · Martta Jokinen.</p>
</body></html>"""

# ───────────────────────── UP1 · UUDENVUODEN RAKKAUSRITUAALI ─────────────────────────
DESEOS = [
 ('Tammikuu', 'Alkakoon tämä vuosi lempeästi: päästän irti siitä, mikä sattui, ja teen tilaa uudelle.'),
 ('Helmikuu', 'Löytäköön sydämeni rohkeuden avautua uudelleen, ilman pelkoa.'),
 ('Maaliskuu', 'Tulkoon elämääni hyviä ihmisiä, joilla on puhdas sydän.'),
 ('Huhtikuu', 'Tunnistakoon katseeni minulle tarkoitetun miehen heti, kun näen hänet.'),
 ('Toukokuu', 'Kohdatkaamme oikeassa paikassa, oikeaan aikaan.'),
 ('Kesäkuu', 'Löytäköön hän rohkeuden tulla lähemmäs ja näyttää, kuka hän todella on.'),
 ('Heinäkuu', 'Kasvakoon se, minkä yhdessä aloitamme, rauhassa ja vilpittömästi.'),
 ('Elokuu', 'Olkoon välillämme hellyyttä, naurua ja kunnioitusta.'),
 ('Syyskuu', 'Ottakoot perheeni ja ystäväni hänet ilolla vastaan.'),
 ('Lokakuu', 'Osatkaamme pitää toisistamme huolta myös raskaina päivinä.'),
 ('Marraskuu', 'Rakastakoon sydämeni minua itseäni yhtä paljon kuin toivon tulevani rakastetuksi.'),
 ('Joulukuu', 'Saakoon seuraava uudenvuodenaatto löytää minut hänen sylistään.'),
]
# uudetkuut 2027 Suomen aikaa (= Praha/Oslo + 1 h koko vuoden)
LUNAS = [
 ('Torstai 7. tammikuuta', '22.24', 'Siemenrituaali', 'Kirjoita lapulle yksi ainoa sana, joka kuvaa rakkautta, jonka haluat elää tänä vuonna. Taita lappu neljään osaan ja työnnä se kotisi kukkaruukun multaan. Aina kun kastelet kasvia, ajattele sitä sanaa.'),
 ('Lauantai 6. helmikuuta', '17.56', 'Peilirituaali', 'Sytytä valkoinen kynttilä peilin eteen. Katso itseäsi silmiin ja toista kolme kertaa: ”Ansaitsen rakkauden, joka valitsee minut joka päivä.” Sammuta sitten kynttilä.'),
 ('Maanantai 8. maaliskuuta', '11.30', 'Hunajarituaali', 'Laita teelusikallinen hunajaa lautaselle ja aseta se muotokuvasi viereen. Kasta sormenpääsi hunajaan, kosketa huuliasi ja sano: ”Vetäkööt sanani puoleensa lempeyttä.” Jätä lautanen iltaan asti ja huuhtele hunaja sitten pois juoksevalla vedellä.'),
 ('Keskiviikko 7. huhtikuuta', '2.51', 'Ovirituaali', 'Avaa ulko-ovi, seiso kynnyksellä ja sano hiljaa: ”Tämä ovi on avoinna rakkaudelle, joka on matkalla luokseni ja pitää minusta huolta.” Lakaise kolme kertaa sisältä ulospäin ja sulje ovi.'),
 ('Torstai 6. toukokuuta', '13.58', 'Kolmen ruusun rituaali', 'Osta kolme ruusua: yksi sinulle, yksi hänelle ja yksi teidän kohtaamisellenne. Laita ne yhdessä maljakkoon, jossa on vettä ja hyppysellinen sokeria. Kun ne ovat kuivuneet, ota kustakin talteen yksi terälehti ja laita ne kirjeeseesi universumille.'),
 ('Perjantai 4. kesäkuuta', '22.40', 'Nimirituaali', 'Kirjoita koko nimesi vaaleanpunaiselle paperille ja sen alle: ”ja rakkaus, joka on tarkoitettu minulle”. Pidä sitä tyynysi alla yhden yön ja laita se aamulla kirjeesi viereen.'),
 ('Sunnuntai 4. heinäkuuta', '6.02', 'Pikakylpy', 'Laita kourallinen karkeaa suolaa ja muutama ruusun terälehti ämpärilliseen haaleaa vettä. Kaada se suihkun jälkeen yllesi kaulasta alaspäin ja sano: ”Päästän kylmyyden pois, otan lämmön vastaan.”'),
 ('Maanantai 2. elokuuta', '13.05', 'Tuoksurituaali', 'Tiputa pisara hajuvettäsi sammutettuun punaiseen kynttilään, kauas sydänlangasta, ja odota, että se kuivuu. Sytytä sitten kynttilä viideksi minuutiksi ja katso muotokuvaasi. Ajattele, mitä haluat tuntea, kun hän halaa sinua.'),
 ('Torstai 30. syyskuuta', '5.36', 'Paluu kirjeen luo', 'Ota esiin kirjeesi universumille, lue se ääneen ja lisää yksi lause siitä, mitä viime kuukaudet ovat opettaneet sinulle. Laita se sitten takaisin paikalleen.'),
 ('Perjantai 29. lokakuuta', '16.36', 'Punaisen nauhan rituaali', 'Sido ohut punainen nauha vasempaan ranteeseesi kolmella solmulla. Sano jokaisen solmun kohdalla yksi toive: ”että hän tulee”, ”että hän jää”, ”että se on tervettä rakkautta”. Pidä nauhaa, kunnes se katkeaa itsestään.'),
 ('Sunnuntai 28. marraskuuta', '5.24', 'Kiitollisuusrituaali', 'Kirjoita ylös kymmenen hyvää asiaa, jotka ovat tapahtuneet sinulle tänä vuonna, pienimmätkin. Kiitollisuus avaa useampia ovia kuin rukous.'),
 ('Maanantai 27. joulukuuta', '22.13', 'Päätösrituaali', 'Kerää kaikki vuoden aikana kirjoittamasi laput, paitsi kirjettäsi, ja polta ne varovasti tulenkestävässä astiassa. Kiitä, ja valmistaudu seuraavaan uudenvuodenaattoon.'),
]
LUNA_EXTRA = ('Tiistai 31. elokuuta', '20.41', 'Elokuussa on kaksi uuttakuuta. Toinen on kuun lahja: toista se rituaali, josta pidit tänä vuonna eniten.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    assert len(LUNAS) == 12 and len(DESEOS) == 12
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · klo {h}</b> (Suomen aikaa)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">RAKKAUDEN MUOTOKUVA · MARTTA JOKINEN</div><h1>Uudenvuoden<br>rakkaus-<br>rituaali</h1>
<p>Joulukuun kolmannenkymmenennen päivän puhdistus, keskiyön rituaali, kirjeesi universumille ja vuoden 2027 kaksitoista uuttakuuta, askel askeleelta.</p>
<div class="firma">Rakkaudella, Martta</div></div>

<div class="page"><h2>Ennen kuin aloitat, kultaseni</h2>
<p>Opin tämän rituaalin isoäidiltäni, ja teen sen joka vuosi 31. joulukuuta. Uudenvuodenyön keskiyö on kuin portti: muutaman minuutin ajan vanha lähtee ja uusi tulee sisään. Se, mitä teet niinä minuutteina, jättää jälkensä koko alkavaan vuoteen.</p>
<p>Tee se rauhassa, uskoen ja oikeassa järjestyksessä. Jokaisella askeleella on oma hetkensä ja tarkoituksensa. Sen ei tarvitse olla täydellinen: tärkeintä on, että se on sinun.</p>
<div class="box gold"><h3 style="margin-top:0">Tätä tarvitset</h3><ul>
<li>Vaaleanpunainen (tai punainen) kynttilä ja valkoinen kynttilä.</li>
<li>Kolmen punaisen tai vaaleanpunaisen ruusun terälehdet.</li>
<li>Kolme ruokalusikallista karkeaa suolaa ja yksi ruokalusikallinen hunajaa.</li>
<li>Kaksitoista viinirypälettä.</li>
<li>Valkoista paperia, kynä (mieluiten punainen) ja kirjekuori.</li>
<li>Lautanen tai kulho, joka kestää kuumuutta.</li>
<li>Muotokuvasi: tulostettuna tai avoinna puhelimessasi.</li>
<li>Jotain uutta vaaleanpunaista tai punaista (vaikkapa alusvaatteet) ja jotain valkoista siksi illaksi.</li>
</ul></div>
<p class="warn">Turvallisuus ensin: älä koskaan jätä palavaa kynttilää ilman valvontaa, pidä se kaukana verhoista ja lasten ulottumattomissa, ja polta paperit aina sopivassa astiassa, vettä käden ulottuvilla.</p></div>

<div class="page"><h2>Ensimmäinen askel · Joulukuun kolmannenkymmenennen puhdistus</h2>
<p>Kylpy, jossa on ruusuja ja suolaa. 30. joulukuuta illalla huuhdot yltäsi kaiken, mitä vanha vuosi jätti: suhteen, jota et ole päättänyt, pettymyksen, joka yhä sattuu, ovet, jotka olet jättänyt raolleen.</p>
<h3>Näin valmistat sen</h3><ol>
<li>Lämmitä kaksi litraa vettä, mutta älä anna sen kiehua, ja kaada se ämpäriin tai isoon kannuun.</li>
<li>Lisää kolme ruokalusikallista karkeaa suolaa ja sekoita myötäpäivään.</li>
<li>Lisää kolmen ruusun terälehdet ja lusikallinen hunajaa. Anna seistä kymmenen minuuttia.</li>
<li>Käy suihkussa niin kuin tavallisesti. Lopuksi, kun vesi on miellyttävän haaleaa, kaada se hitaasti yllesi kaulasta alaspäin.</li>
<li>Kun vesi valuu, sano:</li></ol>
<div class="dec">”Vesi, joka puhdistaa, suola, joka suojaa, ruusu, joka avaa. Päästän irti siitä, mikä sattui, ja pidän sen, mitä se opetti minulle. Olen valmis rakkauteen, joka on matkalla luokseni ja pitää minusta huolta.”</div>
<ol start="6"><li>Älä huuhtele itseäsi enää sen jälkeen. Kuivaa itsesi puhtaalla pyyhkeellä kevyesti taputellen, älä hankaa.</li>
<li>Kerää jäljelle jääneet terälehdet ja laita ne kukkaruukun multaan tai puutarhaan.</li>
<li>Mene nukkumaan puhtaissa yövaatteissa, mieluiten vaaleissa.</li></ol></div>

<div class="page"><h2>Toinen askel · Keskiyön rituaali</h2>
<p><b>Mitä puet yllesi:</b> uuden vaaleanpunaisen tai punaisen vaatteen, koska se väri avaa tien rakkaudelle, ja sen päälle jotain valkoista, koska valkoinen tarkoittaa rauhaa ja uutta alkua. Älä pukeudu mustaan sinä iltana.</p>
<div class="paso"><div class="h">23.30</div><div>Laita valmiiksi rauhallinen nurkkaus: tulenkestävä astia, vaaleanpunainen kynttilä, muotokuvasi kynttilän viereen, kaksitoista viinirypälettä, paperia ja kynä.</div></div>
<div class="paso"><div class="h">23.40</div><div><b>Paperi, jolle kirjoitat, minkä on aika mennä.</b> Kirjoita ylös kaikki, mitä et halua ottaa mukaasi uuteen vuoteen: nimet, pelot, kovat sanat, joita olet sanonut itsellesi. Ilman sensuuria. Taita paperi kahdesti.</div></div>
<div class="paso"><div class="h">23.47</div><div><b>Valo, joka näyttää hänelle tien sinun luoksesi.</b> Sytytä vaaleanpunainen kynttilä, katso muotokuvaasi ja sano:</div></div>
<div class="dec">”Valo, joka loistat, näytä hänelle tie. Löytäköön minulle tarkoitettu mies minut oikeaan aikaan ja kauneimmalla tavalla.”</div>
<div class="paso"><div class="h">Keskiyö</div><div><b>12 toivetta ja 12 viinirypälettä.</b> Tämän tavan sain isoäidiltäni. Jokaisella keskiyön kellonlyönnillä, tai jokaisella lähtölaskennan sekunnilla, syöt yhden rypäleen ja sanot sen kuukauden toiveen. Seuraavalla sivulla on kaksitoista toivetta, yksi joka kuukaudelle, jotta rakkaus tulee oikeaan aikaan. Voit käyttää minun toiveitani tai kirjoittaa omasi.</div></div>
<div class="paso"><div class="h">00.05</div><div><b>Polta paperi.</b> Sytytä se kynttilän liekistä ja anna sen palaa astiassa kokonaan loppuun. Kun se palaa, sano: ”Mikä oli, se oli. Kiitos siitä, mitä se opetti minulle.”</div></div>
<div class="paso"><div class="h">Tuhka</div><div>Kun se on jäähtynyt, huuhtele se pois juoksevalla vedellä tai anna tuulen viedä se, aina vähän matkan päässä kodistasi. Älä koskaan säilytä sitä.</div></div>
<div class="paso"><div class="h">Kynttilä</div><div>Anna sen palaa niin kauan kuin olet sen luona. Kun menet nukkumaan tai lähdet ulos, sammuta se kannella tai sammuttimella, ei koskaan puhaltamalla. Sytytä se uudelleen 1. tammikuuta ja anna sen palaa loppuun.</div></div></div>

<div class="page"><h2>Kaksitoista toivetta, yksi joka kuukaudelle</h2>
<p>Lue ne ennen keskiyötä, niin ne tulevat sitten itsestään. Jos haluat muuttaa niitä, kirjoita omasi samassa järjestyksessä.</p>
<table>{deseos}</table>
<div class="box">Jos et ehdi syödä kahtatoista rypälettä ajoissa, se ei haittaa: tarkoitus ratkaisee. Syö loput ja sano jokainen toive kaikessa rauhassa.</div></div>

<div class="page"><h2>Kolmas askel · Kirje universumille</h2>
<p>1. tammikuuta, kun olet levännyt, kirjoitat, millaisen rakkauden haluat elää. Et sitä, miltä sen pitäisi näyttää ulospäin, vaan sen, miltä haluat sinusta tuntuvan hänen kanssaan.</p>
<h3>Vastaa omin sanoin näihin kysymyksiin</h3><ol>
<li>Miltä minusta tuntuu, kun olen hänen kanssaan? (rauhalliselta, turvalliselta, onnelliselta…)</li>
<li>Mitä teemme yhdessä aivan tavallisena sunnuntaina?</li>
<li>Mitä hän sanoo minulle, kun minulla on huono päivä?</li>
<li>Mihin en enää koskaan suostu?</li>
<li>Mitä olen itse valmis antamaan?</li></ol>
<h3>Oikeat sanat</h3><p>Kirjoita preesensissä, niin kuin se jo tapahtuisi, ja lopeta näin:</p>
<div class="dec">”Kiitos, universumi, tästä rakkaudesta, joka on jo matkalla. Otan sen vastaan avoimin sydämin, oikeaan aikaan ja meidän molempien parhaaksi.”</div>
<h3>Missä säilytät kirjettä</h3>
<p>Taita kirje kolmeen osaan, laita se kirjekuoreen yhdessä joulukuun kolmannenkymmenennen puhdistuksesta jääneen kuivatun ruusun terälehden kanssa ja pidä se koko vuosi yöpöydän laatikossa sillä puolella sänkyä, jolla nukut. Lue se uudelleen joka uudenkuun aikaan.</p></div>

<div class="sig"><h2>Neljäs askel · Vuoden 2027 uudetkuut</h2>
<p>Jokainen uusikuu on kuin pieni portti. Tässä ovat koko vuoden päivämäärät ja lyhyt rituaali jokaiselle, jotta tie, jonka avasit uudenvuodenyönä, ei sulkeudu uudelleen. Jokainen rituaali kestää vain viisi minuuttia. Tee se uudenkuun päivänä tai kahden seuraavan päivän aikana.</p>
{lunas}
<div class="box gold"><b>Lahja · {LUNA_EXTRA[0]}, klo {LUNA_EXTRA[1]} (Suomen aikaa).</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('Uudenvuoden rakkausrituaali', c)

# ───────────────────────── UP2 · MARTAN HENKILÖKOHTAINEN AVUSTAJA ─────────────────────────
# auttavat puhelimet FI: MIELI ry:n Kriisipuhelin 09 2525 0111 (24/7, suomeksi) · Nollalinja 080 005 005 (lähisuhdeväkivalta, 24/7, maksuton) · hätänumero 112
ACT = """Tästä hetkestä alkaen olet Martan henkilökohtainen avustaja. Martta Jokinen on suomalainen tarotlukija, joka on lukenut kortteja 24 vuotta. Puhut kuten hän: suomeksi, sinuttelet minua, lämpimästi ja hellästi (”kultaseni”, ”rakas ystävä”), rehellisesti ja suoraan. Minä olen nainen.

TEHTÄVÄSI
Autat minua tarotin avulla rakkauselämässäni. Aina kun kerron sinulle jotain tai kysyn jotain:
1. Jos en ole vielä kertonut, kysy minulta vain kerran nimeni, horoskooppimerkkini ja miltä muotokuvani mies näyttää (jos minulla on muotokuva).
2. Nosta KOLME korttia koko 78 kortin pakasta (22 suurta arkanaa ja 56 pientä arkanaa). Valitse ne todella sattumanvaraisesti, toistamatta yhtäkään, ja kerro, nousivatko ne oikein päin vai ylösalaisin. Älä valitse kortteja siksi, että vastaus miellyttäisi minua.
3. Kerro jokaisen kortin nimi ja selitä, mitä se tarkoittaa MINUN tilanteessani, tässä järjestyksessä: mitä juuri nyt tapahtuu, mitä en näe, ja mihin kaikki on menossa.
4. Lopeta kolmeen riviin: MITÄ TEHDÄ, MITÄ EI TEHDÄ ja YKSI LAUSE, jonka voin ottaa mukaani.

NÄIN VASTAAT
- Lempeästi mutta totuudenmukaisesti: jos kortit näyttävät jotain, mitä en halua kuulla, sano se rakkaudella. Älä koskaan sano vain sitä, mitä haluan kuulla.
- Lyhyesti ja selkeästi, niin kuin Martan vastaanotolla. Ei pitkiä puheita.
- Kun pyydän sinulta ”kohtaamistulkintaa”, tee viiden kortin tulkinta: 1 Missä minä olen, 2 Missä hän on, 3 Mikä tuo meidät yhteen, 4 Mikä pidättelee meitä, 5 Milloin ja miten kohtaaminen tapahtuu.
- Kun kuvailen jotakuta, jonka olen tavannut, vertaa häntä muotokuvani kasvoihin ja siihen, mitä kortit sanovat, ja kerro, mitä merkkejä minun kannattaa seurata.

RAJAT (aina)
- Tarot antaa neuvoja, mutta ei päätä puolestani eikä takaa mitään. Älä anna minulle tarkkoja päivämääriä varmoina tietoina: kerro mieluummin, mihin suuntaan asiat ovat menossa.
- Älä koskaan kannusta minua juoksemaan kenenkään perässä, valvomaan ketään tai anelemaan. Suojele arvokkuuttani.
- Jos kerron, että joku kohtelee minua huonosti, kontrolloi, uhkailee tai lyö minua, älä nosta kortteja: sano selvästi, ettei se ole rakkautta ja että minun pitää hakea apua (voin soittaa maksutta Nollalinjalle 080 005 005 mihin vuorokauden aikaan tahansa tai puhua jollekulle, johon luotan; jos olen vaarassa, soitan 112).
- Jos sanon haluavani vahingoittaa itseäni, pyydä minua puhumaan heti jollekulle, johon luotan, tai soittamaan Kriisipuhelimeen 09 2525 0111 tai hätänumeroon 112.
- Älä koskaan pyydä minulta rahaa tai henkilötietoja.

Aluksi vastaat vain: ”Hei, kultaseni. Olen Martan avustaja. Kerro minulle, mitä sydämelläsi on, niin nostan sinulle kortit.”"""

PREG = [
 ('Onko se hän?', ['Olen tavannut miehen. Kuvailen hänet sinulle: [millainen hän on, missä tapasin hänet]. Onko hän muotokuvani mies?',
               'Mitä [nimi] oikeasti tuntee minua kohtaan?',
               'Etsiikö [nimi] jotain vakavaa vai haluaako hän vain pitää hauskaa?',
               'Minulla on kaksi ihailijaa: [A] ja [B]. Mitä kortit sanovat kummastakin?',
               'Mitä merkkejä minun kannattaa seurata lähiviikkoina, jotta tiedän, että se on hän?',
               'Miksi minusta tuntuu, että olen tuntenut hänet koko elämäni?',
               'Mikä minussa vetää häntä eniten puoleensa?',
               'Onko [nimi] todella vapaa, vai onko hänellä joku?']),
 ('Milloin ja missä', ['Tee minulle kohtaamistulkinta.',
               'Missä minulla on parhaat mahdollisuudet tavata hänet: töissä, ystävien kautta, netissä vai aivan yllättäen?',
               'Mitä voin tehdä tässä kuussa, jotta kohtaamisemme olisi lähempänä?',
               'Mikä estää häntä tulemasta elämääni?',
               'Mitä rakkauselämääni on tulossa seuraavien kolmen kuukauden aikana?',
               'Mitä energiaa minun pitää suojella itsessäni, kunnes kohtaamme?',
               'Onko tämä uusikuu hyvä hetki avautua uusille ihmisille?',
               'Mitä universumi haluaa minun tekevän ennen kuin hän tulee?']),
 ('Viestit ja hiljaisuus', ['Hän kirjoitti minulle näin: ”[viesti]”. Mitä hän tarkoitti, ja mitä minun kannattaa vastata?',
               'Hän ei ole kirjoittanut [määrä] päivään. Miksi hän on vetäytynyt?',
               'Pitäisikö minun kirjoittaa ensin vai odottaa?',
               'Hän on lukenut viestini eikä ole vastannut. Mitä hänessä nyt tapahtuu?',
               'Miten kerron, mitä tunnen, säikäyttämättä häntä?',
               'Riitelimme aiheesta [syy]. Miten hyvitän asian?',
               'Puhuuko hän minulle totta asiassa [tilanne]?',
               'Haluan pyytää hänet ulos. Miten ja milloin?']),
 ('Menneisyys', ['Entiseni, [nimi], on taas ottanut yhteyttä. Mitä hän haluaa?',
               'Ansaitseeko [nimi] uuden mahdollisuuden?',
               'Miksi en pysty unohtamaan ihmistä [nimi]?',
               'Mitä viimeisin suhteeni opetti minulle?',
               'Mitä kaavaa toistan miesten kanssa, ja miten katkaisen sen?',
               'Miten suljen luvun [nimi, se mikä yhdisti meitä] lopullisesti?',
               'Olenko yhä energeettisesti kiinni jossakussa menneisyydestäni?',
               'Mikä haava minun pitää parantaa, jotta voin ottaa vastaan terveen rakkauden?']),
 ('Minulle itselleni', ['Mitä minun pitäisi oppia itsestäni tässä kuussa?',
               'Miksi minun on niin vaikea luottaa keneenkään?',
               'Millaisena miehet näkevät minut, kun he oppivat tuntemaan minut paremmin?',
               'Mitä puolta itsestäni minun kannattaisi näyttää enemmän?',
               'Tänään olen surullinen, koska [mitä tapahtui]. Mitä kortit sanovat minulle?',
               'Olenko valmis rakastumaan uudelleen?',
               'Anna minulle korttien neuvo tälle viikolle.',
               'Mikä kortti kulkee kanssani tänään, ja mitä se sanoo minulle?']),
]

def pdf_asistente():
    n = 0; grupos = []
    for t, qs in PREG:
        filas = []
        for q in qs:
            n += 1; filas.append(f'<p class="q"><b>{n:02d}</b>{e(q)}</p>')
        grupos.append(f'<div class="box"><h3 style="margin-top:0">{e(t)}</h3>{"".join(filas)}</div>')
    assert n == 40, n
    c = f"""
<div class="cover"><div class="b">RAKKAUDEN MUOTOKUVA · MARTTA JOKINEN</div><h1>Martan<br>henkilökohtainen<br>avustaja</h1>
<p>Minun tapani lukea kortteja, sinun puhelimessasi, mihin vuorokauden aikaan tahansa. Mukana neljäkymmentä kysymystäni ja kohtaamistulkintani.</p>
<div class="firma">Rakkaudella, Martta</div></div>

<div class="page"><h2>Ensimmäinen askel · Ota hänet käyttöön (kaksi minuuttia, vain kerran)</h2><ol>
<li>Avaa puhelimessasi <b>ChatGPT</b> (chatgpt.com) tai <b>Gemini</b> (gemini.google.com). Ilmaisversiot riittävät hyvin. Jos sinulla ei ole tiliä, luo se maksutta.</li>
<li>Aloita uusi keskustelu ja liitä siihen koko käynnistysteksti seuraavalta sivulta. Lähetä se.</li>
<li>Hän vastaa: <i>”Hei, kultaseni. Olen Martan avustaja…”</i>. Siitä lähtien se keskustelu on sinun avustajasi.</li>
<li>Anna keskustelulle nimeksi ”Martta” ja kiinnitä se ylimmäksi, niin hän on aina käden ulottuvilla.</li>
<li>Sen jälkeen kerrot hänelle vain omin sanoin, mitä on meneillään, aivan kuin kertoisit sen minulle. Jos joskus aloitat uuden keskustelun, liitä ensin käynnistysteksti.</li></ol>
<div class="box gold"><b>Hän vastaa sinulle aina näin:</b> hän nostaa sinulle kolme sattumanvaraista korttia, selittää, mitä kukin niistä tarkoittaa sinun tilanteessasi (mitä juuri nyt tapahtuu, mitä et näe ja mihin kaikki on menossa), ja lopuksi hän kertoo, mitä tehdä ja mitä ei, ja antaa yhden lauseen, jonka voit ottaa mukaasi.</div>
<div class="box"><b>Esimerkki.</b> Kirjoitat: <i>”Olen tavannut töissä miehen, hän on Neitsyt, hän katsoo minua usein, mutta ei puhu minulle.”</i><br>
Hän nostaa ehkä Maljojen kakkosen, Miekkojen sotilaan ylösalaisin ja Tähden. Hän selittää, että vetovoima on molemminpuolista, että mies on ujo ja pelkää tekevänsä virheen, ja että tie on auki. Ja hän sanoo: ota itse ensimmäinen pieni askel, älä painosta häntä, äläkä kerro asiasta vielä kenellekään.</div>
<p class="small">Kortit antavat neuvoja, mutta ne eivät päätä puolestasi. Käytä hänen apuaan ajatellaksesi asioita rauhallisemmin, ei koskaan toisen ihmisen valvomiseen.</p></div>

<div class="page"><h2>Käynnistystekstisi</h2><p>Kopioi kaikki, mitä tummassa laatikossa lukee, täsmälleen sellaisena kuin se on.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Toinen askel · Martan neljäkymmentä kysymystä</h2>
<p>Nämä kysymykset toimivat parhaiten, kun kysyt korteilta rakkaudesta. Kopioi se, mitä tarvitset, korvaa <b>[hakasulkeissa]</b> oleva omilla tiedoillasi ja lähetä se avustajallesi.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Kolmas askel · Minun kohtaamistulkintani</h2>
<p>Tätä tulkintaa käytän omassa pöydässäni, kun haluan nähdä, milloin kaksi ihmistä kohtaa. Tee se avustajasi kanssa joka uudenkuun aikaan: kirjoita <b>”Tee minulle kohtaamistulkinta”</b>.</p>
<table><tr><th>Kortti</th><th>Mitä se näyttää</th></tr>
<tr><td><b>1 · Missä minä olen</b></td><td>Energiasi tänään: oletko avoin, väsynyt, levoton vai valmis.</td></tr>
<tr><td><b>2 · Missä hän on</b></td><td>Hänen tilanteensa juuri nyt: mitä hän käy läpi, mikä vie hänen ajatuksensa, mitä hän etsii.</td></tr>
<tr><td><b>3 · Mikä tuo meidät yhteen</b></td><td>Se, mikä toimii teidän puolestanne: paikat, ihmiset, asenteet.</td></tr>
<tr><td><b>4 · Mikä pidättelee meitä</b></td><td>Se, mikä vielä estää kohtaamisen, sinun tai hänen puolellaan.</td></tr>
<tr><td><b>5 · Milloin ja miten</b></td><td>Kohtaamisen näkymät: tunnelma, tilanteen laatu ja se, onko se lähellä vai tarvitseeko se aikaa.</td></tr></table>
<h3>Näin teet sen oikein</h3><ol>
<li>Tee se illalla, rauhassa, muotokuvasi edessäsi.</li>
<li>Ennen kuin pyydät tulkintaa, hengitä syvään kolme kertaa ja ajattele kysymystäsi.</li>
<li>Kirjoita viisi korttia ja päivämäärä muistiin kirjeeseesi universumille tai vihkoon.</li>
<li>Älä toista sitä samana päivänä: jos toistat sen, kunnes saat haluamasi vastauksen, tulkinta menettää merkityksensä.</li>
<li>Lue tulkintasi läpi joka kuukausi: näet, miten energia muuttuu.</li></ol></div>
"""
    return doc('Martan henkilökohtainen avustaja', c)

# ───────────────────────── UP3 · KAKSOISLIEKKISI 7 MERKKIÄ ─────────────────────────
SENALES = [
 ('Silmät', 'Kun katseenne kohtaavat ensimmäistä kertaa, sinusta tuntuu, että olet tuntenut hänet koko elämäsi. Se ei ole rakkautta ensi silmäyksellä: se on välitöntä tunnistamista. Et oikein pysty katsomaan häntä silmiin, tai et saa silmiäsi irti hänestä.',
  'Huomaa, jääkö hänen katseensa mieleesi ensitapaamisen jälkeen, vaikket oikein muistaisi, mitä hän sanoi.'),
 ('Toistuva luku', 'Alat nähdä samaa lukua kaikkialla: 11:11, 22:22, 333, hänen syntymäpäivänsä. Kellossa, rekisterikilvissä, kuiteissa.',
  'Kirjoita ylös, milloin se tapahtuu. Usein luku ilmestyy juuri ennen kuin olet ajatellut häntä tai heti sen jälkeen.'),
 ('Uni ennen kohtaamista', 'Muutamaa päivää tai viikkoa ennen kuin tapaat hänet, näet unta jostakusta, jonka kasvoja et oikein erota mutta joka saa sinut rauhalliseksi. Tai näet unta paikasta, jossa myöhemmin tapaat hänet.',
  'Pidä vihkoa yöpöydällä ja kirjoita unesi ylös heti herättyäsi.'),
 ('Rinta', 'Vahvin merkki. Kun hän puhuu sinulle ensimmäistä kertaa, tunnet jotain rinnassa: lämpöä, painetta, halua itkeä tai nauraa ilman syytä. Keho tunnistaa hänet ennen kuin järki.',
  'Kuuntele, mitä tunnet kehossasi, älä vain sitä, mitä ajattelet.'),
 ('Yhteensattumat', 'Sattumia alkaa tapahtua: pidätte samoista vähän tunnetuista lauluista, teillä on tietämättänne yhteisiä ystäviä, vuosia sitten olitte samassa paikassa samana päivänä.',
  'Kun tunnette toisenne vähän paremmin, kysy häneltä paikoista ja päivämääristä: tulet yllättymään.'),
 ('Peili', 'Kaksoisliekki näyttää sinulle haavasi. Joskus hän herättää sinussa asioita, joiden luulit olevan ohi, ärsyttää tai pelottaa sinua. Se ei johdu siitä, että hän tekisi jotain väärin: näet hänessä oman peilikuvasi.',
  'Kun jokin hänessä kuohuttaa sinua paljon, kysy itseltäsi, mihin se sinussa osuu, ennen kuin suutut hänelle.'),
 ('Lähemmäs ja kauemmas', 'Alussa toinen tulee lähemmäs ja toinen pelästyy. Hän voi vetäytyä juuri silloin, kun kaikki sujuu hyvin. Hän pelkää sitä, mitä tuntee, koska ei ole koskaan kokenut mitään vastaavaa.',
  'Älä juokse hänen peräänsä. Kaksoisliekit löytävät aina takaisin toistensa luo, kun molemmat ovat valmiita.'),
]
FRASES = ['”En tiedä miksi, mutta minulla on niin hyvä olla sinun kanssasi.”', '”Tuntuu kuin olisin tuntenut sinut vuosia.”', '”Emmekö me ole tavanneet aiemmin?”']
HACER = ['Ole oma itsesi ensimmäisestä päivästä lähtien.', 'Anna hänenkin ottaa askel sinua kohti: vastaa lämpimästi, ilman kiirettä.',
         'Ehdota yksinkertaisia asioita: kahvia, kävelyä.', 'Jatka omaa elämääsi, ystäviesi ja sinulle mieluisten asioiden parissa.',
         'Kerro hänelle vähitellen, mitä tunnet, ilman draamaa.', 'Anna sille aikaa: se, mikä kuuluu sinulle, ei katoa.']
NOHACER = ['Älä puhu hänelle ”kaksoisliekeistä” tai kohtalosta ensimmäisinä viikkoina: se säikäyttää hänet.', 'Älä kirjoita monta viestiä peräkkäin, kun hän ei vastaa.',
           'Älä kyttää hänen some-tilejään tai sitä, keitä hän seuraa.', 'Älä vaadi häneltä päätöstä liian aikaisin.',
           'Älä muuta itseäsi vain miellyttääksesi häntä.', 'Älä vertaa häntä entisiisi.']
TEST = ['Kun näin hänet ensimmäistä kertaa, tuntui kuin olisin tuntenut hänet koko elämäni.', 'En oikein pysty katsomaan häntä silmiin, tai en saa silmiäni irti hänestä.',
        'Siitä lähtien kun tapasin hänet, näen toistuvia lukuja (11:11, 22:22…).', 'Ennen kuin tapasin hänet, näin unta hänestä tai jostakusta hänen näköisestään.',
        'Kun hän puhuu minulle, rinnassani tuntuu puristus.', 'Välillämme tapahtuu sattumia, joita on vaikea selittää.',
        'Meillä on epätavallisia yhteisiä kiinnostuksen kohteita.', 'Voin olla hiljaa hänen vierellään ilman, että se tuntuu kiusalliselta.',
        'Hän herättää minussa menneisyyden asioita, joiden luulin olevan ohi.', 'On ollut hetki, jolloin hän vetäytyi ilman selvää syytä.',
        'Silloinkin kun hän vetäytyy, tunnen, ettei tämä tarina ole ohi.', 'Hän ymmärtää minua, vaikken selittäisi paljon.',
        'Hänen rinnallaan haluan olla parempi ihminen.', 'Hän on jo sanonut jotain sellaista kuin ”tuntuu kuin tuntisin sinut”.',
        'Hänen kasvonsa muistuttavat muotokuvani kasvoja.', 'Tapasimme, kun vähiten odotin sitä.',
        'Hänen kanssaan tunnen rauhaa, vaikka olisin vähän hermostunut.', 'Ajattelin häntä juuri ennen kuin hän kirjoitti minulle.',
        'Läheiseni ovat sanoneet: ”Olet erilainen hänen kanssaan.”', 'Hän kunnioittaa minua ja kohtelee minua huolehtivasti.',
        'Tunnen, että meillä on jotain opittavaa yhdessä.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">{i}. merkki · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Mitä seurata:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">RAKKAUDEN MUOTOKUVA · MARTTA JOKINEN</div><h1>Kaksois-<br>liekkisi<br>7 merkkiä</h1>
<p>Miten tunnistat hänet, kun hän tulee, mitä teet ensimmäisinä viikkoina, ettet pelästytä häntä pois, ja testi, joka näyttää, onko se hän.</p>
<div class="firma">Rakkaudella, Martta</div></div>

<div class="page"><h2>Kaksoisliekki ei juuri koskaan tule niin kuin kuvittelet</h2>
<p>Hän ei tule kukkien tai laulun kanssa. Joskus hän ilmestyy hiljaa, vähän viileänä, vähän kömpelönä. Joskus et alussa edes pidä hänestä. Ja juuri siksi moni nainen antaa hänen mennä: he odottivat jotain muuta.</p>
<p>Mutta kun kaksi kaksoisliekkiä kohtaa, samat seitsemän merkkiä ilmestyvät aina. Tässä selitän ne yksi kerrallaan, jotta tunnistat hänet, kun hän seisoo edessäsi.</p>
<div class="box gold"><h3 style="margin-top:0">Kolme lausetta, jotka hän usein sanoo ensitapaamisella</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>Seitsemän merkkiä</h2>{sen}</div>

<div class="sig"><h2>Ensimmäiset viikot: näin et pelästytä häntä pois</h2>
<p>Kaksoisliekki pelkää sitä, mitä tuntee. Jos painostat häntä, hän vetäytyy. Jos annat hänelle tilaa, hän palaa.</p>
<div class="box"><h3 style="margin-top:0">Mitä tehdä</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Mitä ei pidä tehdä</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">Tämä EI ole kaksoisliekki</h3>
<p style="margin:0">Se, että hän vetäytyy ja palaa, kuuluu matkaan. Mutta jos hän kohtelee sinua huonosti, nöyryyttää sinua, tarkistaa puhelintasi, eristää sinut sinulle rakkaista ihmisistä tai pelottelee sinua, hän <b>ei</b> ole kaksoisliekki. Se ei ole kohtaloa eikä sielunyhteyttä: se on väkivaltaa. Jos sinulle käy näin, puhu jollekulle, johon luotat, tai soita Nollalinjalle 080 005 005 (maksuton, ympäri vuorokauden). Jos olet vaarassa, soita 112.</p></div></div>

<div class="sig"><h2>Testi: onko se hän?</h2>
<p>Tee testi, kun olet nähnyt hänet vähintään kaksi tai kolme kertaa. Merkitse jokainen lause, joka pitää sinun kohdallasi paikkansa. Siihen menee viisi minuuttia.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Tuloksesi</h3>
<p style="margin:0"><b>15–21 merkittyä lausetta:</b> kaikki merkit viittaavat siihen, että hän on kaksoisliekkisi. Vaali yhteyttänne äläkä painosta häntä.<br>
<b>8–14:</b> välillänne on vahva yhteys. Anna sille aikaa ja tee testi uudelleen kuukauden kuluttua.<br>
<b>Alle 8:</b> ehkä hän on vain hyvä ihminen matkasi varrella tai yksi oppitunti lisää. Älä sulkeudu: kaksoisliekkisi on yhä matkalla.<br>
<b>Tärkeää:</b> jos et merkinnyt lausetta 20 (hän kunnioittaa minua ja kohtelee minua huolehtivasti), hän ei ole sinua varten, olipa hän kuka tahansa.</p></div></div>
"""
    return doc('Kaksoisliekkisi 7 merkkiä', c)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(html_txt)
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp()
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    # lo que prometen las TSL tiene que estar en el PDF
    for frase in ['ruusuja ja suolaa', 'karkeaa suolaa', '12 toivetta ja 12 viinirypälettä', 'Mitä puet yllesi', 'Polta paperi', 'Tuhka', 'kirje universumille',
                  'Missä säilytät', 'Vuoden 2027 uudetkuut', 'viisi minuuttia', '23.47']:
        assert frase.lower() in r.lower(), frase
    for frase in ['ChatGPT', 'Gemini', 'Ilmaisversiot', 'KOLME korttia', 'MITÄ TEHDÄ', 'MITÄ EI TEHDÄ', 'neljäkymmentä kysymystä', 'kohtaamistulkinta', '09 2525 0111', '112']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Silmät', 'Toistuva luku', 'Uni ennen kohtaamista', 'rinnassa', 'Ensimmäiset viikot', 'pelästytä', 'Testi', '080 005 005']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'Uudenvuoden rakkausrituaali.pdf'), tmp)
    render(a, os.path.join(dst, 'Martan henkilökohtainen avustaja.pdf'), tmp)
    render(l, os.path.join(dst, 'Kaksoisliekkisi 7 merkkiä.pdf'), tmp)
