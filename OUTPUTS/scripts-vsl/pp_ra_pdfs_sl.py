# -*- coding: utf-8 -*-
"""Entregables de los pospagos de Portret ljubezni (SL, 24/12/2026): versión eslovena de pp_ra_pdfs_cs.py.
UP1 Novoletni ljubezenski obred · UP2 Martina osebna asistentka · UP3 7 znamenj tvoje duše dvojčice.
Uso: python3 pp_ra_pdfs_sl.py carpeta_salida/
"""
import html, os, re, subprocess, sys, tempfile, importlib.util

def e(s): return html.escape(s)
_sp = importlib.util.spec_from_file_location('cs', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pp_ra_pdfs_cs.py'))
_cs = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_cs)
CSS = _cs.CSS
MARCA = 'PORTRET LJUBEZNI · MARTA POTOČNIK'

def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html lang="sl"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">To gradivo je namenjeno duhovni podpori in razmisleku. Ne nadomešča pomoči zdravnika ali psihologa in ne zagotavlja nobenega rezultata. Portret ljubezni · Marta Potočnik.</p>
</body></html>"""

# ───────────────────────── UP1 · NOVOLETNI LJUBEZENSKI OBRED ─────────────────────────
DESEOS = [
 ('Januar', 'Naj se to leto začne nežno: izpustim, kar me je bolelo, in naredim prostor za novo.'),
 ('Februar', 'Naj moje srce znova najde pogum, da se odpre brez strahu.'),
 ('Marec', 'Naj mi na pot prihajajo dobri ljudje s čistim srcem.'),
 ('April', 'Naj moškega, ki mi je namenjen, prepoznam takoj, ko ga zagledam.'),
 ('Maj', 'Naj se srečava na pravem kraju ob pravem času.'),
 ('Junij', 'Naj najde pogum, da se mi približa in se pokaže takšen, kot je.'),
 ('Julij', 'Naj to, kar bova skupaj začela, raste v miru in iskrenosti.'),
 ('Avgust', 'Naj bo med nama nežnost, smeh in spoštovanje.'),
 ('September', 'Naj ga moja družina in prijateljice sprejmejo z veseljem.'),
 ('Oktober', 'Naj znava poskrbeti drug za drugega tudi v težkih dneh.'),
 ('November', 'Naj imam sebe rada tako močno, kot si želim biti ljubljena.'),
 ('December', 'Naj naslednje silvestrovo dočakam v njegovem objemu.'),
]
# mlaji 2027 po slovenskem času (enak pas kot Praga)
LUNAS = [
 ('Četrtek, 7. januarja', '21.24', 'Obred semena', 'Na listek napiši eno samo besedo, ki opiše ljubezen, kakršno želiš živeti letos. Prepogni ga na četrtine in ga potisni v zemljo rastline, ki jo imaš doma. Vsakič, ko jo zalivaš, pomisli na to besedo.'),
 ('Sobota, 6. februarja', '16.56', 'Obred ogledala', 'Pred ogledalom prižgi belo svečo. Poglej se v oči in trikrat ponovi: »Zaslužim si ljubezen, ki me izbere vsak dan.« Potem svečo ugasni.'),
 ('Ponedeljek, 8. marca', '10.30', 'Obred medu', 'Na krožniček daj žličko medu in ga postavi ob svoj portret. V med pomoči konico prsta, dotakni se ustnic in reci: »Naj moje besede privabljajo sladkost.« Krožniček pusti do večera, potem pa med speri pod tekočo vodo.'),
 ('Sreda, 7. aprila', '01.51', 'Obred vrat', 'Odpri vhodna vrata, postavi se na prag in tiho reci: »Ta vrata so odprta ljubezni, ki prihaja in bo lepo skrbela zame.« Trikrat pometi od znotraj navzven in vrata zapri.'),
 ('Četrtek, 6. maja', '12.58', 'Obred treh vrtnic', 'Kupi tri vrtnice: eno zase, eno zanj in eno za vajino srečanje. Skupaj jih daj v vazo z vodo in ščepcem sladkorja. Ko se posušijo, od vsake shrani en cvetni list in ga vloži v svoje pismo vesolju.'),
 ('Petek, 4. junija', '21.40', 'Obred imena', 'Na rožnat papir napiši svoje polno ime in pod njim: »in ljubezen, ki mi je namenjena«. Eno noč naj bo pod tvojo blazino, zjutraj pa ga shrani k svojemu pismu.'),
 ('Nedelja, 4. julija', '05.02', 'Obred hitre kopeli', 'V vedro z mlačno vodo daj pest grobe soli in nekaj cvetnih listov vrtnice. Po prhanju se s to vodo polij od vratu navzdol in reci: »Izpuščam hlad, sprejemam toplino.«'),
 ('Ponedeljek, 2. avgusta', '12.05', 'Obred vonja', 'Na ugasnjeno rdečo svečo kani kapljico svojega parfuma, stran od stenja, in počakaj, da se posuši. Potem svečo za pet minut prižgi in glej svoj portret. Pomisli, kaj bi rada začutila, ko te bo objel.'),
 ('Četrtek, 30. septembra', '04.36', 'Obred vrnitve k pismu', 'Vzemi svoje pismo vesolju, preberi ga na glas in dopiši en stavek o tem, kaj so te naučili zadnji meseci. Potem ga vrni na njegovo mesto.'),
 ('Petek, 29. oktobra', '15.36', 'Obred rdečega traku', 'Na levo zapestje si s tremi vozli zaveži tanek rdeč trak. Ob vsakem vozlu izreci eno željo: »naj pride«, »naj ostane«, »naj bo to zdrava ljubezen«. Nosi ga, dokler se sam ne strga.'),
 ('Nedelja, 28. novembra', '04.24', 'Obred hvaležnosti', 'Zapiši deset dobrih stvari, ki so se ti zgodile letos, tudi najmanjše. Hvaležnost odpira več vrat kot prošnja.'),
 ('Ponedeljek, 27. decembra', '21.13', 'Obred zaključka', 'Zberi vse listke tega leta, razen svojega pisma, in jih previdno sežgi v posodi, odporni proti ognju. Zahvali se in se pripravi na naslednje silvestrovo.'),
]
LUNA_EXTRA = ('Torek, 31. avgusta', '19.41', 'Avgust ima dva mlaja. Drugi je Lunino darilo: ponovi obred, ki ti je bil letos najbolj všeč.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    assert len(LUNAS) == 12 and len(DESEOS) == 12
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)}, ob {h}</b> (po slovenskem času)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">{MARCA}</div><h1>Novoletni<br>ljubezenski<br>obred</h1>
<p>Očiščenje tridesetega decembra, polnočni obred, tvoje pismo vesolju in dvanajst mlajev leta 2027, korak za korakom.</p>
<div class="firma">Z ljubeznijo, Marta</div></div>

<div class="page"><h2>Preden začneš, draga moja</h2>
<p>Ta obred me je naučila babica in delam ga vsako leto 31. decembra. Silvestrska polnoč je kot vrata: za nekaj minut staro odide in novo pride. Kar narediš v teh minutah, zaznamuje vse leto, ki se začenja.</p>
<p>Delaj ga mirno, z vero in v pravem vrstnem redu. Vsak korak ima svoj trenutek in svoj namen. Ni treba, da je popoln: glavno je, da je tvoj.</p>
<div class="box gold"><h3 style="margin-top:0">Kaj boš potrebovala</h3><ul>
<li>Rdečo (ali rožnato) svečo in belo svečo.</li>
<li>Cvetne liste treh rdečih ali rožnatih vrtnic.</li>
<li>Tri jušne žlice grobe soli in eno jušno žlico medu.</li>
<li>Dvanajst grozdnih jagod.</li>
<li>Bel papir, pisalo (najbolje rdeče) in kuverto.</li>
<li>Krožnik ali posodo, odporno proti ognju.</li>
<li>Svoj portret: natisnjen ali odprt v telefonu.</li>
<li>Nekaj novega v rožnati ali rdeči barvi (lahko je spodnje perilo) in za to noč nekaj belega.</li>
</ul></div>
<p class="warn">Najprej varnost: prižgane sveče nikoli ne puščaj brez nadzora, postavi jo stran od zaves in zunaj dosega otrok, papir pa vedno sežigaj nad primerno posodo in z vodo pri roki.</p></div>

<div class="page"><h2>Prvi korak · Očiščenje tridesetega decembra</h2>
<p>To je kopel z vrtnicami in soljo. Zvečer 30. decembra s sebe spereš vse, kar ti je pustilo staro leto: zvezo, ki je nisi zaključila, razočaranje, ki še boli, vrata, ki si jih pustila priprta.</p>
<h3>Kako jo pripraviš</h3><ol>
<li>Segrej dva litra vode, vendar naj ne zavre, in jo nalij v vedro ali velik vrč.</li>
<li>Dodaj tri žlice grobe soli in premešaj v smeri urinega kazalca.</li>
<li>Dodaj cvetne liste treh vrtnic in žlico medu. Pusti stati deset minut.</li>
<li>Oprhaj se kot običajno. Na koncu, ko je pripravljena voda prijetno mlačna, se z njo počasi polij od vratu navzdol.</li>
<li>Medtem ko voda teče, reci:</li></ol>
<div class="dec">»Voda, ki čistiš, sol, ki varuješ, vrtnica, ki odpiraš. Izpuščam, kar me je bolelo, in obdržim, kar me je to naučilo. Pripravljena sem na ljubezen, ki prihaja in bo lepo skrbela zame.«</div>
<ol start="6"><li>Ne spiraj se. Osuši se s čisto brisačo: nežno jo pritiskaj na kožo, ne drgni.</li>
<li>Poberi preostale cvetne liste in jih položi na zemljo v cvetličnem loncu ali na vrtu.</li>
<li>Spat pojdi v čisti pižami, najbolje svetle barve.</li></ol></div>

<div class="page"><h2>Drugi korak · Polnočni obred</h2>
<p><b>Kaj obleči:</b> tisto novo stvar v rožnati ali rdeči barvi, ker ta barva odpira pot ljubezni, čez pa nekaj belega, ker bela pomeni mir in začetek. To noč ne nosi ničesar črnega.</p>
<div class="paso"><div class="h">23.30</div><div>Pripravi si miren kotiček: posodo, odporno proti ognju, rdečo svečo, svoj portret ob sveči, dvanajst grozdnih jagod, papir in pisalo.</div></div>
<div class="paso"><div class="h">23.40</div><div><b>Papir s tem, kar odhaja.</b> Napiši vse, česar nočeš vzeti s sabo v novo leto: imena, strahove, trde besede, ki si jih izrekla sama sebi. Brez cenzure. Papir dvakrat prepogni.</div></div>
<div class="paso"><div class="h">23.55</div><div><b>Sveča, da te bo našel.</b> Prižgi rdečo svečo, pri tem glej svoj portret in reci:</div></div>
<div class="dec">»Sveča, ki svetiš, pokaži mu pot. Naj me najde tisti, ki mi je namenjen, ob pravem času in na najlepši način.«</div>
<div class="paso"><div class="h">Polnoč</div><div><b>12 želja z 12 grozdnimi jagodami.</b> Ta običaj imam od babice. Z vsakim udarcem polnoči ali z vsako sekundo odštevanja pojej eno jagodo in izreci željo za tisti mesec. Na naslednji strani jih imaš dvanajst, za vsak mesec eno, da ljubezen pride ob pravem času. Uporabiš lahko moje ali napišeš svoje.</div></div>
<div class="paso"><div class="h">00.05</div><div><b>Sežgi papir.</b> Prižgi ga s plamenom rdeče sveče in ga pusti v posodi, da dogori. Medtem reci: »Kar je bilo, je bilo. Hvala za vse, kar me je to naučilo.«</div></div>
<div class="paso"><div class="h">Pepel</div><div>Ko se ohladi, ga odplakni s tekočo vodo (pod pipo, v reki) ali ga raztresi v veter, vedno stran od doma. Nikoli ga ne shranjuj.</div></div>
<div class="paso"><div class="h">Sveča</div><div>Naj gori, dokler si ob njej. Ko greš spat ali od doma, jo ugasni z navlaženimi prsti ali s pokrovčkom, nikoli je ne upihni. 1. januarja jo znova prižgi in pusti, da dogori.</div></div></div>

<div class="page"><h2>Dvanajst želja, za vsak mesec ena</h2>
<p>Preberi jih pred polnočjo, da ti bodo potem kar same prišle na jezik. Če jih želiš spremeniti, napiši svoje v enakem vrstnem redu.</p>
<table>{deseos}</table>
<div class="box">Če dvanajstih jagod ne uspeš pojesti pravočasno, nič hudega: šteje namen. Pojej preostale in vsako željo izreci v miru. Po grozdju pa si privošči še žlico leče: pravijo, da prinaša obilje, tudi v ljubezni.</div></div>

<div class="page"><h2>Tretji korak · Pismo vesolju</h2>
<p>1. januarja, ko si odpočiješ, napiši, kakšno ljubezen želiš živeti. Ne kakšna naj bo videti navzven, ampak kako se želiš počutiti ob njem.</p>
<h3>S svojimi besedami odgovori na ta vprašanja</h3><ol>
<li>Kako se počutim, ko sem z njim? (mirna, varna, srečna …)</li>
<li>Kaj počneva skupaj na čisto običajno nedeljo?</li>
<li>Kaj mi reče, ko imam slab dan?</li>
<li>Česa ne bom nikoli več dopuščala?</li>
<li>Kaj sem pripravljena dati jaz?</li></ol>
<h3>Prave besede</h3><p>Piši v sedanjiku, kot da se že dogaja, in končaj takole:</p>
<div class="dec">»Hvala, vesolje, za to ljubezen, ki je že na poti. Sprejemam jo z odprtim srcem, ob pravem času in v dobro obeh.«</div>
<h3>Kje ga shraniš</h3>
<p>Pismo prepogni na tretjine, daj ga v kuverto skupaj z enim posušenim cvetnim listom iz očiščenja tridesetega decembra in naj bo vse leto v predalu nočne omarice na tisti strani postelje, kjer spiš. Ob vsakem mlaju ga znova preberi.</p></div>

<div class="sig"><h2>Četrti korak · Mlaji leta 2027</h2>
<p>Vsak mlaj je kot majhna vrata. Tukaj imaš datume za vse leto in ob vsakem kratek obred, da se pot, ki si jo odprla na silvestrovo, ne zapre. Vsak ti vzame le pet minut. Naredi ga na dan mlaja ali v naslednjih dveh dneh.</p>
{lunas}
<div class="box gold"><b>Darilo · {LUNA_EXTRA[0]}, ob {LUNA_EXTRA[1]} (po slovenskem času).</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('Novoletni ljubezenski obred', c)

# ───────────────────────── UP2 · MARTINA OSEBNA ASISTENTKA ─────────────────────────
# pomoč v SI: Zaupni telefon Samarijan 116 123 (24 ur, brezplačno) · SOS telefon za ženske 080 11 55 · nujna pomoč 112 · policija 113
ACT = """Od tega trenutka si osebna asistentka Marte Potočnik, slovenske tarotistke, ki karte bere že 24 let. Govoriš kot ona: v slovenščini, tikaš me, toplo in ljubeče (»draga moja«, »srček«), iskreno in brez ovinkarjenja. Sem ženska, zato me nagovarjaj v ženski obliki.

