# -*- coding: utf-8 -*-
"""Entregables de los pospagos de Portret Miłości (PL, 15/12/2026): versión polaca de pp_ra_pdfs_it.py.
UP1 Noworoczny Rytuał Miłości · UP2 Osobista Asystentka Marty · UP3 7 Znaków Twojego Bliźniaczego Płomienia.
Uso: python3 pp_ra_pdfs_pl.py carpeta_salida/
"""
import html, os, re, subprocess, sys, tempfile

def e(s): return html.escape(s)

CSS = """
@page{size:A4;margin:17mm 16mm}
body{font-family:Poppins,sans-serif;color:#2b1418;font-size:11pt;line-height:1.65;margin:0}
h1,h2,h3{font-family:'Playfair Display',serif}
.cover{height:258mm;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;
 background:radial-gradient(circle at 30% 20%,#7a1f35,#3a0a17 70%);color:#fff;border-radius:16px;padding:22mm;break-after:page}
.cover .b{font-weight:600;letter-spacing:.18em;font-size:9pt;color:#e9c77b}
.cover h1{font-size:36pt;line-height:1.1;margin:10mm 0 6mm;color:#fff3dc}
.cover p{color:#f1d9cf;font-size:12.5pt;max-width:135mm}
.cover .firma{margin-top:14mm;font-family:'Playfair Display',serif;font-style:italic;color:#e9c77b;font-size:14pt}
h2{font-size:19pt;margin:0 0 4mm;color:#7a1f35}
h3{font-size:13.5pt;margin:5mm 0 2mm;color:#5a1426}
.page{break-after:page}
.box{background:#fbf2ea;border:1px solid #ecd2bf;border-radius:12px;padding:5mm 6mm;margin:4mm 0;break-inside:avoid}
.gold{background:#fff8e6;border:1px solid #e9c77b}
.act{font-family:Menlo,monospace;font-size:8.3pt;line-height:1.5;white-space:pre-wrap;background:#2b0d15;color:#f7e6dc;border-radius:12px;padding:6mm;margin:3mm 0}
ol li,ul li{margin-bottom:1.8mm}
.paso{display:flex;gap:4mm;margin:3mm 0;break-inside:avoid}
.paso .h{flex:0 0 22mm;font-weight:700;color:#7a1f35;font-size:11pt}
.dec{font-style:italic;background:#fff8e6;border-left:3px solid #d4a64a;padding:3mm 4mm;margin:2.5mm 0;break-inside:avoid}
table{width:100%;border-collapse:collapse;margin:3mm 0;font-size:10pt}
td,th{border-bottom:1px solid #ecd2bf;padding:2.4mm 2mm;text-align:left;vertical-align:top}
th{color:#7a1f35;font-weight:700}
.card{border:1px solid #ecd2bf;border-radius:12px;padding:4mm 5mm;margin:0 0 4mm;break-inside:avoid}
.q{margin:0 0 2.6mm;padding-left:9mm;text-indent:-9mm}
.q b{color:#7a1f35;display:inline-block;width:9mm;text-indent:0}
.warn{color:#9c2b2b;font-weight:600}
.small{font-size:9pt;color:#6b5258}
.sig{break-before:page}
"""


def doc(titulo, cuerpo):
    return f"""<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Materiał służy wsparciu duchowemu i osobistej refleksji. Nie zastępuje pomocy lekarza ani psychologa i nie gwarantuje żadnych rezultatów. Portret Miłości · Marta Rybicka.</p>
</body></html>"""

