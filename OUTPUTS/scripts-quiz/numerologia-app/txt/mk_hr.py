# traducción croata de es.json -> hr.json ; uso: python3 txt/mk_hr.py
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TI=os.path.expanduser('~/Desktop/numerologia/numerologia-fr/.taller/tienda/')
lib=open(TI+'lib_hr.py').read()
ns={};exec(re.search(r"ACC=\{.*?\n9:.*?\)\}",lib,re.S)[0],ns);ACC=ns['ACC']   # textos ya aprobados, tal cual
def kv(t): return dict(l.split(': ',1) for l in t.strip().split('\n'))
# meses en nominativo: app.js los usa también solos (título del calendario, selector, PDF y notas)
ui=dict(marca='Indijska numerologija',prod='Drevni indijski numerološki ritual',guia='s Anayom Sharmom',dir='ltr',
 meses='siječanj veljača ožujak travanj svibanj lipanj srpanj kolovoz rujan listopad studeni prosinac'.split(),dsem='PUSČPSN',lun1=1,fecha='{d}. {m}',veces=['nijednom','jednom','{n} puta'])
ui.update(kv('''
b_k: Tvoj osobni ritual
b_h: Pozdrav. Ja sam Anaya.
b_p: Da pripremim tvoje čitanje, trebam isto što i u testu: tvoje puno ime i datum rođenja.
b_nom: Tvoje puno ime i prezime
b_nomh: Isto kao u testu, sa svim prezimenima.
b_ph: Ime i prezime
b_lla: Kako te zovu?
b_llah: Ime kojim te zovu svaki dan ili nadimak. Ako ostaviš prazno, uzet ću tvoje prvo ime.
b_fec: Tvoj datum rođenja
dia: Dan
mes: Mjesec
ano: Godina
b_go: Pripremi moje čitanje
e_nom: Upiši ime i barem jedno prezime.
e_fec: Odaberi cijeli datum rođenja.
e_fec2: Taj datum ne postoji. Provjeri dan.
e_alf: Upiši ime hrvatskim slovima, kao u testu.
b_priv: Tvoji podaci ostaju na ovom telefonu. Ne šalju se nikome.
c_h: Pripremam tvoje čitanje…
c1: Čitam tvoj datum
c2: Zbrajam slova tvoga imena
c3: Tražim tvoja tri čvora
c4: Računam tvoj majstorski broj
n_in: Početna
n_le: Čitanje
n_ri: Ritual
n_fe: Datumi
n_ma: Više
volver: Natrag
cerrar: Zatvori
letra: Veća slova
hola: Pozdrav, {n}
i_k: Tvoj majstorski broj
i_b: Pročitaj moj broj
i_tres: Tri broja koja te blokiraju
i_tresp: Dodirni svaki broj i vidi koliko je težak u tvome imenu.
i_sig: Tvoj sljedeći korak
i_hoy: Tvoj današnji dan
i_hoyf: Danas je tvoj snažan dan
i_preg: Za razmišljanje danas:
i_prox: Tvoj sljedeći snažan dan: {f}
i_reg: Tvoji darovi
g1: Provjera tvoga imena
g1s: Tvoje ime, nadimak i potpis
g2: Tajni datumi novca 2027.
g2s: Tvoji dani, mjesec po mjesec
g3: Listovi za izračun za ispis
g3s: Tvoji izračuni, već gotovi
s_lec: Pročitaj cijelo svoje čitanje
s_lecs: Deset minuta. Počni od broja sudbine.
s_n: {t}: {s}
s_ns: Večeras, deset minuta prije spavanja.
s_esp: Vrati se večeras
s_esps: Sljedeća noć rituala je danas, prije spavanja.
s_cua: Četvrto jutro
s_cuas: Što napraviti s listom.
s_d: Dan {n} od 7: {t}
s_ds: Jedna rečenica i jedna mala radnja.
s_fin: Završila si svoj ritual
s_fins: Ponovno pročitaj svoje bilješke i odaberi sljedeći snažan dan.
l_h: Tvoje čitanje
l_sub: Izračunato prema tvome imenu i datumu rođenja.
l_leido: Pročitano dijelova: {a} od {b}.
l_pdf: Spremi moje čitanje kao PDF
l_leer: Označi kao pročitano
l_ok: Pročitano
sig: Dalje
t_des: Tvoj broj sudbine
t_dess: Što tvoj datum govori o tebi
t_dia: Dan i planet
t_dias: Što je bilo na nebu kad si se rodila
t_nom: Broj tvoga imena
t_noms: Kako te svijet čita
t_rel: Tvoj datum i tvoje ime
t_rels: Što trebaš i što pokazuju tvoja slova
t_blo: Tvoja tri čvora
t_blos: Koji je najteži i gdje djeluje
t_fal: Brojevi koji nedostaju
t_fals: Ono čega u tvome imenu nema, a može se vježbati
t_mae: Tvoj majstorski broj
t_maes: Ključ za tri čvora
t_ano: Tvoja osobna godina
t_anos: Što ova godina traži od tebe
cuenta: Izračun
r_dia: Dan
r_mes: Mjesec
r_ano: Godina
r_tot: Ukupno
ult: zadnja znamenka: {n}
planeta: Planet: {p}
h_fue: Tvoje jake strane
h_som: Što te koči
h_din: Ti i novac
h_amo: Ljubav i obitelj
h_tra: Tvoj posao
h_des: Tvoj odmor
h_con: Tvoj prvi korak
h_fra: Tvoja rečenica
d_num: Broj tvoga dana rođenja je {n}
d_num2: Računa se samo iz dana: {d}.
d_sem: Rođena si u {d}
nm_full: Zbroj tvoga punog imena je {s} i daje broj {n}
nm_lla: Kad te netko zove „{x}”, čuje se broj {n}
nm_ini: Vrata tvoga imena
nm_init: Tvoje prvo slovo je {l}, s vrijednošću {n}. I prije nego što progovoriš, tvoje ime već kaže „{c}”.
bl_h: Danas te najviše pritišće broj {n}
bl_p: Mjerim to prema slovima tvoga imena, tvome broju sudbine i danu rođenja.
bl_1: Najteži
bl_2: Prilično težak
bl_3: Najlakši
bl_des: To je ujedno i tvoj broj sudbine, pa se osjeti u velikim odlukama.
bl_dia: To je ujedno i broj tvoga dana rođenja, pa se vidi u načinu na koji reagiraš.
bl_vida: Kako se pokazuje u svakodnevici
bl_preg: Pitanja za tebe
bl_ejer: Kratka vježba
bl_nota: Tvoji odgovori
fa_no: Tvoje ime ima svih devet brojeva. Ne nedostaje ti nijedan. Tvoj je zadatak koristiti ih u ravnoteži.
fa_si: U tvome imenu nema ovih brojeva: {l}. To nije mana. To je ono što se uči vježbom.
fa_mas: Najčešće se ponavlja broj {n}: {c}. To je snaga koja ti je najbliže ruci, ali i ono s čime lako pretjeraš.
fa_tab: Tvoja slova, prebrojena
ma_calc: Izračun majstorskog broja
ma_l1: Zbroj tvoga imena × 2
ma_l2: Dan rođenja × 3
ma_l3: Godina rođenja
ma_abre: Što otvara
ma_hoja: Kako ga napisati na list
ma_pedir: Za što ga koristiti
ma_dia: U tvojoj svakodnevici
ma_rit: Idi na ritual od 3 noći
an_h: U {y}. tvoja je osobna godina {n}
r_h: Ritual od 3 noći
r_sub: Deset minuta svake večeri. Tri noći zaredom.
r_vid: Anaya ti objašnjava
r_nec: Što ti treba
r_hoja: Ovako izgleda tvoj list
r_hojap: Samo broj, velik i u sredini.
r_man: Mantra
r_mant: Om Gam Ganapataye Namaha
r_manp: Om · Gam · Gana-pa-ta-je · Na-ma-ha
r_manq: To je sanskrt. Mantra pozdravlja Ganeshu, koji u Indiji otvara putove. Znači otprilike: „Klanjam se onome koji uklanja prepreke”.
r_manc: Poslušaj mantru
r_manl: Na svaki „Om” ispusti zrak. Izgovaraj polako, bez pjevanja.
r_res: Diši s Anayom
r_ins: Udahni
r_exh: Izdahni
r_listo: Gotovo. Sada piši.
r_cta: Završila sam za večeras
r_ctad: Završila sam ovaj dan
r_ctam: Napravila sam to
r_hecha: Obavljeno: {f}
r_des: Poništi
r_nota: Piši ovdje
r_temprano: Prethodnu noć rituala obavila si nedavno. Najbolje je jedna noć na dan: vrati se sutra prije spavanja. Ako si već spavala, nastavi.
r_igual: Svejedno nastavi
r_7: 7 dana poslije
r_7p: Jedna rečenica i jedna radnja na dan. Pet minuta.
r_fr: Rečenica
r_ac: Radnja
r_nd: Što sam danas primijetila?
r_ics: Dodaj 3 noći u moj kalendar
r_icsn: Od večeras, u 22:00.
r_rep: Započni ritual ispočetka
r_repq: Oznake rituala bit će izbrisane. Tvoje bilješke ostaju. Nastavljamo?
si: Da
no: Ne
f_h: Tvoji datumi u {y}.
f_sub: Izračunati prema tvome broju sudbine, {n}, i datumu rođenja.
f_cu: Tvoji snažni dani imaju isti broj kao tvoja sudbina. Uz to ti svaki mjesec označavam po jedan datum za svaku važnu stvar.
f_mes: Ovaj mjesec
f_vis: Večer prije
f_dia: Sam dan
f_ojo: Ako te netko požuruje da odmah potpišeš, stani. I na snažan dan prvo se čita, a tek onda potpisuje.
f_ics: Dodaj moje datume u kalendar
f_icsm: Dodaj samo ovaj mjesec
f_nota: Što želim napraviti ovaj mjesec
f_ant: Prethodni mjesec
f_sigm: Sljedeći mjesec
f_acc: Što raditi na svoj snažan dan
no_h: Provjera tvoga imena
no_sub: Upiši svaki oblik u kojem se tvoje ime pojavljuje i pogledaj koji broj daje.
no_tab: Tvoja imena
no_ph: Upiši ovdje
no_vac: Nije ispunjeno
no_rec: Moja preporuka
no_r1: Tvoj najsnažniji oblik je „{x}”. Koristi ga kad potpisuješ, kad se predstavljaš i kad nešto tražiš.
no_r2: Nijedan od tvojih oblika ne podudara se potpuno s tvojom sudbinom, i to je najčešći slučaj. Ne trebaš mijenjati ime. Isprobaj ove inačice za potpis:
no_r3: Ništa ne trebaš službeno mijenjati. Dovoljno je kako se potpisuješ i kako se predstavljaš.
no_var: Inačice tvoga imena koje prate tvoju sudbinu
no_fir: Provjeri svoj potpis
no_firp: Potpiši se na papir i odgovaraj gledajući potpis.
no_ok: Za ispravak: {n}
no_bien: Tvoj je potpis vrlo dobar. Ponavljaj ga uvijek jednako.
no_7: 7 dana za učvršćivanje tvoga imena
hj_h: Tvoji listovi za izračun
hj_sub: Svi tvoji izračuni, slovo po slovo. Možeš ih ispisati ili prepisati rukom.
hj_imp: Ispiši moje listove
hj_blk: Listovi za 3 noći
hj_let: Slovo
hj_val: Vrijednost
hj_tab: Tablica slova
hj_7: Praćenje kroz 7 dana
hj_not: Što sam primijetila
hj_acc: Jedna mala radnja
m_h: Više
m_dat: Moji podaci
m_dats: Ime i datum
m_ay: Pomoć i pitanja
m_ays: Nedoumice o ritualu i aplikaciji
m_not: Moje bilješke
m_nots: Sve što si napisala
m_tie: Za nastavak
m_ties: Četiri dodatka
m_pdf: Moje čitanje u PDF-u
m_pdfs: Za spremanje ili ispis
m_let: Veličina slova
m_nov: Još nisi ništa napisala. Ovdje će se pojaviti tvoje bilješke iz rituala.
buscar: Potraži pitanje
nada: Nisam pronašla to pitanje. Odgovori na e-mail o svojoj kupnji i pomoći ćemo ti.
dat_g: Spremi promjene
dat_a: Ako promijeniš ime ili datum, svi se tvoji brojevi računaju ponovno. Tvoje bilješke ostaju.
legal: Sadržaj za osobni razvoj i zabavu. Ne zamjenjuje liječnički, pravni ni financijski savjet.
u_k: Za nastavak nakon 3 noći
u_h: Upotpuni svoj ritual
u_p: Dodaju se tvojoj kupnji i stižu ti e-mailom.
u_mas: Saznaj više
u_c: Dodaj mom ritualu
u_uno: Jednokratno plaćanje. Stiže ti e-mailom za nekoliko minuta.
u_gar: Uz jamstvo od 30 dana.
u_ya: Već ga imam
u_tengo: Već ga imaš. Nalazi se u e-mailu o tvojoj kupnji.
u_desh: Još ga nemam
u_no: Ne sada
u_lib: Tvoji dodaci
uc_nom: A brojevi tvoje obitelji?
uc_blo: Ponavlja li se ovaj čvor u tvojoj obitelji?
uc_rit: A sutra ujutro?
uc_7: Jesi li počela viđati brojeve koji se ponavljaju?
tst_g: Spremljeno
tst_c: Datumi su spremni za tvoj kalendar
tst_p: Ako se ispis ne otvori, otvori aplikaciju u Safariju ili Chromeu.
tst_s: Ovaj preglednik ne sprema tvoj napredak. Otvori aplikaciju u Safariju ili Chromeu, bez privatnog načina rada.
'''))
ui.update(r_necl=['Bijeli list papira, po mogućnosti bez crta','Kemijska olovka koja ti se sviđa','Deset minuta bez prekida','Tvoj majstorski broj: {m}'],
r_dob=['Prvo presavijanje: 8','Drugo presavijanje: 5','Treće presavijanje: 1'],
f_tip=[['Snažan dan','Za ono što si već odlučila napraviti.'],['Novac','Naplatiti, pregovarati, srediti račune.'],['Početak','Započeti nešto novo.'],['Osvajanje','Zatražiti, predstaviti se, uvjeriti.'],['Pomirenje','Razgovarati s osobom do koje ti je stalo.']],
f_visl=['Napiši jednu radnju za sutra. Samo jednu.','Pripremi papire i iznose koji će ti trebati.','Zapiši pitanje na koje želiš odgovor.'],
f_dial=['Jedan dubok udah prije početka.','Još jednom provjeri iznos, datum i uvjete.','Napravi to i napiši dva retka o tome kako je prošlo.'],
no_l=['Na osobnoj iskaznici','Kako te zovu','Kako se potpisuješ','S djevojačkim prezimenom','Drugi oblik (mreže, posao)'],
no_rel=['Zvuči isto kao i tvoja sudbina. To je oblik koji ti daje najviše oslonca.','Iz iste je obitelji kao i tvoja sudbina. Dobro te prati.','Iz druge je obitelji nego tvoja sudbina. Može poslužiti, ali od tebe traži više truda.'])
K='ti pl cu lead fue som din amo tra des con fra nom lla dia fal anio'.split()
def N(n,*v):
    assert len(v)==len(K),(n,len(v));d=dict(zip(K,v))
    for k in('fue','som'): d[k]=d[k].split(' | ')
    d['acc']=list(ACC[n]);return d