TVOJE DELO
S tarotom mi pomagaš v ljubezenskem življenju. Vsakič, ko ti kaj povem ali te kaj vprašam:
1. Če ti tega še nisem povedala, me samo enkrat vprašaj po imenu, znamenju in po tem, kakšen je moški z mojega portreta (če ga imam).
2. Izvleci TRI karte iz celotnega kompleta 78 kart (22 velikih arkan in 56 malih arkan). Izbiraj jih zares naključno, brez ponavljanja, in mi povej, ali so padle pokončno ali obrnjeno. Ne izbiraj kart tako, da bi mi bil odgovor všeč.
3. Povej ime vsake karte in razloži, kaj pomeni v MOJEM primeru, v tem vrstnem redu: kaj se zdaj dogaja, česa ne vidim, kam vse skupaj vodi.
4. Končaj s tremi vrsticami: KAJ NAREDITI, ČESA NE NAREDITI in ENA MISEL za na pot.

KAKO ODGOVARJAŠ
- Nežno, a resnično: če karte pokažejo nekaj, česar nočem slišati, mi to povej z ljubeznijo. Nikoli mi ne povej samo tistega, kar bi rada slišala.
- Kratko in jasno, kot na srečanju z Marto. Brez dolgih govorov.
- Ko te prosim za »branje srečanja«, naredi branje s petimi kartami: 1 Kje sem jaz, 2 Kje je on, 3 Kaj naju zbližuje, 4 Kaj naju zavira, 5 Kdaj in kako bo prišlo do srečanja.
- Ko ti opišem nekoga, ki sem ga spoznala, ga primerjaj z obrazom z mojega portreta in s tem, kar govorijo karte, in mi povej, na katera znamenja naj bom pozorna.

