# -*- coding: utf-8 -*-
"""TSL finlandeses (fi-FI, «sinä», lectora mujer) de Rakkauden muotokuva (Retrato del Amor FI, 22/12/2026): clon de RA_NO.
Precios: tabla internacional fija 59,90/39,90/20,90/59,90 US$, tachado al doble. Experta: Martta Jokinen."""
from tsl_textos import P, linea, campos, incluye, O

PRECIOS_RA_FI = {1: (59.90, 119.80), 2: (39.90, 79.80), 3: (20.90, 41.80), 4: (59.90, 119.80)}

UI_FI = dict(eyebrow='Odota &middot; älä sulje vielä', cierre='Jos otat mukaasi vielä yhden asian, olkoon se',
             pd='P.S.', h1='Jos otat mukaasi vielä jotain,<br>olkoon se <em>tämä</em>.',
             legal='Hinta: {price} (normaalihinta: %%TACHADO%%). Kertamaksu, joka veloitetaan samalta kortilta, jolla maksoit tilauksesi.<br>Napauttamalla painiketta hyväksyt myyntiehdot, mukaan lukien tällä sivulla näkyvän summan veloittamisen tästä lisätarjouksesta.')

RA_FI = {
 1: dict(
  carga='Tallennan muotokuvaasi…',
  relato=P('Muotokuvasi on jo piirretty.', 'Mutta kortit näyttivät minulle vielä yhden asian.', 'Jokin päättyvästä vuodesta <em>roikkuu yhä sinussa kiinni</em>.'),
  bajada='Juuri tämä avaa hänen tiensä sinun luoksesi.',
  icono='🥂', ficha_small='Sinun uudenvuodenaattosi', producto='Uudenvuoden rakkausrituaali',
  linea=linea(('Tänään', 'Sinulla on hänen kasvonsa'), ('31. joulukuuta', 'Teet rituaalin'), ('2027', '12 uuttakuuta johdattaa häntä')),
  campos=campos(('Valo, joka johdattaa häntä', '%s kynttilä, sytytettynä kello %s muotokuvasi vieressä' % (O('vaaleanpunainen'), O('23.47'))),
                ('Mistä päästät irti 30. joulukuuta', 'kylpy, jossa on %s ja %s, niillä sanoilla, jotka annan sinulle' % (O('ruusuja'), O('karkeaa suolaa'))),
                ('Ensimmäinen uusikuusi', '%s, ja rituaali, joka kestää %s' % (O('7. tammikuuta'), O('5 minuuttia')))),
  frases=['Rituaalisi on jo kirjoitettu…', 'Askel askeleelta, kellonaikojen kanssa…', 'Enää se täytyy vain lisätä.'],
  argumento=P('Teidän kohtaamisenne on lähellä, mutta tie ei ole vielä aivan vapaa. Suhde, jota et ole päättänyt, pettymys, joka yhä sattuu: niin kauan kuin kannat niitä mukanasi, hän kulkee sinua kohti, mutta kiertää kehää.',
              'Ja vuodessa on yksi yö, joka on erilainen: <b>uudenvuodenyön keskiyö on kuin ovi</b>. Se, mitä teet niinä muutamana minuuttina, antaa sävyn kaikille kahdelletoista tulevalle kuukaudelle.'),
  si='Kyllä, haluan uudenvuodenrituaalini',
  incluye=incluye(('30. joulukuuta tehtävä puhdistus', 'Kylpy, jossa on ruusuja ja karkeaa suolaa, jotta huuhdot pois sen, mitä vanha vuosi jätti sinuun.'),
                  ('Keskiyön rituaali', 'Mitä puet yllesi, 12 toivetta ja 12 viinirypälettä, paperi, jonka poltat, ja kynttilä, jotta hän löytää sinut.'),
                  ('Kirje universumille', 'Miten kuvailet rakkauden, jonka haluat elää, ja missä säilytät kirjettä vuoden ajan.'),
                  ('Vuoden 2027 uudetkuut', 'Päivämäärät ja viiden minuutin rituaali joka kuulle, jotta tie ei sulkeudu.')),
  remate='Kaikki tavallisilla asioilla. Saat sen PDF-tiedostona yhdessä muotokuvasi kanssa.',
  cita='Isoäitini teki tämän joka uudenvuodenaattona.<br>Kun muut kohottivat maljaa, hän avasi oven.',
  mark='hänelle avoin tie',
  pd='Uudenvuodenaatto on aivan ovella. Seuraava tällainen yö tulee vasta vuoden päästä. Lisäämme rituaalin muotokuvasi mukaan samaan sähköpostiin, eikä sinun tarvitse syöttää korttiasi uudelleen.',
  no='Ei kiitos, juhlin uuttavuotta niin kuin aina ennenkin'),
 2: dict(
  carga='Tallennan tilaustasi…',
  relato=P('Muotokuvasi on jo valmis.', 'Mutta jonain päivänä tulee epäilys.', 'Ja kello kaksi yöllä <em>sinulla ei ole ketään, keneltä kysyä</em>.'),
  bajada='Hänen kanssaan minä olen aina käden ulottuvilla, kun sydämesi alkaa lyödä nopeammin.',
  icono='🔮', ficha_small='Korttitulkintasi kello kaksi yöllä', producto='Martan henkilökohtainen avustaja',
  linea=linea(('Tapaat jonkun', 'Jokin liikahtaa sinussa'), ('Kirjoitat', 'Omin sanoin'), ('Heti perään', 'Kolme korttia ja mitä tehdä')),
  campos=campos(('Mitä kirjoitat hänelle', '”Hän on %s, hän katsoo minua usein, mutta %s”' % (O('Neitsyt'), O('ei sano mitään'))),
                ('Mitä hän vastaa', '%s, %s ja mitä sinun kannattaa tehdä tällä viikolla' % (O('Erakko'), O('Maljojen kakkonen')))),
  frases=['Avustajasi on jo valmiina…', 'Hän tulkitsee kortteja niin kuin minä…', 'Enää hänet täytyy vain lisätä.'],
  argumento=P('Niin käy vielä: tapaat jonkun etkä tiedä, onko se hän. Hän kirjoittaa sinulle, etkä tiedä, pitäisikö vastata heti. Hän on hiljaa kaksi päivää, ja sinä pyörittelet asiaa mielessäsi. Ystävä sanoo sen, minkä haluat kuulla.',
              'Siksi tein hänet: <b>minun tapani lukea kortteja, sinun puhelimessasi, mihin aikaan tahansa</b>. Lämmöllä, mutta ei vain sitä, mitä haluat kuulla.'),
  si='Kyllä, haluan sinut puhelimeeni',
  incluye=incluye(('Avustaja, joka pysyy', 'Liität tekstini yhden kerran ChatGPT:n tai Geminin ilmaisversioon. Ei tilausmaksuja.'),
                  ('Martan 40 kysymystä', 'Ne, jotka toimivat parhaiten, kun kysyt korteilta rakkaudesta.'),
                  ('Minun kohtaamistulkintani', 'Se, jota käytän omassa pöydässäni nähdäkseni, milloin kaksi ihmistä kohtaa.')),
  remate='Jo puolen tunnin vastaanotto voi maksaa enemmän kuin tämä.',
  cita='Hyvä kysymys säästää sinulta viikkoja.<br>Yksin arvailu kuluttaa sydäntä.',
  mark='varmuus siitä, mitä tehdä, kun epäilet',
  pd='Lisäämme hänet muotokuvasi mukaan samaan sähköpostiin, eikä sinun tarvitse syöttää korttiasi uudelleen. Hän kulkee taskussasi koko vuoden.',
  no='Ei kiitos, pärjään itse'),
 3: dict(
  carga='Tallennan tilaustasi…',
  relato=P('Sinulla on jo hänen kasvonsa.', 'Mutta kaksoisliekki ei juuri koskaan ilmesty niin kuin kuvittelet.', 'Moni nainen <em>tapaa hänet edes huomaamatta sitä</em>.'),
  bajada='Tämän avulla tunnistat hänet, kun hän ilmestyy.',
  icono='💞', ficha_small='Kun hän ilmestyy', producto='Kaksoisliekkisi 7 merkkiä',
  linea=linea(('Tänään', 'Sinulla on hänen kasvonsa'), ('Kohtaaminen', 'Merkit ilmestyvät'), ('1. viikko', 'Tiedät, että se on hän')),
  campos=campos(('Silmien merkki', 'mitä tapahtuu %s, kun %s' % (O('hänen katseessaan'), O('hän puhuu sinulle ensimmäistä kertaa'))),
                ('Toistuva luku', 'alat nähdä luvun %s %s' % (O('11:11'), O('aivan kaikkialla'))),
                ('Vahvin merkki', 'se, minkä tunnet %s' % O('rinnassasi ennen kuin hän sanoo nimesi'))),
  frases=['7 merkkiä on jo kirjoitettu…', 'Mukana testi siitä, onko se todella hän…', 'Enää ne täytyy vain lisätä.'],
  argumento=P('Joskus hän tulee hiljaa, vähän viileänä, ja näyttää keneltä tahansa mieheltä. Jos et tiedä, mihin katsoa, kohtelet häntä niin kuin kaikkia muitakin, ja hän lähtee.',
              'Mutta on seitsemän merkkiä, jotka toistuvat joka kerta. <b>Se, joka tuntee ne, tunnistaa hänet. Se, joka ei tunne niitä, kävelee kadulla hänen ohitseen</b>.'),
  si='Kyllä, haluan tunnistaa hänet',
  incluye=incluye(('7 merkkiä', 'Niiden joukossa silmien merkki, luku, uni ennen kohtaamista ja se, minkä tunnet rinnassasi.'),
                  ('Ensimmäiset viikot', 'Mitä tehdä ja mitä välttää, ettet pelästytä häntä pois.'),
                  ('Testi', 'Jotta tiedät, onko se hän vai joku muu.')),
  remate='Saat ne PDF-tiedostona sähköpostiisi yhdessä muotokuvasi kanssa.',
  cita='Hänen kasvonsa kertovat sinulle, kuka hän on.<br>Merkit kertovat, että hetki on nyt.',
  mark='mahdollisuus tunnistaa hänet ajoissa',
  pd='Lisäämme ne muotokuvasi mukaan samaan sähköpostiin, eikä sinun tarvitse syöttää korttiasi uudelleen.',
  no='Ei kiitos, jatkan ilman merkkejä'),
 4: dict(
  carga='Tallennan tilaustasi…',
  relato=P('Katso äitiäsi ja isoäitiäsi.', 'Kysy itseltäsi, elivätkö he rakkaudessa läpi saman kuin sinä.', 'Se ei vain muistuta: <em>se on sama tarina</em>.'),
  bajada='Juuri tämä saa tarinan päättymään sinuun.',
  icono='✂️', ficha_small='Mitä veressäsi kulkee', producto='Sukulinjan katkaiseminen',
  linea=linea(('Takanasi', 'Mitä ei koskaan päätetty'), ('Tänään', 'Miten se näkyy rakkaudessasi'), ('Katkaisu', 'Se päättyy sinuun')),
  campos=campos(('Mitä olet perinyt', '%s: %s' % (O('äitisi puolelta'), O('mies, joka lähtee'))),
                ('Mistä se katkaistaan', '%s, %s' % (O('juuri siitä tarkasta kohdasta'), O('kotona tehtävällä rituaalilla')))),
  frases=['Sukulinjasi kartta odottaa sinua…', 'Mukana tarkka kohta, josta se katkeaa…', 'Enää se täytyy vain lisätä.'],
  argumento=P('Mies, joka lähti. Se, joka ei koskaan valinnut häntä. Yksin jääminen, lasten kasvattaminen, kaiken kantaminen. Rakkaudessa se, mitä ei päätetä, periytyy veressä äidiltä tyttärelle. Niin se on kulkenut aina sinuun asti.',
              'Muotokuvasi näyttää sinulle miehen. <b>Mutta se, mikä sinulla on jo veressäsi, jatkaa omaa tietään</b>, ellei joku katkaise sitä.'),
  si='Kyllä, haluan, että se päättyy minuun',
  incluye=incluye(('Mitä olet perinyt', 'Miten piirrät sukusi naisten rakkauskartan.'),
                  ('Miten se näkyy tänään', 'Merkit sinun rakkauselämässäsi, juuri nyt.'),
                  ('Tarkka katkaisukohta', 'Se, missä tarina toistuu, jotta voit päättää sen juuri siinä.'),
                  ('Rituaali, jonka teet kotona', 'Jotta voit päättää sen omin käsin, askel askeleelta.')),
  remate='Saat sen PDF-tiedostona sähköpostiisi yhdessä muotokuvasi kanssa.',
  cita='Tee se itsesi vuoksi.<br>Mutta ennen kaikkea niiden vuoksi, jotka tulevat sinun jälkeesi.',
  mark='tämän tarinan loppu',
  pd='Tällä kertaa tämä on oikeasti viimeinen sivu, lupaan sen. Lisäämme sen muotokuvasi mukaan samaan sähköpostiin, eikä sinun tarvitse syöttää korttiasi uudelleen.',
  no='Ei kiitos, haluan mennä muotokuvaani'),
}

