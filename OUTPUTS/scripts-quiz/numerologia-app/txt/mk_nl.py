# traducción holandesa de es.json -> nl.json ; uso: python3 txt/mk_nl.py
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TI=os.path.expanduser('~/Desktop/numerologia/numerologia-fr/.taller/tienda/')
lib=open(TI+'lib_nl.py').read()
ns={};exec(re.search(r"ACC=\{.*?\n9:.*?\)\}",lib,re.S)[0],ns);ACC=ns['ACC']   # textos ya aprobados, tal cual
def kv(t): return dict(l.split(': ',1) for l in t.strip().split('\n'))
ui=dict(marca='Indiase Numerologie',prod='Het Oude Indiase Numerologieritueel',guia='met Anaya Sharma',dir='ltr',
 meses='januari februari maart april mei juni juli augustus september oktober november december'.split(),dsem='MDWDVZZ',lun1=1,fecha='{d} {m}',veces=['geen enkele keer','één keer','{n} keer'])
ui.update(kv('''
b_k: Jouw persoonlijke ritueel
b_h: Hallo. Ik ben Anaya.
b_p: Om je lezing klaar te maken heb ik hetzelfde nodig als in de test: je volledige naam en je geboortedatum.
b_nom: Je volledige naam
b_nomh: Precies zoals in de test, met je volledige achternaam.
b_ph: Voornaam en achternaam
b_lla: Hoe noemen ze je?
b_llah: De naam die je elke dag hoort, of je bijnaam. Laat je dit leeg, dan gebruik ik je eerste voornaam.
b_fec: Je geboortedatum
dia: Dag
mes: Maand
ano: Jaar
b_go: Maak mijn lezing klaar
e_nom: Vul je voornaam en je achternaam in.
e_fec: Kies je volledige geboortedatum.
e_fec2: Die datum bestaat niet. Controleer de dag.
e_alf: Schrijf je naam met gewone letters van A tot Z, net als in de test.
b_priv: Je gegevens blijven op deze telefoon. Ze worden naar niemand verstuurd.
c_h: Ik maak je lezing klaar…
c1: Ik lees je datum
c2: Ik tel de letters van je naam op
c3: Ik zoek je drie knopen
c4: Ik bereken je meestergetal
n_in: Start
n_le: Lezing
n_ri: Ritueel
n_fe: Data
n_ma: Meer
volver: Terug
cerrar: Sluiten
letra: Grotere letters
hola: Hallo, {n}
i_k: Jouw meestergetal
i_b: Lees over mijn getal
i_tres: De drie getallen die je blokkeren
i_tresp: Tik op een getal en zie hoe zwaar het weegt in je naam.
i_sig: Je volgende stap
i_hoy: Jouw dag vandaag
i_hoyf: Vandaag is een sterke dag voor jou
i_preg: Om vandaag over na te denken:
i_prox: Je volgende sterke dag: {f}
i_reg: Jouw cadeaus
g1: De check van je naam
g1s: Je naam, je bijnaam en je handtekening
g2: De Geheime Gelddata 2027
g2s: Jouw dagen, maand voor maand
g3: Jouw rekenbladen
g3s: Je berekeningen, al ingevuld en klaar om te printen
s_lec: Lees je volledige lezing
s_lecs: Tien minuten. Begin met je lotsgetal.
s_n: {t}: {s}
s_ns: Vanavond, tien minuten voordat je gaat slapen.
s_esp: Kom vanavond terug
s_esps: De volgende nacht van het ritueel begint vanavond, voor het slapen.
s_cua: De vierde ochtend
s_cuas: Wat je met het vel doet.
s_d: Dag {n} van 7: {t}
s_ds: Een zin en een kleine actie.
s_fin: Je hebt je ritueel afgerond
s_fins: Lees je notities nog eens en kies je volgende sterke dag.
l_h: Jouw lezing
l_sub: Berekend met je naam en je geboortedatum.
l_leido: {a} van {b} delen gelezen
l_pdf: Bewaar mijn lezing als pdf
l_leer: Markeer als gelezen
l_ok: Gelezen
sig: Volgende
t_des: Jouw lotsgetal
t_dess: Wat je datum over je vertelt
t_dia: De dag en de planeet
t_dias: Wat er aan de hemel stond toen je werd geboren
t_nom: Jouw naamgetal
t_noms: Hoe de wereld je leest
t_rel: Je datum en je naam
t_rels: Wat je nodig hebt en wat je letters laten zien
t_blo: Jouw drie knopen
t_blos: Welke het zwaarst weegt en waar die werkt
t_fal: De getallen die ontbreken
t_fals: Wat niet in je naam zit en wat je kunt oefenen
t_mae: Jouw meestergetal
t_maes: De sleutel van de drie knopen
t_ano: Jouw persoonlijke jaar
t_anos: Wat dit jaar van je vraagt
cuenta: De berekening
r_dia: Dag
r_mes: Maand
r_ano: Jaar
r_tot: Totaal
ult: laatste cijfer: {n}
planeta: Planeet: {p}
h_fue: Jouw sterke kanten
h_som: Wat je afremt
h_din: Jij en geld
h_amo: In de liefde en de familie
h_tra: Op je werk
h_des: Jouw rust
h_con: Je eerste stap
h_fra: Jouw zin
d_num: Je geboortedaggetal is {n}
d_num2: Dat komt alleen van de dag: {d}.
d_sem: Je bent op een {d} geboren
nm_full: De som van je volledige naam is {s}, en dat geeft {n}
nm_lla: Als iemand je ‘{x}’ noemt, klinkt er een {n}
nm_ini: De deur van je naam
nm_init: Je eerste letter is {l}, met de waarde {n}. Nog voordat je iets zegt, zegt je naam al: ‘{c}’.
bl_h: Het getal dat nu het zwaarst op je drukt, is de {n}
bl_p: Ik meet dat met de letters van je naam, je lotsgetal en je geboortedag.
bl_1: Weegt het zwaarst
bl_2: Weegt behoorlijk zwaar
bl_3: Weegt het minst
bl_des: Het is ook je lotsgetal, dus je merkt het bij de grote beslissingen.
bl_dia: Het is ook je geboortedaggetal, dus je ziet het terug in hoe je reageert.
bl_vida: Zo merk je het in het dagelijks leven
bl_preg: Vragen voor jou
bl_ejer: Korte oefening
bl_nota: Jouw antwoorden
fa_no: Je naam heeft alle negen getallen. Er ontbreekt er geen een. Jouw taak is ze in evenwicht te gebruiken.
fa_si: Deze getallen komen niet voor in je naam: {l}. Dat is geen gebrek. Het is wat je leert door te oefenen.
fa_mas: Het getal dat het vaakst terugkomt, is de {n}: {c}. Daar grijp je het makkelijkst naar, en daarin schiet je ook het snelst door.
fa_tab: Jouw letters, geteld
ma_calc: Zo vind je het meestergetal
ma_l1: Som van je naam × 2
ma_l2: Geboortedag × 3
ma_l3: Geboortejaar
ma_abre: Wat het opent
ma_hoja: Zo schrijf je het op het vel
ma_pedir: Waar je het voor gebruikt
ma_dia: In je dagelijks leven
ma_rit: Naar het ritueel van 3 nachten
an_h: In {y} zit je in een {n}-jaar
r_h: Het ritueel van 3 nachten
r_sub: Tien minuten per avond. Drie nachten achter elkaar.
r_vid: Anaya legt het je uit
r_nec: Wat je nodig hebt
r_hoja: Zo ziet je vel eruit
r_hojap: Alleen het getal, groot en in het midden.
r_man: De mantra
r_mant: Om Gam Ganapataye Namaha
r_manp: Om · Gam · Gana-pa-ta-ye · Na-ma-ha
r_manq: Het is Sanskriet. Het is een groet aan Ganesha, die in India de wegen opent. Het betekent ongeveer: ‘Ik buig voor wie de obstakels wegneemt’.
r_manc: Luister naar de mantra
r_manl: Adem uit bij elke ‘Om’. Zeg hem langzaam, zonder te zingen. De g klinkt als in ‘goal’.
r_res: Adem met Anaya
r_ins: Adem in
r_exh: Adem uit
r_listo: Klaar. Nu ga je schrijven.
r_cta: Ik ben klaar voor vanavond
r_ctad: Ik ben klaar met deze dag
r_ctam: Dit heb ik gedaan
r_hecha: Gedaan op {f}
r_des: Ongedaan maken
r_nota: Schrijf hier
r_temprano: Je hebt de vorige nacht nog maar net gedaan. Het mooist is één nacht per dag: kom morgen terug voordat je gaat slapen. Heb je al geslapen, ga dan gewoon door.
r_igual: Toch doorgaan
r_7: De 7 dagen erna
r_7p: Een zin en een actie per dag. Vijf minuten.
r_fr: De zin
r_ac: De actie
r_nd: Wat viel me vandaag op?
r_ics: Zet de 3 nachten in mijn agenda
r_icsn: Vanaf vanavond, om 22.00 uur.
r_rep: Het ritueel opnieuw beginnen
r_repq: De vinkjes van het ritueel worden gewist. Je notities blijven staan. Zullen we doorgaan?
si: Ja
no: Nee
f_h: Jouw data in {y}
f_sub: Berekend met je lotsgetal, {n}, en je geboortedatum.
f_cu: Je sterke dagen hebben hetzelfde getal als je lotsgetal. Daarnaast markeer ik elke maand een datum voor elk van de belangrijke dingen.
f_mes: Deze maand
f_vis: De avond ervoor
f_dia: De dag zelf
f_ojo: Jaagt iemand je op om meteen te tekenen? Stop dan. Ook op een sterke dag lees je eerst en teken je daarna.
f_ics: Zet mijn data in de agenda
f_icsm: Alleen deze maand toevoegen
f_nota: Wat ik deze maand wil doen
f_ant: Vorige maand
f_sigm: Volgende maand
f_acc: Wat je op je sterke dag doet
no_h: De check van je naam
no_sub: Schrijf elke vorm op waarin je naam voorkomt en kijk welk getal er klinkt.
no_tab: Jouw namen
no_ph: Schrijf het hier
no_vac: Nog niet ingevuld
no_rec: Mijn advies
no_r1: Jouw sterkste vorm is ‘{x}’. Gebruik die om te ondertekenen, je voor te stellen en iets te vragen.
no_r2: Geen van je vormen past helemaal bij je lotsgetal, en dat is heel gewoon. Je hoeft je naam niet te veranderen. Probeer deze varianten als je ondertekent:
no_r3: Je hoeft officieel niets te veranderen. Het gaat erom hoe je ondertekent en hoe je je voorstelt.
no_var: Varianten van je naam die bij je lotsgetal passen
no_fir: Bekijk je handtekening
no_firp: Zet je handtekening op papier en kijk ernaar terwijl je antwoord geeft.
no_ok: Te verbeteren: {n}
no_bien: Je handtekening is heel goed. Zet hem altijd op dezelfde manier.
no_7: 7 dagen om je naam te versterken
hj_h: Jouw rekenbladen
hj_sub: Al je berekeningen, letter voor letter. Je kunt ze printen of met de hand overschrijven.
hj_imp: Print mijn bladen
hj_blk: Bladen voor de 3 nachten
hj_let: Letter
hj_val: Waarde
hj_tab: De lettertabel
hj_7: Opvolgblad voor 7 dagen
hj_not: Wat me opviel
hj_acc: Eén kleine actie
m_h: Meer
m_dat: Mijn gegevens
m_dats: Naam en datum
m_ay: Hulp en vragen
m_ays: Vragen over het ritueel en de app
m_not: Mijn notities
m_nots: Alles wat je hebt opgeschreven
m_tie: Om verder te gaan
m_ties: De vier aanvullingen
m_pdf: Mijn lezing als pdf
m_pdfs: Om te bewaren of te printen
m_let: Lettergrootte
m_nov: Je hebt nog niets opgeschreven. Je notities van het ritueel verschijnen hier.
buscar: Zoek een vraag
nada: Ik heb die vraag niet gevonden. Beantwoord de e-mail van je aankoop, dan helpen we je.
dat_g: Wijzigingen opslaan
dat_a: Als je de naam of de datum verandert, worden al je getallen opnieuw berekend. Je notities blijven staan.
legal: Inhoud voor persoonlijke ontwikkeling en ontspanning. Vervangt geen medisch, juridisch of financieel advies.
u_k: Om door te gaan na de 3 nachten
u_h: Maak je ritueel compleet
u_p: Ze worden aan je aankoop toegevoegd en je krijgt ze per e-mail.
u_mas: Meer bekijken
u_c: Voeg toe aan mijn ritueel
u_uno: Eenmalige betaling. Je krijgt het binnen enkele minuten per e-mail.
u_gar: Met 30 dagen garantie.
u_ya: Dit heb ik al
u_tengo: Je hebt dit al. Het staat in de e-mail van je aankoop.
u_desh: Ik heb dit nog niet
u_no: Nu niet
u_lib: Jouw aanvullingen
uc_nom: En de getallen van je familie?
uc_blo: Komt deze knoop vaker voor in je familie?
uc_rit: En morgenochtend?
uc_7: Zie je steeds vaker getallen die zich herhalen?
tst_g: Opgeslagen
tst_c: De data staan klaar voor je agenda
tst_p: Opent het printvenster niet? Open de app dan in Safari of Chrome.
tst_s: Deze browser bewaart je voortgang niet. Open de app in Safari of Chrome, niet in een privévenster.
'''))
ui.update(r_necl=['Een wit vel papier, liefst zonder lijntjes','Een pen die je fijn vindt','Tien minuten zonder onderbreking','Je meestergetal: {m}'],
r_dob=['Eerste vouw: de 8','Tweede vouw: de 5','Derde vouw: de 1'],
f_tip=[['Sterke dag','Voor wat je al hebt besloten te doen.'],['Geld','Geld innen, onderhandelen, je rekeningen ordenen.'],['Begin','Iets nieuws beginnen.'],['Doorbraak','Iets vragen, je voorstellen, overtuigen.'],['Verzoening','Praten met iemand die belangrijk voor je is.']],
f_visl=['Schrijf één actie op voor morgen. Eén maar.','Leg de papieren en bedragen klaar die je nodig hebt.','Noteer de vraag waarop je antwoord wilt.'],
f_dial=['Eén diepe ademhaling voordat je begint.','Controleer nog eens het bedrag, de datum en de voorwaarden.','Doe het, en schrijf in twee regels op hoe het ging.'],
no_l=['In je paspoort','Hoe ze je noemen','Hoe je ondertekent','Je meisjesnaam','Een andere vorm (sociale media, werk)'],
no_rel=['Klinkt hetzelfde als je lotsgetal. Dit is de vorm die je het meest steunt.','Hoort bij dezelfde familie als je lotsgetal. Deze vorm past goed bij je.','Hoort bij een andere familie dan je lotsgetal. Bruikbaar, maar vraagt meer van je.'])
K='ti pl cu lead fue som din amo tra des con fra nom lla dia fal anio'.split()
def N(n,*v):
    assert len(v)==len(K),(n,len(v));d=dict(zip(K,v))
    for k in('fue','som'): d[k]=d[k].split(' | ')
    d['acc']=list(ACC[n]);return d