# ───────────────────────── UP1 · NOWOROCZNY RYTUAŁ MIŁOŚCI ─────────────────────────
DESEOS = [
 ('Styczeń', 'Niech ten rok zacznie się łagodnie: puszczam wolno to, co mnie zraniło, i robię miejsce na nowe.'),
 ('Luty', 'Niech moje serce znów odważy się otworzyć, bez lęku.'),
 ('Marzec', 'Niech na mojej drodze stają dobrzy ludzie o czystym sercu.'),
 ('Kwiecień', 'Obym rozpoznała mężczyznę, który jest mi pisany, gdy tylko go zobaczę.'),
 ('Maj', 'Obyśmy spotkali się we właściwym miejscu i we właściwym czasie.'),
 ('Czerwiec', 'Niech on zbierze się na odwagę, podejdzie i pokaże mi się takim, jaki jest.'),
 ('Lipiec', 'Niech to, co zaczynamy, rośnie spokojnie i w prawdzie.'),
 ('Sierpień', 'Niech będzie między nami czułość, śmiech i szacunek.'),
 ('Wrzesień', 'Niech moja rodzina i przyjaciółki przyjmą go z radością.'),
 ('Październik', 'Obyśmy umieli zadbać o siebie nawzajem w trudne dni.'),
 ('Listopad', 'Obym kochała siebie tak mocno, jak sama chcę być kochana.'),
 ('Grudzień', 'Obym następnego sylwestra spędziła w jego ramionach.'),
]
# nowie 2027 w czasie polskim (te same momenty co w wersji włoskiej; Rzym = Warszawa, sprawdzone zoneinfo + datetime)
LUNAS = [
 ('Czwartek, 7 stycznia', '21:24', 'Rytuał ziarna', 'Napisz na karteczce jedno słowo, w którym mieści się cała miłość, jaką chcesz przeżyć w tym roku. Złóż ją na cztery i wsuń do doniczki z rośliną, którą masz w domu. Za każdym razem, gdy ją podlewasz, pomyśl o tym słowie.'),
 ('Sobota, 6 lutego', '16:56', 'Rytuał lustra', 'Zapal białą świecę przed lustrem. Spójrz sobie w oczy i powtórz trzy razy: „Zasługuję na miłość, która wybiera mnie każdego dnia”. Potem zgaś świecę.'),
 ('Poniedziałek, 8 marca', '10:30', 'Rytuał miodu', 'Nałóż łyżeczkę miodu na spodeczek i postaw go obok swojego portretu. Zanurz w miodzie czubek palca, dotknij nim ust i powiedz: „Niech moje słowa przyciągają słodycz”. Zostaw spodeczek do wieczora, a potem spłucz miód pod bieżącą wodą.'),
 ('Środa, 7 kwietnia', '01:51', 'Rytuał drzwi', 'Otwórz drzwi swojego domu, stań w progu i powiedz półgłosem: „Te drzwi są otwarte dla miłości, która przychodzi się o mnie zatroszczyć”. Zamieć trzy razy od środka na zewnątrz i zamknij drzwi.'),
 ('Czwartek, 6 maja', '12:58', 'Rytuał trzech róż', 'Kup trzy róże: jedną dla siebie, jedną dla niego i jedną dla waszego spotkania. Wstaw je razem do wazonu z wodą i szczyptą cukru. Kiedy uschną, zachowaj po jednym płatku z każdej i włóż je do swojego listu do wszechświata.'),
 ('Piątek, 4 czerwca', '21:40', 'Rytuał imienia', 'Na różowej kartce napisz swoje imię i nazwisko, a pod spodem: „i miłość, która jest mi pisana”. Połóż ją na jedną noc pod poduszką, a rano schowaj razem ze swoim listem.'),
 ('Niedziela, 4 lipca', '05:02', 'Rytuał krótkiej kąpieli', 'Wsyp garść gruboziarnistej soli i kilka płatków róży do wiadra letniej wody. Po prysznicu polej się nią od szyi w dół i powiedz: „Puszczam chłód, przyjmuję ciepło”.'),
 ('Poniedziałek, 2 sierpnia', '12:05', 'Rytuał zapachu', 'Nanieś kroplę swoich perfum na zgaszoną czerwoną świecę, z dala od knota, i odczekaj, aż wyschnie. Potem zapal świecę na pięć minut i patrz na swój portret. Pomyśl, co chciałabyś poczuć, kiedy on weźmie cię w ramiona.'),
 ('Czwartek, 30 września', '04:36', 'Rytuał ponownego czytania listu', 'Wyjmij swój list do wszechświata, przeczytaj go na głos i dopisz jedno zdanie o tym, czego nauczyły cię ostatnie miesiące. Potem odłóż go na miejsce.'),
 ('Piątek, 29 października', '15:36', 'Rytuał czerwonej wstążki', 'Zawiąż na lewym nadgarstku cienką czerwoną wstążkę na trzy supełki. Przy każdym poproś o jedno: „niech przyjdzie”, „niech zostanie”, „niech to będzie zdrowa miłość”. Noś ją, aż sama się przerwie.'),
 ('Niedziela, 28 listopada', '04:24', 'Rytuał wdzięczności', 'Zapisz dziesięć dobrych rzeczy, które spotkały cię w tym roku, nawet tych najmniejszych. Wdzięczność otwiera więcej drzwi niż prośba.'),
 ('Poniedziałek, 27 grudnia', '21:13', 'Rytuał domknięcia', 'Zbierz wszystkie karteczki z całego roku, oprócz swojego listu, i ostrożnie spal je w żaroodpornym naczyniu. Podziękuj i przygotuj się na kolejną noc sylwestrową.'),
]
LUNA_EXTRA = ('Wtorek, 31 sierpnia', '19:41', 'W sierpniu są dwa nowie. Ten drugi to prezent od księżyca: powtórz rytuał, który w tym roku najbardziej przypadł ci do serca.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    assert len(LUNAS) == 12 and len(DESEOS) == 12
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · godz. {h}</b> (czasu polskiego)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">PORTRET MIŁOŚCI · MARTA RYBICKA</div><h1>Noworoczny<br>Rytuał<br>Miłości</h1>
<p>Oczyszczenie trzydziestego grudnia, rytuał o północy, twój list do wszechświata i dwanaście nowiów 2027 roku, krok po kroku.</p>
<div class="firma">z czułością, Marta</div></div>

<div class="page"><h2>Zanim zaczniesz, kochana</h2>
<p>Tego rytuału nauczyła mnie babcia i odprawiam go co roku 31 grudnia. Sylwestrowa północ to brama: przez kilka minut stare odchodzi, a nowe wchodzi. To, co zrobisz w tych minutach, zostawia ślad na całym nadchodzącym roku.</p>
<p>Zrób to spokojnie, z wiarą i we właściwej kolejności. Każdy krok ma swoją chwilę i swoją intencję. Nie musi być idealnie: ma być po twojemu.</p>
<div class="box gold"><h3 style="margin-top:0">Co będzie ci potrzebne</h3><ul>
<li>Jedna czerwona (albo różowa) świeca i jedna biała.</li>
<li>Płatki z trzech czerwonych lub różowych róż.</li>
<li>Trzy łyżki gruboziarnistej soli i łyżka miodu.</li>
<li>Dwanaście winogron.</li>
<li>Biała kartka, długopis (najlepiej czerwony) i koperta.</li>
<li>Żaroodporny talerz lub naczynie.</li>
<li>Twój portret: wydrukowany albo otwarty w telefonie.</li>
<li>Coś nowego do ubrania w różowym lub czerwonym kolorze (może być bielizna) i coś białego na ten wieczór.</li>
</ul></div>
<p class="warn">Bezpieczeństwo przede wszystkim: nigdy nie zostawiaj zapalonej świecy bez opieki, trzymaj ją z dala od zasłon i dzieci, a karteczki pal zawsze nad odpowiednim naczyniem, blisko wody.</p></div>

<div class="page"><h2>Krok pierwszy · Oczyszczenie trzydziestego grudnia</h2>
<p>To kąpiel z róż i soli. Wieczorem 30 grudnia zmywasz z siebie wszystko, co zostawił ci stary rok: związek, którego nie zamknęłaś, rozczarowanie, które wciąż boli, drzwi, które zostawiłaś uchylone.</p>
<h3>Jak ją przygotować</h3><ol>
<li>Podgrzej dwa litry wody, ale jej nie gotuj, i przelej ją do wiadra albo dużego dzbanka.</li>
<li>Wsyp trzy łyżki gruboziarnistej soli i wymieszaj zgodnie z ruchem wskazówek zegara.</li>
<li>Dodaj płatki trzech róż i łyżkę miodu. Odstaw na dziesięć minut.</li>
<li>Weź prysznic jak zwykle. Na koniec, gdy przygotowana woda będzie przyjemnie letnia, polej się nią powoli od szyi w dół.</li>
<li>Kiedy woda po tobie spływa, powiedz:</li></ol>
<div class="dec">„Wodo, która oczyszczasz, soli, która chronisz, różo, która otwierasz. Odcinam się od tego, co mnie zraniło, i zachowuję to, czego się nauczyłam. Jestem gotowa na miłość, która przychodzi się o mnie zatroszczyć.”</div>
<ol start="6"><li>Nie spłukuj się. Osusz ciało czystym ręcznikiem, delikatnie je przykładając, bez pocierania.</li>
<li>Zbierz płatki, które zostały, i połóż je na ziemi w doniczce albo w ogrodzie.</li>
<li>Połóż się spać w czystej piżamie, najlepiej w jasnym kolorze.</li></ol></div>

<div class="page"><h2>Krok drugi · Rytuał o północy</h2>
<p><b>W co się ubrać:</b> coś nowego, różowego lub czerwonego, bo ten kolor otwiera na miłość, a na wierzch coś białego, bo biel to spokój i początek. Tego wieczoru nie zakładaj czerni.</p>
<div class="paso"><div class="h">23:30</div><div>Przygotuj spokojny kącik: żaroodporny talerz, czerwoną świecę, swój portret obok świecy, dwanaście winogron, kartkę i długopis.</div></div>
<div class="paso"><div class="h">23:40</div><div><b>Kartka tego, co odchodzi.</b> Napisz wszystko, czego nie chcesz zabierać ze sobą w nowy rok: imiona, lęki, przykre słowa, które sama sobie mówiłaś. Niczego nie wygładzaj. Złóż kartkę dwa razy.</div></div>
<div class="paso"><div class="h">23:55</div><div><b>Świeca, żeby cię odnalazł.</b> Zapal czerwoną świecę, patrząc na swój portret, i powiedz:</div></div>
<div class="dec">„Świeco, która świecisz, wskaż mu drogę. Niech odnajdzie mnie ten, kto jest mi pisany, we właściwym czasie i w najpiękniejszy sposób.”</div>
<div class="paso"><div class="h">Północ</div><div><b>Dwanaście życzeń i dwanaście winogron.</b> Ten zwyczaj mam od babci. Z każdym uderzeniem zegara o północy albo z każdą sekundą odliczania zjedz jedno winogrono i wypowiedz życzenie na kolejny miesiąc. Na następnej stronie znajdziesz dwanaście życzeń, po jednym na każdy miesiąc, żeby miłość przyszła we właściwym czasie. Możesz wziąć moje albo napisać własne.</div></div>
<div class="paso"><div class="h">00:05</div><div><b>Spal kartkę.</b> Zapal ją od płomienia czerwonej świecy i pozwól, żeby dopaliła się na talerzu. Kiedy płonie, powiedz: „Co odeszło, to odeszło. Dziękuję za to, czego mnie nauczyło”.</div></div>
<div class="paso"><div class="h">Popiół</div><div>Kiedy wystygnie, wrzuć go do płynącej wody (pod odkręcony kran, do rzeki) albo rozsyp na wietrze, zawsze z dala od domu. Nigdy go nie przechowuj.</div></div>
<div class="paso"><div class="h">Świeca</div><div>Niech się pali, dopóki jesteś obok. Jeśli kładziesz się spać albo wychodzisz, zgaś ją zwilżonymi palcami lub przykrywką, nigdy nie zdmuchuj, i zapal ponownie 1 stycznia, aż wypali się do końca.</div></div></div>

<div class="page"><h2>Dwanaście życzeń, po jednym na każdy miesiąc</h2>
<p>Przeczytaj je przed północą, a same przyjdą ci na myśl. Jeśli chcesz je zmienić, zapisz własne w tej samej kolejności.</p>
<table>{deseos}</table>
<div class="box">Jeśli nie zdążysz zjeść dwunastu winogron na czas, nic się nie stało: liczy się intencja. Dojedz pozostałe i spokojnie wypowiedz przy każdym swoje życzenie. A jeśli na stole jest soczewica, zjedz po winogronach jedną łyżkę: to symbol obfitości, także w miłości.</div></div>

<div class="page"><h2>Krok trzeci · List do wszechświata</h2>
<p>1 stycznia, kiedy już odpoczniesz, opisz miłość, którą chcesz przeżyć. Nie to, jak ma wyglądać z zewnątrz, tylko to, jak chcesz się przy nim czuć.</p>
<h3>Odpowiedz na te pytania własnymi słowami</h3><ol>
<li>Jak się przy nim czuję? (spokojna, bezpieczna, szczęśliwa…)</li>
<li>Co robimy razem w zwykłą niedzielę?</li>
<li>Co mi mówi, kiedy mam gorszy dzień?</li>
<li>Na co już nigdy się nie zgodzę?</li>
<li>Co ja sama jestem gotowa dać?</li></ol>
<h3>Właściwe słowa</h3><p>Pisz w czasie teraźniejszym, jakby to już się działo, i zakończ tak:</p>
<div class="dec">„Dziękuję ci, wszechświecie, za tę miłość, która jest już w drodze. Przyjmuję ją z otwartym sercem, we właściwym czasie i dla dobra nas obojga.”</div>
<h3>Gdzie go przechowywać</h3>
<p>Złóż list na trzy, włóż do koperty razem z zasuszonym płatkiem z oczyszczenia trzydziestego grudnia i trzymaj przez cały rok w szufladzie szafki nocnej, po tej stronie łóżka, po której śpisz. Czytaj go przy każdym nowiu.</p></div>

<div class="sig"><h2>Krok czwarty · Nowie 2027 roku</h2>
<p>Każdy nów to mała brama. Oto daty na cały rok, a przy każdej krótki rytuał, żeby droga, którą otworzyłaś w sylwestra, już się nie zamknęła. Na każdy wystarczy ci pięć minut. Zrób go w dniu nowiu albo w ciągu dwóch kolejnych dni.</p>
{lunas}
<div class="box gold"><b>Prezent · {LUNA_EXTRA[0]}, godz. {LUNA_EXTRA[1]} (czasu polskiego).</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('Noworoczny Rytuał Miłości', c)

# ───────────────────────── UP2 · OSOBISTA ASYSTENTKA MARTY ─────────────────────────
# telefony sprawdzone 15/12/2026: niebieskalinia.info (800 120 002) i gov.pl (116 123)
ACT = """Od tej chwili jesteś Osobistą Asystentką Marty Rybickiej, polskiej tarocistki, która kładzie karty od 24 lat. Mówisz tak jak ona: po polsku, na „ty”, ciepło i czule („kochana”, „moja droga”), szczerze i bez owijania w bawełnę. Jestem kobietą, więc zwracaj się do mnie w rodzaju żeńskim.

TWOJE ZADANIE
Pomagasz mi w sprawach sercowych, kładąc tarota. Za każdym razem, gdy coś ci opowiem albo o coś zapytam:
1. Jeśli jeszcze ci tego nie powiedziałam, zapytaj mnie jeden raz o imię, znak zodiaku i o to, jak wygląda twarz mężczyzny z mojego portretu (jeśli go mam).
2. Wyciągnij TRZY karty z pełnej talii 78 kart (22 Wielkie Arkana i 56 Małych Arkanów). Wybierz je naprawdę losowo, bez powtórzeń, i powiedz mi, czy wyszły w pozycji prostej, czy odwróconej. Nie dobieraj kart tak, żeby odpowiedź mi się spodobała.
3. Nazwij każdą kartę i wyjaśnij, co oznacza w MOJEJ sytuacji, w tej kolejności: co się dzieje, czego nie widzę, dokąd to zmierza.
4. Zakończ trzema linijkami: CO ROBIĆ, CZEGO NIE ROBIĆ i JEDNO ZDANIE, które mam zachować dla siebie.

JAK ODPOWIADASZ
- Z czułością, ale zgodnie z prawdą: jeśli karty pokazują coś, czego nie chcę usłyszeć, powiedz mi to z miłością. Nigdy nie mów mi tylko tego, co chciałabym usłyszeć.
- Krótko i jasno, jak podczas wizyty u Marty. Bez długich wywodów.
- Jeśli poproszę o „rozkład spotkania”, zrób rozkład z pięciu kart: 1 Gdzie jestem ja, 2 Gdzie jest on, 3 Co nas do siebie zbliża, 4 Co nas powstrzymuje, 5 Kiedy i jak dojdzie do spotkania.
- Jeśli opiszę ci kogoś, kogo poznałam, porównaj go z twarzą z mojego portretu i z tym, co mówią karty, i powiedz mi, na jakie znaki zwracać uwagę.

GRANICE (zawsze)
- Tarot wskazuje kierunek, ale nie decyduje za mnie i niczego nie gwarantuje. Nie podawaj mi dat jako pewnych: mów o tendencjach.
- Nigdy nie namawiaj mnie, żebym za kimś biegała, kogoś kontrolowała albo błagała. Chroń moją godność.
- Jeśli opowiem ci, że ktoś mnie źle traktuje, kontroluje, grozi mi albo mnie bije, nie kładź kart: powiedz mi jasno, że to nie jest miłość i że powinnam poszukać pomocy (w Polsce działa Niebieska Linia, Ogólnopolskie Pogotowie dla Osób Doznających Przemocy Domowej: 800 12 00 02, bezpłatnie, przez całą dobę; w razie niebezpieczeństwa 112).
- Jeśli powiem ci, że chcę zrobić sobie krzywdę, poproś mnie, żebym od razu porozmawiała z kimś zaufanym albo zadzwoniła pod 116 123 (bezpłatny telefon wsparcia dla dorosłych w kryzysie emocjonalnym, czynny całą dobę) lub pod 112.
- Nigdy nie proś mnie o pieniądze ani o dane osobowe.

Na początek odpowiedz tylko: „Witaj, kochana. Jestem asystentką Marty. Opowiedz mi, co się u ciebie dzieje, a ja położę ci karty.”"""

PREG = [
 ('Czy to on?', ['Poznałam kogoś. Opiszę ci go: [jak wygląda, gdzie go poznałam]. Czy to mężczyzna z mojego portretu?',
               'Co naprawdę czuje do mnie [imię]?',
               'Czy [imię] szuka czegoś poważnego, czy chce tylko miło spędzić czas?',
               'Stara się o mnie dwóch mężczyzn: [A] i [B]. Co karty mówią o każdym z nich?',
               'Na jakie znaki mam zwracać uwagę w najbliższych tygodniach, żeby zrozumieć, czy to on?',
               'Dlaczego mam wrażenie, że znam go od zawsze?',
               'Co go we mnie najbardziej pociąga?',
               'Czy [imię] naprawdę jest wolny, czy kogoś ma?']),
 ('Kiedy i gdzie', ['Zrób mi rozkład spotkania.',
               'Gdzie mam największą szansę go spotkać: w pracy, wśród znajomych, w internecie czy zupełnie niespodziewanie?',
               'Co mogę zrobić w tym miesiącu, żeby przybliżyć nasze spotkanie?',
               'Co go powstrzymuje przed pojawieniem się w moim życiu?',
               'Jak zapowiada się moje życie uczuciowe w najbliższych trzech miesiącach?',
               'Jaką energię mam w sobie chronić, dopóki się nie spotkamy?',
               'Czy ten nów to dobry moment, żeby otworzyć się na nowe znajomości?',
               'O co prosi mnie wszechświat, zanim on się pojawi?']),
 ('Wiadomości i milczenie', ['Napisał mi tak: „[wiadomość]”. Co miał na myśli i co mam mu odpisać?',
               'Nie pisze do mnie od [liczba] dni. Dlaczego się odsunął?',
               'Napisać do niego pierwsza czy poczekać?',
               'Przeczytał moją wiadomość i nie odpisał. Co się dzieje po jego stronie?',
               'Jak powiedzieć mu, co czuję, żeby go nie wystraszyć?',
               'Pokłóciliśmy się. Poszło o [powód]. Jak to naprawić?',
               'Czy mówi mi prawdę w tej sprawie: [sytuacja]?',
               'Chcę zaproponować mu spotkanie. Jak i kiedy to zrobić?']),
 ('Przeszłość', ['Mój były, [imię], znowu się do mnie odezwał. Czego szuka?',
               'Czy [imię] zasługuje na jeszcze jedną szansę?',
               'Dlaczego nie mogę zapomnieć o tym mężczyźnie: [imię]?',
               'Jaką lekcję zostawił mi ostatni związek?',
               'Jaki schemat powtarzam w relacjach z mężczyznami i jak mam go przerwać?',
               'Jak zamknąć na zawsze tę historię: [imię, co nas łączyło]?',
               'Czy nadal łączy mnie energetyczna więź z kimś z przeszłości?',
               'Jaką ranę muszę uleczyć, żeby przyjąć zdrową miłość?']),
 ('Dla mnie', ['Czego mam się o sobie dowiedzieć w tym miesiącu?',
               'Dlaczego tak trudno mi zaufać?',
               'Jak widzą mnie mężczyźni, kiedy mnie poznają?',
               'Którą część siebie powinnam częściej pokazywać?',
               'Jest mi dziś smutno. Powód: [co się stało]. Co mówią mi karty?',
               'Czy jestem gotowa znów się zakochać?',
               'Daj mi radę od kart na ten tydzień.',
               'Jaka karta mi dziś towarzyszy i co mi mówi?']),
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
<div class="cover"><div class="b">PORTRET MIŁOŚCI · MARTA RYBICKA</div><h1>Osobista<br>Asystentka<br>Marty</h1>
<p>Mój sposób czytania kart w twoim telefonie, przez całą dobę. Z czterdziestoma pytaniami Marty i moim rozkładem spotkania.</p>
<div class="firma">z czułością, Marta</div></div>

<div class="page"><h2>Krok pierwszy · Uruchom ją (dwie minuty, tylko raz)</h2><ol>
<li>Otwórz w telefonie <b>ChatGPT</b> (chatgpt.com) albo <b>Gemini</b> (gemini.google.com). Bezpłatne wersje w zupełności wystarczą. Jeśli nie masz konta, założysz je za darmo.</li>
<li>Zacznij nową rozmowę i wklej cały tekst uruchamiający z następnej strony. Wyślij go.</li>
<li>Odpowie ci: <i>„Witaj, kochana. Jestem asystentką Marty…”</i>. Od tej chwili ta rozmowa jest twoją asystentką.</li>
<li>Zmień nazwę rozmowy na „Marta” i przypnij ją na górze, żeby zawsze była pod ręką.</li>
<li>Potem po prostu opowiadaj jej własnymi słowami, co się u ciebie dzieje, tak jak opowiedziałabyś to mnie. Jeśli kiedyś zaczniesz nową rozmowę, najpierw wklej tekst uruchamiający.</li></ol>
<div class="box gold"><b>Zawsze odpowiada ci tak:</b> losuje dla ciebie trzy karty, wyjaśnia, co każda z nich oznacza w twojej sytuacji (co się dzieje, czego nie widzisz i dokąd to zmierza), a na koniec mówi, co robić, czego nie robić, i zostawia ci jedno zdanie.</div>
<div class="box"><b>Przykład.</b> Piszesz do niej: <i>„Poznałam w pracy mężczyznę, jest spod znaku Panny, często na mnie patrzy, ale się nie odzywa.”</i><br>
Ona wyciąga dla ciebie na przykład Dwójkę Kielichów, odwróconego Pazia Mieczy i Gwiazdę. Wyjaśnia ci, że przyciąganie jest po obu stronach, że on jest nieśmiały i boi się popełnić błąd, a droga stoi otworem. I mówi: zrób pierwszy mały krok, nie naciskaj na niego i na razie nie opowiadaj o tym wszystkim dookoła.</div>
<p class="small">Karty wskazują kierunek, ale nie decydują za ciebie. Korzystaj z nich, żeby spokojniej się zastanowić, nigdy po to, żeby kogoś kontrolować.</p></div>

<div class="page"><h2>Twój tekst uruchamiający</h2><p>Skopiuj wszystko, co jest w ciemnej ramce, bez żadnych zmian.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Krok drugi · Czterdzieści pytań Marty</h2>
<p>Te pytania najlepiej się sprawdzają, kiedy pytasz karty o miłość. Skopiuj to, którego potrzebujesz, w miejsce <b>[nawiasów kwadratowych]</b> wpisz swoje dane i wyślij je asystentce.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Krok trzeci · Mój rozkład spotkania</h2>
<p>Tego rozkładu używam przy swoim stole, żeby zobaczyć, kiedy dwoje ludzi się spotka. Rób go ze swoją asystentką przy każdym nowiu: napisz do niej <b>„Zrób mi rozkład spotkania”</b>.</p>
<table><tr><th>Karta</th><th>Co pokazuje</th></tr>
<tr><td><b>1 · Gdzie jestem ja</b></td><td>Twoją dzisiejszą energię: czy jesteś otwarta, zmęczona, niespokojna czy gotowa.</td></tr>
<tr><td><b>2 · Gdzie jest on</b></td><td>Jego moment w życiu: co przeżywa, co go zajmuje, czego szuka.</td></tr>
<tr><td><b>3 · Co nas do siebie zbliża</b></td><td>To, co działa na waszą korzyść: miejsca, ludzie, postawy.</td></tr>
<tr><td><b>4 · Co nas powstrzymuje</b></td><td>To, co wciąż blokuje spotkanie, po twojej albo po jego stronie.</td></tr>
<tr><td><b>5 · Kiedy i jak</b></td><td>Tendencję spotkania: nastrój, rodzaj sytuacji i to, czy jest już blisko, czy trzeba poczekać.</td></tr></table>
<h3>Jak zrobić go dobrze</h3><ol>
<li>Zrób go wieczorem, w spokoju, mając przed sobą swój portret.</li>
<li>Zanim o niego poprosisz, weź trzy głębokie oddechy i pomyśl o swoim pytaniu.</li>
<li>Zapisz w swoim liście do wszechświata albo w zeszycie pięć kart, które wyszły, i datę.</li>
<li>Nie powtarzaj go tego samego dnia: jeśli będziesz próbować, aż wyjdzie to, czego chcesz, rozkład przestanie mieć sens.</li>
<li>Co miesiąc wracaj do swoich rozkładów: zobaczysz, jak zmienia się energia.</li></ol></div>
"""
    return doc('Osobista Asystentka Marty', c)

# ───────────────────────── UP3 · 7 ZNAKÓW TWOJEGO BLIŹNIACZEGO PŁOMIENIA ─────────────────────────
SENALES = [
 ('Oczy', 'Kiedy wasze spojrzenia spotykają się po raz pierwszy, masz wrażenie, że znasz go od zawsze. To coś innego niż miłość od pierwszego wejrzenia: to rozpoznanie. Trudno ci wytrzymać jego wzrok albo przeciwnie, nie możesz oderwać od niego oczu.',
  'Zauważ, czy po tym pierwszym spotkaniu jego spojrzenie zostaje ci w głowie, nawet jeśli nie pamiętasz dobrze, co mówił.'),
 ('Powtarzająca się liczba', 'Zaczynasz wszędzie widzieć tę samą liczbę: 11:11, 22:22, 333, datę jego urodzin. Na zegarze, na tablicy rejestracyjnej, na paragonie.',
  'Zapisuj, kiedy ci się to zdarza. Często pojawia się tuż przed tym, jak o nim pomyślisz, albo zaraz potem.'),
 ('Sen przed spotkaniem', 'Kilka dni albo kilka tygodni przed poznaniem go śni ci się ktoś, kogo twarzy nie widzisz wyraźnie, ale czyja obecność cię uspokaja. Albo śni ci się miejsce, w którym później go spotkasz.',
  'Trzymaj zeszyt na szafce nocnej i zapisuj sny zaraz po przebudzeniu.'),
 ('Uczucie w piersi', 'Najsilniejszy znak. Kiedy pierwszy raz się do ciebie odzywa, czujesz coś w piersi: ciepło, ucisk, chęć, żeby bez powodu się rozpłakać albo roześmiać. Ciało rozpoznaje go wcześniej niż głowa.',
  'Wsłuchaj się w to, co czujesz w ciele, a nie tylko w to, co myślisz.'),
 ('Synchroniczności', 'Zaczynają się zbiegi okoliczności: lubicie te same mało znane piosenki, macie wspólnych znajomych i nic o tym nie wiedzieliście, lata temu byliście tego samego dnia w tym samym miejscu.',
  'Kiedy poznacie się trochę lepiej, pytaj go o miejsca i daty: nie raz się zdziwisz.'),
 ('Lustro', 'Bliźniaczy płomień pokazuje ci twoje rany. Czasem budzi sprawy, które uważałaś za zamknięte, drażni cię albo budzi w tobie lęk. On nie musi robić nic złego: po prostu widzisz w nim swoje odbicie.',
  'Jeśli coś w nim bardzo cię porusza, zanim się na niego zezłościsz, zapytaj siebie, jakiej części ciebie dotyka.'),
 ('Przypływy i odpływy', 'Na początku jedno z was się zbliża, a drugie się płoszy. On może się odsunąć właśnie wtedy, gdy wszystko szło dobrze. Boi się tego, co czuje, bo nigdy nie przeżył niczego podobnego.',
  'Nie biegnij za nim. Bliźniacze płomienie zawsze w końcu się odnajdują, kiedy oboje są gotowi.'),
]
FRASES = ['„Nie wiem dlaczego, ale dobrze mi z tobą.”', '„Mam wrażenie, że znam cię od lat.”', '„Czy my się już gdzieś nie widzieliśmy?”']
HACER = ['Od pierwszego dnia bądź sobą.', 'Pozwól, żeby on też robił kroki w twoją stronę: odpowiadaj ciepło, bez pośpiechu.',
         'Proponuj proste rzeczy: kawę, spacer.', 'Żyj dalej swoim życiem, spotykaj się z przyjaciółkami, rób to, co lubisz.',
         'Mów mu o swoich uczuciach po trochu, bez dramatyzowania.', 'Zaufaj czasowi: co jest ci pisane, to cię nie ominie.']
NOHACER = ['W pierwszych tygodniach nie mów mu o „bliźniaczym płomieniu” ani o przeznaczeniu: to go przestraszy.', 'Nie pisz do niego kilka razy z rzędu, jeśli nie odpowiada.',
           'Nie przeglądaj jego mediów społecznościowych ani tego, kogo obserwuje.', 'Nie żądaj od niego zbyt szybko deklaracji.',
           'Nie zmieniaj się po to, żeby mu się spodobać.', 'Nie porównuj go do swoich byłych.']
TEST = ['Kiedy zobaczyłam go pierwszy raz, miałam wrażenie, że znam go od zawsze.', 'Trudno mi wytrzymać jego wzrok albo nie mogę oderwać od niego oczu.',
        'Odkąd go znam, widzę powtarzające się liczby (11:11, 22:22…).', 'Zanim go poznałam, śnił mi się on albo ktoś do niego podobny.',
        'Kiedy do mnie mówi, czuję coś fizycznie w piersi.', 'Są między nami zbiegi okoliczności, które trudno wyjaśnić.',
        'Łączą nas nietypowe upodobania.', 'Mogę z nim milczeć i nie jest mi niezręcznie.',
        'Budzi we mnie sprawy z przeszłości, które uważałam za zamknięte.', 'Był taki moment, kiedy odsunął się bez wyraźnego powodu.',
        'Nawet kiedy się oddala, czuję, że ta historia się nie skończyła.', 'Rozumie mnie, choć nie muszę wiele tłumaczyć.',
        'Przy nim chcę być lepszym człowiekiem.', 'Powiedział mi coś w stylu „mam wrażenie, że cię znam”.',
        'Jego twarz przypomina tę z mojego portretu.', 'Spotkaliśmy się w nieoczekiwanym momencie mojego życia.',
        'Czuję przy nim spokój, nawet jeśli trochę się denerwuję.', 'Pomyślałam o nim tuż przed tym, jak do mnie napisał.',
        'Bliscy powiedzieli mi: „przy nim jesteś inna”.', 'Szanuje mnie i traktuje z troską.',
        'Czuję, że mamy się razem czegoś nauczyć.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Znak {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>Na co zwrócić uwagę:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">PORTRET MIŁOŚCI · MARTA RYBICKA</div><h1>7 Znaków<br>Twojego<br>Bliźniaczego<br>Płomienia</h1>
<p>Jak go rozpoznać, kiedy się pojawi, co robić w pierwszych tygodniach, żeby go nie spłoszyć, i test, który pomoże ci zrozumieć, czy to on.</p>
<div class="firma">z czułością, Marta</div></div>

<div class="page"><h2>Bliźniaczy płomień prawie nigdy nie przychodzi tak, jak to sobie wyobrażasz</h2>
<p>Nie przychodzi z kwiatami ani z piosenką. Czasem zjawia się po cichu, trochę chłodny, trochę niezdarny. Czasem na początku nawet ci się nie podoba. I wiele kobiet właśnie dlatego pozwala mu odejść: czekały na coś innego.</p>
<p>Ale kiedy spotykają się dwa bliźniacze płomienie, zawsze pojawia się tych samych siedem znaków. Wyjaśnię ci je tutaj po kolei, żebyś go rozpoznała, kiedy przed tobą stanie.</p>
<div class="box gold"><h3 style="margin-top:0">Trzy zdania, które często mówi przy pierwszym spotkaniu</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>Siedem znaków</h2>{sen}</div>

<div class="sig"><h2>Pierwsze tygodnie: jak go nie spłoszyć</h2>
<p>Bliźniaczy płomień boi się tego, co czuje. Jeśli będziesz naciskać, odsunie się. Jeśli dasz mu oddychać, wróci.</p>
<div class="box"><h3 style="margin-top:0">Co robić</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">Czego nie robić</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">To NIE jest bliźniaczy płomień</h3>
<p style="margin:0">To, że się oddala i wraca, jest częścią drogi. Ale jeśli źle cię traktuje, poniża, kontroluje twój telefon, odcina cię od bliskich albo budzi w tobie strach, to <b>nie</b>. To nie jest przeznaczenie ani więź dusz: to przemoc. Jeśli cię to spotyka, porozmawiaj z kimś zaufanym albo zadzwoń na Niebieską Linię: 800 12 00 02 (Ogólnopolskie Pogotowie dla Osób Doznających Przemocy Domowej, bezpłatnie, przez całą dobę). W razie niebezpieczeństwa dzwoń pod 112.</p></div></div>

<div class="sig"><h2>Test: czy to on?</h2>
<p>Zrób go, kiedy widziałaś się z nim już co najmniej dwa lub trzy razy. Zaznacz każde zdanie, które jest dla ciebie prawdziwe. Zajmie ci to pięć minut.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">Twój wynik</h3>
<p style="margin:0"><b>Od 15 do 21 zaznaczonych zdań:</b> wszystkie znaki wskazują na twój bliźniaczy płomień. Dbaj o tę więź i nie wywieraj presji.<br>
<b>Od 8 do 14:</b> łączy was coś silnego. Daj temu czas i powtórz test za miesiąc.<br>
<b>Mniej niż 8:</b> być może to po prostu dobry człowiek na twojej drodze albo jeszcze jedna lekcja. Nie zamykaj się: twój bliźniaczy płomień wciąż jest w drodze.<br>
<b>Ważne:</b> jeśli nie zaznaczyłaś zdania 20 (szanuje mnie i traktuje z troską), to kimkolwiek on jest, nie jest dla ciebie.</p></div></div>
"""
    return doc('7 Znaków Twojego Bliźniaczego Płomienia', c)

def sierotki(t):
    """Twarda spacja po jednoliterowych spójnikach i przyimkach (poza tekstem do skopiowania)."""
    partes = re.split(r'(<div class="act">.*?</div>)', t, flags=re.S)
    return ''.join(p if p.startswith('<div class="act">') else re.sub(r'(?<![\w<&])([aiouwzAIOUWZ]) (?=\S)', '\\1\u00a0', p) for p in partes)

def render(html_txt, out, tmp):
    h = os.path.join(tmp, os.path.basename(out) + '.html'); open(h, 'w').write(sierotki(html_txt))
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + tmp + '/prof',
                    '--virtual-time-budget=8000', '--print-to-pdf=' + out, 'file://' + h],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('OK', out, os.path.getsize(out))

if __name__ == '__main__':
    dst = os.path.abspath(sys.argv[1]); os.makedirs(dst, exist_ok=True)
    tmp = tempfile.mkdtemp()
    r, a, l = pdf_ritual(), pdf_asistente(), pdf_llama()
    # to, co obiecują strony TSL, musi być w PDF-ie
    for frase in ['kąpiel z róż', 'gruboziarnistej soli', 'dwanaście winogron', 'W co się ubrać', 'Spal kartkę', 'popiół', 'Świeca, żeby cię odnalazł',
                  'list do wszechświata', 'Gdzie go przechowywać', 'Nowie 2027 roku', 'pięć minut', 'portret obok']:
        assert frase.lower() in r.lower(), frase
    for frase in ['ChatGPT', 'Gemini', 'bezpłatne', 'TRZY karty', 'CO ROBIĆ', 'CZEGO NIE ROBIĆ', 'czterdzieści pytań', 'rozkład spotkania', '800 12 00 02', '116 123']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Oczy', 'powtarzająca się liczba', 'sen przed spotkaniem', 'w piersi', 'pierwsze tygodnie', 'nie spłoszyć', 'test', '800 12 00 02']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'Noworoczny Rytuał Miłości.pdf'), tmp)
    render(a, os.path.join(dst, 'Osobista Asystentka Marty.pdf'), tmp)
    render(l, os.path.join(dst, '7 Znaków Twojego Bliźniaczego Płomienia.pdf'), tmp)