num={}
num['1']=N(1,'Ona koja otvara put','Sunce','započeti',
'Došla si započinjati. Gdje drugi čekaju dopuštenje, ti si već napravila prvi korak. 1 je broj Sunca: obasjava, odlučuje, ide naprijed. Zato ti je tako teško zatražiti pomoć i zato te ljudi traže kad nešto treba riješiti.',
'Brzo odlučuješ kad ti je do nečega stalo | Ne treba ti pljesak da bi krenula | Kad padneš, sama ustaneš',
'Radije nosiš sve sama nego da zatražiš pomoć | Ljuti te sve što ide sporo | Započneš tri stvari, a završiš jednu',
'Novac ti dolazi kad pokažeš što znaš. Odlazi kad platiš samo da se ne bi prepirala ili kad kreneš u nešto novo, a staro nisi završila. Tvoje pravilo: jedan po jedan projekt i cijena izgovorena naglas.',
'Ljubav pokazuješ djelima. Onima koje voliš katkad trebaju riječi. Reci što osjećaš prije nego što riješiš ono što nedostaje. U obitelji si već ona koja sve drži: dopusti da netko pridrži i tebe.',
'Najbolje radiš kad vodiš nešto svoje, pa makar i malo. Šef koji ti stoji nad glavom gasi te. Potraži dio posla u kojem ti nitko ne propisuje svaki korak.',
'Tvoj odmor počinje kad pustiš kontrolu. Deset minuta na dan u kojima ne odlučuješ ni o čemu, čak ni o tome što je za večeru.',
'Ovaj tjedan zatraži pomoć za samo jednu stvar. Jednu. I nemoj ispravljati kako je to netko napravio.',
'Činim prvi korak i dopuštam drugima da me prate.',
'Tvoje puno ime zvuči kao početak. Ljudi te doživljavaju kao snažnu osobu, čak i onih dana kad to nisi.',
'Kad te netko pozove, tvoje ime otvara vrata: zvuči odlučno i izravno. Dobro je kad nešto tražiš, kad se predstavljaš i kad postavljaš granicu.',
'Dan kad si se rodila dao ti je vlastiti zamah. Prvo reagiraš, a onda razmišljaš. Izbroji do deset prije nego što odgovoriš na poruku koja te smeta.',
'U tvome imenu nedostaje broj 1. Teško ti je reći „ja želim” bez objašnjavanja. Vježba: jednom na dan reci što želiš, u jednoj kratkoj rečenici, bez razloga.',
'Godina početka. Ono što posadiš u 2027. obilježit će sljedećih devet godina. Odaberi samo jednu stvar i započni je prije ožujka.')
num['2']=N(2,'Ona koja spaja','Mjesec','povezati',
'Osjetiš što se događa u prostoriji prije nego što itko progovori. 2 je broj Mjeseca: osjeća, prati, spaja ono što je razdvojeno. Tvoja osjetljivost nije slabost. To je tvoj način da nešto znaš.',
'Znaš zaista slušati | Znaš smiriti svađu | Pamtiš što je drugima važno',
'Šutiš da ne bi bilo problema | Povrijedi te ton glasa | Odlučuješ prema onome što drugi očekuju od tebe',
'Novac ti dolazi preko drugih ljudi: preporuka, dogovor, netko tko se sjeti tebe. Odlazi u posudbe koje se ne usudiš tražiti natrag. Tvoje pravilo: prije nego što posudiš, pitaj se bi li to mogla i pokloniti.',
'Daješ mnogo i nadaš se da će se to primijetiti. Katkad se ne primijeti, i to nije zloba. Traži riječima. Odnosi ti čine dobro kad su ravnopravni.',
'Najbolje radiš udvoje. Treba ti mjesto na kojem se lijepo razgovara. U napetom okruženju daješ upola manje.',
'Tijelo te upozori prije glave. Ako si se naglo zatvorila, nemoj se taj dan prepirati: prespavaj i razgovaraj sutra.',
'Pomisli na jednu stvar koju si ovaj mjesec prešutjela. Reci je ovaj tjedan, mirnim tonom i u dvije rečenice.',
'Slušam druge i ne prestajem slušati sebe.',
'Tvoje puno ime zvuči nježno i ulijeva povjerenje. Ljudi ti govore ono što ne govore nikome.',
'Kad te netko pozove, tvoje ime zbližava. Dobro je za pomirenje i za dogovor. Kad postavljaš granice, trebaš govoriti čvršće nego što ti je prirodno.',
'Dan kad si se rodila dao ti je istančanu intuiciju. Tvoj prvi dojam često je točan. Zapiši ga prije nego što te uvjere u nešto drugo.',
'U tvome imenu nedostaje broj 2. Teško ti je zatražiti društvo i prihvatiti tuđi ritam. Vježba: pusti drugoga da završi i izbroji do tri prije nego što odgovoriš.',
'Godina odnosa i strpljenja. Ono što si posijala raste u tišini. Dobra godina za dogovore, za zbližavanje s nekim i za život bez žurbe.')
num['3']=N(3,'Ona koja govori i veseli','Jupiter','govoriti',
'Gdje si ti, razgovor se mijenja. 3 je broj Jupitera, učitelja: podučava, pripovijeda, širi volju. Imaš dar za riječi, a kad ga zadržiš za sebe, pretvara se u tugu.',
'Teške stvari objašnjavaš jednostavno | Svakome znaš izmamiti osmijeh | Ideja imaš napretek',
'Šališ se kad te nešto boli | Rasipaš se na sve strane | Obećaš više nego što možeš',
'Novac ti dolazi kad govoriš: kad nudiš, pitaš i pokazuješ. Odlazi na sitna zadovoljstva koja ublaže loš dan. Tvoje pravilo: zapiši svaki trošak manji od 10 €, jer upravo njih ne primjećuješ.',
'Osvajaš riječima. Riječima i povrijediš kad si umorna. Jedno iskreno pitanje vrijedi više od dobrog savjeta.',
'Treba ti kontakt s ljudima. Posluživati, podučavati, prodavati, organizirati. Zatvorena među papirima, gasiš se.',
'Odmaraš se kad nešto stvaraš rukama ili kad pjevaš dok kuhaš. Zaslon te ne odmara, samo ti odvlači pažnju.',
'Odaberi jednu od ideja koje ti se motaju po glavi i ispričaj je danas osobi koja ti može pomoći.',
'Govorim ono što osjećam i ispunjavam ono što kažem.',
'Tvoje puno ime zvuči veselo. Ljudi te pamte, čak i oni koji su te vidjeli samo jednom.',
'Kad te netko pozove, tvoje ime poziva na razgovor. Koristi ga cijelo kad želiš da te shvate ozbiljno.',
'Dan kad si se rodila dao ti je lakoću izražavanja. Pisanje ti unosi red u misli: jedna stranica na tjedan, bez ponovnog čitanja.',
'U tvome imenu nedostaje broj 3. Ono što misliš držiš u sebi dok ne eksplodira. Vježba: svaki dan nekome ispričaj jednu dobru stvar iz svoga dana.',
'Godina u kojoj se pokazuješ. Govori, nudi, obnovi kontakte. Ono što se ove godine kaže naći će nekoga tko sluša.')
num['4']=N(4,'Ona koja gradi','Rahu','uvesti red',
'Zbog tebe stvari funkcioniraju. 4 je broj Rahua, koji traži ono što nedostaje: zato odmah vidiš što nije na svome mjestu. Gradiš polako, a ono što izgradiš traje. Nitko ne primijeti što sve držiš dok te jednoga dana nema.',
'Držiš se onoga što kažeš | Nađeš rješenje i s malo sredstava | Ustraješ kad drugi popuste',
'Teško mijenjaš planove | Radiš i kad to nitko ne traži | Prvo vidiš što bi moglo poći po zlu',
'Novac ti dolazi malo-pomalo i ostaje kad ima reda. Odlazi na hitne popravke koji su se mogli predvidjeti. Tvoje pravilo: jedna omotnica ili poseban račun samo za nepredviđeno.',
'Ljubav pokazuješ radom: kuhaš, popravljaš, voziš. Reci da je to nježnost, jer je ne prepoznaju svi. I ostavi malo vremena bez obveza, samo da budete zajedno.',
'Ti si osoba koju tvrtke ne žele izgubiti, a zaborave joj povećati plaću. Prikupi dokaze o onome što radiš i zatraži sastanak.',
'Treba ti raspored. Odlazak na spavanje uvijek u isto vrijeme čini ti više dobra nego cijeli vikend odmora.',
'Izbaci danas iz kuće jednu pokvarenu stvar koju čuvaš „za svaki slučaj”.',
'Gradim mirno. Ne ovisi sve o meni.',
'Tvoje puno ime zvuči čvrsto. Ljudi ti povjeravaju ključeve, novac i tajne.',
'Kad te netko pozove, tvoje ime zvuči ozbiljno i pouzdano. Ako želiš zvučati bliskije, koristi nadimak s ljudima od povjerenja.',
'Dan kad si se rodila dao ti je izdržljivost. Ali pazi: izdržati nije uvijek odgovor. Pitaj se je li to još potrebno.',
'U tvome imenu nedostaje broj 4. Papiri i datumi ti izmiču. Vježba: deset stalnih minuta na tjedan za račune i papire, uvijek istoga dana.',
'Godina temelja. Rad, red i sređeni papiri. Nije blistava godina, ali nosi ono što dolazi poslije.')
num['5']=N(5,'Ona koja se kreće','Merkur','mijenjati',
'Dosadno ti je ono što se ne mijenja. 5 je broj Merkura, glasnika: putuje, uspoređuje i brzo uči. Proživjela si nekoliko života u jednome. O tvojoj se slobodi ne pregovara, a kad te zatvore, nešto u tebi traži vrata.',
'Prilagodiš se svakome mjestu | Za nekoliko dana naučiš ono za što drugima trebaju mjeseci | Nađeš izlaz kad je sve zatvoreno',
'Ostavljaš stvari napola | Teško podnosiš rutinu | Odlučiš u trenu, a objašnjavaš poslije',
'Novac ti ulazi s više strana, a izlazi na još više njih. 5 je kretanje, a bez korita se razlije. Tvoje pravilo: prespavaj prije svake kupnje koja nije bila na popisu.',
'U ljubavi trebaš zraka. Reci to baš tim riječima prije nego što to netko shvati kao udaljavanje. Nove planove predloži ti.',
'Traži raznolikost: različite ljude, različite zadatke. Posao koji je svaki dan isti umara te i kad je lagan.',
'Tvoja glava ne staje. Petnaest minuta šetnje bez telefona sredi te više nego pokušaj da ne misliš.',
'Odaberi jednu stvar koju si ostavila napola. Dovrši je ili se oprosti od nje, ali odluči ovaj tjedan.',
'Mijenjam ono što želim promijeniti i čuvam ono što želim zadržati.',
'Tvoje puno ime zvuči okretno. Ljudi te zamišljaju kao ženu punu posla koja je vidjela svijeta, čak i kad miruješ.',
'Kad te netko pozove, tvoje ime zvuči lagano i znatiželjno. Dobro je za upoznavanje ljudi i za predstavljanje ideje.',
'Dan kad si se rodila dao ti je znatiželju. Usmjeri je: jedna tema na mjesec, i to do kraja.',
'U tvome imenu nedostaje broj 5. Promjena te plaši više nego što priznaješ. Vježba: jednom na tjedan napravi nešto poznato na nov način.',
'Godina promjena. Može se pokrenuti nešto oko doma, posla ili ljudi. Ostavi prostora u kalendaru, a i u novčaniku.')
num['6']=N(6,'Ona koja se brine','Venera','brinuti se',
'Tvoj je dom drugima utočište. 6 je broj Venere: ljepota, dom, nježnost. Malo tko se zna brinuti kao ti. Ali pitanje koje te dovelo ovamo drukčije je: tko se brine o tebi?',
'Kod tebe se svatko osjeća kao kod kuće | Imaš dobar ukus i s malo sredstava | Ne napuštaš svoje',
'Umiješaš se i kad te nitko ne zove, s ljubavlju | Zaboraviš na sebe | Pamtiš sve što si dala',
'Novac ti dolazi za kuću, a odlazi na druge. 6 daje prije nego što izbroji. Tvoje pravilo: prvo odvoji svoj dio, pa makar i malen, a onda dijeli.',
'Voliš tako što se brineš, a briga se katkad pretvori u kontrolu. Pitaj: „Želiš li da ti pomognem ili da te saslušam?” Ta rečenica može promijeniti mnogo u obitelji.',
'Blistaš ondje gdje ima ljudi o kojima se treba brinuti ili stvari koje treba uljepšati. Pazi da ne budeš uvijek ona koja ostaje najduže.',
'Odmaraš se kad je kuća tiha. Odvoji pola sata samo za sebe i reci da te tada nema ni za koga.',
'Ovaj tjedan napravi nešto lijepo za sebe, od čega nitko drugi nema koristi.',
'Brinem se o sebi s istom ljubavlju s kojom se brinem o drugima.',
'Tvoje puno ime zvuči toplo. Ljudi ti prilaze kad im treba utjeha.',
'Kad te netko pozove, tvoje ime zvuči kao obitelj. Dobro je da okupiš sve i da zatražiš oprost.',
'Dan kad si se rodila dao ti je osjećaj odgovornosti. Rano si naučila preuzimati brigu. Nije tvoje sve što nosiš.',
'U tvome imenu nedostaje broj 6. Teško ti je primiti brigu, a da je odmah ne uzvratiš. Vježba: kad ti nešto ponude, reci „hvala” i ništa više.',
'Godina doma i bliskosti. Obiteljske odluke, popravci u kući, obveze. Zapiši svoje granice, pa makar samo na svoj papir.')
num['7']=N(7,'Ona koja vidi iza','Ketu','razumjeti',
'Ne zadovoljavaš se prvim odgovorom. 7 je broj Ketua, broj nevidljivoga: traži ono što je iza. Još kao djevojčica znala si stvari, a nisi znala kako. Tebi treba tišina kao što drugima treba društvo.',
'Primijetiš pojedinost koju nitko nije vidio | Razmisliš prije nego što progovoriš | Ne nasjedaš na svašta',
'Povučeš se kad nekoga najviše trebaš | Ne vjeruješ dobrome | Noću prevrćeš iste misli',
'Novac ti nije omiljena tema i zato ti se nakupi nereda. 7 vjeruje da će se već nekako srediti. Tvoje pravilo: jednom na tjedan pogledaj stvarni iznos, bez osuđivanja.',
'Voliš duboko, a pokazuješ malo. Drugi nagađaju, i to pogrešno. Reci što ti se događa dok se događa, a ne tri tjedna poslije.',
'Dobro radiš kad te puste da se usredotočiš. Istraživati, provjeravati, učiti, baviti se finim ručnim radom. Dugi te sastanci iscrpe.',
'Odmor je za tebe biti sama, bez grižnje savjesti. Reci „trebam malo vremena za sebe”, a onda se vrati: tako izbjegneš pola svađa.',
'Ispričaj osobi od povjerenja nešto o čemu već neko vrijeme razmišljaš sama.',
'Vjerujem onome što vidim, a i onome što osjećam.',
'Tvoje puno ime zvuči tajanstveno. Ljudi te poštuju i katkad se ne usude prići.',
'Kad te netko pozove, tvoje ime traži stanku. Dobro je kad želiš da te slušaju. Nasmiješi se kad se predstavljaš i zvučat će blaže.',
'Dan kad si se rodila dao ti je vlastiti pogled na stvari. Zapisuj snove i predosjećaje: za mjesec dana vidjet ćeš nit.',
'U tvome imenu nedostaje broj 7. Teško ti je ostati na miru sama sa sobom. Vježba: pet minuta na dan bez telefona, bez glazbe i bez zadataka.',
'Godina stanke i preispitivanja. Uči, odmaraj se, pregledaj papire. Ne forsiraj ono što ne ide: ova godina pokazuje, sljedeća žanje.')
num['8']=N(8,'Ona koja nosi snagu','Saturn','ostvariti',
'Tvoj život nije bio lak i ti to znaš. 8 je broj Saturna, koji prvo traži trud, a plaća poslije. To je i broj obilja. Oboje je istina: ono što drugi dobiju odjednom, ti gradiš ciglu po ciglu, i ne ruši se.',
'Izdržiš ono što drugi ne mogu | Znaš preuzeti vodstvo kad treba | Imaš nos za ono što vrijedi',
'Teško se opuštaš | Svoju vrijednost mjeriš onim što si postigla | U srcu čuvaš stare dugove',
'Novac je tvoj veliki učitelj. Pojavi se kad tražiš da te poštuju, a zapne kad pristaneš na manje iz straha od gubitka. Tvoje pravilo: prije nego što pristaneš na cijenu, reci „razmislit ću i javiti se sutra”.',
'Druge mnogo štitiš, a rijetko pokažeš što te boli. Oni misle da ništa ne trebaš. Reci im da trebaš. U obitelji nosiš priče koje su počele prije tebe.',
'Možeš voditi. Možda to već radiš, bez titule i bez plaće. Napiši za što si sve odgovorna: dobro će ti doći kad budeš pregovarala.',
'Staneš tek kad te tijelo zaustavi. Preduhitri ga: jedno poslijepodne na tjedan bez ičega korisnog.',
'Napravi popis triju starih dugova, u novcu ili u riječima. Odaberi najmanji i zatvori ga.',
'Primam onoliko koliko moj rad vrijedi.',
'Tvoje puno ime zvuči kao autoritet. Ljudi ti se obraćaju s poštovanjem, a katkad i s malo straha.',
'Kad te netko pozove, tvoje ime ima težinu. Dobro je za pregovore i kad tražiš svoje. Kod kuće malo spusti ton.',
'Dan kad si se rodila dao ti je ranu zrelost. Brzo si odrasla. Daj mjesta igri koju nisi stigla odigrati.',
'U tvome imenu nedostaje broj 8. Neugodno ti je govoriti o novcu. Vježba: jednom na tjedan naglas izgovori neki iznos: koliko zarađuješ, koliko naplaćuješ ili koliko želiš.',
'Godina žetve i čistih računa. Vidi se rezultat onoga što si napravila. Pregovaraj, sredi dugove i naplati ono što ti duguju.')
num['9']=N(9,'Ona koja zatvara krug','Mars','pustiti',
'Tuđu bol osjećaš kao svoju. 9 je broj Marsa: hrabrost, predanost, kraj jednoga kruga. Pomogla si mnogima kojih više nema u tvome životu. Tvoj je zadatak težak i lijep: naučiti dobro završavati stvari.',
'Daješ bez računice | Braniš onoga tko ne može sam | Razumiješ vrlo različite ljude',
'Ostaješ ondje gdje je već gotovo | Nepravda te raspali, a poslije se kaješ | Svoje vrijeme obećaš svima',
'Novac ti dođe i produži dalje, prema nekome kome je bio potrebniji. 9 pušta, čak i ono što ti je trebalo. Tvoje pravilo: pomaži stalnim iznosom na mjesec. Kad se potroši, potrošen je.',
'Voliš velikim srcem i teško stavljaš točku. Neki razgovor ili neka priča još je otvorena. Ne treba se uvijek vraćati: katkad je dovoljno to napisati i spremiti.',
'Treba ti da tvoj rad nekome koristi. Ako je samo zbog plaće, isprazniš se. Pronađi kome pomaže to što radiš.',
'Odmaraš se kad pustiš. Na kraju dana napiši na papir ono što nisi riješila i ostavi to ondje do sutra.',
'Odaberi jednu stvar koja je već gotova i daj joj vidljiv završetak: vrati je, arhiviraj, oprosti se.',
'Zahvaljujem na onome što je bilo i otvaram ruke.',
'Tvoje puno ime zvuči velikodušno. Ljudi te zamole za uslugu prije nego što te pozdrave.',
'Kad te netko pozove, tvoje ime dira. Dobro je kad tražiš za druge. Vježbaj tražiti i za sebe.',
'Dan kad si se rodila dao ti je hrabrost. Koristiš je za druge. Jednom na mjesec upotrijebi je za sebe.',
'U tvome imenu nedostaje broj 9. Teško se opraštaš i teško bacaš stvari. Vježba: mjesec dana pokloni po jedan predmet na tjedan.',
'Godina završetka. Dovrši, pusti, napravi mjesta. Ne započinji ništa veliko do zadnjeg tromjesečja: prvo isprazni kuću.')
def B(t,s,zona,que,vacio,justo,cargado,vida,preg,ejer): return dict(t=t,s=s,zona=zona,que=que,vacio=vacio,justo=justo,cargado=cargado,vida=vida.split(' | '),preg=preg.split(' | '),ejer=ejer)
bl={'8':B('Čvor broja 8','Karmička blokada','ono što vučeš za sobom',
'8 govori o onome što dolazi iz prošlosti: dugovi, krivnja, obećanja, obiteljske priče. Kad nije na svome mjestu, osjećaš teret za koji ne znaš odakle je. Radiš, napreduješ, a nešto te vraća na istu točku.',
'U tvome imenu nema nijednog slova s vrijednošću 8. To je čvor zbog manjka: nisi naučila tražiti ono što je tvoje. Popuštaš, poklanjaš svoj rad, kažeš „nije to ništa”. Teret se ne vidi jer ga nosiš u tišini.',
'U tvome se imenu broj 8 pojavljuje {c}. To je labav čvor: tu je, ali ne vlada. Zategne se u određenim razdobljima, kad se spoje stari dug i nova briga.',
'U tvome se imenu broj 8 pojavljuje {c}, više nego što je uobičajeno. To je čvor zbog viška: preuzela si previše. Rješavaš tuđe, a tvoje ostaje za poslije.',
'Platiš nešto što nije bila tvoja obveza | Teško naplaćuješ ili tražiš svoje | Ponavljaš rečenicu svojih roditelja o novcu | Odmaraš se s grižnjom savjesti',
'Koji dug, u novcu ili u riječi, još nosim? | Od koga sam naučila ovako trpjeti? | Što bi se dogodilo da to ovaj tjedan ne riješim ja?',
'Podijeli list na dva dijela. Lijevo napiši „ovo je moje”, a desno „ovo nije”. Zapiši pet tereta iz svoga života, jedan po jedan, na njihovu stranu. Presavij list po sredini i prereži ga. Zadrži samo svoju polovicu.'),
'5':B('Čvor broja 5','Poteškoće s novcem','tvoj novac',
'5 je kretanje. Kad je na svome mjestu, novac kruži. Kad nije, ulazi na jedna vrata, a izlazi na druga. Novac dolazi, ali ne ostaje.',
'U tvome imenu nema nijednog slova s vrijednošću 5. To je čvor zbog manjka: novac te plaši ili ti je dosadan, pa ga rijetko pogledaš. Iznenađenja te zateknu bez pričuve.',
'U tvome se imenu broj 5 pojavljuje {c}. To je labav čvor: znaš se snaći, a tu i tamo nagla kupnja poremeti ti cijeli mjesec.',
'U tvome se imenu broj 5 pojavljuje {c}, više nego što je uobičajeno. To je čvor zbog viška: sve se kreće prebrzo. Uđe, izađe, a na kraju mjeseca ne znaš na što je otišlo.',
'Svi troškovi stignu odjednom | Kupiš nešto nakon lošeg dana | Izbjegavaš pogledati stanje računa | Ono što si uštedjela ode na krpanje rupe',
'Što osjećam trenutak prije nego što pogledam račun u banci? | Na što je otišao zadnji novac koji mi je došao kao višak? | Koji trošak plaćam da nešto ne bih osjetila?',
'Sedam dana zapisuj svaki trošak čim nastane i dodaj jednu riječ: potreba, užitak ili flaster. Sedmoga dana prebroji flastere. Ne osuđuj ih. Odaberi samo jedan koji ćeš promijeniti.'),
'1':B('Čvor broja 1','Manjak samopouzdanja','tvoje samopouzdanje',
'1 je tvoj glas. Kad je na svome mjestu, kaže „mogu” i „želim”. Kad nije, traži dopuštenje, čeka savršen trenutak i povuče se baš kad se vrata otvore.',
'U tvome imenu nema nijednog slova s vrijednošću 1. To je čvor zbog manjka: napamet znaš što drugima treba, a teško ti je reći što želiš ti.',
'U tvome se imenu broj 1 pojavljuje {c}. To je labav čvor: imaš samopouzdanja kad braniš druge, a nestane ti kad je riječ o tebi.',
'U tvome se imenu broj 1 pojavljuje {c}, više nego što je uobičajeno. To je čvor zbog viška: izvana djeluješ sigurno i zato nitko ne zna kad sumnjaš. Sve rješavaš sama.',
'Uvježbavaš poruku i ne pošalješ je | Kažeš „nije važno” kad jest važno | Čekaš da budeš spremna | Uspoređuješ se i gubiš',
'Što bih napravila kad nitko ne bi davao svoje mišljenje? | Tko me naučio da ne smijem smetati? | Što već znam, a ne govorim?',
'Stani pred zrcalo i triput naglas izgovori svoje puno ime, svaki put malo sporije. Zatim dovrši: „Ja, [tvoje ime], želim…” Samo jednu stvar. Napiši je i ostavi ondje gdje ćeš je vidjeti ujutro.')}
def M(t,lead,abre,hoja,pedir,dia,fra): return dict(t=t,lead=lead,abre=abre,hoja=hoja,pedir=pedir.split(' | '),dia=dia,fra=fra)
ma={'11':M('11, vrata intuicije',
'Tvoj je majstorski broj 11. To su dvije jedinice, jedna do druge, kao dva stupa s vratima u sredini. To je ključ za onu koja nešto zna prije nego što to može objasniti.',
'11 broju 1 vraća glas, broju 5 oduzima žurbu, a broju 8 pokazuje koji dio tereta nije tvoj. Djeluje kroz jasnoću: odjednom vidiš ono što ti je bilo pred očima.',
'Napiši dvije jedinice posve ravno i ostavi malo zraka među njima. Taj su razmak vrata. Nemoj ih spajati ni podcrtavati.',
'Jasnoća za odluku koju odgađaš | Prepoznati koga je dobro poslušati | Vjerovati svome prvom dojmu',
'Obrati pozornost na 11 sati ujutro i na 11 sati navečer. Zastani na minutu i pitaj se: što je to što već znam?',
'Već znam sljedeći korak. Danas se usuđujem vidjeti ga.'),
'22':M('22, vrata graditeljice',
'Tvoj je majstorski broj 22. To su dvije dvojke koje se međusobno podupiru i zajedno daju 4, broj temelja. To je ključ za onu koja ideju pretvara u nešto što se može dotaknuti.',
'22 broju 5 daje korito da novac ostane, broju 1 daje plan umjesto sumnje, a teret broja 8 pretvara u čvrst temelj. Djeluje korak po korak: prvo jedan, pa sljedeći.',
'Postavi oba broja na istu zamišljenu crtu, jednake visine, kao dva temelja. Piši ih veliko i polako.',
'Dovršiti nešto što si započela | Red u tvojim računima | Ljudi koji će graditi s tobom',
'Odaberi jedan zadatak od 22 minute na dan. Namjesti sat, počni i stani kad zazvoni, čak i ako nije gotovo.',
'Gradim jedan korak na dan, i ne ruši se.'),
'33':M('33, vrata srca',
'Tvoj je majstorski broj 33. To su dvije trojke, riječ koja se ponavlja, i zajedno daju 6, broj doma. To je ključ za onu koja donosi utjehu kamo god dođe, a sebe još nije stavila na popis.',
'33 podsjeća broj 1 da se tvoj glas čuje i kod kuće, uči broj 5 trošiti na tebe bez grižnje savjesti i omekšava broj 8, jer neki tereti odu tek kad ih imenuješ. Djeluje kroz odnose.',
'Neka obline budu okrugle i meko zatvorene. Ako ti crta zadrhti, u redu je. Nemoj je podebljavati.',
'Mir s nekim u obitelji | Primati bez osjećaja da nešto duguješ | Prave riječi za razgovor koji te čeka',
'Jednom na dan reci nekome nešto dobro što si pomislila, a nisi rekla. Jedan dan u tjednu reci to sebi.',
'Ono što dajem i za mene je.'),
'44':M('44, vrata mirne snage',
'Tvoj je majstorski broj 44. To su dvije četvorke, četiri čvrsta zida, i zajedno daju 8: isti broj koji te pritiskao, sada na svome mjestu. To je ključ za onu koja je već mnogo izdržala i želi da se to isplati.',
'44 radi izravno na broju 8: slaže ono što vučeš za sobom sve dok se ne može podići. Broju 5 postavlja jasne granice, a broju 1 djelima dokazuje da možeš. Sporo je i čvrsto.',
'Neka crte budu ravne, a kutovi oštri. Udahni i izdahni četiri puta prije nego što počneš pisati.',
'Da se tvoj rad prizna | Zatvoriti stari dug | Odmoriti se, a da se sve ne sruši',
'Svako jutro odaberi četiri stvari za taj dan. Četiri, ne deset. Ostalo može čekati.',
'Ono što sam napravila drži me. Sada se mogu na to osloniti i odmoriti.'),
'88':M('88, vrata obilja',
'Tvoj je majstorski broj 88. To su dvije osmice, dva kruga koja se ne prekidaju: ono što ode, vrati se. To je ključ za onu koja treba naučiti primati jednako koliko daje.',
'88 uzima broj 8 koji te blokirao i udvostručuje ga, u ravnoteži: davati i primati. Broj 5 uči vratiti se kući, a broj 1 izgovoriti cijenu bez spuštanja pogleda. Djeluje kroz razmjenu.',
'Nacrtaj svaku osmicu u jednom potezu, bez podizanja olovke. Crta treba završiti ondje gdje je počela. Ako se ne zatvori, uzmi drugi list.',
'Naplatiti koliko tvoj rad vrijedi | Da ti se vrati nešto što si posudila drugima | Primiti pomoć bez srama',
'Svaki put kad nešto platiš, reci u sebi „ode i vrati se”. Svaki put kad nešto primiš, reci „hvala” i ništa više.',
'Dajem i primam u jednakoj mjeri.')}
# día en acusativo: solo se usa en «Rođena si u {d}»
sem=[['nedjelju','Sunce','Rođena si na dan Sunca. To se primijeti kad negdje uđeš, čak i kad bi najradije prošla nezapaženo. Tvoj dan da se pokažeš i nešto zatražiš je nedjelja.'],
['ponedjeljak','Mjesec','Rođena si na dan Mjeseca. Tvoje raspoloženje ima plimu i oseku, i to nije mana: to je tvoj sat. Tvoj dan za slušanje i zbližavanje je ponedjeljak.'],
['utorak','Mars','Rođena si na dan Marsa. Hrabrosti imaš napretek, a strpljenja malo. Tvoj dan da se suočiš s onim što izbjegavaš je utorak.'],
['srijedu','Merkur','Rođena si na dan Merkura. Tvoja glava brzo povezuje, a brza ti je i riječ. Tvoj dan za pozive, pisanje i pregovore je srijeda.'],
['četvrtak','Jupiter','Rođena si na dan Jupitera, učitelja. Ljudi te pitaju za savjet. Tvoj dan da učiš, podučavaš i zatražiš povišicu je četvrtak.'],
['petak','Venera','Rođena si na dan Venere. U onome što radiš tražiš sklad i ljepotu. Tvoj dan za pomirenje i za mali užitak je petak.'],
['subotu','Saturn','Rođena si na dan Saturna. Rano si naučila da sve ima svoju cijenu. Tvoj dan za pospremanje, završavanje i planiranje je subota.']]
rel=dict(igual='Tvoj datum i tvoje ime daju isti broj, {a}. To se rijetko događa. Ono što si iznutra i ono što pokazuješ idu u istom smjeru: {ca}. To ti daje veliku snagu, ali te ostavlja i bez protuteže. Kad s time pretjeraš, potraži nekoga tko će te s ljubavlju zaustaviti.',
familia='Tvoj datum daje {a}, a tvoje ime daje {b}. To su brojevi iz iste obitelji i razumiju se bez napora. Tvoj datum od tebe traži jedno: {ca}. Tvoje ti ime pomaže u drugome: {cb}. Kad oboje napraviš u istom tjednu, osjećaš da sve teče. Kad napraviš samo jedno, nešto ti nedostaje i ne znaš što.',
distinta='Tvoj datum daje {a}, a tvoje ime daje {b}. Oni su iz različitih obitelji i u tome je tvoja stalna napetost. Iznutra ti treba jedno: {ca}. Svi od tebe očekuju drugo: {cb}. Ne moraš birati. Daj svakome njegovo vrijeme: prvo ono što trebaš ti, a zatim ono što trebaju drugi.')
def Nt(t,s,i,p,o,m): return dict(t=t,s=s,in_=i,pasos=p,obs=o,man=m)
noc=[Nt('Prva noć','Otvaranje','Večeras otvaraš. Ne moraš ništa postići. Samo napiši svoj broj, izgovori mantru i pusti da list obavi svoje.',
['Ugasi televizor i utišaj telefon. Sjedni na krevet ili za stol, s bijelim listom papira i kemijskom olovkom.','Triput polako udahni i izdahni. Ako ti pomaže, koristi gumb za disanje.','Napiši svoj majstorski broj, {m}, velik i u sredini lista. Ništa drugo: ni svoje ime ni želju.','Gledaj u broj i triput tiho izgovori mantru: {mantra}.','Presavij list na pola: to je za broj 8, ono što vučeš za sobom. Presavij ga još jednom: to je za broj 5, tvoj novac. Presavij ga treći put: to je za broj 1, tvoje samopouzdanje.','Stavi list pod madrac, u visini prsa. Ugasi svjetlo.'],
'Prije spavanja: što želim pustiti?','Ujutro: prvo čega se sjetiš, pa makar to bila samo jedna riječ.'),
Nt('Druga noć','Slušanje','Večeras ne pišeš nikakav broj. List ostaje gdje jest. Tvoj je zadatak slušati.',
['Provjeri je li list još pod madracem. Nemoj ga otvarati.','Lezi i stavi jednu ruku na prsa.','Triput polako udahni i izdahni.','Triput tiho izgovori mantru: {mantra}.','Pomisli na čvor koji te najviše pritišće: {nudo}. Ne traži rješenje. Samo se pitaj: otkad?','Ugasi svjetlo s tim pitanjem.'],
'Prije spavanja: otkad me ovo pritišće?','Ujutro: je li se pojavila neka osoba, mjesto ili datum?'),
Nt('Treća noć','Zatvaranje','Ovo je zadnja noć. Zatvaraš čvor i biraš što će doći na njegovo mjesto.',
['Provjeri je li list još na svome mjestu, presavijen.','Lezi, jednu ruku stavi na prsa, a drugu na trbuh.','Triput polako udahni i izdahni.','Triput tiho izgovori mantru: {mantra}.','Izgovori svoju rečenicu: „{frase}”','Pomisli na samo jednu stvar koju ćeš ovaj tjedan napraviti drukčije. Malu i konkretnu.'],
'Prije spavanja: što želim da dođe na to mjesto?','Ujutro: izvadi list ispod madraca i nastavi s četvrtim jutrom.')]
cua=dict(t='Četvrto jutro',s='Što napraviti s listom',tx=['Izvadi list bez otvaranja i zadrži ga trenutak među dlanovima.','Reci „hvala, gotovo je”.','Odaberi što ćeš s njim: poderi ga na komadiće i baci ili ga zakopaj u posudu za cvijeće. Ako ga radije želiš sačuvati, stavi ga u ladicu koju rijetko koristiš.','Nemoj ga paliti u kući.','U jednom retku zapiši kako se danas osjećaš. Usporedit ćeš to za sedam dana.'])
sie=[dict(t=a,fra=b,acc=c) for a,b,c in[
('Pogledaj','Danas gledam svoj život onakav kakav jest, bez borbe s njim.','Zapiši tri stvarna broja: koliko imaš, koliko duguješ i koliko drugi duguju tebi.'),
('Imenuj','Dajem ime onome što me pritišće.','Napiši ime svoga glavnog čvora i gdje si ga jučer osjetila.'),
('Zatraži','Tražim jasno, bez ispričavanja.','Pošalji poruku koju odgađaš. Dovoljne su dvije rečenice.'),
('Zatvori','Što je završilo, završilo je.','Zatvori jednu malu stvar: pretplatu, ladicu, odgovor koji si ostala dužna.'),
('Primi','Kažem hvala i ne umanjujem to.','Prihvati danas kompliment, pomoć ili kavu, a da odmah ne uzvratiš.'),
('Pospremi','Svaka stvar na svoje mjesto, a počinjem od sebe.','Dvadeset minuta s papirima ili računima. Namjesti sat.'),
('Odaberi','Biram što će me pratiti odsad.','Ponovno pročitaj što si napisala u tri noći. Podcrtaj jednu rečenicu i ostavi je na vidljivome mjestu.')]]
fir=[['Spušta li se tvoj potpis prema kraju?','Nacrtaj ravnu crtu na papir i potpisuj se na njoj dok potpis ne bude ravan ili blago uzlazan.'],
['Prelazi li neka crta preko tvoga imena?','Premjesti tu crtu ispod imena, kao oslonac, ili je izostavi.'],
['Može li se pročitati barem tvoj inicijal?','Prvo slovo napiši jasno. Ono je vrata tvoga imena.'],
['Je li tvoj potpis mnogo manji od tvoga rukopisa?','Povećaj ga dok ne bude veličine tvojih uobičajenih slova.'],
['Nedostaje li ime i stoji samo prezime?','Dodaj barem inicijal imena. Ime je ono što je samo tvoje.'],
['Je li prvo slovo manje od ostalih?','Neka bude malo više od drugih.'],
['Prekida li se potez na više mjesta?','Vježbaj potpis u jednom ili dva poteza, bez žurbe.'],
['Ostaje li zadnje slovo otvoreno ili pada?','Završi kratkim potezom prema gore ili prema naprijed.'],
['Mijenja li se svaki put kad se potpišeš?','Odaberi jednu inačicu i ponovi je dvadeset puta na listu papira.'],
['Pritišćeš li toliko da se vidi na listu ispod?','Opusti ruku i izdahni dok se potpisuješ.']]
pra=['Napiši svoje puno ime deset puta, polako, i pogledaj koje slovo uvijek napišeš na brzinu.','Odaberi ispravak s popisa koji ti se najviše svidio i vježbaj ga dvadeset puta.','Triput naglas izgovori svoje puno ime pred zrcalom.','Potpiši se deset puta s pogledom na prvome slovu.','Danas se predstavi imenom koje si odabrala, bez umanjivanja.','Vježbaj novi potpis na tri nevažna papira: na popisu, poruci i omotnici.','Usporedi potpis iz prvoga dana s današnjim. Zadrži onaj uz koji ispraviš leđa.']
faq=[dict(q=a,a=b) for a,b in[
('Dobijem drukčiji majstorski broj nego u testu','Provjeri je li ime napisano isto kao u testu: s istim prezimenima i drugim imenima. Jedno slovo mijenja zbroj. Provjeri i dan i godinu. Ispraviti možeš pod „Više”, u „Moji podaci”.'),
('Koje ime trebam upisati?','Puno ime s osobne iskaznice. Nadimak i potpis provjeravaju se zasebno, u „Provjera tvoga imena”.'),
('Udala sam se i promijenila prezime','Koristi ime s kojim si napravila test. Poslije isprobaj drugo u „Provjera tvoga imena” i pogledaj što se mijenja. Oba su tvoja: djevojačko govori odakle dolaziš, a sadašnje kako se predstavljaš.'),
('Pogriješila sam kad sam pisala broj','Uzmi novi list i započni tu noć ispočetka. Ništa strašno.'),
('Preskočila sam jednu noć','Nastavi sljedeće večeri ondje gdje si stala. Ako je prošlo više od tri dana, bolje je vratiti se na prvu noć s novim listom.'),
('Mogu li to raditi ako ne spavam sama?','Da. Stavi list na svoju stranu kreveta. Ne trebaš o tome govoriti.'),
('Moj krevet nema madrac koji mogu podići','Stavi list u jastučnicu ili pod krevet, u visini prsa.'),
('Moram li savršeno izgovoriti mantru?','Ne. Izgovaraj je polako i tiho, kako je napisana u vodiču. Važno je da joj posvetiš pozornost.'),
('Mogu li je izgovarati ako sam druge vjere?','Mantra je tradicionalni indijski pozdrav Ganeshi, koji otvara putove. Ako je radije ne bi koristila, zamijeni je svojom osobnom rečenicom ili svojom molitvom.'),
('Kad mogu ponoviti ritual?','Kad završiš 7 dana. Mnogi ga ponove na početku novog razdoblja ili na svoj snažan dan.'),
('Što je snažan dan?','Dan čiji se broj podudara s tvojim brojem sudbine. Pomaže ti odabrati kada ćeš napraviti nešto što si već odlučila. I na snažan dan prije potpisa sve se pročita.'),
('A ako ništa ne osjetim?','To je prvih dana uobičajeno. Nastavi sa 7 dana i zapisuj. Ako na kraju osjetiš da to nije za tebe, imaš jamstvo od 30 dana od kupnje.'),
('Brišu li se moje bilješke?','Spremaju se na ovom telefonu i u ovom pregledniku. Tvoji se brojevi mogu ponovno izračunati iz imena i datuma, a bilješke ne mogu. Da ih ne izgubiš, spremi svoje čitanje kao PDF.'),
('Kako da spremim aplikaciju na telefon?','iPhone: otvori je u Safariju, dodirni Podijeli i „Dodaj na početni zaslon”. Android: otvori je u Chromeu, dodirni tri točke i „Dodaj na početni zaslon”.'),
('Kupila sam dodatak, gdje je?','Stiže ti e-mailom, na adresu s kojom si kupila. Pogledaj i u Promocije i u neželjenu poštu (spam). Ako ga nema, odgovori na e-mail o svojoj kupnji.'),
('Imam drugo pitanje','Odgovori na e-mail o svojoj kupnji i reci nam o čemu je riječ.')]]
ups=[dict(t=t,s=s,intro=i,ben=b.split(' | ')) for t,s,i,b in[
('Bilježnica moga oca: 21 ritual s brojevima','Jedan ritual na dan, nakon 3 noći','Ritual od tri noći otvara. Višegodišnja navika vraća se četvrtoga dana. Ova bilježnica nastavlja još 21 dan, s jednim kratkim ritualom na dan.',
'21 ritual, jedan na dan, s onim što već imaš kod kuće | Vrijeme i mjesto za svaki ritual | Znak koji promatraš i mjesto za pisanje | Tjedni ritual za nastavak nakon 21. dana'),
('Brojevi tvojih najbližih','Tvoj partner, tvoja djeca, tvoji roditelji','Svoje brojeve već znaš. S ovom bilježnicom izračunaš brojeve ljudi koje voliš i vidiš što se događa među vama.',
'Listovi za izračun za 8 osoba | 9 profila: kao partner, kao dijete i kao roditelj | 45 kombinacija: što funkcionira, a gdje zapinje | 10 rečenica za novi razgovor'),
('Presijecanje obiteljske veze','Ono što prelazi s generacije na generaciju','Ima stvari koje nisi odabrala: dobila si ih kod kuće. Ovaj ti vodič pomaže pronaći broj koji se ponavlja u tvojoj obitelji i staviti točku.',
'Stablo brojeva kroz 3 generacije | 9 obrazaca i što napraviti drukčije | Ritual s niti, korak po korak | Završno pismo i blagoslov za tvoju djecu i unuke'),
('Tvojih 90 dana: dnevnik znakova','11:11, 222, 777, 888…','Nakon rituala počneš obraćati pozornost. Ovaj te dnevnik prati 90 dana, da vidiš što se promijenilo.',
'Rječnik brojeva koji se ponavljaju | 90 vođenih dana: jedno pitanje i jedna radnja | Test od 5 pitanja: znak ili slučajnost | 4 stanke za pogled unatrag: 7., 30., 60. i 90. dan')]]
D=dict(ui=ui,num=num,bl=bl,ma=ma,sem=sem,rel=rel,noc=noc,cua=cua,sie=sie,fir=fir,pra=pra,faq=faq,ups=ups)
tx=open(TI+'tx_hr.py').read()
for u in ups: assert "t='"+u['t']+"'" in tx,u['t']
for g in('g1','g2','g3'): assert f"t='Dar {g[1]} · {ui[g]}'" in tx,ui[g]
json.dump(D,open('hr.json','w'),ensure_ascii=False,indent=1)
