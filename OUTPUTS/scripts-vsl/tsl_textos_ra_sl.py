# -*- coding: utf-8 -*-
"""TSL eslovenos (sl, «ti», lectora mujer) de Portret ljubezni (Retrato del Amor SL, 24/12/2026): clon de RA_FI.
Precios: tabla internacional fija 59,90/39,90/20,90/59,90 US$, tachado al doble. Experta: Marta Potočnik."""
from tsl_textos import P, linea, campos, incluye, O

PRECIOS_RA_SL = {1: (59.90, 119.80), 2: (39.90, 79.80), 3: (20.90, 41.80), 4: (59.90, 119.80)}

UI_SL = dict(eyebrow='Počakaj &middot; ne zapri še', cierre='Če boš s sabo vzela še eno stvar, naj bo to',
             pd='P. S.', h1='Če boš s sabo vzela še kaj,<br>naj bo to <em>tole</em>.',
             legal='Cena: {price} (redna cena: %%TACHADO%%). Enkratno plačilo, zaračunano na isto kartico, s katero si plačala svoje naročilo.<br>Z dotikom gumba sprejmeš prodajne pogoje, vključno z zaračunanjem zneska te dodatne ponudbe, prikazanega na tej strani.')

RA_SL = {
 1: dict(
  carga='Shranjujem tvoj portret…',
  relato=P('Tvoj portret je že narisan.', 'A karte so mi pokazale še nekaj.', 'Nekaj iz leta, ki se končuje, <em>se te še vedno drži</em>.'),
  bajada='Prav to mu odpre pot do tebe.',
  icono='🥂', ficha_small='Tvoje silvestrovo', producto='Novoletni ljubezenski obred',
  linea=linea(('Danes', 'Imaš njegov obraz'), ('31. decembra', 'Narediš obred'), ('2027', '12 mlajev ga vodi k tebi')),
  campos=campos(('Luč, ki ga vodi', '%s sveča, prižgana ob %s poleg tvojega portreta' % (O('rdeča'), O('23.55'))),
                ('Kaj izpustiš 30. decembra', 'kopel z %s in %s, z besedami, ki ti jih dam' % (O('vrtnicami'), O('grobo soljo'))),
                ('Prvi mlaj', '%s in obred, ki traja %s' % (O('7. januarja'), O('5 minut')))),
  frases=['Tvoj obred je že napisan…', 'Korak za korakom, z urami…', 'Samo še dodati ga je treba.'],
  argumento=P('Vajino srečanje je blizu, vendar pot še ni povsem prosta. Zveza, ki je nisi zaključila, razočaranje, ki še boli: dokler to nosiš s sabo, hodi proti tebi, a se vrti v krogu.',
              'In v letu je ena noč, ki je drugačna: <b>silvestrska polnoč je kot vrata</b>. Kar narediš v tistih nekaj minutah, da ton vsem dvanajstim mesecem, ki prihajajo.'),
  si='Da, želim svoj novoletni obred',
  incluye=incluye(('Očiščenje 30. decembra', 'Kopel z vrtnicami in grobo soljo, da s sebe spereš, kar ti je pustilo staro leto.'),
                  ('Polnočni obred', 'Kaj obleči, 12 želja z 12 grozdnimi jagodami, papir, ki ga sežgeš, in sveča, da te bo našel.'),
                  ('Pismo vesolju', 'Kako opišeš ljubezen, ki jo želiš živeti, in kje pismo hraniš vse leto.'),
                  ('Mlaji leta 2027', 'Datumi in petminutni obred za vsak mesec, da se pot ne zapre.')),
  remate='Vse z običajnimi stvarmi. Dobiš ga v PDF-ju skupaj s svojim portretom.',
  cita='Moja babica je to delala vsako silvestrovo.<br>Ko so drugi nazdravljali, je ona odprla vrata.',
  mark='prosto pot zanj',
  pd='Silvestrovo je tik pred vrati. Naslednja takšna noč bo šele čez eno leto. Obred dodamo k tvojemu portretu v isto e-pošto in kartice ti ni treba znova vnašati.',
  no='Ne, hvala, novo leto bom praznovala kot vedno'),
 2: dict(
  carga='Shranjujem tvoje naročilo…',
  relato=P('Tvoj portret je že končan.', 'A nekega dne bo prišel dvom.', 'In ob dveh ponoči <em>nimaš nikogar, ki bi ga vprašala</em>.'),
  bajada='Z njo sem ti vedno pri roki, ko ti začne srce hitreje biti.',
  icono='🔮', ficha_small='Tvoje branje kart ob dveh ponoči', producto='Martina osebna asistentka',
  linea=linea(('Nekoga spoznaš', 'Nekaj se v tebi premakne'), ('Napišeš ji', 'S svojimi besedami'), ('Takoj zatem', 'Tri karte in kaj narediti')),
  campos=campos(('Kaj ji napišeš', '»Po horoskopu je %s, pogosto me gleda, vendar %s«' % (O('devica'), O('nič ne reče'))),
                ('Kaj ti odgovori', '%s, %s in kaj je dobro narediti ta teden' % (O('Puščavnik'), O('Dvojka čaš')))),
  frases=['Tvoja asistentka je že pripravljena…', 'Karte bere tako kot jaz…', 'Samo še dodati jo je treba.'],
  argumento=P('Zgodilo se bo: spoznala boš nekoga in ne boš vedela, ali je to on. Pisal ti bo in ne boš vedela, ali naj odgovoriš takoj. Dva dni bo tiho, ti pa boš premlevala. Prijateljica ti bo rekla tisto, kar želiš slišati.',
              'Zato sem naredila njo: <b>moj način branja kart, v tvojem telefonu, ob kateri koli uri</b>. Z ljubeznijo, a ne samo tistega, kar želiš slišati.'),
  si='Da, želim te v svojem telefonu',
  incluye=incluye(('Asistentka, ki ostane', 'Moje besedilo enkrat prilepiš v brezplačni ChatGPT ali Gemini. Brez naročnine.'),
                  ('40 Martinih vprašanj', 'Tista, ki najbolje delujejo, ko karte sprašuješ o ljubezni.'),
                  ('Moje branje srečanja', 'Tisto, ki ga za svojo mizo uporabljam, da vidim, kdaj se bosta dva človeka srečala.')),
  remate='Že pol ure pri vedeževalki lahko stane več kot to.',
  cita='Dobro vprašanje ti prihrani tedne.<br>Samotno ugibanje utruja srce.',
  mark='gotovost, kaj narediti, ko dvomiš',
  pd='Dodamo jo k tvojemu portretu v isto e-pošto in kartice ti ni treba znova vnašati. V tvojem žepu bo vse leto.',
  no='Ne, hvala, znašla se bom sama'),
 3: dict(
  carga='Shranjujem tvoje naročilo…',
  relato=P('Njegov obraz že imaš.', 'A duša dvojčica skoraj nikoli ne pride tako, kot si predstavljaš.', 'Veliko žensk <em>jo sreča, ne da bi to sploh opazile</em>.'),
  bajada='S tem ga boš prepoznala, ko se pojavi.',
  icono='💞', ficha_small='Ko se pojavi', producto='7 znamenj tvoje duše dvojčice',
  linea=linea(('Danes', 'Imaš njegov obraz'), ('Srečanje', 'Pokažejo se znamenja'), ('1. teden', 'Veš, da je to on')),
  campos=campos(('Znamenje oči', 'kaj se zgodi %s, ko %s' % (O('v njegovem pogledu'), O('te prvič ogovori'))),
                ('Številka, ki se ponavlja', '%s začneš videvati %s' % (O('11:11'), O('prav povsod'))),
                ('Najmočnejše znamenje', 'tisto, kar začutiš %s' % O('v prsih, še preden izgovori tvoje ime'))),
  frases=['7 znamenj je že napisanih…', 'S testom, ali je to res on…', 'Samo še dodati jih je treba.'],
  argumento=P('Včasih pride tiho, malo hladen in videti kot kateri koli moški. Če ne veš, na kaj biti pozorna, z njim ravnaš kot z vsemi drugimi in odide.',
              'A obstaja sedem znamenj, ki se vsakič ponovijo. <b>Katera jih pozna, ga prepozna. Katera jih ne pozna, gre na ulici mimo njega</b>.'),
  si='Da, želim ga prepoznati',
  incluye=incluye(('7 znamenj', 'Med njimi znamenje oči, številka, sanje pred srečanjem in tisto, kar začutiš v prsih.'),
                  ('Prvi tedni', 'Kaj narediti in čemu se izogniti, da ga ne prestrašiš.'),
                  ('Test', 'Da boš vedela, ali je to on ali kdo drug.')),
  remate='Dobiš jih v PDF-ju po e-pošti skupaj s svojim portretom.',
  cita='Njegov obraz ti pove, kdo je.<br>Znamenja ti povedo, da je trenutek zdaj.',
  mark='možnost, da ga pravočasno prepoznaš',
  pd='Dodamo jih k tvojemu portretu v isto e-pošto in kartice ti ni treba znova vnašati.',
  no='Ne, hvala, nadaljujem brez znamenj'),
 4: dict(
  carga='Shranjujem tvoje naročilo…',
  relato=P('Poglej svojo mamo in svojo babico.', 'Vprašaj se, ali sta v ljubezni doživeli isto kot ti.', 'To ni samo podobno: <em>to je ista zgodba</em>.'),
  bajada='Prav to naredi, da se zgodba konča pri tebi.',
  icono='✂️', ficha_small='Kaj teče po tvojih žilah', producto='Prerez rodovne linije',
  linea=linea(('Za tabo', 'Kar se nikoli ni zaključilo'), ('Danes', 'Kako se kaže v tvoji ljubezni'), ('Prerez', 'Konča se pri tebi')),
  campos=campos(('Kaj si podedovala', '%s: %s' % (O('po mamini strani'), O('moški, ki odide'))),
                ('Kje se prereže', '%s, %s' % (O('prav na tisti točki'), O('z obredom, ki ga narediš doma')))),
  frases=['Zemljevid tvojega rodu te čaka…', 'S točko, kjer se pretrga…', 'Samo še dodati ga je treba.'],
  argumento=P('Moški, ki je odšel. Tisti, ki je nikoli ni izbral. Ostati sama, vzgajati otroke, nositi vse. V ljubezni se tisto, kar ni zaključeno, po krvi prenaša z matere na hčer. In tako je prišlo vse do tebe.',
              'Portret ti pokaže moškega. <b>A tisto, kar že nosiš v krvi, gre svojo pot naprej</b>, če tega nihče ne prereže.'),
  si='Da, želim, da se konča pri meni',
  incluye=incluye(('Kaj si podedovala', 'Kako narišeš ljubezenski zemljevid žensk svoje družine.'),
                  ('Kako se kaže danes', 'Znaki v tvojem ljubezenskem življenju, prav zdaj.'),
                  ('Natančna točka prereza', 'Tam, kjer se zgodba ponovi, da jo lahko prav tam zaključiš.'),
                  ('Obred, ki ga narediš doma', 'Da jo zaključiš z lastnimi rokami, korak za korakom.')),
  remate='Dobiš ga v PDF-ju po e-pošti skupaj s svojim portretom.',
  cita='Naredi to zase.<br>Predvsem pa za tiste, ki bodo prišle za tabo.',
  mark='konec te zgodbe',
  pd='Tokrat je to res zadnja stran, obljubim. Dodamo ga k tvojemu portretu v isto e-pošto in kartice ti ni treba znova vnašati.',
  no='Ne, hvala, rada bi šla k svojemu portretu'),
}