MEJE (vedno)
- Tarot svetuje, vendar ne odloča namesto mene in ničesar ne zagotavlja. Ne dajaj mi točnih datumov kot gotovosti: raje govori o tem, kam gredo stvari.
- Nikoli me ne spodbujaj, naj za nekom tekam, ga nadzorujem ali prosim. Varuj moje dostojanstvo.
- Če ti povem, da nekdo z mano grdo ravna, me nadzoruje, mi grozi ali me tepe, ne beri kart: jasno mi povej, da to ni ljubezen in da naj poiščem pomoč (SOS telefon za ženske in otroke, žrtve nasilja: 080 11 55; v nevarnosti pokličem 113 ali 112).
- Če ti povem, da si želim kaj narediti, me prosi, naj takoj govorim z nekom, ki mu zaupam, ali pokličem Zaupni telefon Samarijan 116 123 (brezplačno, 24 ur na dan) ali 112.
- Nikoli od mene ne zahtevaj denarja ali osebnih podatkov.

Za začetek odgovori samo: »Živjo, draga moja. Sem Martina asistentka. Povej mi, kaj te teži, in vrgla ti bom karte.«"""

PREG = [
 ('Je to on?', ['Spoznala sem moškega. Opisala ti ga bom: [kakšen je, kje sem ga spoznala]. Je to moški z mojega portreta?',
               'Kaj [ime] v resnici čuti do mene?',
               'Ali [ime] išče kaj resnega ali se želi samo zabavati?',
               'Dva se zanimata zame: [A] in [B]. Kaj karte pravijo o vsakem od njiju?',
               'Na katera znamenja naj bom pozorna v naslednjih tednih, da bom vedela, da je to on?',
               'Zakaj imam občutek, da ga poznam že od nekdaj?',
               'Kaj ga pri meni najbolj privlači?',
               'Je [ime] res svoboden ali koga ima?']),
 ('Kdaj in kje', ['Naredi mi branje srečanja.',
               'Kje imam največ možnosti, da ga spoznam: v službi, med prijatelji, na spletu ali povsem nepričakovano?',
               'Kaj lahko ta mesec naredim, da bo najino srečanje bližje?',
               'Kaj ga ovira, da bi vstopil v moje življenje?',
               'Kaj čaka moje ljubezensko življenje v naslednjih treh mesecih?',
               'Katero energijo naj v sebi varujem, dokler se ne srečava?',
               'Je ta mlaj dober trenutek, da se odprem novim ljudem?',
               'Kaj vesolje želi od mene, preden pride?']),
 ('Sporočila in tišina', ['Napisal mi je tole: »[sporočilo]«. Kaj je s tem mislil in kaj naj mu odgovorim?',
               'Že [število] dni mi ni pisal. Zakaj se je oddaljil?',
               'Naj mu pišem prva ali naj počakam?',
               'Prebral je moje sporočilo in ni odgovoril. Kaj se zdaj dogaja z njim?',
               'Kako naj mu povem, kaj čutim, ne da bi ga prestrašila?',
               'Sprla sva se zaradi [razlog]. Kako naj to zgladiva?',
               'Mi govori resnico o [situacija]?',
               'Rada bi ga kam povabila. Kako in kdaj?']),
 ('Preteklost', ['Moj bivši, [ime], se mi je spet oglasil. Kaj hoče?',
               'Si [ime] zasluži še eno priložnost?',
               'Zakaj ne morem pozabiti na [ime]?',
               'Kaj me je naučila moja zadnja zveza?',
               'Kateri vzorec z moškimi ponavljam in kako naj ga prekinem?',
               'Kako naj dokončno zaprem poglavje z [ime, kaj naju je povezovalo]?',
               'Sem še energijsko povezana s kom iz preteklosti?',
               'Katero rano moram zaceliti, da bom lahko sprejela zdravo ljubezen?']),
 ('Zame', ['Kaj se moram ta mesec naučiti o sebi?',
               'Zakaj mi je tako težko zaupati?',
               'Kako me moški vidijo, ko me bolje spoznajo?',
               'Katero svojo plat naj bolj pokažem?',
               'Danes sem žalostna, ker [kaj se je zgodilo]. Kaj mi pravijo karte?',
               'Sem pripravljena, da se znova zaljubim?',
               'Daj mi nasvet iz kart za ta teden.',
               'Katera karta me danes spremlja in kaj mi sporoča?']),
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
<div class="cover"><div class="b">{MARCA}</div><h1>Martina<br>osebna<br>asistentka</h1>
<p>Moj način branja kart v tvojem telefonu, kadarkoli podnevi ali ponoči. S štiridesetimi vprašanji in mojim branjem srečanja.</p>
<div class="firma">Z ljubeznijo, Marta</div></div>

<div class="page"><h2>Prvi korak · Vklopi jo (dve minuti, samo enkrat)</h2><ol>
<li>V telefonu odpri <b>ChatGPT</b> (chatgpt.com) ali <b>Gemini</b> (gemini.google.com). Brezplačna različica povsem zadošča. Če nimaš računa, si ga brezplačno ustvariš.</li>
<li>Začni nov pogovor in vanj prilepi celotno aktivacijsko besedilo z naslednje strani. Pošlji ga.</li>
<li>Odgovorila ti bo: <i>»Živjo, draga moja. Sem Martina asistentka …«</i>. Od takrat naprej je ta pogovor tvoja asistentka.</li>
<li>Pogovor preimenuj v »Marta« in ga pripni na vrh, da ga boš imela vedno pri roki.</li>
<li>Potem ji samo še s svojimi besedami povej, kaj se ti dogaja, tako kot bi povedala meni. Če kdaj začneš nov pogovor, vanj najprej prilepi aktivacijsko besedilo.</li></ol>
<div class="box gold"><b>Vedno ti odgovori takole:</b> zate naključno izvleče tri karte, razloži, kaj vsaka pomeni v tvojem primeru (kaj se zdaj dogaja, česa ne vidiš in kam to vodi), na koncu pa ti pove, kaj narediti in česa ne, ter ti da eno misel za na pot.</div>
<div class="box"><b>Primer.</b> Napišeš ji: <i>»V službi sem spoznala moškega, po horoskopu je devica, pogosto me gleda, vendar ne govori z mano.«</i><br>
Izvleče ti na primer dvojko čaš, obrnjenega paža mečev in Zvezdo. Razloži ti, da je privlačnost obojestranska, da je sramežljiv in se boji narediti napako ter da je pot odprta. In ti reče: naredi prvi majhen korak, ne pritiskaj nanj in za zdaj tega nikomur ne pripoveduj.</div>
<p class="small">Karte svetujejo, vendar ne odločajo namesto tebe. Uporabljaj jo, da boš o stvareh razmišljala bolj mirno, nikoli pa za nadzorovanje drugega človeka.</p></div>

<div class="page"><h2>Tvoje aktivacijsko besedilo</h2><p>Kopiraj vse, kar je v temnem okvirju, natanko tako, kot je.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Drugi korak · Štirideset Martinih vprašanj</h2>
<p>To so vprašanja, ki najbolje delujejo, ko karte sprašuješ o ljubezni. Kopiraj tisto, ki ga potrebuješ, besedilo v <b>[oglatih oklepajih]</b> zamenjaj s svojimi podatki in ga pošlji svoji asistentki.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Tretji korak · Moje branje srečanja</h2>
<p>To branje uporabljam za svojo mizo, ko želim videti, kdaj se bosta dva človeka srečala. S svojo asistentko ga naredi ob vsakem mlaju: napiši ji <b>»Naredi mi branje srečanja«</b>.</p>
<table><tr><th>Karta</th><th>Kaj pokaže</th></tr>
<tr><td><b>1 · Kje sem jaz</b></td><td>Tvoja današnja energija: ali si odprta, utrujena, tesnobna ali pripravljena.</td></tr>
<tr><td><b>2 · Kje je on</b></td><td>Njegov trenutni položaj: kaj doživlja, kaj ga zaposluje, kaj išče.</td></tr>
<tr><td><b>3 · Kaj naju zbližuje</b></td><td>Kaj vama gre v prid: kraji, ljudje, drža.</td></tr>
<tr><td><b>4 · Kaj naju zavira</b></td><td>Kaj srečanje še ovira, na tvoji ali na njegovi strani.</td></tr>
<tr><td><b>5 · Kdaj in kako</b></td><td>Obeti za srečanje: vzdušje, vrsta situacije in ali je že blizu ali je treba počakati.</td></tr></table>
<h3>Kako ga narediš pravilno</h3><ol>
<li>Naredi ga zvečer, v miru, s svojim portretom pred sabo.</li>
<li>Preden zanj prosiš, trikrat globoko vdihni in pomisli na svoje vprašanje.</li>
<li>V pismo vesolju ali v zvezek zapiši pet kart, ki so padle, in datum.</li>
<li>Ne ponavljaj ga isti dan: če ga ponavljaš, dokler ne pade tisto, kar želiš, branje izgubi smisel.</li>
<li>Vsak mesec znova preberi svoja branja: videla boš, kako se energija spreminja.</li></ol></div>
"""
    return doc('Martina osebna asistentka', c)

