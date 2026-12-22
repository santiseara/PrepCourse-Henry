# Ebooks finlandeses (fi-FI) de Vidas Pasadas: mismo diseño que build_sk.py (CSS, tapa y PDF salen de ahí). Uso: python3 build_fi.py
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, A + '/../ebooks-sk']
import build_sk as B
from contenido_mapa_fi import REGISTROS
B.SALIDA = f'{B.OFERTA}/finlandes/producto'; B.TMP = '/private/tmp/claude-501/s/693493140169/scratchpad/ebooks_fi_' + sys.argv[1]
os.makedirs(B.SALIDA, exist_ok=True); os.makedirs(B.TMP, exist_ok=True)
e, img, red, pagina, portada = B.e, B.img, B.red, B.pagina, B.portada
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{B.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">Elias Varjola · Numerologi</div></div></section>')
B.tapa = tapa
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="fi"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{B.CSS}</style></head><body>{"".join(paginas)}</body></html>'
B.documento = documento
def a_pdf(h, p, d): return B.a_pdf(h, p, d, B.SALIDA)

MAPA = 'Edellisten elämiesi kartta'
LEGAL = 'Tämä sisältö on luonteeltaan henkistä ja viihteellistä ja tarkoitettu henkilökohtaiseen pohdintaan. Se ei korvaa lääketieteellistä, psykologista, oikeudellista eikä taloudellista neuvontaa.'

def mapa():
    P = [tapa('03', 'Karminen merkintäsi', 'Edellisten<br><i>elämiesi<br>kartta</i>', 'Mistä elämästä velkasi on peräisin ja miten kuittaat sen')]
    P.append(pagina("""
<div class="kick">Ennen kuin aloitat</div><h2>Kirje sinulle</h2>
<p>Kun pidät tätä karttaa kädessäsi, teet jotain, mitä moni lykkää koko elämänsä: <b>katsot läheltä sitä, mikä toistuu</b>.</p>
<p>Vuosien ajan olet antanut kaikkesi, tehnyt työtä, säästänyt ja pitänyt huolta muista. Ja silti jokin vie aina sen, minkä olisi pitänyt tulla sinulle. Se ei johdu siitä, ettet olisi yrittänyt tarpeeksi. Karmisessa numerologiassa kutsumme sitä vanhaksi velaksi: joksikin, mikä jäi auki toisessa elämässä ja kaikuu siinä, mitä elät nyt.</p>
<p>Näiltä sivuilta löydät sen, mitä numerosi kätkevät: <b>kuka olet siinä elämässä</b>, <b>mitä nimeä kannat</b>, <b>kuinka monta elämää sinussa yhä kaikuu</b> ja mikä niistä jätti raskaimman velan, <b>kuka nykyisessä elämässäsi on jo kulkenut rinnallasi</b>, ja lisäksi oman <b>merkkisi</b>.</p>
<p>Lue hitaasti, mieluiten hiljaisena hetkenä, jotain lämmintä juoden. Osa puhuttelee sinua heti, osa saa merkityksensä vasta ajan myötä.</p>
<p>Sinun ei tarvitse osata mitään eikä toistaa mitään. Sinun tehtäväsi on lukea ja kirjoittaa merkkisi muistiin.</p>
<div class="firma">Elias Varjola</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Kartta on osa Karmisen tilinteon rituaalia. Sen mukana saat kolme lahjaa: <i>Ensimmäisen yön helpotus</i> (äänite), <i>Karmisten siteiden kartta</i> ja <i>Vahvimpien päiviesi kalenteri</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Vaihe 1</div><h2>Löydä kolme numeroasi</h2>
<p>Ne tulevat syntymäajastasi ja nimestäsi eli samoista tiedoista, jotka kirjoitit testiin:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Tiesi numero</h3>
<p>Laske yhteen syntymäaikasi <b>kaikki numerot</b>. Jos summa on yli 9, jatka yhteenlaskua, kunnes jäljellä on vain yksi numero.</p>
<h3>2 · Päiväsi numero</h3>
<p>Ota vain <b>päivä</b>, jona synnyit, ja tee samoin (23 on 2 + 3 = 5).</p>
<h3>3 · Karminen numerosi</h3>
<p>Laske yhteen tiesi numero, päiväsi numero ja <b>nimesi kirjainten määrä</b> (niin kuin kirjoitit sen testiin, myös välilyönnit), ja supista kaikki yhdeksi numeroksi. <b>Se on numero, joka oli testissä vielä lukittuna.</b></p></div>
<div class="caja violeta"><b>Esimerkki:</b> Raija, syntynyt 14. huhtikuuta 1968.<br>
Tie: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Päivä: 14 → 1+4 = <b>5</b><br>
Karminen: 6 + 5 + 5 kirjainta (R-a-i-j-a) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Kirjoita omasi tähän:</b></p>
<div class="fila"><div class="casillero"><small>Tie</small><div class="v"></div></div><div class="casillero"><small>Päivä</small><div class="v"></div></div><div class="casillero"><small>Karminen</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Vaihe 2</div><h2>Näin tilintekosi etenee</h2>
<img class="fotito" src="{img('52')}">
<p>Karmisen tilinteon rituaalissa on kolme vaihetta, aina samassa järjestyksessä:</p>
<p><b>1. Velan löytäminen.</b> Testi näyttää yhden elämän, sen, joka painaa sinua tänään eniten. Mutta tällainen velka tulee harvoin yksin, ja siksi kartassa ovat ne kaikki.</p>
<p><b>2. Jokaisen velan kuittaaminen, yksi kerrallaan.</b> Se on teko, jota Mestari Salimin suku on vaalinut sukupolvien ajan. Siinä ei ole mustaa magiaa eikä mitään, mikä sotisi uskoasi vastaan.</p>
<p><b>3. Kaikki mustaa valkoisella.</b> Juuri sitä tämä kartta on: kuka olet siinä elämässä, mikä velka jäi avoimeksi ja mikä teko auttaa sinua kuittaamaan sen.</p>
<div class="caja"><b>Sinun osuutesi:</b> lue merkintäsi rauhassa, kuuntele tänä iltana äänite <i>Ensimmäisen yön helpotus</i> ja kirjoita tulevina päivinä merkkisi muistiin (tila sille on kartan lopussa).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Yhdeksän merkintää</div><h2>Ennen kuin luet numerosi</h2>
<p>Jokainen karminen numero kantaa yhtä merkintää: elämää, joka jätti niin syvän jäljen, että se on kulkenut ajan halki. Jokaisesta löydät:</p>
<ul class="cobro">
<li><b>Kuka olet siinä elämässä:</b> aika, paikka ja roolisi.</li>
<li><b>Nimi, jota kannat:</b> kolme vaihtoehtoa. Pidä se, joka koskettaa sinussa jotain, kun luet sen.</li>
<li><b>Velka, joka jäi avoimeksi</b>, ja <b>kuinka monta elämää sinussa yhä kaikuu</b>.</li>
<li><b>Missä se tuntuu tänään:</b> rahassa, rakkaudessa, terveydessä vai rauhassa. Kiinnitä huomiota alueeseen, jonka valitsit testissä.</li>
<li><b>Kuka kulki rinnallasi:</b> joku nykyisestä elämästäsi.</li>
<li><b>Merkkisi:</b> hetki, jolloin kannattaa pysähtyä.</li>
</ul>
<div class="caja violeta">Lue ensin oma merkintäsi. Sen jälkeen voit halutessasi lukea myös rakkaidesi merkinnät: <i>Karmisten siteiden kartassa</i> näytän, miten lasket heidän numeronsa.</div>
<p class="small">Ajat ja paikat ovat tapa, jolla numerosi kuvaavat sitä elämää. Sinun ei tarvitse ”muistaa” mitään. Huomaa, mitä tunnet tänään.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karminen numero {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Kuka olet siinä elämässä</h3><p>{e(r['quien'])}</p>
<h3>Nimi, jota kannat</h3>
<div class="nombres"><div><small>Jos olet nainen</small>{e(r['nombres'][0])}</div><div><small>Jos olet mies</small>{e(r['nombres'][1])}</div></div>
<h3>Velka, joka jäi avoimeksi</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Merkintä {n}'))
        P.append(pagina(f"""
<div class="kick">Karminen numero {n} · jatkoa</div>
<h3 style="margin-top:0">Missä se tuntuu tänään</h3><ul class="cobro">{cobro}</ul>
<h3>Kuka kulki rinnallasi</h3><p>{e(r['quien_hoy'])}</p>
<h3>Merkkisi</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Teko, joka kuittaa tämän velan:</b> {GESTOS[n]}</div>
""", f'Merkintä {n}'))
    P.append(pagina("""
<div class="kick">Tilinteon jälkeen</div><h2>Tiesi päivä päivältä</h2>
<div class="caja"><h3 style="margin-top:0">Ensimmäiset yöt</h3><p>Kuuntelet äänitteen ja annat kehon levätä. Käyt makuulle ja hengität rauhallisemmin. Muuta ei tarvita.</p>
<h3>Ensimmäinen viikko</h3><p>Luet merkintäsi, mieluiten useamman kerran. Alat huomata, mikä toistuu: samat tilanteet, samat ajatukset.</p>
<h3>Seuraavat viikot</h3><p>Teet merkintäsi teon ja pidät merkkipäiväkirjaa. Yksi lause päivässä riittää.</p>
<h3>Kolmenkymmenen päivän kuluttua</h3><p>Palaat päiväkirjan ensimmäiselle sivulle ja vertaat. Mitä katsot tänään toisin? Mikä ei enää paina sinua?</p></div>
<p class="small">Jokainen etenee omaan tahtiinsa. Tämä on tie itseesi, ei lupaus rahasta tai tapahtumista. Jos voimat välillä loppuvat, voit panna kartan syrjään ja palata siihen, kun haluat.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Merkkipäiväkirjasi</div><h2>Kirjoita muistiin, mitä tapahtuu</h2>
<p class="small">Päivämäärä ja mitä tapahtui. Silloinkin, kun se näyttää sattumalta.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Lopuksi</div><h2>Mitä Mestari Salim sanoi minulle</h2>
<p>Sinä yönä, jona oma velkani kuitattiin, Mestari Salim sanoi minulle jotain, mitä en unohda koskaan:</p>
<p class="senal">”Se, mitä velanperijä vie, ei vie sinulta arvoasi. Arvosi on aina ollut täällä. Se oli vain peitossa.”</p>
<p style="margin-top:3mm">Paperiarkki ei muuta elämää. Elämä muuttuu, kun katsot tarinaasi toisin etkä enää kanna sitä, minkä voit laskea maahan.</p>
<p>Pidä tämä kartta tallessa. Palaa siihen aina, kun epäilet.</p>
<div class="firma">Lämpimin terveisin, Elias</div>
<div class="caja" style="margin-top:6mm"><b>Takuu kuin kädenpuristus.</b> Jos sinusta milloin tahansa 30 päivän aikana tuntuu, ettei tämä ole sinua varten, vastaa ostovahvistuksen sähköpostiin, niin saat takaisin joka sentin. Ei kysymyksiä. Kolme lahjaa saat pitää joka tapauksessa.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Luovuta tällä viikolla pois yksi tehtävä, jonka teet aina itse, ja anna toisen tehdä se omalla tavallaan.",
2: "Sano yhdelle ihmiselle rauhallisesti ja yhdellä ainoalla lauseella se, mistä yleensä vaikenet.",
3: "Tee jotain omin käsin ja pane siihen nimesi. Näytä se yhdelle ihmiselle.",
4: "Ole yksi päivä kantamatta muiden huolia. Vastaa jokaiseen pyyntöön: ”Mietin asiaa ja palaan siihen.”",
5: "Soita jollekulle, joka joskus odotti sinua. Ilman syytä. Kysy vain, mitä kuuluu.",
6: "Pyydä joltakulta yksi pieni asia itsellesi ja ota se vastaan pyytelemättä anteeksi.",
7: "Jaa jotain, minkä osaat ja mistä voi olla jollekulle hyötyä, vaikkei kukaan kysyisi.",
8: "Päästä irti pienestä velasta: palveluksesta, vanhasta vääryydestä tai oikeudesta olla oikeassa vanhassa riidassa. Kirjoita muistiin, miltä se tuntuu.",
9: "Hyvästele jotain, mikä päättyi ilman sanoja: kirjoita kirje, jota sinun ei tarvitse lähettää.",
}

TIPOS = {
 'Peili': ("Teillä on sama numero: toinen näkee itsensä toisessa. Siksi ymmärrätte toisianne ilman sanoja… ja siksi välillänne joskus kipinöi, eikä kukaan tiedä miksi.", "Peilin velka on ylpeys: kumpikaan ei halua antaa ensin periksi.", "Anna kerran periksi, jossain pienessä, äläkä pyydä mitään takaisin."),
 'Täydentäjät': ("Numeronne ovat yhteensä kymmenen: täydennätte toisianne. Sen, mikä toiselta puuttuu, toinen tuo mukanaan.", "Täydentäjien velka on riippuvuus: toinen kantaa sen, mitä toinen ei tee.", "Kumpikin ottaa oman osansa takaisin, vaikka se aluksi vähän maksaisi."),
 'Matkakumppanit': ("Numeronne ovat vierekkäin: toisessa elämässä kuljette yhdessä, samassa ammatissa tai samassa perheessä.", "Matkakumppanien velka on kilpailu: kuka pääsi pisimmälle, kuka teki eniten.", "Sano tälle ihmiselle ääneen yksi asia, jonka hän tekee hyvin."),
 'Huolenpidon side': ("Edellisessä elämässä toinen teistä pitää huolta toisesta ja antaa kaikkensa. Siksi välillänne on tänään hellyyttä, mutta joskus myös katkeruutta.", "Huolenpidon velka ovat moitteet: ”Kaiken sen jälkeen, mitä olen vuoksesi tehnyt.”", "Kiitä siitä, mitä olet saanut tältä ihmiseltä, ja päästä irti siitä, mitä hän on saanut sinulta. Mikä on annettu, on annettu."),
 'Mestari ja oppilas': ("Toisella teistä on jotain opetettavaa toiselle. Sen ei tarvitse olla vanhempi: joskus mestari on nuorempi.", "Mestarin ja oppilaan velka on etäisyys: toisesta tuntuu, ettei toinen kuuntele.", "Kysy tältä ihmiseltä, mitä hän on oppinut sinulta, ja kerro, mitä sinä opit häneltä."),
}
def tipo(a, b):
    if a == b: return 'Peili'
    if a + b == 10: return 'Täydentäjät'
    if abs(a - b) == 1: return 'Matkakumppanit'
    if (a + b) % 3 == 0: return 'Huolenpidon side'
    return 'Mestari ja oppilas'
ABREV = {'Peili': 'P', 'Täydentäjät': 'T', 'Matkakumppanit': 'K', 'Huolenpidon side': 'H', 'Mestari ja oppilas': 'M'}
VINCULOS = 'Karmisten siteiden kartta'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Lahja 2', 'Karmisten<br><i>siteiden<br>kartta</i>', 'Kuka perheestäsi kantaa vanhaa velkaa yhdessä sinun kanssasi')]
    P.append(pagina("""
<div class="kick">Mihin tämä lahja on tarkoitettu</div><h2>Kun velka koskettaa myös muita</h2>
<p>Joskus vanha velka ei jää vain yhden ihmisen kannettavaksi: <b>se koskettaa myös läheisiä</b>. Suvussa on ihmisiä, jotka kantavat sitä yhdessä sinun kanssasi, ja siitä tulee se etäisyys, jännite tai suru, jota kukaan ei osaa selittää.</p>
<p>Ajattele Marjattaa, josta puhun videolla. Hän on vain esimerkki, mutta ehkä tunnet jonkun hänen kaltaisensa: hänen pojastaan ei ollut kuulunut mitään lähes kahteen vuoteen. Tällaisissa numeroissa raskain on usein velka läheisille. Silloin aloitetaan juuri siitä.</p>
<p>Tästä kartasta näet ihminen kerrallaan, <b>mikä karminen side teitä yhdistää</b>, mikä velka on välillänne useimmiten auki ja <b>mikä teko voi lievittää sitä</b>.</p>
<div class="caja violeta"><b>Tarvitset:</b> karmisen numerosi (löydät sen Edellisten elämiesi kartasta) sekä toisen ihmisen syntymäajan ja nimen.</div>
""", F))
    P.append(pagina("""
<div class="kick">Vaihe 1</div><h2>Laske toisen ihmisen numero</h2>
<p>Aivan samalla tavalla kuin omasi:</p>
<p><b>Tie:</b> kaikki syntymäajan numerot, supistettuna yhteen.<br><b>Päivä:</b> syntymäpäivä, supistettuna yhteen numeroon.<br><b>Karminen:</b> tie + päivä + nimen kirjainten määrä, supistettuna yhteen numeroon.</p>
<div class="caja"><b>Esimerkki:</b> Markus, syntynyt 2. syyskuuta 1991.<br>Tie: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Päivä: <b>2</b> · Karminen: 4 + 2 + 6 kirjainta = 12 → <b>3</b></div>
<p>Kirjoita tähän ihmiset, jotka merkitsevät sinulle eniten:</p>
<table><tr><th>Nimi</th><th>Karminen numero</th><th>Side</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Vaihe 2</div><h2>Etsi siteenne taulukosta</h2>
<p>Etsi oma numerosi vasemmasta sarakkeesta ja toisen numero ylimmältä riviltä. Kirjain kertoo, mikä side teitä yhdistää.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>P</b> Peili · <b>T</b> Täydentäjät · <b>K</b> Matkakumppanit · <b>H</b> Huolenpidon side · <b>M</b> Mestari ja oppilas</p>
<div class="caja">”Huonoja” siteitä ei ole. Jokainen niistä tuo mukanaan jotain kaunista, ja jokaisella voi olla velkansa. Kun tietää, mikä velka on kyseessä, on jo puolimatkassa. Toinen puoli on teko, jonka löydät jokaisen siteen kohdalta.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Side · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Mikä teitä yhdistää</h3><p>{e(que)}</p>
<h3>Velka, joka jää usein auki</h3><p>{e(cuenta)}</p>
<h3>Teko, joka lievittää sitä</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Tähän voit kiinnittää huomiota:</b> puhutteko vähän pidempään, voiko aiheista, jotka ennen päättyivät riitaan, nyt puhua rauhassa, ja millainen olo sinulla on sellaisen keskustelun jälkeen.</div>
<h3>Omat muistiinpanoni</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Kaikille siteille</div><h2>Kirje, jota et lähetä</h2>
<p>Jos jokin välillänne on lukossa etkä tiedä, mistä aloittaa, voit aloittaa tästä.</p>
<p><b>1.</b> Kirjoita tälle ihmiselle kirje rauhallisena iltana, käsin ja mitään kaunistelematta: mikä sattuu, mitä kaipaat, mitä ei koskaan saatu sanotuksi.</p>
<p><b>2.</b> Päätä se sanoihin: <em>”Se, mikä jäi välillämme auki, tässä elämässä tai toisessa, voidaan kuitata tänään.”</em></p>
<p><b>3.</b> Älä lähetä sitä. Taita se kolmesti ja pane kirjekuoreen seitsemäksi päiväksi.</p>
<p><b>4.</b> Lue se uudelleen seitsemäntenä päivänä. Jos siinä on jotain, minkä todella haluat sanoa, sano se omin sanoin. Jos ei ole, revi kirje.</p>
<div class="caja violeta">Emme voi päättää, mitä toinen tekee. Voimme päättää, miten itse astumme keskusteluun. Usein se riittää siihen, että tartumme puhelimeen.</div>
<p class="small" style="margin-top:4mm">Jos ihmissuhde vahingoittaa sinua, sinun ei tarvitse korjata sitä. Turvallisuutesi on tärkeintä. {LEGAL}</p>
""", F))
    portada(f'Lahja 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Lahja 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Tammikuu', 'Helmikuu', 'Maaliskuu', 'Huhtikuu', 'Toukokuu', 'Kesäkuu', 'Heinäkuu', 'Elokuu', 'Syyskuu', 'Lokakuu', 'Marraskuu', 'Joulukuu']
ANIO = 2027
QUE_HACER = {1: "aloittaa jotain uutta, esittää idea, ottaa ensimmäinen askel", 2: "neuvotella, pyytää jotain, sopia jonkun kanssa",
             3: "näyttää, mitä teet, ja ottaa puheenvuoro", 4: "panna kodin raha-asiat ja paperit järjestykseen",
             5: "lähteä matkaan, vaihtaa suuntaa, uskaltaa", 6: "olla perheen ja kodin parissa: pitää huolta muista ja antaa muiden pitää huolta sinusta",
             7: "oppia, päättää viileästi harkiten, kysyä neuvoa", 8: "pyytää oma osuutesi ja saattaa raha-asiat päätökseen",
             9: "päättää jaksoja, hyvästellä mennyttä, antaa anteeksi"}
CALENDARIO = 'Vahvimpien päiviesi kalenteri'

def calendario_():
    F = f'Kalenteri {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Lahja 3 · {ANIO}', 'Vahvimpien<br><i>päiviesi<br>kalenteri</i>', 'Koko vuosi, laskettuna numerosi mukaan')]
    P.append(pagina(f"""
<div class="kick">Näin käytät sitä</div><h2>Kaikki päivät eivät ole samanlaisia</h2>
<p>Joka kuussa on päiviä, jotka ovat numerologian mukaan sinulle suotuisampia kuin toiset. Ne ovat päiviä, jolloin <b>päivän numero on sama kuin karminen numerosi</b>.</p>
<p>Tästä kalenterista löydät koko vuodelle {ANIO}:</p>
<div class="caja"><p><b>✦ Vahvimmat päiväsi.</b> Tärkeisiin asioihin: pyytämiseen, aloittamiseen, päättämiseen.</p>
<p style="margin:0"><b>○ Päätöspäiväsi.</b> Irti päästämiseen: keskeneräisen loppuun saattamiseen, anteeksi antamiseen, menneen hyvästelemiseen.</p></div>
<h3>Näin lasket päivän numeron</h3>
<p>Laske yhteen päivämäärän kaikki numerot ja supista ne yhdeksi. Esimerkiksi 15. maaliskuuta {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Avaa oman karmisen numerosi sivu (löydät numeron Edellisten elämiesi kartasta) ja merkitse päiväsi tavalliseen kalenteriisi. Mitään ei tarvitse kääntää ylösalaisin: siirrä vain sinulle tärkeimmät asiat niille päiville.</div>
""", F))
    for n in range(1, 10):
        f, c = B.dias_fuerza(n), B.dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karminen numero {n} · {ANIO}</div><h2>Vahvimmat päiväsi</h2>