DS_RA_SL = {
 1: ('Počakaj. Naj o tem ne odloča denar.', 'Očiščenje 30. decembra, polnočni obred, tvoje pismo vesolju in mlaji leta 2027. Kolo zavrti samo enkrat in dobiš ga s popustom.', 'Ne, hvala, nadaljujem brez obreda'),
 2: ('Še ena priložnost, draga moja.', 'Moj način branja kart, v tvojem telefonu, ob kateri koli uri, s 40 Martinimi vprašanji in branjem srečanja. Kolo zavrti samo enkrat.', 'Ne, hvala, nadaljujem brez asistentke'),
 3: ('Preden greš naprej: še en vrtljaj.', 'Sedem znamenj, ki se pokažejo, ko se bliža tvoja duša dvojčica, in test, ki ti pove, ali je to on. Kolo zavrti samo enkrat.', 'Ne, hvala, nadaljujem brez znamenj'),
 4: ('Zadnji vrtljaj, obljubim.', 'Prerez rodovne linije: kaj si podedovala od žensk svoje družine, kako se to danes kaže v tvoji ljubezni, in obred, s katerim se konča pri tebi. Kolo zavrti samo enkrat.', 'Ne, hvala, rada bi šla k svojemu portretu'),
}

# Descripción para la IA de Impul (UP4: el PDF lo escribe la IA como en los demás idiomas)
UP4_DESC = ('Praktičen in topel vodnik, ki ga je napisala tarotistka Marta, za ženske, ki v ljubezni ponavljajo isto zgodbo kot njihove mame in babice. '
            'Ima štiri dele: 1) Kaj si podedovala: kako narišeš ljubezenski zemljevid žensk svoje družine (mame, babic, tet) in prepoznaš vzorec, ki se ponavlja. '
            '2) Kako se to danes kaže v tvojem ljubezenskem življenju: konkretni znaki in vprašalnik. 3) Natančna točka prereza: kako najdeš mesto, kjer se zgodba ponovi, in stavek, ki jo zaključi. '
            '4) Obred za prerez rodovne linije doma, korak za korakom, s svečo, rdečo nitjo in pismom, ter kaj narediti v naslednjih 21 dneh. '
            'Slovenski jezik, tikanje, bralka je ženska, topel in simboličen ton, brez obljub o zagotovljenih rezultatih in brez zdravniških nasvetov.')
