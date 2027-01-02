# traducción polaca de es.json -> pl.json ; uso: python3 txt/mk_pl.py
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TI=os.path.expanduser('~/Desktop/numerologia/numerologia-fr/.taller/tienda/')
lib=open(TI+'lib_pl.py').read()
ns={};exec(re.search(r"ACC=\{.*?\n9:.*?\)\}",lib,re.S)[0],ns);ACC=ns['ACC']   # textos ya aprobados, tal cual
def kv(t): return dict(l.split(': ',1) for l in t.strip().split('\n'))
# meses en nominativo; el genitivo para las fechas va aparte (clave mesesG)
ui=dict(marca='Numerologia indyjska',prod='Starożytny Rytuał Numerologii Indyjskiej',guia='z Anayą Sharmą',dir='ltr',
 meses='styczeń luty marzec kwiecień maj czerwiec lipiec sierpień wrzesień październik listopad grudzień'.split(),dsem='PWŚCPSN',lun1=1,fecha='{d} {m}',veces=['ani razu','raz','{n} razy'])
ui.update(kv('''
b_k: Twój osobisty rytuał
b_h: Witaj. Jestem Anaya.
b_p: Żeby przygotować twój odczyt, potrzebuję tego samego co w teście: twojego imienia i nazwiska oraz daty urodzenia.
b_nom: Twoje pełne imię i nazwisko
b_nomh: Tak samo jak w teście, ze wszystkimi nazwiskami.
b_ph: Imię i nazwisko
b_lla: Jak się do ciebie zwracają?
b_llah: Imię, którego używasz na co dzień, albo zdrobnienie. Jeśli zostawisz puste pole, wezmę twoje pierwsze imię.
b_fec: Twoja data urodzenia
dia: Dzień
mes: Miesiąc
ano: Rok
b_go: Przygotuj mój odczyt
e_nom: Wpisz imię i co najmniej jedno nazwisko.
e_fec: Wybierz pełną datę urodzenia.
e_fec2: Taka data nie istnieje. Sprawdź dzień.
e_alf: Wpisz imię i nazwisko polskimi literami, tak jak w teście.
b_priv: Twoje dane zostają w tym telefonie. Nikomu ich nie wysyłamy.
c_h: Przygotowuję twój odczyt…
c1: Odczytuję twoją datę
c2: Dodaję litery twojego imienia
c3: Szukam twoich trzech węzłów
c4: Obliczam twoją liczbę mistrzowską
n_in: Start
n_le: Odczyt
n_ri: Rytuał
n_fe: Daty
n_ma: Więcej
volver: Wróć
cerrar: Zamknij
letra: Większe litery
hola: Witaj, {n}
i_k: Twoja liczba mistrzowska
i_b: Przeczytaj o mojej liczbie
i_tres: Trzy liczby, które cię blokują
i_tresp: Dotknij każdej z nich i zobacz, ile waży w twoim imieniu.
i_sig: Twój następny krok
i_hoy: Twój dzisiejszy dzień
i_hoyf: Dziś jest twój mocny dzień
i_preg: Do przemyślenia na dziś:
i_prox: Twój następny mocny dzień: {f}
i_reg: Twoje prezenty
g1: Analiza twojego imienia
g1s: Twoje imię, zdrobnienie i podpis
g2: Tajne Daty Pieniędzy 2027
g2s: Twoje dni, miesiąc po miesiącu
g3: Arkusze obliczeń do druku
g3s: Twoje obliczenia, już gotowe
s_lec: Przeczytaj cały swój odczyt
s_lecs: Dziesięć minut. Zacznij od liczby przeznaczenia.
s_n: {t}: {s}
s_ns: Dziś wieczorem, dziesięć minut przed snem.
s_esp: Wróć dziś wieczorem
s_esps: Kolejna noc rytuału jest dzisiaj, przed snem.
s_cua: Czwarty poranek
s_cuas: Co zrobić z kartką.
s_d: Dzień {n} z 7: {t}
s_ds: Jedno zdanie i jedno małe działanie.
s_fin: Ukończyłaś swój rytuał
s_fins: Przeczytaj jeszcze raz swoje notatki i wybierz następny mocny dzień.
l_h: Twój odczyt
l_sub: Obliczony na podstawie twojego imienia i nazwiska oraz daty urodzenia.
l_leido: Przeczytane części: {a} z {b}
l_pdf: Zapisz mój odczyt jako PDF
l_leer: Oznacz jako przeczytane
l_ok: Przeczytane
sig: Dalej
t_des: Twoja liczba przeznaczenia
t_dess: Co mówi o tobie twoja data
t_dia: Dzień i planeta
t_dias: Co było na niebie, kiedy się urodziłaś
t_nom: Liczba twojego imienia
t_noms: Jak odbiera cię świat
t_rel: Twoja data i twoje imię
t_rels: Czego potrzebujesz i co pokazują twoje litery
t_blo: Twoje trzy węzły
t_blos: Który waży najwięcej i gdzie działa
t_fal: Brakujące liczby
t_fals: Czego nie ma w twoim imieniu, a co można ćwiczyć
t_mae: Twoja liczba mistrzowska
t_maes: Klucz do trzech węzłów
t_ano: Twój rok osobisty
t_anos: O co prosi cię ten rok
cuenta: Obliczenie
r_dia: Dzień
r_mes: Miesiąc
r_ano: Rok
r_tot: Razem
ult: ostatnia cyfra: {n}
planeta: Planeta: {p}
h_fue: Twoje mocne strony
h_som: Co cię hamuje
h_din: Ty i pieniądze
h_amo: Miłość i rodzina
h_tra: Twoja praca
h_des: Twój odpoczynek
h_con: Twój pierwszy krok
h_fra: Twoje zdanie
d_num: Liczba twojego dnia urodzenia to {n}
d_num2: Wynika tylko z dnia: {d}.
d_sem: Dzień tygodnia, w którym się urodziłaś: {d}
nm_full: Suma liter twojego imienia i nazwiska to {s}, a po sprowadzeniu: {n}
nm_lla: Kiedy ktoś mówi do ciebie „{x}”, brzmi liczba {n}
nm_ini: Brama twojego imienia
nm_init: Twoja pierwsza litera to {l}, o wartości {n}. Zanim się odezwiesz, twoje imię już mówi: „{c}”.
bl_h: Dziś najbardziej ciąży ci liczba {n}
bl_p: Mierzę to na podstawie liter twojego imienia i nazwiska, liczby przeznaczenia i dnia urodzenia.
bl_1: Waży najwięcej
bl_2: Waży sporo
bl_3: Waży najmniej
bl_des: To także twoja liczba przeznaczenia, więc widać ją w dużych decyzjach.
bl_dia: To także liczba twojego dnia urodzenia, więc widać ją w tym, jak reagujesz.
bl_vida: Jak to wygląda na co dzień
bl_preg: Pytania dla ciebie
bl_ejer: Krótkie ćwiczenie
bl_nota: Twoje odpowiedzi
fa_no: W twoim imieniu i nazwisku są wszystkie liczby od 1 do 9. Żadnej ci nie brakuje. Twoje zadanie to używać ich w równowadze.
fa_si: W twoim imieniu i nazwisku nie ma tych liczb: {l}. To nie wada. To coś, czego można się nauczyć, ćwicząc.
fa_mas: Najczęściej powtarza się liczba {n}: {c}. Tę siłę masz zawsze pod ręką, ale z nią też najłatwiej przesadzić.
fa_tab: Twoje litery, policzone
ma_calc: Obliczenie liczby mistrzowskiej
ma_l1: Suma liter imienia i nazwiska × 2
ma_l2: Dzień urodzenia × 3
ma_l3: Rok urodzenia
ma_abre: Co otwiera
ma_hoja: Jak zapisać ją na kartce
ma_pedir: Do czego jej używać
ma_dia: W twoim codziennym życiu
ma_rit: Przejdź do rytuału 3 nocy
an_h: Twój rok osobisty w {y} roku: {n}
r_h: Rytuał 3 nocy
r_sub: Dziesięć minut każdego wieczoru. Trzy noce z rzędu.
r_vid: Anaya wszystko ci wyjaśni
r_nec: Czego potrzebujesz
r_hoja: Tak wygląda twoja kartka
r_hojap: Tylko liczba, duża i na środku.
r_man: Mantra
r_mant: Om Gam Ganapataye Namaha
r_manp: Om · Gam · Gana-pa-ta-je · Na-ma-ha
r_manq: To sanskryt. Mantra pozdrawia Ganeśę, który w Indiach otwiera drogi. Znaczy mniej więcej: „Kłaniam się temu, który usuwa przeszkody”.
r_manc: Posłuchaj mantry
r_manl: Przy każdym „Om” wypuść powietrze. Mów powoli, bez śpiewania.
r_res: Oddychaj z Anayą
r_ins: Wdech
r_exh: Wydech
r_listo: Gotowe. Teraz pisz.
r_cta: Na dziś skończone
r_ctad: Ten dzień mam za sobą
r_ctam: Już to zrobiłam
r_hecha: Zrobione: {f}
r_des: Cofnij
r_nota: Pisz tutaj
r_temprano: Poprzednią noc rytuału zrobiłaś niedawno. Najlepiej jedna noc na dobę: wróć jutro przed snem. Jeśli już spałaś, idź dalej.
r_igual: Mimo to idę dalej
r_7: 7 dni po rytuale
r_7p: Jedno zdanie i jedno działanie dziennie. Pięć minut.
r_fr: Zdanie
r_ac: Działanie
r_nd: Co dziś zauważyłam?
r_ics: Dodaj 3 noce do mojego kalendarza
r_icsn: Od dziś wieczorem, o 22:00.
r_rep: Zacznij rytuał od nowa
r_repq: Oznaczenia rytuału zostaną usunięte. Twoje notatki zostaną. Kontynuować?
si: Tak
no: Nie
f_h: Twoje daty na {y} rok
f_sub: Obliczone na podstawie twojej liczby przeznaczenia, {n}, i daty urodzenia.
f_cu: Twoje mocne dni mają tę samą liczbę co twoje przeznaczenie. Poza tym w każdym miesiącu zaznaczam ci po jednej dacie na każdą ważną sprawę.
f_mes: Ten miesiąc
f_vis: Wieczór przed
f_dia: Sam dzień
f_ojo: Jeśli ktoś ponagla cię, żeby podpisać od razu, zatrzymaj się. W mocny dzień też najpierw się czyta, a potem podpisuje.
f_ics: Dodaj moje daty do kalendarza
f_icsm: Dodaj tylko ten miesiąc
f_nota: Co chcę zrobić w tym miesiącu
f_ant: Poprzedni miesiąc
f_sigm: Następny miesiąc
f_acc: Co robić w swój mocny dzień
no_h: Analiza twojego imienia
no_sub: Wpisz każdą formę, w jakiej pojawia się twoje imię, i zobacz, jaką daje liczbę.
no_tab: Twoje imiona
no_ph: Wpisz tutaj
no_vac: Nieuzupełnione
no_rec: Moja rada
no_r1: Twoja najmocniejsza forma to „{x}”. Używaj jej w podpisie, przedstawiając się i prosząc.
no_r2: Żadna z twoich form nie zgadza się w pełni z twoim przeznaczeniem, i tak jest najczęściej. Nie musisz zmieniać imienia. Wypróbuj te warianty podpisu:
no_r3: Nie musisz niczego zmieniać urzędowo. Wystarczy to, jak się podpisujesz i jak się przedstawiasz.
no_var: Warianty twojego imienia zgodne z twoim przeznaczeniem
no_fir: Sprawdź swój podpis
no_firp: Podpisz się na kartce i odpowiadaj, patrząc na swój podpis.
no_ok: Do poprawy: {n}
no_bien: Twój podpis jest bardzo dobry. Powtarzaj go zawsze tak samo.
no_7: 7 dni na umocnienie twojego imienia
hj_h: Twoje arkusze obliczeń
hj_sub: Wszystkie twoje obliczenia, litera po literze. Możesz je wydrukować albo przepisać ręcznie.
hj_imp: Wydrukuj moje arkusze
hj_blk: Arkusze na 3 noce
hj_let: Litera
hj_val: Wartość
hj_tab: Tabela liter
hj_7: Obserwacje na 7 dni
hj_not: Co zauważyłam
hj_acc: Jedno małe działanie
m_h: Więcej
m_dat: Moje dane
m_dats: Imię i data
m_ay: Pomoc i pytania
m_ays: Wątpliwości dotyczące rytuału i aplikacji
m_not: Moje notatki
m_nots: Wszystko, co napisałaś
m_tie: Na dalszą drogę
m_ties: Cztery dodatki
m_pdf: Mój odczyt w PDF
m_pdfs: Do zapisania lub wydrukowania
m_let: Wielkość liter
m_nov: Jeszcze nic nie napisałaś. Tutaj pojawią się twoje notatki z rytuału.
buscar: Szukaj pytania
nada: Nie znalazłam tego pytania. Odpowiedz na e-mail z potwierdzeniem zakupu, a pomożemy ci.
dat_g: Zapisz zmiany
dat_a: Jeśli zmienisz imię, nazwisko lub datę, wszystkie twoje liczby zostaną obliczone od nowa. Twoje notatki zostaną.
legal: Treści służące rozwojowi osobistemu i rozrywce. Nie zastępują porady lekarskiej, prawnej ani finansowej.
u_k: Na dalszą drogę po 3 nocach
u_h: Uzupełnij swój rytuał
u_p: Dołączą do twojego zakupu i przyjdą e-mailem.
u_mas: Zobacz więcej
u_c: Dodaj do mojego rytuału
u_uno: Jednorazowa płatność. Otrzymasz e-mail w ciągu kilku minut.
u_gar: Z 30-dniową gwarancją.
u_ya: Już to mam
u_tengo: Już to masz. Szukaj w e-mailu z potwierdzeniem zakupu.
u_desh: Jeszcze tego nie mam
u_no: Nie teraz
u_lib: Twoje dodatki
uc_nom: A liczby twojej rodziny?
uc_blo: Czy ten węzeł powtarza się w twojej rodzinie?
uc_rit: A jutro rano?
uc_7: Zaczęłaś widywać powtarzające się liczby?
tst_g: Zapisano
tst_c: Daty są gotowe do dodania do kalendarza
tst_p: Jeśli okno drukowania się nie otworzy, otwórz aplikację w Safari lub Chrome.
tst_s: Ta przeglądarka nie zapisuje twoich postępów. Otwórz aplikację w Safari lub Chrome, bez trybu prywatnego.
'''))
ui.update(r_necl=['Biała kartka, najlepiej bez linii','Długopis, który lubisz','Dziesięć minut, w których nikt ci nie przeszkodzi','Twoja liczba mistrzowska: {m}'],
r_dob=['Pierwsze złożenie: 8','Drugie złożenie: 5','Trzecie złożenie: 1'],
f_tip=[['Mocny dzień','Na to, o czym już zdecydowałaś.'],['Pieniądze','Odebrać należność, negocjować, uporządkować rachunki.'],['Początek','Zacząć coś nowego.'],['Zdobywanie','Poprosić, przedstawić się, przekonać.'],['Pojednanie','Porozmawiać z kimś, na kim ci zależy.']],
f_visl=['Zapisz jedno działanie na jutro. Tylko jedno.','Przygotuj dokumenty i kwoty, które będą ci potrzebne.','Zanotuj pytanie, na które chcesz odpowiedzi.'],
f_dial=['Jeden głęboki oddech, zanim zaczniesz.','Jeszcze raz sprawdź kwotę, datę i warunki.','Zrób to i napisz dwie linijki o tym, jak poszło.'],
no_l=['W dowodzie osobistym','Jak się do ciebie zwracają','Jak się podpisujesz','Z nazwiskiem panieńskim','Inna forma (internet, praca)'],
no_rel=['Brzmi tak samo jak twoje przeznaczenie. To forma, która najbardziej cię wspiera.','Jest z tej samej rodziny co twoje przeznaczenie. Dobrze ci towarzyszy.','Jest z innej rodziny niż twoje przeznaczenie. Może służyć, ale wymaga od ciebie więcej wysiłku.'])
K='ti pl cu lead fue som din amo tra des con fra nom lla dia fal anio'.split()
def N(n,*v):
    assert len(v)==len(K),(n,len(v));d=dict(zip(K,v))
    for k in('fue','som'): d[k]=d[k].split(' | ')
    d['acc']=list(ACC[n]);return d