<p class="small" style="max-width:92mm">Hyvä aika: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Kuukausi</th><th>✦ Vahvat päivät</th><th style="width:30%">○ Päätös</th></tr>{filas}</table>
""", f'{F} · Numero {n}'))
    P.append(pagina(f"""
<div class="kick">Eliaksen neuvo</div><h2>Näin saat päivästäsi eniten irti</h2>
<p><b>Edellisenä iltana:</b> kirjoita paperille yksi asia, jonka haluat saada liikkeelle.</p>
<p><b>Itse päivänä:</b> soita, kirjoita, pyydä. Tee se, mitä olet lykännyt pitkään.</p>
<p><b>Illalla:</b> kirjoita merkkipäiväkirjaan, mitä tapahtui, vaikka se olisi vain pikkuasia.</p>
<div class="caja">Älä aloita päätöspäivinä mitään uutta. Käytä ne loppuun saattamiseen: palauta lainaamasi, hoida keskeneräiset asiat, pyydä anteeksi tai anna anteeksi.</div>
<p>Entä jos jokin kiireellinen osuu tavalliselle päivälle? Silloin teet sen. Kalenterin on tarkoitus auttaa sinua, ei jarruttaa.</p>
<p class="small" style="margin-top:4mm">Älä lykkää terveyttä tai rahaa koskevia päätöksiä kalenterin takia. {LEGAL}</p>
""", F))
    portada(f'Lahja 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Lahja 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Lahja 1 - Ensimmäisen yön helpotus', tapa('47', 'Lahja 1 · Ohjattu äänimatka', 'Ensimmäisen<br><i>yön helpotus</i>', 'Kymmenen minuuttia, joiden aikana lasket velan maahan ja nukahdat'))

if __name__ == '__main__':
    {'mapa': mapa, 'vinculos': vinculos, 'calendario': calendario_, 'presente1': presente1}[sys.argv[1]]()