# cu: va siempre después de «:» o entre comillas, nunca con «te» (loslaten, waarmaken son separables)
num={}
num['1']=N(1,'Degene die voorgaat','de Zon','beginnen',
'Je bent gekomen om dingen te beginnen. Waar anderen op toestemming wachten, heb jij de eerste stap al gezet. De 1 is het getal van de Zon: die geeft licht, beslist en gaat voorop. Daarom vind je het zo moeilijk om hulp te vragen, en daarom komen mensen naar jou als er iets opgelost moet worden.',
'Je beslist snel als iets belangrijk voor je is | Je hebt geen applaus nodig om te beginnen | Als je valt, sta je zelf weer op',
'Je draagt liever alles zelf dan dat je om hulp vraagt | Je ergert je aan alles wat traag gaat | Je begint aan drie dingen en maakt er één af',
'Geld komt naar je toe als je laat zien wat je kunt. Het verdwijnt als je betaalt om geen discussie te krijgen, of als je aan iets nieuws begint terwijl het vorige nog openligt. Jouw regel: één project tegelijk, en een prijs die je hardop zegt.',
'Jij laat met daden zien dat je van iemand houdt. De ander heeft soms woorden nodig. Zeg wat je voelt voordat je oplost wat er nog moet gebeuren. In de familie ben jij al degene die alles draagt. Laat iemand ook jou eens dragen.',
'Je werkt het best als je iets van jezelf onder je hoede hebt, ook als het klein is. Een baas die op je vingers kijkt, dooft je vuur. Zoek het deel van je werk waar niemand je elke stap voorschrijft.',
'Jouw rust begint als je de controle loslaat. Tien minuten per dag waarin je niets beslist, zelfs niet wat jullie vanavond eten.',
'Vraag deze week hulp bij één ding. Eén. En verbeter niet hoe de ander het doet.',
'Ik zet de eerste stap en laat anderen met me meelopen.',
'Je volledige naam klinkt als een begin. Mensen zien je als iemand die sterk is, ook op de dagen dat je dat niet bent.',
'Als iemand je roept, opent je naam deuren. Hij klinkt vastberaden en direct. Dat helpt als je iets wilt vragen, je voorstelt of een grens trekt.',
'De dag waarop je bent geboren gaf je dadendrang. Je reageert eerst en denkt daarna. Tel tot tien voordat je antwoordt op een bericht dat je stoort.',
'In je naam ontbreekt de 1. Je vindt het moeilijk om ‘ik wil’ te zeggen zonder uitleg te geven. Oefening: zeg één keer per dag in een korte zin wat je wilt, zonder het waarom.',
'Een jaar om te beginnen. Wat je in 2027 plant, kleurt de negen jaar die volgen. Kies één ding en begin eraan vóór maart.')
num['2']=N(2,'Degene die verbindt','de Maan','verbinden',
'Je voelt wat er in een kamer speelt voordat iemand iets zegt. De 2 is het getal van de Maan: die voelt aan, gaat mee en brengt samen wat gescheiden is. Je gevoeligheid is geen zwakte. Het is jouw manier van weten.',
'Je luistert echt | Je weet een ruzie te sussen | Je onthoudt wat voor de ander belangrijk is',
'Je zwijgt om problemen te voorkomen | De toon van iemands stem kan je kwetsen | Je beslist op basis van wat anderen van je verwachten',
'Geld komt via andere mensen naar je toe: een aanbeveling, een afspraak, iemand die aan je denkt. Het verdwijnt in leningen die je niet durft terug te vragen. Jouw regel: vraag je af of je het ook cadeau zou kunnen geven, voordat je het uitleent.',
'Je geeft veel en hoopt dat de ander het merkt. Soms merkt die het niet, en dat is geen kwade wil. Vraag het met woorden. Relaties doen je goed als het geven van twee kanten komt.',
'Je werkt beter met z’n tweeën. Je hebt een plek nodig waar mensen goed met elkaar praten. In een gespannen sfeer komt maar de helft uit je handen.',
'Je lichaam waarschuwt je eerder dan je hoofd. Klap je ineens dicht, ga die dag dan niet in discussie. Slaap er een nacht over en praat morgen.',
'Denk aan één ding dat je deze maand hebt ingeslikt. Zeg het deze week, op rustige toon en in twee zinnen.',
'Ik luister naar anderen en blijf ook naar mezelf luisteren.',
'Je volledige naam klinkt zacht en wekt vertrouwen. Mensen vertellen je dingen die ze aan niemand anders vertellen.',
'Als iemand je roept, brengt je naam mensen dichterbij. Dat helpt bij verzoenen en afspraken maken. Om grenzen te stellen moet je steviger praten dan je gewend bent.',
'De dag waarop je bent geboren gaf je een fijne intuïtie. Je eerste indruk klopt vaak. Schrijf hem op voordat iemand je iets anders aanpraat.',
'In je naam ontbreekt de 2. Je vindt het moeilijk om gezelschap te vragen en het tempo van een ander af te wachten. Oefening: laat de ander uitpraten en tel tot drie voordat je antwoordt.',
'Een jaar van relaties en geduld. Wat je hebt gezaaid, groeit in stilte. Een goed jaar om afspraken te maken, om dichter bij iemand te komen en om niets te overhaasten.')
num['3']=N(3,'Degene die praat en vrolijk maakt','Jupiter','praten',
'Waar jij bent, verandert het gesprek. De 3 is het getal van Jupiter, de leermeester: die geeft les, vertelt en steekt anderen aan met levenslust. Je hebt een gave voor woorden, en als je die voor jezelf houdt, wordt het verdriet.',
'Je legt moeilijke dingen eenvoudig uit | Je krijgt bij iedereen een glimlach los | Je hebt ideeën genoeg',
'Je maakt grapjes als iets pijn doet | Je wilt te veel tegelijk | Je belooft meer dan je kunt waarmaken',
'Geld komt naar je toe als je praat: als je iets aanbiedt, vraagt of laat zien. Het verdwijnt in kleine extraatjes die een slechte dag verzachten. Jouw regel: noteer elke uitgave onder de € 10. Dat zijn de uitgaven die je niet ziet.',
'Je verovert mensen met woorden. Met woorden kwets je ook, als je moe bent. Een oprechte vraag is meer waard dan een goed advies.',
'Je hebt contact met mensen nodig. Mensen helpen, lesgeven, verkopen, organiseren. Opgesloten tussen de papieren doof je uit.',
'Je rust uit als je iets met je handen maakt of zingt tijdens het koken. Een scherm geeft je geen rust, het leidt je af.',
'Kies een van de ideeën die door je hoofd gaan en vertel het vandaag aan iemand die je kan helpen.',
'Ik zeg wat ik voel en doe wat ik zeg.',
'Je volledige naam klinkt vrolijk. Mensen onthouden je, ook als ze je maar één keer hebben gezien.',
'Als iemand je roept, nodigt je naam uit tot een praatje. Gebruik je volledige naam als je serieus genomen wilt worden.',
'De dag waarop je bent geboren maakte het makkelijk voor je om je te uiten. Schrijven brengt orde in je hoofd: één bladzijde per week, zonder terug te lezen.',
'In je naam ontbreekt de 3. Je houdt je gedachten voor je tot het uitbarst. Oefening: vertel elke dag iemand één goed ding van je dag.',
'Een jaar om je te laten zien. Praat, bied aan, pak oude contacten weer op. Wat je dit jaar zegt, vindt iemand die luistert.')
num['4']=N(4,'Degene die bouwt','Rahu','ordenen',
'Jij zorgt dat dingen werken. De 4 is het getal van Rahu, die zoekt wat er ontbreekt. Daarom zie je meteen wat er niet goed staat. Je bouwt langzaam, en wat je bouwt, blijft staan. Niemand merkt hoeveel jij draagt, tot je er een dag niet bent.',
'Je doet wat je zegt | Je vindt een oplossing met weinig middelen | Je houdt vol als anderen het opgeven',
'Je vindt het moeilijk om je plannen te veranderen | Je werkt ook als niemand het je vraagt | Je ziet eerst wat er mis kan gaan',
'Geld komt beetje bij beetje en blijft als er orde is. Het verdwijnt in dringende reparaties die je had kunnen zien aankomen. Jouw regel: een envelop of een aparte rekening, alleen voor onverwachte kosten.',
'Jij toont liefde door te doen: je kookt, repareert, brengt mensen weg. Zeg erbij dat dit liefde is, want niet iedereen ziet dat. En houd tijd vrij zonder taken, om gewoon samen te zijn.',
'Jij bent degene die bedrijven niet kwijt willen, maar bij wie ze de loonsverhoging vergeten. Verzamel bewijs van wat je doet en vraag een gesprek aan.',
'Jij hebt vaste tijden nodig. Elke avond op dezelfde tijd naar bed doet je meer goed dan een heel weekend uitrusten.',
'Doe vandaag één kapot ding de deur uit dat je al tijden bewaart ‘voor het geval dat’.',
'Ik bouw in alle rust. Niet alles hangt van mij af.',
'Je volledige naam klinkt stevig. Mensen vertrouwen je sleutels, geld en geheimen toe.',
'Als iemand je roept, klinkt je naam serieus en betrouwbaar. Wil je dichterbij klinken, gebruik dan je bijnaam bij mensen die je vertrouwt.',
'De dag waarop je bent geboren gaf je uithoudingsvermogen. Maar let op: volhouden is niet altijd het antwoord. Vraag je af of het nog nodig is.',
'In je naam ontbreekt de 4. Papieren en data ontglippen je. Oefening: tien vaste minuten per week voor rekeningen en papierwerk, altijd op dezelfde dag.',
'Een jaar voor het fundament. Werk, regelmaat en bijgewerkte papieren. Het is geen opvallend jaar, maar het draagt wat daarna komt.')
num['5']=N(5,'Degene die in beweging is','Mercurius','veranderen',
'Wat nooit verandert, verveelt je. De 5 is het getal van Mercurius: de boodschapper, die reist, vergelijkt en snel leert. Je hebt meerdere levens in één geleefd. Over je vrijheid valt niet te onderhandelen, en als iemand je opsluit, zoekt iets in jou de deur.',
'Je past je overal aan | Je leert in dagen waar anderen maanden over doen | Je vindt de uitweg als alles dicht lijkt',
'Je laat dingen half af liggen | Je hebt moeite met routine | Je beslist in een opwelling en legt het daarna uit',
'Geld komt van verschillende kanten binnen en gaat er aan nog meer kanten uit. De 5 is beweging, en zonder bedding stroomt alles weg. Jouw regel: wacht een nacht met elke aankoop die niet op je lijstje stond.',
'Je hebt lucht nodig in de liefde. Zeg het precies zo, voordat de ander het als afstand opvat. En kom zelf met nieuwe plannen voor jullie samen.',
'Zoek afwisseling: verschillende mensen, verschillende taken. Werk dat elke dag hetzelfde is, maakt je moe, ook als het makkelijk is.',
'Je hoofd staat nooit stil. Een kwartier wandelen zonder telefoon brengt je meer orde dan proberen om niet te denken.',
'Kies één ding dat je half af hebt laten liggen. Maak het af of neem er afscheid van, maar beslis het deze week.',
'Ik verander wat ik wil veranderen en zorg voor wat ik wil houden.',
'Je volledige naam klinkt levendig. Mensen denken dat je het druk hebt en veel van de wereld hebt gezien, ook als je het nu rustig aan doet.',
'Als iemand je roept, klinkt je naam licht en nieuwsgierig. Dat helpt om mensen te leren kennen en om een idee te verkopen.',
'De dag waarop je bent geboren gaf je nieuwsgierigheid. Gebruik die met richting: één onderwerp per maand, en dan tot op de bodem.',
'In je naam ontbreekt de 5. Verandering maakt je banger dan je toegeeft. Oefening: doe één keer per week iets bekends op een nieuwe manier.',
'Een jaar van veranderingen. Er kan iets verschuiven in je huis, je werk of de mensen om je heen. Houd ruimte over in je agenda en ook in je portemonnee.')
num['6']=N(6,'Degene die zorgt','Venus','zorg geven',
'Jouw huis is een toevluchtsoord voor anderen. De 6 is het getal van Venus: schoonheid, thuis, genegenheid. Weinig mensen kunnen zo goed zorgen als jij. Maar de vraag die je hier heeft gebracht, is een andere: wie zorgt er voor jou?',
'Iedereen voelt zich bij jou thuis | Je hebt smaak, ook met weinig geld | Je laat je dierbaren niet in de steek',
'Je bemoeit je ongevraagd met dingen, uit liefde | Je vergeet jezelf | Je houdt bij wat je hebt gegeven',
'Geld komt binnen voor het huishouden en gaat op aan de anderen. De 6 geeft voordat hij telt. Jouw regel: zet eerst je eigen deel opzij, ook als het weinig is, en verdeel daarna de rest.',
'Jij houdt van mensen door voor ze te zorgen, en soms wordt zorgen controleren. Vraag: ‘Wil je dat ik je help of dat ik naar je luister?’ Die zin kan een familie veranderen.',
'Je straalt waar mensen zijn om voor te zorgen of dingen om mooier te maken. Pas op dat jij niet altijd degene bent die tot het laatst blijft.',
'Je rust uit als het stil is in huis. Reserveer een half uur dat alleen van jou is en zeg dat je er dan even niet bent.',
'Doe deze week iets moois voor jezelf, zonder dat iemand anders er iets aan heeft.',
'Ik zorg net zo lief voor mezelf als voor anderen.',
'Je volledige naam klinkt warm. Mensen komen naar je toe als ze troost nodig hebben.',
'Als iemand je roept, klinkt er familie in je naam. Dat helpt om iedereen bij elkaar te brengen en om sorry te zeggen.',
'De dag waarop je bent geboren gaf je verantwoordelijkheidsgevoel. Je leerde al vroeg om dingen op je te nemen. Niet alles wat je draagt, is van jou.',
'In je naam ontbreekt de 6. Je vindt het moeilijk om zorg te ontvangen zonder meteen iets terug te doen. Oefening: biedt iemand je iets aan, zeg dan ‘dank je’ en verder niets.',
'Een jaar van thuis en genegenheid. Beslissingen in de familie, klussen in huis, verplichtingen. Zet je grenzen op papier, ook als alleen jij het leest.')
num['7']=N(7,'Degene die verder kijkt','Ketu','begrijpen',
'Je neemt geen genoegen met het eerste antwoord. De 7 is het getal van Ketu, van het onzichtbare: die zoekt wat erachter ligt. Als kind wist je al dingen zonder te weten hoe. Jij hebt stilte nodig zoals anderen gezelschap nodig hebben.',
'Je ziet het detail dat niemand zag | Je denkt na voordat je praat | Je laat je niet zomaar iets wijsmaken',
'Je trekt je terug als je iemand het hardst nodig hebt | Je wantrouwt het goede | Je ligt ’s nachts steeds over hetzelfde te piekeren',
'Geld is niet je favoriete onderwerp, en daarom wordt het rommelig. De 7 vertrouwt erop dat het wel goed komt. Jouw regel: kijk één keer per week naar het echte bedrag, zonder erover te oordelen.',
'Je houdt diep van iemand en laat er weinig van zien. De ander moet raden, en raadt verkeerd. Vertel wat er in je omgaat op het moment zelf, niet drie weken later.',
'Je werkt goed als je je kunt concentreren. Onderzoeken, nakijken, studeren, een precies ambacht uitoefenen. Lange vergaderingen putten je uit.',
'Jouw rust is alleen zijn zonder schuldgevoel. Zeg ‘ik heb even tijd voor mezelf nodig’ en kom daarna terug. Dat scheelt de helft van de ruzies.',
'Vertel iemand die je vertrouwt iets waar je al een tijd in je eentje over nadenkt.',
'Ik vertrouw op wat ik zie en ook op wat ik voel.',
'Je volledige naam klinkt geheimzinnig. Mensen hebben respect voor je, en soms durven ze niet dichterbij te komen.',
'Als iemand je roept, vraagt je naam om een pauze. Dat helpt als je wilt dat mensen luisteren. Glimlach als je je voorstelt, dan klinkt het zachter.',
'De dag waarop je bent geboren gaf je een eigen blik. Schrijf je dromen en voorgevoelens op. Na een maand zie je er een rode draad in.',
'In je naam ontbreekt de 7. Je vindt het moeilijk om stil te zijn met jezelf. Oefening: vijf minuten per dag zonder telefoon, zonder muziek en zonder taak.',
'Een jaar van pauze en terugkijken. Studeer, rust uit, loop je papieren na. Forceer niet wat niet lukt: dit jaar laat zien, het volgende oogst.')
num['8']=N(8,'Degene die de kracht draagt','Saturnus','dingen waarmaken',
'Je leven was niet makkelijk en dat weet je. De 8 is het getal van Saturnus, die eerst inzet vraagt en daarna pas uitbetaalt. Het is ook het getal van overvloed. Het is allebei waar: wat anderen in één keer krijgen, bouw jij steen voor steen op, en het valt niet om.',
'Je houdt vol waar anderen afhaken | Je kunt de leiding nemen als het nodig is | Je hebt een neus voor wat waarde heeft',
'Je vindt het moeilijk om te ontspannen | Je meet je waarde af aan wat je hebt bereikt | Je draagt oude schulden mee in je hart',
'Geld is jouw grote leermeester. Het komt als je respect afdwingt en het stokt als je met minder genoegen neemt uit angst om iets te verliezen. Jouw regel: voordat je ja zegt tegen een prijs, zeg je ‘ik denk erover na en laat het je morgen weten’.',
'Je beschermt veel en laat weinig zien van wat je pijn doet. De ander denkt dat jij niets nodig hebt. Zeg dat dat wel zo is. In de familie draag je verhalen mee die al vóór jou begonnen.',
'Je kunt leidinggeven. Misschien doe je dat al, zonder de titel of het salaris. Zet op papier waar je verantwoordelijk voor bent. Dat helpt je als je gaat onderhandelen.',
'Je stopt pas als je lichaam je afremt. Wees het voor: één middag per week zonder iets nuttigs te doen.',
'Maak een lijstje van drie oude schulden, in geld of in woorden. Kies de kleinste en rond die af.',
'Ik ontvang wat mijn werk waard is.',
'Je volledige naam straalt gezag uit. Mensen spreken je met respect aan, en soms met een beetje angst.',
'Als iemand je roept, heeft je naam gewicht. Dat helpt om te onderhandelen en om op te eisen wat je toekomt. Thuis mag het een toontje zachter.',
'De dag waarop je bent geboren maakte je vroeg volwassen. Je bent snel groot geworden. Geef ruimte aan het spelen dat je toen hebt gemist.',
'In je naam ontbreekt de 8. Je schaamt je als je over geld praat. Oefening: zeg één keer per week een bedrag hardop: wat je verdient, wat je voor je werk vraagt of wat je wilt.',
'Een jaar van oogst en duidelijke afspraken over geld. Je ziet het resultaat van wat je hebt gedaan. Onderhandel, breng orde in je schulden en vraag terug wat anderen je schuldig zijn.')
num['9']=N(9,'Degene die afrondt','Mars','loslaten',
'Je voelt de pijn van anderen alsof het je eigen pijn is. De 9 is het getal van Mars: moed, overgave, het einde van een cyclus. Je hebt veel mensen geholpen die nu niet meer in je leven zijn. Jouw taak is moeilijk en mooi: leren om dingen goed af te sluiten.',
'Je geeft zonder te rekenen | Je komt op voor wie dat zelf niet kan | Je begrijpt mensen die heel verschillend zijn',
'Je blijft waar het al voorbij is | Onrecht maakt je fel, en daarna heb je spijt | Je belooft je tijd aan iedereen',
'Geld komt bij je binnen en gaat meteen door naar iemand die het harder nodig had. De 9 laat los, ook wat je zelf nodig had. Jouw regel: help met een vast bedrag per maand. Als het op is, is het op.',
'Je hebt groots lief en vindt afsluiten moeilijk. Er is een gesprek of een verhaal dat nog openligt. Je hoeft niet altijd terug te gaan. Soms is het genoeg om het op te schrijven en weg te leggen.',
'Je wilt dat je werk iemand helpt. Als het alleen om het salaris gaat, raak je leeg. Kijk wie er iets heeft aan wat jij doet.',
'Jouw rust is loslaten. Schrijf aan het einde van de dag op papier wat je niet hebt opgelost en laat het daar tot morgen liggen.',
'Kies één ding dat al voorbij is en sluit het zichtbaar af: geef het terug, berg het op, neem afscheid.',
'Ik ben dankbaar voor wat was en open mijn handen.',
'Je volledige naam klinkt gul. Mensen vragen je om een gunst nog voordat ze gedag zeggen.',
'Als iemand je roept, raakt je naam mensen. Dat helpt om iets voor anderen te vragen. Oefen ook in vragen voor jezelf.',
'De dag waarop je bent geboren gaf je moed. Je gebruikt die voor anderen. Gebruik hem één keer per maand voor jezelf.',
'In je naam ontbreekt de 9. Je vindt het moeilijk om afscheid te nemen en dingen weg te gooien. Oefening: geef een maand lang elke week één ding weg.',
'Een jaar om af te sluiten. Rond af, laat los, maak ruimte. Begin aan niets groots tot de laatste drie maanden: ruim eerst je huis op.')
def B(t,s,zona,que,vacio,justo,cargado,vida,preg,ejer): return dict(t=t,s=s,zona=zona,que=que,vacio=vacio,justo=justo,cargado=cargado,vida=vida.split(' | '),preg=preg.split(' | '),ejer=ejer)
bl={'8':B('De knoop van de 8','Karmische blokkade','wat je met je meesleept',
'De 8 vertelt over wat van vroeger komt: schulden, schuldgevoel, beloftes, familieverhalen. Als hij niet op zijn plek staat, voelt hij als een last waarvan je niet weet waar die vandaan komt. Je werkt, je komt vooruit, en iets brengt je terug naar hetzelfde punt.',
'In je naam zit geen enkele letter met de waarde 8. Het is een knoop door een tekort: je hebt niet geleerd om op te eisen wat van jou is. Je geeft toe, je geeft je werk gratis weg, je zegt ‘het is niets’. Niemand ziet de last, want je draagt hem in stilte.',
'In je naam komt de 8 {c} voor. Het is een losse knoop: hij is er, maar hij is niet de baas. Hij trekt strak in bepaalde periodes, als een oude schuld en een nieuwe zorg samenkomen.',
'In je naam komt de 8 {c} voor, en dat is meer dan gewoonlijk. Het is een knoop door een teveel: je hebt te veel op je genomen. Je lost de dingen van iedereen op, en jouw eigen zaken komen later.',
'Je betaalt iets wat niet voor jouw rekening was | Je vindt het moeilijk om je geld te vragen of iets op te eisen | Je herhaalt een zin van je ouders over geld | Je rust uit met een schuldgevoel',
'Welke schuld, in geld of in woorden, draag ik nog steeds mee? | Van wie heb ik geleerd om het zo vol te houden? | Wat zou er gebeuren als ik het deze week niet oplos?',
'Verdeel een vel papier in tweeën. Links schrijf je ‘dit is van mij’. Rechts ‘dit niet’. Schrijf vijf lasten uit je leven op, één voor één, aan de kant waar ze horen. Vouw het vel in het midden en knip het door. Bewaar alleen jouw helft.'),
'5':B('De knoop van de 5','Moeite met geld','je geld',
'De 5 is beweging. Op zijn plek laat hij geld stromen. Niet op zijn plek laat hij het door de ene deur binnenkomen en door de andere weer verdwijnen. Het is niet zo dat er niets komt. Het blijft alleen niet.',
'In je naam zit geen enkele letter met de waarde 5. Het is een knoop door een tekort: geld maakt je bang of verveelt je, en je kijkt er weinig naar. Bij een verrassing heb je geen ruimte over.',
'In je naam komt de 5 {c} voor. Het is een losse knoop: je kunt ermee omgaan, maar af en toe gooit een impulsaankoop je hele maand om.',
'In je naam komt de 5 {c} voor, en dat is meer dan gewoonlijk. Het is een knoop door een teveel: alles beweegt te snel. Het komt binnen, het gaat eruit, en aan het einde van de maand weet je niet waaraan het is opgegaan.',
'De uitgaven komen allemaal tegelijk | Je koopt iets na een slechte dag | Je kijkt liever niet op je rekening | Wat je hebt gespaard, vult een gat',
'Wat voel ik vlak voordat ik mijn bankrekening open? | Waaraan is het laatste extra geld opgegaan? | Welke uitgave doe ik om iets niet te voelen?',
'Noteer zeven dagen lang elke uitgave meteen, met één woord ernaast: nodig, leuk of pleister. Tel op de zevende dag de pleisters. Oordeel er niet over. Kies er één om te veranderen.'),
'1':B('De knoop van de 1','Gebrek aan zelfvertrouwen','je zelfvertrouwen',
'De 1 is jouw stem. Op zijn plek zegt hij ‘ik kan het’ en ‘ik wil het’. Niet op zijn plek vraagt hij toestemming, wacht hij op het perfecte moment en maakt hij zich klein, juist als er een deur opengaat.',
'In je naam zit geen enkele letter met de waarde 1. Het is een knoop door een tekort: je weet precies wat anderen nodig hebben, maar je vindt het moeilijk om te zeggen wat jij wilt.',
'In je naam komt de 1 {c} voor. Het is een losse knoop: je hebt genoeg zelfvertrouwen om voor anderen op te komen, maar het is weg zodra het om jou gaat.',
'In je naam komt de 1 {c} voor, en dat is meer dan gewoonlijk. Het is een knoop door een teveel: aan de buitenkant lijk je zeker, en daarom merkt niemand het als je twijfelt. Je lost het alleen op.',
'Je oefent een bericht en verstuurt het niet | Je zegt ‘het maakt niet uit’ als het wel uitmaakt | Je wacht tot je er klaar voor bent | Je vergelijkt je met anderen en verliest',
'Wat zou ik doen als niemand er iets van zou vinden? | Wie heeft me geleerd om niet lastig te zijn? | Wat kan ik al en vertel ik niet?',
'Ga voor de spiegel staan en zeg je volledige naam drie keer hardop, elke keer iets langzamer. Maak dan de zin af: ‘Ik, [jouw naam], wil…’. Eén ding maar. Schrijf het op en leg het ergens waar je het ’s ochtends ziet.')}
def M(t,lead,abre,hoja,pedir,dia,fra): return dict(t=t,lead=lead,abre=abre,hoja=hoja,pedir=pedir.split(' | '),dia=dia,fra=fra)
ma={'11':M('De 11, de deur van de intuïtie',
'Jouw meestergetal is 11. Het zijn twee enen naast elkaar, als twee zuilen met een deur ertussen. Het is de sleutel van wie dingen weet voordat ze uit te leggen zijn.',
'De 11 geeft de 1 zijn stem terug, haalt de haast uit de 5 en laat de 8 zien welk deel van de last niet van jou is. Hij werkt via helderheid: ineens zie je wat al voor je lag.',
'Schrijf de twee enen mooi recht, met een beetje ruimte ertussen. Die ruimte is de deur. Laat ze elkaar niet raken en zet er geen streep onder.',
'Helderheid voor een beslissing die je uitstelt | Herkennen naar wie je beter kunt luisteren | Vertrouwen op je eerste indruk',
'Let op 11 uur ’s ochtends en 11 uur ’s avonds. Sta een minuut stil en vraag je af: wat weet ik eigenlijk al?',
'Ik ken de volgende stap al. Vandaag durf ik ernaar te kijken.'),
'22':M('De 22, de deur van de bouwer',
'Jouw meestergetal is 22. Het zijn twee tweeën die elkaar steunen, en samen geven ze 4, het getal van het fundament. Het is de sleutel van wie een idee omzet in iets wat je kunt aanraken.',
'De 22 geeft de 5 een bedding zodat het geld kan blijven, geeft de 1 een plan in plaats van twijfel en maakt van de last van de 8 een stevige basis. Hij werkt in stappen: eerst de ene, dan de volgende.',
'Zet de twee cijfers op dezelfde denkbeeldige lijn, even hoog, als twee funderingsblokken. Schrijf ze groot en langzaam.',
'Iets afmaken waaraan je bent begonnen | Orde in je rekeningen | Mensen die samen met jou willen bouwen',
'Kies elke dag een taak van 22 minuten. Zet de wekker, begin en stop als hij gaat, ook als je nog niet klaar bent.',
'Ik bouw één stap per dag, en het blijft staan.'),
'33':M('De 33, de deur van het hart',
'Jouw meestergetal is 33. Het zijn twee drieën, het woord dat zich herhaalt, en samen geven ze 6, het getal van thuis. Het is de sleutel van wie overal troost brengt, maar zichzelf nog niet op het lijstje heeft gezet.',
'De 33 herinnert de 1 eraan dat jouw stem ook thuis telt, leert de 5 om zonder schuldgevoel geld aan jezelf uit te geven en maakt de 8 zachter, want sommige lasten gaan pas weg als je ze een naam geeft. Hij werkt via je relaties.',
'Teken de bochten rond en rustig. Is een cijfer wat beverig, dan is dat prima. Ga er niet nog een keer overheen.',
'Vrede met iemand in de familie | Ontvangen zonder het gevoel dat je iets schuldig bent | De juiste woorden voor een gesprek dat nog moet komen',
'Vertel elke dag iemand iets goeds dat je dacht maar niet zei. Zeg het één dag per week tegen jezelf.',
'Wat ik geef, is ook voor mij.'),
'44':M('De 44, de deur van de rustige kracht',
'Jouw meestergetal is 44. Het zijn twee vieren, vier stevige muren, en samen geven ze 8: hetzelfde getal dat op je drukte, maar nu op zijn plek. Het is de sleutel van wie al veel heeft doorstaan en daar nu iets voor terug wil zien.',
'De 44 werkt rechtstreeks aan de 8: hij ordent wat je meesleept tot je het kunt optillen. De 5 geeft hij duidelijke grenzen, en de 1 laat hij met daden zien dat je het kunt. Het gaat langzaam en het is stevig.',
'Maak de lijnen recht en de hoeken scherp. Haal vier keer adem voordat je begint te schrijven.',
'Dat je werk wordt erkend | Een oude schuld afronden | Uitrusten zonder dat alles instort',
'Kies elke ochtend de vier dingen van de dag. Vier, geen tien. De rest wacht.',
'Wat ik heb gedaan, draagt mij. Nu mag ik erop uitrusten.'),
'88':M('De 88, de deur van de overvloed',
'Jouw meestergetal is 88. Het zijn twee achten, twee kringlopen die niet stoppen: wat weggaat, komt terug. Het is de sleutel van wie moet leren om net zo veel te ontvangen als te geven.',
'De 88 neemt de 8 die je blokkeerde en zet er twee naast elkaar, in evenwicht: geven en ontvangen. Hij leert de 5 om weer naar huis te komen, en de 1 om een prijs te noemen zonder de ogen neer te slaan. Hij werkt aan de uitwisseling.',
'Teken elke 8 in één beweging, zonder je pen op te tillen. De lijn moet eindigen waar hij begon. Sluit hij niet, neem dan een nieuw vel.',
'Betaald krijgen wat je werk waard is | Dat iets terugkomt wat je hebt uitgeleend | Hulp ontvangen zonder schaamte',
'Zeg elke keer dat je iets betaalt in jezelf: ‘het gaat weg en het komt terug’. Zeg elke keer dat je iets ontvangt ‘dank je’ en verder niets.',
'Ik geef en ik ontvang in gelijke mate.')}
sem=[['zondag','de Zon','Je bent geboren op de dag van de Zon. Dat merk je als je ergens binnenkomt, ook als je liever niet opvalt. Jouw dag om je te laten zien en iets te vragen is zondag.'],
['maandag','de Maan','Je bent geboren op de dag van de Maan. Je stemming kent eb en vloed, en dat is geen gebrek: het is jouw klok. Jouw dag om te luisteren en toenadering te zoeken is maandag.'],
['dinsdag','Mars','Je bent geboren op de dag van Mars. Je hebt moed genoeg en weinig geduld. Jouw dag om aan te pakken wat je vermijdt is dinsdag.'],
['woensdag','Mercurius','Je bent geboren op de dag van Mercurius. Je hoofd legt snel verbanden en je woorden zijn net zo snel. Jouw dag om te bellen, te schrijven en te onderhandelen is woensdag.'],
['donderdag','Jupiter','Je bent geboren op de dag van Jupiter, de leermeester. Mensen vragen jou om raad. Jouw dag om te leren, les te geven en opslag te vragen is donderdag.'],
['vrijdag','Venus','Je bent geboren op de dag van Venus. Je zoekt harmonie en schoonheid in wat je doet. Jouw dag om het goed te maken en jezelf te verwennen is vrijdag.'],
['zaterdag','Saturnus','Je bent geboren op de dag van Saturnus. Je leerde al vroeg dat dingen moeite kosten. Jouw dag om op te ruimen, af te ronden en te plannen is zaterdag.']]
rel=dict(igual='Je datum en je naam geven hetzelfde getal: {a}. Dat komt niet vaak voor. Wie je vanbinnen bent en wat je laat zien, gaan dezelfde kant op: {ca}. Dat geeft je veel kracht, maar je mist ook een tegenwicht. Schiet je daarin door, zoek dan iemand die je met liefde afremt.',
familia='Je datum geeft {a} en je naam geeft {b}. Die getallen horen bij dezelfde familie en begrijpen elkaar zonder moeite. Dit vraagt je datum van je: {ca}. En hiermee helpt je naam je: {cb}. Doe je allebei in dezelfde week, dan voelt het alsof alles vanzelf gaat. Doe je er maar één, dan mis je iets en weet je niet wat.',
distinta='Je datum geeft {a} en je naam geeft {b}. Ze horen bij verschillende families, en daar zit de spanning die je al zo lang kent. Dit heb je vanbinnen nodig: {ca}. En dit verwacht iedereen van je: {cb}. Je hoeft niet te kiezen. Geef ze elk hun eigen moment: eerst het ene, voor jezelf, en daarna het andere, voor de mensen om je heen.')
def Nt(t,s,i,p,o,m): return dict(t=t,s=s,in_=i,pasos=p,obs=o,man=m)
noc=[Nt('Eerste nacht','Openen','Vanavond open je. Je hoeft niets te bereiken. Je schrijft alleen je getal op, zegt de mantra en laat het vel zijn werk doen.',
['Zet de televisie uit en je telefoon op stil. Ga op bed of aan tafel zitten, met een wit vel papier en een pen.','Adem drie keer langzaam in en uit. Gebruik de ademknop als dat je helpt.','Schrijf je meestergetal, {m}, groot en midden op het vel. Verder niets: niet je naam en ook geen wens.','Zeg de mantra drie keer zachtjes terwijl je naar het getal kijkt: {mantra}.','Vouw het vel dubbel: dat is voor de 8, wat je met je meesleept. Vouw het nog een keer: dat is voor de 5, je geld. Vouw het een derde keer: dat is voor de 1, je zelfvertrouwen.','Leg het vel onder je matras, ter hoogte van je borst. Doe het licht uit.'],
'Voor het slapen: wat wil ik loslaten?','’s Ochtends: het eerste wat je je herinnert, ook al is het maar één woord.'),
Nt('Tweede nacht','Luisteren','Vanavond schrijf je geen getal op. Het vel blijft liggen waar het ligt. Jouw taak is luisteren.',
['Kijk of het vel nog onder je matras ligt. Vouw het niet open.','Ga liggen en leg een hand op je borst.','Adem drie keer langzaam in en uit.','Zeg de mantra drie keer zachtjes: {mantra}.','Denk aan de knoop die het zwaarst op je drukt: {nudo}. Zoek geen oplossing. Vraag je alleen af: sinds wanneer?','Doe het licht uit met die vraag in je hoofd.'],
'Voor het slapen: sinds wanneer drukt dit op me?','’s Ochtends: dook er een persoon, een plek of een datum op?'),
Nt('Derde nacht','Sluiten','Dit is de laatste nacht. Je sluit de knoop af en kiest wat zijn plaats inneemt.',
['Kijk of het vel nog op zijn plek ligt, gevouwen.','Ga liggen, met één hand op je borst en de andere op je buik.','Adem drie keer langzaam in en uit.','Zeg de mantra drie keer zachtjes: {mantra}.','Zeg jouw zin: ‘{frase}’','Denk aan één ding dat je deze week anders gaat doen. Klein en concreet.'],
'Voor het slapen: wat wil ik op die plek hebben?','’s Ochtends: haal het vel onder je matras vandaan en ga verder met de vierde ochtend.')]
cua=dict(t='De vierde ochtend',s='Wat je met het vel doet',tx=['Pak het vel zonder het open te vouwen en houd het even tussen je handen.','Zeg: ‘Dank je, het is klaar.’','Kies wat je ermee doet: scheur het in kleine stukjes en gooi het weg, of begraaf het in een bloempot. Wil je het liever bewaren, leg het dan in een la die je weinig gebruikt.','Verbrand het niet in huis.','Schrijf in één regel op hoe je je vandaag voelt. Over zeven dagen vergelijk je dat.'])
sie=[dict(t=a,fra=b,acc=c) for a,b,c in[
('Kijken','Vandaag kijk ik naar mijn leven zoals het is, zonder ertegen te vechten.','Schrijf drie echte bedragen op: hoeveel je hebt, hoeveel je schuldig bent en hoeveel anderen jou schuldig zijn.'),
('Benoemen','Ik geef een naam aan wat op me drukt.','Schrijf de naam van je belangrijkste knoop op en waar je die gisteren voelde.'),
('Vragen','Ik vraag duidelijk om wat ik wil, zonder me te verontschuldigen.','Verstuur het bericht dat je al een tijd uitstelt. Twee zinnen zijn genoeg.'),
('Afronden','Wat voorbij is, is voorbij.','Rond één klein ding af: een abonnement, een la, een antwoord dat nog openstaat.'),
('Ontvangen','Ik zeg dank je en maak het niet kleiner dan het is.','Neem vandaag een compliment, hulp of een kop koffie aan zonder meteen iets terug te doen.'),
('Opruimen','Alles op zijn plek, te beginnen bij mezelf.','Twintig minuten met je papieren of je rekeningen. Zet de wekker.'),
('Kiezen','Ik kies wat er vanaf nu met me meegaat.','Lees terug wat je in de drie nachten hebt opgeschreven. Onderstreep één zin en leg die in het zicht.')]]
fir=[['Loopt je handtekening naar het einde toe omlaag?','Trek een rechte lijn op papier en zet je handtekening daarop, tot hij recht loopt of een klein beetje omhoog.'],
['Loopt er een streep dwars door je naam?','Zet die streep onder je naam, als steun, of laat hem weg.'],
['Is in elk geval je voorletter leesbaar?','Schrijf de eerste letter duidelijk. Dat is de deur van je naam.'],
['Is je handtekening veel kleiner dan je gewone handschrift?','Maak hem groter, tot hij even groot is als je gewone letters.'],
['Ontbreekt je voornaam en staat er alleen een achternaam?','Zet er in elk geval je voorletter bij. Je voornaam is het deel dat echt van jou is.'],
['Is de eerste letter kleiner dan de andere?','Maak hem iets hoger dan de rest.'],
['Bestaat de lijn uit losse stukken?','Oefen om hem in één of twee halen te zetten, zonder haast.'],
['Blijft de laatste letter open of zakt hij weg?','Eindig met een korte haal omhoog of naar voren.'],
['Ziet hij er elke keer anders uit?','Kies één versie en herhaal die twintig keer op een vel papier.'],
['Druk je zo hard dat je het op het vel eronder ziet?','Ontspan je hand en adem uit terwijl je ondertekent.']]
pra=['Schrijf je volledige naam tien keer langzaam op en kijk welke letter je steeds afraffelt.','Kies de verbetering uit de lijst die je het meest aanspreekt en oefen die twintig keer.','Zeg je volledige naam drie keer hardop voor de spiegel.','Zet tien keer je handtekening met je ogen op de eerste letter.','Stel je vandaag voor met de naam die je hebt gekozen, zonder hem kleiner te maken.','Oefen je nieuwe handtekening op drie onbelangrijke papieren: een lijstje, een briefje, een envelop.','Vergelijk de handtekening van dag 1 met die van vandaag. Houd de versie waarbij je je rug recht.']
faq=[dict(q=a,a=b) for a,b in[
('Ik krijg een ander meestergetal dan in de test','Kijk of je naam precies zo is geschreven als in de test, met dezelfde achternamen en tweede voornamen. Eén letter verandert de som. Controleer ook de dag en het jaar. Je past het aan bij ‘Meer’, onder ‘Mijn gegevens’.'),
('Welke naam moet ik invullen?','De volledige naam uit je paspoort. Je bijnaam en je handtekening bekijk je apart, bij ‘De check van je naam’.'),
('Ik ben getrouwd en heb een andere achternaam','Gebruik de naam waarmee je de test hebt gedaan. Probeer daarna de andere bij ‘De check van je naam’ en kijk wat er verandert. Ze zijn allebei van jou: je meisjesnaam vertelt waar je vandaan komt, en je huidige naam hoe je je voorstelt.'),
('Ik heb het getal verkeerd opgeschreven','Neem een nieuw vel en begin die nacht opnieuw. Het geeft niets.'),
('Ik heb een nacht overgeslagen','Ga de volgende avond verder waar je was gebleven. Zijn er meer dan drie dagen voorbij, begin dan liever weer bij de eerste nacht, met een nieuw vel.'),
('Kan ik het doen als ik niet alleen slaap?','Ja. Leg het vel aan jouw kant van het bed. Je hoeft het niet te vertellen.'),
('Mijn bed heeft geen matras die ik kan optillen','Leg het vel in je kussensloop, of onder het bed ter hoogte van je borst.'),
('Moet ik de mantra perfect uitspreken?','Nee. Zeg hem langzaam en zachtjes, zoals hij in de gids staat. Het gaat erom dat je er aandacht aan geeft.'),
('Mag ik hem zeggen als ik een ander geloof heb?','De mantra is een traditionele Indiase groet aan Ganesha, die de wegen opent. Gebruik je hem liever niet, neem dan je persoonlijke zin of een eigen gebed.'),
('Wanneer kan ik het ritueel herhalen?','Als je klaar bent met de 7 dagen. Veel mensen herhalen het aan het begin van een nieuwe periode of op hun sterke dag.'),
('Wat is een sterke dag?','Een dag waarvan het getal gelijk is aan je lotsgetal. Je gebruikt hem om te kiezen wanneer je iets doet wat je al hebt besloten. Ook op een sterke dag lees je alles voordat je tekent.'),
('En als ik niets voel?','Dat is heel gewoon in de eerste dagen. Ga door met de 7 dagen en schrijf op wat je merkt. Voel je aan het einde dat het niets voor jou is, dan heb je 30 dagen garantie vanaf je aankoop.'),
('Worden mijn notities gewist?','Ze worden bewaard op deze telefoon en in deze browser. Je getallen kun je altijd opnieuw berekenen met je naam en je datum, je notities niet. Bewaar je lezing als pdf om ze niet kwijt te raken.'),
('Hoe zet ik de app op mijn telefoon?','iPhone: open de app in Safari, tik op de deelknop en kies ‘Zet op beginscherm’. Android: open de app in Chrome, tik op de drie puntjes en kies ‘Toevoegen aan startscherm’.'),
('Ik heb een aanvulling gekocht, waar is die?','Je krijgt die per e-mail, op het adres van je aankoop. Kijk ook bij Reclame of Promoties en in je spam. Vind je niets, beantwoord dan de e-mail van je aankoop.'),
('Ik heb een andere vraag','Beantwoord de e-mail van je aankoop en vertel ons wat er is.')]]
ups=[dict(t=t,s=s,intro=i,ben=b.split(' | ')) for t,s,i,b in[
('Het schrift van mijn vader: 21 getallenrituelen','Eén ritueel per dag, na de 3 nachten','Het ritueel van drie nachten opent. Een gewoonte van jaren komt op de vierde dag terug. Dit schrift gaat 21 dagen verder, met één kort ritueel per dag.',
'21 rituelen, één per dag, met wat je al in huis hebt | De tijd en de plek voor elk ritueel | Het teken om op te letten en ruimte om te schrijven | Het wekelijkse ritueel voor na dag 21'),
('De getallen van je dierbaren','Je partner, je kinderen, je ouders','Je kent je eigen getallen al. Met dit werkboek bereken je die van de mensen van wie je houdt en zie je wat er tussen jullie gebeurt.',
'Rekenbladen voor 8 personen | 9 profielen: als partner, als kind en als ouder | 45 combinaties: wat werkt en waar het wringt | 10 zinnen om weer te praten'),
('De familieband doorknippen','Wat van generatie op generatie gaat','Er zijn dingen die je niet hebt gekozen: je kreeg ze thuis mee. Deze gids helpt je om het getal te vinden dat in je familie terugkomt, en er een punt achter te zetten.',
'De getallenboom over 3 generaties | De 9 patronen en wat je anders kunt doen | Het draadritueel, stap voor stap | De afsluitbrief en de zegen voor je kinderen en kleinkinderen'),
('Jouw 90 dagen: het dagboek van de tekens','11:11, 222, 777, 888…','Na het ritueel ga je opletten. Dit dagboek begeleidt je 90 dagen, zodat je ziet wat er is veranderd.',
'Het woordenboek van getallen die zich herhalen | 90 begeleide dagen: één vraag en één actie | De test met 5 vragen: teken of toeval | 4 terugblikpauzes: dag 7, 30, 60 en 90')]]
D=dict(ui=ui,num=num,bl=bl,ma=ma,sem=sem,rel=rel,noc=noc,cua=cua,sie=sie,fir=fir,pra=pra,faq=faq,ups=ups)
tx=open(TI+'tx_nl.py').read()
for u in ups: assert "t='"+u['t']+"'" in tx,u['t']
json.dump(D,open('nl.json','w'),ensure_ascii=False,indent=1)