num={}
num['1']=N(1,'Ta, która otwiera drogę','Słońce','zaczynać',
'Przyszłaś tu, żeby zaczynać. Tam, gdzie inni czekają na pozwolenie, ty masz już za sobą pierwszy krok. 1 to liczba Słońca: oświetla, decyduje, idzie przodem. Dlatego tak trudno ci prosić o pomoc i dlatego ludzie szukają właśnie ciebie, kiedy trzeba coś załatwić.',
'Szybko decydujesz, kiedy na czymś ci zależy | Nie potrzebujesz oklasków, żeby ruszyć | Kiedy upadasz, sama się podnosisz',
'Wolisz dźwigać wszystko sama, niż poprosić o pomoc | Złości cię to, co idzie wolno | Zaczynasz trzy rzeczy, a kończysz jedną',
'Pieniądze przychodzą, kiedy pokazujesz, co potrafisz. Odchodzą, kiedy płacisz, żeby się nie kłócić, albo kiedy zaczynasz coś nowego, a poprzednie zostaje niedokończone. Twoja zasada: jeden projekt naraz i cena wypowiedziana na głos.',
'Kochasz czynami. Druga osoba potrzebuje czasem słów. Powiedz, co czujesz, zanim załatwisz to, co jeszcze zostało. W rodzinie to ty wszystko podtrzymujesz: pozwól, żeby ktoś podtrzymał ciebie.',
'Najlepiej pracujesz, kiedy odpowiadasz za coś swojego, choćby małego. Szef stojący nad głową cię gasi. Poszukaj tej części pracy, w której nikt nie dyktuje ci każdego kroku.',
'Twój odpoczynek zaczyna się, kiedy puszczasz kontrolę. Dziesięć minut dziennie, w których nie decydujesz o niczym, nawet o tym, co będzie na kolację.',
'W tym tygodniu poproś o pomoc w jednej sprawie. Jednej. I nie poprawiaj tego, jak ktoś ją załatwi.',
'Robię pierwszy krok i pozwalam, żeby inni mi towarzyszyli.',
'Twoje imię i nazwisko brzmią jak początek. Ludzie widzą w tobie silną osobę, nawet w dni, kiedy wcale się tak nie czujesz.',
'Kiedy ktoś cię woła, twoje imię otwiera drzwi: brzmi zdecydowanie i wprost. Pomaga, kiedy o coś prosisz, kiedy się przedstawiasz i kiedy stawiasz granicę.',
'Dzień, w którym się urodziłaś, dał ci własny napęd. Najpierw reagujesz, a dopiero potem myślisz. Policz do dziesięciu, zanim odpowiesz na wiadomość, która cię drażni.',
'W twoim imieniu i nazwisku brakuje liczby 1. Trudno ci powiedzieć „ja chcę” bez tłumaczenia się. Ćwiczenie: raz dziennie powiedz, czego chcesz, jednym krótkim zdaniem, bez podawania powodu.',
'Rok początku. To, co zasiejesz w 2027 roku, nada ton kolejnym dziewięciu latom. Wybierz tylko jedną rzecz i zacznij ją przed marcem.')
num['2']=N(2,'Ta, która łączy','Księżyc','łączyć',
'Czujesz, co dzieje się w pokoju, zanim ktokolwiek się odezwie. 2 to liczba Księżyca: wyczuwa, towarzyszy, łączy to, co rozdzielone. Twoja wrażliwość nie jest słabością. To twój sposób, żeby wiedzieć.',
'Naprawdę słuchasz | Umiesz załagodzić kłótnię | Pamiętasz, co jest ważne dla innych',
'Milczysz, żeby nie było problemów | Rani cię sam ton głosu | Decydujesz według tego, czego inni od ciebie oczekują',
'Pieniądze przychodzą do ciebie przez innych ludzi: polecenie, umowa, ktoś, kto sobie o tobie przypomniał. Odchodzą w pożyczkach, o których zwrot nie masz odwagi poprosić. Twoja zasada: zanim pożyczysz, zapytaj siebie, czy mogłabyś to podarować.',
'Dajesz dużo i masz nadzieję, że druga osoba to zauważy. Czasem nie zauważa i nie ma w tym złej woli. Proś słowami. Dobrze ci w relacjach, w których obie strony dają po równo.',
'Najlepiej pracujesz w parze. Potrzebujesz miejsca, w którym ludzie dobrze się do siebie odnoszą. W napiętej atmosferze dajesz z siebie połowę.',
'Twoje ciało ostrzega cię wcześniej niż głowa. Jeśli nagle zamykasz się w sobie, nie dyskutuj tego dnia: prześpij się i porozmawiaj jutro.',
'Pomyśl o jednej rzeczy, którą w tym miesiącu przemilczałaś. Powiedz ją w tym tygodniu, spokojnym tonem i w dwóch zdaniach.',
'Słucham innych i nie przestaję słuchać siebie.',
'Twoje imię i nazwisko brzmią łagodnie i budzą zaufanie. Ludzie mówią ci rzeczy, których nie mówią nikomu.',
'Kiedy ktoś cię woła, twoje imię zbliża. Pomaga się pogodzić i dojść do porozumienia. Kiedy stawiasz granice, mów bardziej stanowczo, niż ci to przychodzi naturalnie.',
'Dzień, w którym się urodziłaś, dał ci subtelną intuicję. Twoje pierwsze wrażenie często jest trafne. Zapisz je, zanim ktoś przekona cię do czegoś innego.',
'W twoim imieniu i nazwisku brakuje liczby 2. Trudno ci prosić o towarzystwo i czekać, aż inni będą gotowi. Ćwiczenie: daj drugiej osobie skończyć i policz do trzech, zanim odpowiesz.',
'Rok relacji i cierpliwości. To, co zasiałaś, rośnie w ciszy. Dobry rok na porozumienia, na zbliżenie się do kogoś i na życie bez pośpiechu.')
num['3']=N(3,'Ta, która mówi i rozwesela','Jowisz','mówić',
'Tam, gdzie jesteś, rozmowa się zmienia. 3 to liczba Jowisza, nauczyciela: uczy, opowiada, zaraża chęcią do życia. Masz dar słowa, a kiedy zatrzymujesz go dla siebie, zamienia się w smutek.',
'Trudne rzeczy wyjaśniasz prosto | Każdego potrafisz rozśmieszyć | Pomysłów masz aż nadto',
'Żartujesz, kiedy coś cię boli | Rozpraszasz się | Obiecujesz więcej, niż możesz',
'Pieniądze przychodzą, kiedy mówisz: proponujesz, pytasz, pokazujesz. Odchodzą na drobne przyjemności, które łagodzą zły dzień. Twoja zasada: zapisuj każdy wydatek poniżej 20 zł, bo właśnie tych nie zauważasz.',
'Zdobywasz serca słowami. Słowami też ranisz, kiedy jesteś zmęczona. Jedno szczere pytanie jest warte więcej niż dobra rada.',
'Potrzebujesz kontaktu z ludźmi. Obsługiwać, uczyć, sprzedawać, organizować. Zamknięta wśród papierów, gaśniesz.',
'Odpoczywasz, kiedy tworzysz coś rękami albo śpiewasz przy gotowaniu. Ekran nie daje ci odpoczynku, tylko odwraca uwagę.',
'Wybierz jeden z pomysłów, które chodzą ci po głowie, i opowiedz o nim dziś osobie, która może ci pomóc.',
'Mówię, co czuję, i dotrzymuję słowa.',
'Twoje imię i nazwisko brzmią wesoło. Ludzie cię pamiętają, nawet ci, którzy widzieli cię tylko raz.',
'Kiedy ktoś cię woła, twoje imię zaprasza do rozmowy. Używaj go w pełnej formie, kiedy chcesz, żeby traktowano cię poważnie.',
'Dzień, w którym się urodziłaś, dał ci łatwość wyrażania siebie. Pisanie porządkuje ci myśli: jedna strona na tydzień, bez czytania od nowa.',
'W twoim imieniu i nazwisku brakuje liczby 3. Trzymasz w sobie to, co myślisz, aż wybucha. Ćwiczenie: codziennie opowiedz komuś o jednej dobrej rzeczy ze swojego dnia.',
'Rok pokazywania się. Mów, proponuj, odnawiaj kontakty. To, co zostanie powiedziane w tym roku, znajdzie kogoś, kto posłucha.')
num['4']=N(4,'Ta, która buduje','Rahu','porządkować',
'Dzięki tobie wszystko działa. 4 to liczba Rahu, który szuka tego, czego brakuje: dlatego od razu widzisz, co jest nie na swoim miejscu. Budujesz powoli, a to, co zbudujesz, trwa. Nikt nie widzi, ile podtrzymujesz, aż pewnego dnia cię zabraknie.',
'Dotrzymujesz słowa | Znajdujesz rozwiązanie, nawet gdy masz niewiele | Jesteś wytrwała, kiedy inni odpuszczają',
'Trudno ci zmienić plany | Pracujesz, choć nikt cię o to nie prosi | Najpierw widzisz, co może pójść źle',
'Pieniądze przychodzą do ciebie po trochu i zostają, kiedy jest porządek. Odchodzą na pilne naprawy, które można było przewidzieć. Twoja zasada: koperta albo osobne konto tylko na nieprzewidziane wydatki.',
'Okazujesz miłość działaniem: gotujesz, naprawiasz, podwozisz. Powiedz, że to czułość, bo nie każdy umie to odczytać. I zostaw chwilę bez obowiązków, żeby po prostu pobyć razem.',
'Jesteś osobą, której firmy nie chcą stracić i której zapominają dać podwyżkę. Zbierz dowody na to, co robisz, i poproś o spotkanie.',
'Potrzebujesz stałych godzin. Chodzenie spać zawsze o tej samej porze robi ci lepiej niż cały weekend odpoczynku.',
'Wynieś dziś z domu jedną zepsutą rzecz, którą trzymasz „na wszelki wypadek”.',
'Buduję spokojnie. Nie wszystko zależy ode mnie.',
'Twoje imię i nazwisko brzmią solidnie. Ludzie powierzają ci klucze, pieniądze i sekrety.',
'Kiedy ktoś cię woła, twoje imię brzmi poważnie i budzi zaufanie. Jeśli chcesz brzmieć cieplej, wśród bliskich używaj zdrobnienia.',
'Dzień, w którym się urodziłaś, dał ci wytrzymałość. Uwaga: wytrzymać to nie zawsze dobra odpowiedź. Zapytaj siebie, czy to jeszcze potrzebne.',
'W twoim imieniu i nazwisku brakuje liczby 4. Papiery i terminy ci umykają. Ćwiczenie: dziesięć stałych minut w tygodniu na rachunki i formalności, zawsze tego samego dnia.',
'Rok fundamentów. Praca, porządek i papiery na bieżąco. To nie jest efektowny rok, ale to na nim oprze się to, co przyjdzie później.')
num['5']=N(5,'Ta, która jest w ruchu','Merkury','zmieniać',
'Nudzi cię to, co się nie zmienia. 5 to liczba Merkurego, posłańca: podróżuje, porównuje i szybko się uczy. Masz za sobą kilka żyć w jednym. Twoja wolność nie podlega negocjacjom, a kiedy ktoś cię zamyka, coś w tobie szuka drzwi.',
'Odnajdujesz się w każdym miejscu | W kilka dni uczysz się tego, co innym zajmuje miesiące | Znajdujesz wyjście, kiedy wszystko jest zamknięte',
'Zostawiasz rzeczy w połowie | Męczy cię rutyna | Decydujesz pod wpływem chwili, a tłumaczysz później',
'Pieniądze przychodzą do ciebie z kilku stron, a wychodzą jeszcze większą liczbą dróg. 5 to ruch, a ruch bez koryta się rozlewa. Twoja zasada: odczekaj jedną noc przed każdym zakupem, którego nie było na liście.',
'W miłości potrzebujesz powietrza. Powiedz to właśnie tymi słowami, zanim druga osoba odbierze to jako dystans. Nowe plany proponuj sama.',
'Szukaj różnorodności: różnych ludzi, różnych zadań. Praca, która codziennie jest taka sama, męczy cię, nawet jeśli jest łatwa.',
'Twoja głowa się nie zatrzymuje. Piętnaście minut spaceru bez telefonu porządkuje ci myśli lepiej niż próby niemyślenia.',
'Wybierz jedną rzecz, którą zostawiłaś w połowie. Dokończ ją albo się z nią pożegnaj, ale zdecyduj w tym tygodniu.',
'Zmieniam to, co chcę zmienić, i dbam o to, co chcę zachować.',
'Twoje imię i nazwisko brzmią lekko i żywo. Ludzie wyobrażają sobie, że jesteś zajęta i znasz świat, nawet jeśli dziś siedzisz w miejscu.',
'Kiedy ktoś cię woła, twoje imię brzmi lekko i ciekawie. Pomaga poznawać ludzi i przekonywać do pomysłu.',
'Dzień, w którym się urodziłaś, dał ci ciekawość. Nadaj jej kierunek: jeden temat na miesiąc, za to do samego końca.',
'W twoim imieniu i nazwisku brakuje liczby 5. Zmiany przerażają cię bardziej, niż przyznajesz. Ćwiczenie: raz w tygodniu zrób coś dobrze znanego w nowy sposób.',
'Rok zmian. Coś może się ruszyć w domu, w pracy albo wśród ludzi. Zostaw trochę miejsca w kalendarzu, a także w portfelu.')
num['6']=N(6,'Ta, która się troszczy','Wenus','troszczyć się',
'Twój dom jest schronieniem dla innych. 6 to liczba Wenus: piękno, dom, czułość. Mało kto umie troszczyć się tak jak ty. Ale pytanie, które cię tu przyprowadziło, jest inne: kto troszczy się o ciebie?',
'Przy tobie każdy czuje się jak w domu | Masz dobry gust, nawet przy skromnych środkach | Nie opuszczasz swoich bliskich',
'Wtrącasz się nieproszona, z miłości | Zapominasz o sobie | Pamiętasz, ile dałaś innym',
'Pieniądze przychodzą na dom, a odchodzą do innych. 6 daje, zanim policzy. Twoja zasada: najpierw odłóż swoją część, choćby małą, a potem rozdzielaj.',
'Kochasz, troszcząc się, a troska czasem zamienia się w kontrolę. Zapytaj: „Chcesz, żebym ci pomogła, czy żebym cię wysłuchała?”. To zdanie potrafi wiele zmienić w rodzinie.',
'Błyszczysz tam, gdzie są ludzie, którymi trzeba się zająć, albo rzeczy, które można upiększyć. Uważaj, żeby nie być tą, która zawsze zostaje do późna.',
'Odpoczywasz, kiedy w domu jest cicho. Zarezerwuj pół godziny tylko dla siebie i uprzedź, że wtedy nie ma cię dla nikogo.',
'Zrób w tym tygodniu coś miłego dla siebie, z czego nikt inny nie skorzysta.',
'Troszczę się o siebie z miłością, tak jak o innych.',
'Twoje imię i nazwisko brzmią ciepło. Ludzie podchodzą do ciebie, kiedy potrzebują pocieszenia.',
'Kiedy ktoś cię woła, twoje imię brzmi jak rodzina. Pomaga zebrać wszystkich razem i poprosić o wybaczenie.',
'Dzień, w którym się urodziłaś, dał ci poczucie odpowiedzialności. Wcześnie nauczyłaś się brać sprawy na siebie. Nie wszystko, co dźwigasz, jest twoje.',
'W twoim imieniu i nazwisku brakuje liczby 6. Trudno ci przyjąć troskę i od razu się nie odwdzięczyć. Ćwiczenie: kiedy ktoś ci coś zaproponuje, powiedz „dziękuję” i nic więcej.',
'Rok domu i bliskości. Decyzje rodzinne, naprawy w domu, zobowiązania. Zapisz swoje granice, choćby tylko na własnej kartce.')
num['7']=N(7,'Ta, która widzi głębiej','Ketu','rozumieć',
'Nie zadowalasz się pierwszą odpowiedzią. 7 to liczba Ketu, liczba tego, co niewidzialne: szuka tego, co kryje się pod spodem. Już jako dziewczynka wiedziałaś różne rzeczy, choć nie wiedziałaś skąd. Potrzebujesz ciszy tak, jak inni potrzebują towarzystwa.',
'Zauważasz szczegół, którego nikt nie dostrzegł | Myślisz, zanim coś powiesz | Nie dasz sobie wcisnąć byle czego',
'Zamykasz się w sobie, kiedy najbardziej kogoś potrzebujesz | Nie ufasz temu, co dobre | Nocą wracasz w kółko do tych samych myśli',
'Pieniądze nie są twoim ulubionym tematem i dlatego robi się w nich bałagan. 7 wierzy, że jakoś się ułoży. Twoja zasada: raz w tygodniu spójrz na prawdziwą kwotę, bez oceniania.',
'Kochasz głęboko, a pokazujesz niewiele. Druga osoba zgaduje, i zgaduje źle. Mów, co się z tobą dzieje, kiedy to się dzieje, a nie trzy tygodnie później.',
'Dobrze pracujesz, kiedy możesz się skupić. Badać, sprawdzać, uczyć się, robić coś precyzyjnego rękami. Długie zebrania cię wyczerpują.',
'Odpoczywasz, kiedy jesteś sama, bez poczucia winy. Powiedz „potrzebuję chwili dla siebie”, a potem wróć: to pozwala uniknąć połowy kłótni.',
'Opowiedz zaufanej osobie o czymś, nad czym od jakiegoś czasu myślisz w samotności.',
'Ufam temu, co widzę, i temu, co czuję.',
'Twoje imię i nazwisko brzmią tajemniczo. Ludzie cię szanują, a czasem nie mają odwagi podejść.',
'Kiedy ktoś cię woła, twoje imię prosi o chwilę ciszy. Pomaga, kiedy chcesz być wysłuchana. Uśmiechnij się, kiedy się przedstawiasz, a zabrzmi łagodniej.',
'Dzień, w którym się urodziłaś, dał ci własne spojrzenie. Zapisuj sny i przeczucia: za miesiąc zobaczysz, że łączy je wspólna nić.',
'W twoim imieniu i nazwisku brakuje liczby 7. Trudno ci pobyć w spokoju sam na sam ze sobą. Ćwiczenie: pięć minut dziennie bez telefonu, bez muzyki i bez zadań.',
'Rok przerwy i przeglądu. Ucz się, odpoczywaj, przejrzyj papiery. Nie forsuj tego, co nie wychodzi: ten rok pokazuje, następny zbiera plony.')
num['8']=N(8,'Ta, która dźwiga moc','Saturn','urzeczywistniać',
'Twoje życie nie było łatwe i dobrze o tym wiesz. 8 to liczba Saturna, który najpierw żąda wysiłku, a płaci później. To także liczba obfitości. Jedno i drugie jest prawdą: to, co inni dostają od razu, ty wznosisz cegła po cegle, i się nie wali.',
'Wytrzymujesz to, czego inni by nie znieśli | Umiesz przejąć dowodzenie, kiedy trzeba | Masz nosa do tego, co wartościowe',
'Trudno ci odpuścić | Mierzysz swoją wartość tym, co udało ci się osiągnąć | Nosisz w sercu stare długi',
'Pieniądze są twoim wielkim nauczycielem. Pojawiają się, kiedy wymagasz szacunku, a zatrzymują się, kiedy godzisz się na mniej ze strachu przed stratą. Twoja zasada: zanim zgodzisz się na cenę, powiedz „zastanowię się i odpowiem jutro”.',
'Bardzo chronisz innych, a rzadko pokazujesz, co cię boli. Druga osoba myśli, że niczego nie potrzebujesz. Powiedz jej, że potrzebujesz. W rodzinie nosisz historie, które zaczęły się przed tobą.',
'Potrafisz kierować. Może już to robisz, bez stanowiska i bez odpowiedniej pensji. Spisz, za co odpowiadasz: przyda ci się to w negocjacjach.',
'Zatrzymujesz się dopiero, kiedy zatrzyma cię ciało. Wyprzedź je: jedno popołudnie w tygodniu bez niczego pożytecznego do zrobienia.',
'Zrób listę trzech starych długów, w pieniądzach albo w słowach. Wybierz najmniejszy i go zamknij.',
'Przyjmuję tyle, ile warta jest moja praca.',
'Twoje imię i nazwisko brzmią jak autorytet. Ludzie mówią do ciebie z szacunkiem, a czasem z odrobiną lęku.',
'Kiedy ktoś cię woła, twoje imię ma swoją wagę. Pomaga negocjować i upominać się o swoje. W domu mów trochę łagodniej.',
'Dzień, w którym się urodziłaś, dał ci wczesną dojrzałość. Szybko dorosłaś. Zrób miejsce na zabawę, na którą wtedy zabrakło czasu.',
'W twoim imieniu i nazwisku brakuje liczby 8. Wstydzisz się mówić o pieniądzach. Ćwiczenie: raz w tygodniu wypowiedz na głos jakąś kwotę: ile zarabiasz, ile bierzesz za swoją pracę albo ile chcesz.',
'Rok zbiorów i jasnych rachunków. Widać efekt tego, co zrobiłaś. Negocjuj, uporządkuj długi i odbierz to, co są ci winni.')
num['9']=N(9,'Ta, która zamyka cykle','Mars','odpuszczać',
'Cudzy ból czujesz jak własny. 9 to liczba Marsa: odwaga, oddanie, koniec cyklu. Pomogłaś wielu ludziom, których już nie ma w twoim życiu. Twoje zadanie jest trudne i piękne: nauczyć się dobrze kończyć.',
'Dajesz bez wyrachowania | Bronisz tych, którzy sami nie mogą | Rozumiesz bardzo różnych ludzi',
'Zostajesz tam, gdzie wszystko już się skończyło | Niesprawiedliwość cię rozpala, a potem żałujesz | Obiecujesz swój czas wszystkim',
'Pieniądze przychodzą i idą dalej, do kogoś, kto potrzebował ich bardziej. 9 wypuszcza z rąk nawet to, co było potrzebne. Twoja zasada: pomagaj stałą kwotą co miesiąc. Kiedy się skończy, to się skończy.',
'Kochasz całym sercem i trudno ci postawić kropkę. Jest jakaś rozmowa albo historia, która wciąż jest otwarta. Nie zawsze trzeba wracać: czasem wystarczy ją spisać i schować.',
'Potrzebujesz, żeby twoja praca komuś służyła. Jeśli pracujesz tylko dla pensji, czujesz pustkę. Poszukaj osób, którym pomaga to, co robisz.',
'Odpoczywasz, kiedy odpuszczasz. Na koniec dnia zapisz na kartce to, czego nie udało ci się rozwiązać, i zostaw to tam do jutra.',
'Wybierz jedną rzecz, która już się skończyła, i nadaj jej widoczne zakończenie: oddaj, odłóż do archiwum, pożegnaj się.',
'Dziękuję za to, co było, i otwieram dłonie.',
'Twoje imię i nazwisko brzmią szczodrze. Ludzie proszą cię o przysługę, zanim się przywitają.',
'Kiedy ktoś cię woła, twoje imię porusza. Pomaga prosić w imieniu innych. Ćwicz proszenie także dla siebie.',
'Dzień, w którym się urodziłaś, dał ci odwagę. Używasz jej dla innych. Raz w miesiącu użyj jej dla siebie.',
'W twoim imieniu i nazwisku brakuje liczby 9. Trudno ci się żegnać i wyrzucać rzeczy. Ćwiczenie: przez miesiąc co tydzień podaruj komuś jeden przedmiot.',
'Rok zamykania. Kończ, odpuszczaj, rób miejsce. Nie zaczynaj niczego dużego aż do ostatniego kwartału: najpierw opróżnij dom.')
def B(t,s,zona,que,vacio,justo,cargado,vida,preg,ejer): return dict(t=t,s=s,zona=zona,que=que,vacio=vacio,justo=justo,cargado=cargado,vida=vida.split(' | '),preg=preg.split(' | '),ejer=ejer)
bl={'8':B('Węzeł ósemki','Karmiczna blokada','to, co ciągniesz za sobą',
'8 opowiada o tym, co przychodzi z przeszłości: długi, winy, obietnice, historie rodzinne. Kiedy nie jest na swoim miejscu, czujesz ciężar i nie wiesz, skąd się wziął. Pracujesz, idziesz do przodu, a coś cofa cię do tego samego punktu.',
'W twoim imieniu i nazwisku nie ma żadnej litery o wartości 8. To węzeł z braku: nikt nie nauczył cię upominać się o swoje. Ustępujesz, oddajesz swoją pracę za darmo, mówisz „to nic takiego”. Ciężaru nie widać, bo nosisz go w milczeniu.',
'W twoim imieniu i nazwisku liczba 8 pojawia się {c}. To luźny węzeł: jest, ale nie rządzi. Zaciska się w określonych okresach, kiedy stary dług spotyka się z nowym zmartwieniem.',
'W twoim imieniu i nazwisku liczba 8 pojawia się {c}, częściej niż zwykle. To węzeł z nadmiaru: bierzesz na siebie za dużo. Załatwiasz sprawy wszystkich, a twoje zostają na później.',
'Płacisz za coś, co nie było twoim obowiązkiem | Trudno ci upomnieć się o zapłatę albo o swoje | Powtarzasz zdanie rodziców o pieniądzach | Odpoczywasz z poczuciem winy',
'Jaki dług, w pieniądzach albo w słowie, wciąż noszę? | Od kogo nauczyłam się tak wytrzymywać? | Co by się stało, gdybym w tym tygodniu tego nie załatwiła?',
'Podziel kartkę na dwie części. Po lewej napisz „to jest moje”, a po prawej „to nie jest moje”. Zapisz pięć ciężarów ze swojego życia, jeden po drugim, każdy po właściwej stronie. Złóż kartkę na pół i przetnij. Zachowaj tylko swoją połowę.'),
'5':B('Węzeł piątki','Trudności z pieniędzmi','twoje pieniądze',
'5 to ruch. Na swoim miejscu sprawia, że pieniądze krążą. Kiedy nie jest na swoim miejscu, wpuszcza je jednymi drzwiami, a wypuszcza drugimi. To nie tak, że pieniądze nie przychodzą. One nie zostają.',
'W twoim imieniu i nazwisku nie ma żadnej litery o wartości 5. To węzeł z braku: pieniądze budzą w tobie lęk albo cię nudzą, więc rzadko na nie patrzysz. Niespodzianki zastają cię bez zapasu.',
'W twoim imieniu i nazwisku liczba 5 pojawia się {c}. To luźny węzeł: umiesz sobie radzić, ale co jakiś czas nieprzemyślany wydatek psuje ci cały miesiąc.',
'W twoim imieniu i nazwisku liczba 5 pojawia się {c}, częściej niż zwykle. To węzeł z nadmiaru: wszystko porusza się za szybko. Wpływa, wypływa, a pod koniec miesiąca nie wiesz, na co poszło.',
'Wszystkie wydatki przychodzą naraz | Kupujesz coś po złym dniu | Unikasz patrzenia na stan konta | To, co udało ci się odłożyć, łata dziurę',
'Co czuję tuż przed otwarciem konta w banku? | Na co poszły ostatnie dodatkowe pieniądze, które do mnie trafiły? | Za co płacę, żeby czegoś nie poczuć?',
'Przez siedem dni zapisuj każdy wydatek od razu i dodaj obok jedno słowo: potrzeba, przyjemność albo plaster. Siódmego dnia policz plastry. Nie oceniaj ich. Wybierz tylko jeden, który zmienisz.'),
'1':B('Węzeł jedynki','Brak pewności siebie','twoja pewność siebie',
'1 to twój głos. Na swoim miejscu mówi „mogę” i „chcę”. Kiedy nie jest na swoim miejscu, prosi o pozwolenie, czeka na idealny moment i kurczy się akurat wtedy, gdy otwierają się drzwi.',
'W twoim imieniu i nazwisku nie ma żadnej litery o wartości 1. To węzeł z braku: znasz na pamięć potrzeby innych, a trudno ci powiedzieć, czego chcesz ty.',
'W twoim imieniu i nazwisku liczba 1 pojawia się {c}. To luźny węzeł: masz pewność siebie, kiedy bronisz innych, a tracisz ją, kiedy chodzi o ciebie.',
'W twoim imieniu i nazwisku liczba 1 pojawia się {c}, częściej niż zwykle. To węzeł z nadmiaru: z zewnątrz wydajesz się pewna siebie, więc nikt nie wie, kiedy masz wątpliwości. Radzisz sobie z tym sama.',
'Układasz w głowie wiadomość i jej nie wysyłasz | Mówisz „nieważne”, kiedy to ważne | Czekasz, aż będziesz gotowa | Porównujesz się i przegrywasz',
'Co bym zrobiła, gdyby nikt nie miał tego komentować? | Kto nauczył mnie nie przeszkadzać? | Co już potrafię, a o tym nie mówię?',
'Stań przed lustrem i trzy razy powiedz na głos swoje imię i nazwisko, za każdym razem trochę wolniej. Potem dokończ: „Ja, [twoje imię], chcę…”. Tylko jedna rzecz. Zapisz ją i zostaw tam, gdzie zobaczysz ją rano.')}
def M(t,lead,abre,hoja,pedir,dia,fra): return dict(t=t,lead=lead,abre=abre,hoja=hoja,pedir=pedir.split(' | '),dia=dia,fra=fra)
ma={'11':M('11, brama intuicji',
'Twoja liczba mistrzowska to 11. To dwie jedynki, jedna obok drugiej, jak dwie kolumny z bramą pośrodku. To klucz dla tej, która wie, zanim potrafi to wyjaśnić.',
'11 oddaje jedynce głos, piątce odbiera pośpiech, a ósemce pokazuje, która część ciężaru nie jest twoja. Działa przez jasność: nagle widzisz to, co było tuż przed tobą.',
'Napisz dwie jedynki zupełnie prosto i zostaw między nimi trochę powietrza. Ta przestrzeń to brama. Nie łącz ich ani nie podkreślaj.',
'Jasność w decyzji, którą odkładasz | Rozpoznać, kogo warto posłuchać | Zaufać swojemu pierwszemu wrażeniu',
'Zwróć uwagę na godzinę 11 rano i 11 wieczorem. Zatrzymaj się na minutę i zapytaj siebie: co takiego już wiem?',
'Już znam następny krok. Dziś mam odwagę go zobaczyć.'),
'22':M('22, brama budowniczej',
'Twoja liczba mistrzowska to 22. To dwie dwójki, które się wspierają, a razem dają 4, liczbę fundamentów. To klucz dla tej, która zamienia pomysł w coś, czego można dotknąć.',
'22 daje piątce koryto, żeby pieniądze zostały, daje jedynce plan zamiast wątpliwości i zamienia ciężar ósemki w solidną podstawę. Działa krok po kroku: najpierw jeden, potem następny.',
'Oprzyj obie cyfry na jednej wyobrażonej linii, równo, jak dwa fundamenty. Niech będą duże. Pisz powoli.',
'Dokończyć coś, co już zaczęłaś | Porządek w twoich rachunkach | Ludzie, którzy będą budować z tobą',
'Wybierz jedno zadanie na 22 minuty dziennie. Nastaw minutnik, zacznij i przerwij, kiedy zadzwoni, nawet jeśli coś jeszcze zostało.',
'Buduję jeden krok dziennie, i to się nie wali.'),
'33':M('33, brama serca',
'Twoja liczba mistrzowska to 33. To dwie trójki, słowo powtórzone, a razem dają 6, liczbę domu. To klucz dla tej, która niesie ukojenie, dokądkolwiek idzie, a siebie jeszcze nie wpisała na listę.',
'33 przypomina jedynce, że twój głos liczy się też w domu, uczy piątkę wydawać na ciebie bez poczucia winy i zmiękcza ósemkę, bo niektóre ciężary odchodzą dopiero wtedy, gdy się je nazwie. Działa przez relacje.',
'Narysuj łuki okrągłe i miękko domknięte. Jeśli linia ci zadrży, nic nie szkodzi. Nie poprawiaj jej.',
'Zgoda z kimś z rodziny | Przyjmować bez poczucia, że jesteś coś winna | Właściwe słowa do rozmowy, która cię czeka',
'Raz dziennie powiedz komuś coś dobrego, co pomyślałaś, a czego nie powiedziałaś. Raz w tygodniu powiedz to sobie.',
'To, co daję, jest też dla mnie.'),
'44':M('44, brama spokojnej siły',
'Twoja liczba mistrzowska to 44. To dwie czwórki, cztery mocne ściany, a razem dają 8: tę samą liczbę, która ci ciążyła, teraz na swoim miejscu. To klucz dla tej, która już wiele wytrzymała i chce, żeby to przyniosło owoce.',
'44 pracuje wprost nad ósemką: porządkuje to, co ciągniesz za sobą, aż da się to unieść. Piątce stawia jasne granice, a jedynce pokazuje na faktach, że potrafisz. Jest powolna i solidna.',
'Rysuj proste linie i wyraźne kąty. Weź cztery spokojne oddechy, zanim zaczniesz pisać.',
'Żeby twoja praca była doceniona | Zamknąć stary dług | Odpocząć i nie bać się, że wszystko się zawali',
'Każdego ranka wybierz cztery sprawy na ten dzień. Cztery, nie dziesięć. Reszta poczeka.',
'Podtrzymuje mnie to, co już zrobiłam. Teraz mogę się na tym oprzeć i odpocząć.'),
'88':M('88, brama obfitości',
'Twoja liczba mistrzowska to 88. To dwie ósemki, dwa obiegi, które się nie przerywają: co wychodzi, to wraca. To klucz dla tej, która ma się nauczyć przyjmować tyle samo, ile daje.',
'88 bierze ósemkę, która cię blokowała, i ustawia ją w parze, w równowadze: dawać i przyjmować. Uczy piątkę wracać do domu, a jedynkę mówić cenę bez spuszczania wzroku. Działa przez wymianę.',
'Narysuj każdą ósemkę jednym ruchem, bez odrywania długopisu. Linia ma się zamknąć tam, gdzie się zaczęła. Jeśli się nie zamknie, weź nową kartkę.',
'Otrzymać tyle, ile warta jest twoja praca | Żeby wróciło coś, co komuś pożyczyłaś | Przyjąć pomoc bez wstydu',
'Za każdym razem, gdy za coś płacisz, powiedz w myślach „wychodzi i wraca”. Za każdym razem, gdy coś dostajesz, powiedz „dziękuję” i nic więcej.',
'Daję i przyjmuję w tej samej mierze.')}
# día en nominativo: solo se usa en «Dzień tygodnia, w którym się urodziłaś: {d}»
sem=[['niedziela','Słońce','To dzień Słońca. Widać to, kiedy gdzieś wchodzisz, nawet gdy wolisz pozostać niezauważona. Twój dzień, żeby się pokazać i o coś poprosić, to niedziela.'],
['poniedziałek','Księżyc','To dzień Księżyca. Twój nastrój ma przypływy i odpływy, i to nie wada: to twój zegar. Twój dzień na słuchanie i zbliżanie się do ludzi to poniedziałek.'],
['wtorek','Mars','To dzień Marsa. Odwagi masz aż nadto, a cierpliwości mało. Twój dzień, żeby zmierzyć się z tym, czego unikasz, to wtorek.'],
['środa','Merkury','To dzień Merkurego. Twoja głowa szybko łączy fakty, a słowa przychodzą ci równie szybko. Twój dzień na telefony, pisanie i negocjacje to środa.'],
['czwartek','Jowisz','To dzień Jowisza, nauczyciela. Ludzie proszą cię o radę. Twój dzień, żeby się uczyć, uczyć innych i poprosić o podwyżkę, to czwartek.'],
['piątek','Wenus','To dzień Wenus. W tym, co robisz, szukasz harmonii i piękna. Twój dzień na pojednanie i na małą przyjemność to piątek.'],
['sobota','Saturn','To dzień Saturna. Wcześnie nauczyłaś się, że wszystko kosztuje. Twój dzień na porządki, zamykanie spraw i planowanie to sobota.']]
rel=dict(igual='Twoja data i twoje imię dają tę samą liczbę: {a}. To zdarza się rzadko. To, jaka jesteś w środku, i to, co pokazujesz, idą w jednym kierunku: {ca}. Daje ci to dużo siły, ale też zostawia cię bez przeciwwagi. Kiedy z tym przesadzisz, poszukaj kogoś, kto czule cię zatrzyma.',
familia='Twoja data daje {a}, a twoje imię daje {b}. To liczby z tej samej rodziny i rozumieją się bez wysiłku. Twoja data prosi cię o jedno: {ca}. Twoje imię pomaga ci w drugim: {cb}. Kiedy robisz obie te rzeczy w jednym tygodniu, czujesz, że wszystko płynie. Kiedy robisz tylko jedną, czegoś ci brakuje i nie wiesz czego.',
distinta='Twoja data daje {a}, a twoje imię daje {b}. Są z różnych rodzin i stąd bierze się twoje stałe napięcie. W środku potrzebujesz jednego: {ca}. Wszyscy oczekują od ciebie drugiego: {cb}. Nie musisz wybierać. Daj każdej z tych rzeczy jej czas: najpierw to, czego potrzebujesz ty, potem to, czego potrzebują inni.')
def Nt(t,s,i,p,o,m): return dict(t=t,s=s,in_=i,pasos=p,obs=o,man=m)
noc=[Nt('Pierwsza noc','Otwarcie','Dziś wieczorem otwierasz. Nie musisz niczego osiągnąć. Wystarczy, że napiszesz swoją liczbę, wypowiesz mantrę i pozwolisz kartce zrobić swoje.',
['Wyłącz telewizor i wycisz telefon. Usiądź na łóżku albo przy stole, z białą kartką i długopisem.','Weź trzy powolne oddechy. Jeśli ci to pomaga, użyj przycisku oddychania.','Napisz swoją liczbę mistrzowską, {m}, dużą i na środku kartki. Nic więcej: ani swojego imienia, ani prośby.','Patrząc na liczbę, trzy razy cicho wypowiedz mantrę: {mantra}.','Złóż kartkę na pół. To złożenie jest dla 8: to, co ciągniesz za sobą. Złóż ją jeszcze raz. To dla 5: twoje pieniądze. Złóż ją trzeci raz. To dla 1: twoja pewność siebie.','Połóż kartkę pod materacem, na wysokości klatki piersiowej. Zgaś światło.'],
'Przed snem: co chcę puścić?','Rano: pierwsze, co pamiętasz, choćby jedno słowo.'),
Nt('Druga noc','Słuchanie','Dziś wieczorem nie piszesz żadnej liczby. Kartka zostaje tam, gdzie jest. Twoim zadaniem jest słuchać.',
['Sprawdź, czy kartka nadal leży pod materacem. Nie rozkładaj jej.','Połóż się i oprzyj jedną dłoń na piersi.','Weź trzy powolne oddechy.','Trzy razy cicho wypowiedz mantrę: {mantra}.','Pomyśl o węźle, który najbardziej ci ciąży: {nudo}. Nie szukaj rozwiązania. Zapytaj siebie tylko: od kiedy?','Zgaś światło z tym pytaniem.'],
'Przed snem: od kiedy mi to ciąży?','Rano: czy pojawiła się jakaś osoba, miejsce albo data?'),
Nt('Trzecia noc','Zamknięcie','To ostatnia noc. Zamykasz węzeł i wybierasz, co zajmie jego miejsce.',
['Sprawdź, czy kartka nadal jest na swoim miejscu, złożona.','Połóż się, jedną dłoń oprzyj na piersi, a drugą na brzuchu.','Weź trzy powolne oddechy.','Trzy razy cicho wypowiedz mantrę: {mantra}.','Powiedz swoje zdanie: „{frase}”','Pomyśl o jednej rzeczy, którą w tym tygodniu zrobisz inaczej. Małej i konkretnej.'],
'Przed snem: co ma zająć to miejsce?','Rano: wyjmij kartkę spod materaca i przejdź do czwartego poranka.')]
cua=dict(t='Czwarty poranek',s='Co zrobić z kartką',tx=['Wyjmij kartkę, nie rozkładając jej, i przytrzymaj ją przez chwilę w dłoniach.','Powiedz „dziękuję, gotowe”.','Wybierz, co się z nią stanie: podrzyj ją na małe kawałki i wyrzuć albo zakop w doniczce. Jeśli wolisz ją zachować, włóż ją do szuflady, której rzadko używasz.','Nie pal jej w domu.','Zapisz w jednej linijce, jak się dziś czujesz. Porównasz to za siedem dni.'])
sie=[dict(t=a,fra=b,acc=c) for a,b,c in[
('Spójrz','Dziś patrzę na swoje życie takie, jakie jest, i nie walczę z nim.','Zapisz trzy prawdziwe liczby: ile masz, ile jesteś winna i ile inni są winni tobie.'),
('Nazwij','Nadaję imię temu, co mi ciąży.','Zapisz nazwę swojego głównego węzła i gdzie dał o sobie znać wczoraj.'),
('Poproś','Proszę jasno i nie przepraszam za to.','Wyślij wiadomość, którą odkładasz. Wystarczą dwa zdania.'),
('Zamknij','Co się skończyło, to się skończyło.','Zamknij jedną małą sprawę: subskrypcję, szufladę, zaległą odpowiedź.'),
('Przyjmij','Mówię „dziękuję” i nie umniejszam tego.','Przyjmij dziś komplement, pomoc albo kawę i nie odwdzięczaj się od razu.'),
('Uporządkuj','Każda rzecz na swoim miejscu, a zaczynam od siebie.','Dwadzieścia minut z papierami albo rachunkami. Nastaw minutnik.'),
('Wybierz','Wybieram, co będzie mi odtąd towarzyszyć.','Przeczytaj jeszcze raz swoje zapiski z trzech nocy. Podkreśl jedno zdanie i zostaw je na widoku.')]]
fir=[['Czy twój podpis opada ku końcowi?','Narysuj na kartce prostą linię i podpisuj się na niej, aż podpis będzie równy albo lekko wznoszący się.'],
['Czy jakaś kreska przekreśla twoje imię?','Przenieś tę kreskę pod imię, jak podparcie, albo ją usuń.'],
['Czy da się odczytać przynajmniej twój inicjał?','Napisz pierwszą literę wyraźnie. To brama twojego imienia.'],
['Czy litery w podpisie są dużo mniejsze niż w twoim zwykłym piśmie?','Powiększ podpis, aż litery będą takie same jak wtedy, gdy piszesz.'],
['Czy brakuje imienia i jest samo nazwisko?','Dodaj przynajmniej inicjał imienia. Imię to ta część, która jest tylko twoja.'],
['Czy pierwsza litera jest mniejsza od pozostałych?','Zrób ją trochę wyższą od reszty.'],
['Czy linia przerywa się w kilku miejscach?','Ćwicz podpis jednym lub dwoma pociągnięciami, bez pośpiechu.'],
['Czy ostatnia litera zostaje otwarta albo opada?','Zakończ krótką kreską w górę albo do przodu.'],
['Czy za każdym razem podpisujesz się inaczej?','Wybierz jedną wersję i powtórz ją dwadzieścia razy na kartce.'],
['Czy naciskasz tak mocno, że odbija się na kartce pod spodem?','Rozluźnij dłoń i zrób wydech, kiedy się podpisujesz.']]
pra=['Napisz powoli swoje imię i nazwisko dziesięć razy i zobacz, która litera zawsze wychodzi ci w pośpiechu.','Wybierz z listy poprawkę, która najbardziej ci się podoba, i przećwicz ją dwadzieścia razy.','Trzy razy powiedz na głos swoje imię i nazwisko przed lustrem.','Podpisz się dziesięć razy, patrząc na pierwszą literę.','Przedstaw się dziś imieniem, które wybrałaś, bez umniejszania go.','Przećwicz nowy podpis na trzech nieważnych papierach: liście zakupów, notatce i kopercie.','Porównaj podpis z pierwszego dnia z dzisiejszym. Zostań przy tym, który sprawia, że prostujesz plecy.']
faq=[dict(q=a,a=b) for a,b in[
('Wychodzi mi inna liczba mistrzowska niż w teście','Sprawdź, czy imię i nazwisko są wpisane tak samo jak w teście, razem z drugim imieniem i wszystkimi nazwiskami. Jedna litera zmienia sumę. Sprawdź też dzień i rok. Poprawisz to w zakładce „Więcej”, w części „Moje dane”.'),
('Jakie imię i nazwisko mam wpisać?','Pełne imię i nazwisko z dowodu osobistego. Zdrobnienie i podpis sprawdza się osobno, w części „Analiza twojego imienia”.'),
('Wyszłam za mąż i zmieniłam nazwisko','Użyj nazwiska, które podałaś w teście. Potem wypróbuj drugie w części „Analiza twojego imienia” i zobacz, co się zmienia. Oba są twoje: panieńskie mówi, skąd pochodzisz, a obecne, jak się przedstawiasz.'),
('Pomyliłam się, pisząc liczbę','Weź nową kartkę i zacznij tę noc od początku. Nic się nie stało.'),
('Opuściłam jedną noc','Następnego wieczoru zacznij tam, gdzie przerwałaś. Jeśli minęło więcej niż trzy dni, lepiej wrócić do pierwszej nocy z nową kartką.'),
('Czy mogę to robić, jeśli nie śpię sama?','Tak. Połóż kartkę po swojej stronie łóżka. Nie musisz nikomu o tym mówić.'),
('Moje łóżko nie ma materaca, który da się podnieść','Włóż kartkę do poszewki poduszki albo połóż ją pod łóżkiem, na wysokości klatki piersiowej.'),
('Czy muszę idealnie wymawiać mantrę?','Nie. Mów ją powoli i cicho, tak jak jest zapisana w przewodniku. Liczy się to, że poświęcasz jej uwagę.'),
('Czy mogę ją wypowiadać, jeśli wyznaję inną religię?','Mantra to tradycyjne indyjskie pozdrowienie dla Ganeśi, który otwiera drogi. Jeśli wolisz jej nie używać, zastąp ją swoim osobistym zdaniem albo własną modlitwą.'),
('Kiedy mogę powtórzyć rytuał?','Kiedy skończysz 7 dni. Wiele osób powtarza go na początku nowego etapu albo w swój mocny dzień.'),
('Co to jest mocny dzień?','To dzień, którego liczba zgadza się z twoją liczbą przeznaczenia. Pomaga wybrać, kiedy zrobić coś, o czym już zdecydowałaś. Nawet w mocny dzień przed podpisaniem czyta się wszystko.'),
('A jeśli nic nie czuję?','W pierwszych dniach to częste. Przejdź przez 7 dni i zapisuj. Jeśli na koniec poczujesz, że to nie dla ciebie, masz 30 dni gwarancji od dnia zakupu.'),
('Czy moje notatki się usuwają?','Zapisują się w tym telefonie i w tej przeglądarce. Twoje liczby można ponownie obliczyć z imienia, nazwiska i daty, a notatek nie da się odtworzyć. Żeby ich nie stracić, zapisz swój odczyt jako PDF.'),
('Jak zapisać aplikację w telefonie?','iPhone: otwórz ją w Safari, stuknij „Udostępnij”, a potem „Do ekranu początkowego”. Android: otwórz ją w Chrome, stuknij trzy kropki, a potem „Dodaj do ekranu głównego”.'),
('Kupiłam dodatek, gdzie on jest?','Przyjdzie e-mailem na adres podany przy zakupie. Zajrzyj też do zakładki Oferty i do folderu Spam. Jeśli go nie ma, odpowiedz na e-mail z potwierdzeniem zakupu.'),
('Mam inne pytanie','Odpowiedz na e-mail z potwierdzeniem zakupu i napisz nam, o co chodzi.')]]
ups=[dict(t=t,s=s,intro=i,ben=b.split(' | ')) for t,s,i,b in[
('Zeszyt mojego ojca: 21 rytuałów liczb','Jeden rytuał dziennie, po 3 nocach','Rytuał trzech nocy otwiera. Wieloletni nawyk wraca czwartego dnia. Ten zeszyt prowadzi cię przez kolejne 21 dni, z jednym krótkim rytuałem dziennie.',
'21 rytuałów, jeden dziennie, z tym, co już masz w domu | Pora i miejsce każdego rytuału | Znak do obserwacji i miejsce na zapiski | Cotygodniowy rytuał na czas po 21. dniu'),
('Liczby twoich bliskich','Twój partner, twoje dzieci, twoi rodzice','Swoje liczby już znasz. Z tym zeszytem obliczysz liczby ludzi, których kochasz, i zobaczysz, co dzieje się między wami.',
'Arkusze obliczeń dla 8 osób | 9 profili: jako partner, jako dziecko i jako rodzic | 45 połączeń: co działa, a gdzie się zacina | 10 zdań, żeby znów zacząć rozmawiać'),
('Przetnij rodzinny sznur','To, co przechodzi z pokolenia na pokolenie','Są rzeczy, których nie wybrałaś: dostałaś je w domu. Ten przewodnik pomaga znaleźć liczbę, która powtarza się w twojej rodzinie, i postawić kropkę.',
'Drzewo liczb 3 pokoleń | 9 wzorców i co zrobić inaczej | Rytuał nici, krok po kroku | List na zakończenie i błogosławieństwo dla twoich dzieci i wnuków'),
('Twoje 90 dni: dziennik znaków','11:11, 222, 777, 888…','Po rytuale zaczynasz zwracać uwagę. Ten dziennik towarzyszy ci przez 90 dni, żebyś zobaczyła, co się zmieniło.',
'Słownik powtarzających się liczb | 90 dni z przewodnikiem: jedno pytanie i jedno działanie | Test 5 pytań: znak czy przypadek | 4 przystanki, żeby spojrzeć wstecz: dzień 7, 30, 60 i 90')]]
D=dict(ui=ui,num=num,bl=bl,ma=ma,sem=sem,rel=rel,noc=noc,cua=cua,sie=sie,fir=fir,pra=pra,faq=faq,ups=ups)
if os.path.exists(TI+'tx_pl.py'):   # cuando exista la ficha de la tienda, los títulos tienen que coincidir
    tx=open(TI+'tx_pl.py').read()
    for u in ups: assert "t='"+u['t']+"'" in tx,u['t']
    for g in('g1','g2','g3'): assert f"t='Prezent {g[1]} · {ui[g]}'" in tx,ui[g]
json.dump(D,open('pl.json','w'),ensure_ascii=False,indent=1)