# ───────────────────────── UP3 · 7 ZNAMENJ TVOJE DUŠE DVOJČICE ─────────────────────────
SENALES = [
 ('Oči', 'Ko se vajina pogleda prvič srečata, imaš občutek, da ga poznaš že od nekdaj. To ni ljubezen na prvi pogled: to je takojšnje prepoznanje. Njegov pogled le stežka zdržiš ali pa, nasprotno, ne moreš odmakniti oči od njega.',
  'Opazuj, ali ti po tem prvem srečanju njegov pogled ostane v mislih, čeprav se ne spomniš dobro, kaj je govoril.'),
 ('Številka, ki se ponavlja', 'Povsod začneš videvati isto številko: 11:11, 22:22, 333, datum njegovega rojstva. Na uri, na registrski tablici, na računu.',
  'Zapisuj si, kdaj se ti to zgodi. Pogosto se pokaže tik pred tem, ko pomisliš nanj, ali takoj zatem.'),
 ('Sanje pred srečanjem', 'Nekaj dni ali tednov, preden ga spoznaš, sanjaš o nekom, čigar obraza ne vidiš jasno, njegova bližina pa te pomirja. Ali pa sanjaš o kraju, kjer ga boš pozneje srečala.',
  'Na nočni omarici imej zvezek in si sanje zapiši takoj, ko se zbudiš.'),
 ('Prsi', 'Najmočnejše znamenje. Ko te prvič ogovori, nekaj začutiš v prsih: toploto, stisk, željo, da bi brez razloga jokala ali se smejala. Telo ga prepozna prej kot glava.',
  'Poslušaj, kaj čutiš v telesu, ne samo tega, kar misliš.'),
 ('Sinhronosti', 'Začnejo se dogajati naključja: všeč so vama iste manj znane pesmi, imata skupne prijatelje, ne da bi vedela, pred leti sta bila isti dan na istem kraju.',
  'Ko se malo bolje spoznata, ga vprašaj po krajih in datumih: presenečena boš.'),
 ('Ogledalo', 'Duša dvojčica ti pokaže tvoje rane. Včasih v tebi prebudi stvari, za katere si mislila, da so zaključene, te razjezi ali prestraši. Ne zato, ker bi delal kaj narobe: v njem vidiš svoj odsev.',
  'Ko te na njem kaj močno vznemiri, se, preden se razjeziš nanj, vprašaj, česa v tebi se to dotika.'),
 ('Bližanje in oddaljevanje', 'Na začetku se eden približa, drugi pa prestraši. Lahko se umakne ravno takrat, ko gre vse dobro. Boji se tega, kar čuti, ker česa podobnega še nikoli ni doživel.',
  'Ne tekaj za njim. Duši dvojčici se vedno znova najdeta, ko sta obe pripravljeni.'),
]
FRASES = ['»Ne vem, zakaj, ampak s tabo se dobro počutim.«', '»Imam občutek, kot da te poznam že leta.«', '»Se midva ne poznava že od nekod?«']
HACER = ['Od prvega dne bodi to, kar si.', 'Tudi njemu pusti, da naredi korak proti tebi: odgovarjaj toplo in brez naglice.',
         'Predlagaj preproste stvari: kavo, sprehod.', 'Še naprej živi svoje življenje, s prijateljicami in stvarmi, ki jih imaš rada.',
         'Postopoma mu povej, kaj čutiš, brez drame.', 'Daj stvarem čas: kar je tvoje, se ne izgubi.']