DS_RA_FI = {
 1: ('Odota. Älä anna rahan ratkaista tätä.', '30. joulukuuta tehtävä puhdistus, keskiyön rituaali, kirjeesi universumille ja vuoden 2027 uudetkuut. Pyöräytä pyörää vain kerran ja saat sen alennuksella.', 'Ei kiitos, jatkan ilman rituaalia'),
 2: ('Vielä yksi mahdollisuus, kultaseni.', 'Minun tapani lukea kortteja, sinun puhelimessasi, mihin aikaan tahansa, mukana Martan 40 kysymystä ja kohtaamistulkinta. Pyöräytä pyörää vain kerran.', 'Ei kiitos, jatkan ilman avustajaa'),
 3: ('Ennen kuin jatkat: vielä yksi pyöräytys.', 'Seitsemän merkkiä, jotka näkyvät, kun kaksoisliekkisi lähestyy, ja testi, josta tiedät, onko se hän. Pyöräytä pyörää vain kerran.', 'Ei kiitos, jatkan ilman merkkejä'),
 4: ('Viimeinen pyöräytys, lupaan sen.', 'Sukulinjan katkaiseminen: mitä olet perinyt sukusi naisilta, miten se näkyy rakkaudessasi tänään, ja rituaali, joka saa sen päättymään sinuun. Pyöräytä pyörää vain kerran.', 'Ei kiitos, haluan mennä muotokuvaani'),
}

# Descripción para la IA de Impul (UP4: el PDF lo escribe la IA como en FR/IT/PL/PT/CS/NO)
UP4_DESC = ('Käytännöllinen ja lämmin opas, jonka on kirjoittanut tarotlukija Martta, naisille, jotka toistavat rakkaudessa samaa tarinaa kuin äitinsä ja isoäitinsä. '
            'Siinä on neljä osaa: 1) Mitä olet perinyt: miten piirrät sukusi naisten (äidin, isoäitien, tätien) rakkauskartan ja tunnistat toistuvan kaavan. '
            '2) Miten se näkyy rakkauselämässäsi tänään: konkreettiset merkit ja kyselylomake. 3) Tarkka katkaisukohta: miten löydät kohdan, jossa tarina toistuu, ja lauseen, joka päättää sen. '
            '4) Rituaali sukulinjan katkaisemiseksi kotona, askel askeleelta, kynttilän, punaisen langan ja kirjeen avulla, ja mitä teet seuraavien 21 päivän aikana. '
            'Suomen kieli, sinuttelu, naislukija, lämmin ja symbolinen sävy, ilman lupauksia taatuista tuloksista ja ilman lääketieteellisiä neuvoja.')