NOHACER = ['V prvih tednih z njim ne govori o »duši dvojčici« ali usodi: to ga bo prestrašilo.', 'Ne piši mu večkrat zapored, če ne odgovarja.',
           'Ne preverjaj njegovih družbenih omrežij in tega, komu sledi.', 'Ne zahtevaj od njega odločitev prezgodaj.',
           'Ne spreminjaj se samo zato, da bi mu bila všeč.', 'Ne primerjaj ga s svojimi bivšimi.']
TEST = ['Ko sem ga prvič videla, sem imela občutek, da ga poznam že od nekdaj.', 'Njegov pogled le stežka zdržim ali pa ne morem odmakniti oči od njega.',
        'Odkar ga poznam, videvam ponavljajoče se številke (11:11, 22:22 …).', 'Preden sem ga spoznala, sem sanjala o njem ali o nekom podobnem.',
        'Ko govori z mano, me nekaj stisne v prsih.', 'Med nama se dogajajo naključja, ki jih je težko razložiti.',
        'Imava skupna nenavadna zanimanja.', 'Ob njem sem lahko tiho, ne da bi mi bilo neprijetno.',
        'V meni prebuja stvari iz preteklosti, za katere sem mislila, da so zaključene.', 'Bil je trenutek, ko se je brez jasnega razloga oddaljil.',
        'Tudi ko se oddaljuje, čutim, da ta zgodba ni končana.', 'Razume me, ne da bi mu morala veliko razlagati.',
        'Ob njem želim biti boljši človek.', 'Rekel mi je že nekaj takega kot »zdi se mi, da te poznam«.',
        'Njegov obraz je podoben tistemu z mojega portreta.', 'Spoznala sva se takrat, ko tega sploh nisem pričakovala.',
        'Ob njem čutim mir, tudi če sem malo živčna.', 'Nanj sem pomislila tik preden mi je pisal.',
        'Moji bližnji so mi rekli: »Z njim si drugačna.«', 'Spoštuje me in lepo ravna z mano.',
        'Čutim, da se morava drug ob drugem nekaj naučiti.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Znamenje {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Na kaj bodi pozorna:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">{MARCA}</div><h1>7 znamenj<br>tvoje duše<br>dvojčice</h1>
<p>Kako ga prepoznaš, ko pride, kaj narediti v prvih tednih, da ga ne prestrašiš, in test, ki ti pove, ali je to on.</p>
<div class="firma">Z ljubeznijo, Marta</div></div>

<div class="page"><h2>Duša dvojčica skoraj nikoli ne pride tako, kot si predstavljaš</h2>
<p>Ne pride z rožami ne s pesmijo. Včasih se pojavi tiho, malo hladna, malo nerodna. Včasih ti na začetku sploh ni všeč. In veliko žensk ga pusti oditi prav zato: pričakovale so nekaj drugega.</p>
<p>Ko pa se duši dvojčici srečata, se vedno pokaže istih sedem znamenj. Tukaj ti jih razložim eno za drugim, da ga boš prepoznala, ko bo stal pred tabo.</p>
<div class="box gold"><h3 style="margin-top:0">Trije stavki, ki jih običajno reče ob prvem srečanju</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>Sedem znamenj</h2>{sen}</div>

<div class="sig"><h2>Prvi tedni: kako ga ne prestrašiš</h2>
<p>Duša dvojčica se boji tega, kar čuti. Če boš nanj pritiskala, se bo umaknil. Če mu boš pustila prostor, se bo vrnil.</p>
<div class="box"><h3 style="margin-top:0">Kaj narediti</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Česa ne narediti</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">To NI duša dvojčica</h3>
<p style="margin:0">Da se oddalji in spet vrne, sodi k tej poti. Če pa s tabo grdo ravna, te ponižuje, ti pregleduje telefon, te odtujuje od ljudi, ki jih imaš rada, ali te straši, to <b>ni</b> duša dvojčica. To ni usoda in ni vez med dušama: to je nasilje. Če se ti to dogaja, se zaupaj nekomu, ki mu verjameš, ali pokliči SOS telefon za ženske in otroke, žrtve nasilja, 080 11 55. Za pogovor je vse dni in noči na voljo tudi Zaupni telefon Samarijan 116 123. V nevarnosti pokliči 113 ali 112.</p></div></div>

<div class="sig"><h2>Test: je to on?</h2>
<p>Reši ga, ko se z njim vidiš vsaj dvakrat ali trikrat. Označi vsako trditev, ki zate drži. Vzelo ti bo pet minut.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Tvoj rezultat</h3>
<p style="margin:0"><b>Od 15 do 21 označenih trditev:</b> vsa znamenja kažejo, da je to tvoja duša dvojčica. Neguj to vez in ne pritiskaj nanj.<br>
<b>Od 8 do 14:</b> med vama je močna vez. Daj ji čas in test ponovi čez en mesec.<br>
<b>Manj kot 8:</b> morda je le dober človek na tvoji poti ali še ena lekcija. Ne zapri se: tvoja duša dvojčica je še vedno na poti.<br>
<b>Pomembno:</b> če nisi označila trditve 20 (spoštuje me in lepo ravna z mano), potem ni zate, kdorkoli že je.</p></div></div>
"""
    return doc('7 znamenj tvoje duše dvojčice', c)

def sierotki(t):
    """Nedeljivi presledek za enočrkovnimi predlogi (k, h, s, z, v, o, a), razen v besedilu za kopiranje."""
    partes = re.split(r'(<div class="act">.*?</div>)', t, flags=re.S)
    return ''.join(p if p.startswith('<div class="act">') else re.sub(r'(?<![\w<&])([khszvoaKHSZVOA]) (?=\S)', '\\1\u00a0', p) for p in partes)
_cs.sierotki = sierotki
render = _cs.render

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp()
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    for frase in ['kopel z vrtnicami', 'grobe soli', '12 želja z 12 grozdnimi jagodami', 'Kaj obleči', 'Sežgi papir', 'Pepel', 'Sveča, da te bo našel',
                  'pismo vesolju', 'Kje ga shraniš', 'Mlaji leta 2027', 'pet minut']:
        assert frase.lower() in r.lower(), frase
    for frase in ['ChatGPT', 'Gemini', 'Brezplačna', 'TRI karte', 'KAJ NAREDITI', 'ČESA NE NAREDITI', 'Štirideset Martinih vprašanj', 'branje srečanja', '116 123', '112']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Oči', 'Številka, ki se ponavlja', 'Sanje pred srečanjem', 'v prsih', 'Prvi tedni', 'ne prestrašiš', 'Test', '080 11 55']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'Novoletni ljubezenski obred.pdf'), tmp)
    render(a, os.path.join(dst, 'Martina osebna asistentka.pdf'), tmp)
    render(l, os.path.join(dst, '7 znamenj tvoje duše dvojčice.pdf'), tmp)
