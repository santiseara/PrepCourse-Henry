# Builds the 3 Past Lives ebooks (HTML -> A5 PDF with headless Chrome). Polish version, same design as the FR/AR ones.
# Usage: python3 build_pl.py   ->  ~/Desktop/Vidas Pasadas/polaco/producto/*.pdf  (+ "tapa - <name>.jpg" covers)
import os, re, base64, subprocess, datetime, calendar, html, io
from PIL import Image
from contenido_mapa_pl import REGISTROS

AQUI = os.path.dirname(os.path.abspath(__file__))
OFERTA = os.path.expanduser('~/Desktop/Vidas Pasadas')
BROLL = f'{OFERTA}/.taller/vsl/broll'
SALIDA = f'{OFERTA}/polaco/producto'
TMP = '/private/tmp/claude-501/s/378755704644/scratchpad/ebooks_pl'
os.makedirs(SALIDA, exist_ok=True); os.makedirs(TMP, exist_ok=True)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

def img(nombre, ancho=900):
    im = Image.open(f'{BROLL}/{nombre}.png').convert('RGB')
    im.thumbnail((ancho, ancho * 2))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=84)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

def red(n):
    while n > 9: n = sum(int(c) for c in str(n))
    return n

e = html.escape

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,800;1,9..144,500&family=Inter:wght@400;500;600;700&display=swap');
@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Inter,sans-serif;color:#2B2236;font-size:10.4pt;line-height:1.55;background:#F8F2E8}
.pg{width:148mm;height:210mm;padding:17mm 15mm 16mm;position:relative;page-break-after:always;overflow:hidden;background:#F8F2E8}
.pg:last-child{page-break-after:auto}
.pg::after{content:"";position:absolute;inset:7mm;border:0.5pt solid rgba(160,120,50,.35);border-radius:3mm;pointer-events:none}
.folio{position:absolute;bottom:9.5mm;left:0;right:0;text-align:center;font-size:7.5pt;letter-spacing:.18em;color:#A58A5A;text-transform:uppercase}
h1,h2,h3{font-family:Fraunces,serif;color:#3B1F5C;line-height:1.15}
h2{font-size:19pt;font-weight:800;margin-bottom:3mm}
h3{font-size:11.5pt;font-weight:600;margin:4.2mm 0 1.4mm;color:#5A2E86}
.kick{max-width:96mm;font-size:7.6pt;letter-spacing:.22em;text-transform:uppercase;color:#B08A3E;font-weight:700;margin-bottom:2mm}
p{margin-bottom:2.6mm}
.orn{text-align:center;color:#C9A24E;font-size:12pt;margin:3mm 0;letter-spacing:.6em}
em{color:#5A2E86;font-style:italic}
b{color:#3B1F5C}
/* tapa */
.tapa{padding:0;background:#120A1E}
.tapa::after{display:none}
.tapa img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tapa .velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,10,30,.15) 0%,rgba(18,10,30,.25) 45%,rgba(18,10,30,.92) 78%,#120A1E 100%)}
.tapa .txt{position:absolute;left:12mm;right:12mm;bottom:20mm;text-align:center;color:#F6E7C1}
.tapa .sup{font-size:8pt;letter-spacing:.32em;text-transform:uppercase;color:#E9C476;margin-bottom:4mm}
.tapa h1{font-size:30pt;font-weight:800;color:#F6E7C1;margin-bottom:4mm}
.tapa h1 i{font-weight:500;color:#E9C476}
.tapa .sub{font-size:10pt;color:#E8DCC4;margin-bottom:7mm;font-family:Fraunces,serif;font-style:italic}
.tapa .autor{font-size:8.5pt;letter-spacing:.24em;text-transform:uppercase;color:#E9C476}
.tapa .marco{position:absolute;inset:6mm;border:0.6pt solid rgba(233,196,118,.55);border-radius:3mm}
/* cajas */
.caja{background:#FFFDF8;border:0.6pt solid #E5D3AE;border-radius:3mm;padding:4mm 4.5mm;margin:3mm 0}
.caja.violeta{background:#3B1F5C;border:none;color:#F3E8D2}
.caja.violeta b,.caja.violeta h3{color:#E9C476}
.fila{display:flex;gap:3mm;margin:2mm 0}
.casillero{flex:1;border:0.8pt solid #C9A24E;border-radius:2.5mm;padding:2.5mm;text-align:center;background:#FFFDF8}
.casillero small{display:block;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:#A58A5A;margin-bottom:1mm}
.casillero .v{font-family:Fraunces,serif;font-size:17pt;font-weight:800;color:#3B1F5C;height:6mm}
.linea{border-bottom:0.6pt solid #D9C59C;height:7mm}
ul.cobro{list-style:none}
ul.cobro li{margin:1.6mm 0;padding-left:4mm;position:relative}
ul.cobro li::before{content:"✦";position:absolute;left:0;color:#C9A24E;font-size:8pt;top:.5mm}
.num-grande{position:absolute;top:13mm;right:14mm;font-family:Fraunces,serif;font-size:56pt;font-weight:800;color:rgba(201,162,78,.28);line-height:1}
.nombres{display:flex;gap:3mm}
.nombres div{flex:1;background:#FFFDF8;border:0.6pt solid #E5D3AE;border-radius:2.5mm;padding:2.4mm 3mm;font-size:9.5pt}
.nombres small{display:block;font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;color:#A58A5A}
.senal{border-left:2pt solid #C9A24E;padding:1mm 0 1mm 3.5mm;font-family:Fraunces,serif;font-style:italic;color:#3B1F5C;font-size:10.6pt}
.fotito{width:100%;height:44mm;object-fit:cover;border-radius:3mm;margin:2mm 0 3mm}
table{width:100%;border-collapse:collapse;font-size:8.6pt}
td,th{border:0.5pt solid #E0CDA4;padding:1.3mm 1mm;text-align:center}
th{background:#3B1F5C;color:#F3E8D2;font-weight:600}
table.cal{font-size:10pt;margin-top:3mm}
table.cal td{padding:2.6mm 1mm}
.small{font-size:8.6pt;color:#6A5C78}
.firma{font-family:Fraunces,serif;font-style:italic;font-size:13pt;color:#3B1F5C;margin-top:4mm}
"""

def pagina(cuerpo, folio=None, clase=''):
    f = f'<div class="folio">{e(folio)}</div>' if folio else ''
    return f'<section class="pg {clase}">{cuerpo}{f}</section>'

def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">Elias Varela · Numerolog</div></div></section>')

def tipografia(t):
    # en polaco las palabras de una letra no quedan colgadas a fin de renglon
    return re.sub(r'(?<=[\s>(])([aiouwzAIOUWZ]) (?=[^<\s])', '\\1\u00a0', t)

def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{CSS}</style></head><body>{tipografia("".join(paginas))}</body></html>'

def a_pdf(nombre_html, nombre_pdf, doc, carpeta=SALIDA):
    h = f'{TMP}/{nombre_html}'; open(h, 'w', encoding='utf-8').write(doc)
    out = f'{carpeta}/{nombre_pdf}'
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                    f'--user-data-dir={TMP}/chrome', f'--print-to-pdf={out}', f'file://{h}'],
                   capture_output=True, check=True)
    print('ok', out, os.path.getsize(out) // 1024, 'KB')
    return out

def portada(nombre, pagina_tapa):
    # Cover JPG = the first page alone, rendered like the FR covers (1234x1748)
    pdf = a_pdf(f'tapa_{abs(hash(nombre))}.html', f'_tapa_{abs(hash(nombre))}.pdf', documento(nombre, [pagina_tapa]), TMP)
    jpg = f'{SALIDA}/tapa - {nombre}.jpg'
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', '-Z', '1748', pdf, '--out', jpg],
                   capture_output=True, check=True)
    print('ok', jpg)

MAPA = 'Mapa Poprzednich Wcieleń'
LEGAL = 'Ta treść ma charakter duchowy i rozrywkowy i służy osobistej refleksji. Nie zastępuje porady lekarskiej, psychologicznej, prawnej ani finansowej.'

def mapa():
    P = [tapa('03', 'Twój zapis karmiczny', 'Mapa<br><i>Poprzednich<br>Wcieleń</i>', 'Z którego życia pochodzi twój dług i jak go zamknąć')]
    P.append(pagina("""
<div class="kick">Zanim zaczniesz</div><h2>List do ciebie</h2>
<p>Skoro trzymasz w rękach tę Mapę, to znaczy, że robisz coś, co wiele osób odkłada przez całe życie: <b>przyglądasz się z bliska temu, co się powtarza</b>.</p>
<p>Przez lata dajesz z siebie wszystko, pracujesz, oszczędzasz, opiekujesz się innymi. A jednak coś zawsze zabiera to, co miało do ciebie przyjść. To nie jest brak starań. W numerologii karmicznej nazywamy to starym długiem: czymś otwartym w innym życiu, co odzywa się w tym.</p>
<p>Na tych stronach odkryjesz, co kryją twoje liczby: <b>kim jesteś w tamtym życiu</b>, jakie <b>nosisz w nim imię</b>, <b>ile wcieleń wciąż się w tobie odzywa</b> i które zostawiło najcięższy dług, <b>kto z twojego obecnego życia szedł już obok ciebie</b>, a także swój <b>znak</b>.</p>
<p>Czytaj powoli, najlepiej w spokojnej chwili, z czymś ciepłym do picia. Jedne rzeczy przemówią do ciebie od razu, inne nabiorą sensu z czasem.</p>
<p>Nie musisz niczego umieć ani niczego powtarzać. Twoja część to czytać i zapisywać swoje znaki.</p>
<div class="firma">Elias Varela</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Mapa jest częścią Rytuału Spłaty Karmicznej. Razem z nią dostajesz trzy prezenty: <i>Ulga Pierwszej Nocy</i> (nagranie), <i>Mapa Więzi Karmicznych</i> i <i>Kalendarz Twoich Najsilniejszych Dni</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Krok 1</div><h2>Znajdź swoje trzy liczby</h2>
<p>Powstają z daty urodzenia i imienia, czyli z tych samych danych, które podajesz w teście:</p>
<div class="caja" style="padding:3mm 4mm"><h3 style="margin-top:0">1 · Liczba drogi</h3>
<p>Dodaj <b>wszystkie cyfry</b> swojej daty urodzenia. Jeśli wynik jest większy niż 9, dodawaj dalej, aż zostanie jedna cyfra.</p>
<h3>2 · Liczba dnia</h3>
<p>Weź tylko <b>dzień</b> urodzenia i zrób to samo (23 daje 2 + 3 = 5).</p>
<h3>3 · Liczba karmiczna</h3>
<p>Dodaj liczbę drogi, liczbę dnia i <b>liczbę liter swojego imienia</b> (tak, jak je wpisujesz w teście; przy dwóch imionach policz też spację). Sprowadź do jednej cyfry. <b>To jest ta liczba, która w teście była zablokowana.</b></p></div>
<div class="caja violeta"><b>Przykład:</b> Halina, urodzona 14 kwietnia 1968.<br>
Droga: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Dzień: 14 → 1+4 = <b>5</b><br>
Karmiczna: 6 + 5 + 6 liter (H-a-l-i-n-a) = 17 → 1+7 = <b>8</b></div>
<p style="margin:2.5mm 0 0"><b>Wpisz swoje:</b></p>
<div class="fila"><div class="casillero"><small>Droga</small><div class="v"></div></div><div class="casillero"><small>Dzień</small><div class="v"></div></div><div class="casillero"><small>Karmiczna</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Krok 2</div><h2>Jak działa twoja spłata</h2>
<img class="fotito" src="{img('52')}">
<p>Rytuał Spłaty Karmicznej ma trzy etapy, zawsze w tej samej kolejności:</p>
<p><b>1. Odnaleźć dług.</b> Test pokazuje jedno wcielenie, to, które dziś ciąży ci najbardziej. Taki dług rzadko przychodzi sam, dlatego w Mapie są wszystkie.</p>
<p><b>2. Zamknąć każdy dług, jeden po drugim.</b> To gest, którego linia mistrza Salima strzeże od pokoleń. Nie ma w nim czarnej magii ani niczego przeciwko twojej wierze.</p>
<p><b>3. Mieć wszystko na papierze.</b> To właśnie ta Mapa: kim jesteś w tamtym życiu, jaki dług zostaje otwarty i jaki gest pomaga go zamknąć.</p>
<div class="caja"><b>Twoja część:</b> przeczytaj spokojnie swój zapis, posłuchaj dziś wieczorem nagrania <i>Ulga Pierwszej Nocy</i> i przez kolejne dni zapisuj swoje znaki (miejsce na nie jest na końcu Mapy).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Dziewięć zapisów</div><h2>Zanim przeczytasz swoją liczbę</h2>
<p>Każda liczba karmiczna kryje jeden zapis: życie, które zostawiło tak silny ślad, że przetrwał czas. W każdym znajdziesz:</p>
<ul class="cobro">
<li><b>Kim jesteś w tamtym życiu:</b> epokę, miejsce i swoją rolę.</li>
<li><b>Imię, które nosisz:</b> trzy możliwości. Zostań przy tej, która coś w tobie porusza, kiedy ją czytasz.</li>
<li><b>Dług, który został otwarty</b>, i <b>ile wcieleń wciąż się w tobie odzywa</b>.</li>
<li><b>Gdzie odzywa się dziś:</b> w pieniądzach, miłości, ciele albo spokoju. Spójrz na dziedzinę, którą zaznaczasz w teście.</li>
<li><b>Kto szedł obok ciebie:</b> ktoś z twojego obecnego życia.</li>
<li><b>Twój znak:</b> chwila, przy której warto się zatrzymać.</li>
</ul>
<div class="caja violeta">Najpierw przeczytaj swój zapis. Potem, jeśli chcesz, zapisy bliskich: w <i>Mapie Więzi Karmicznych</i> pokazuję, jak obliczyć ich liczby.</div>
<p class="small">Epoki i miejsca to sposób, w jaki twoje liczby opisują tamto życie. Nie musisz niczego „pamiętać”. Zwróć uwagę na to, co czujesz dzisiaj.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Liczba karmiczna {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Kim jesteś w tamtym życiu</h3><p>{e(r['quien'])}</p>
<h3>Imię, które nosisz</h3>
<div class="nombres"><div><small>Jeśli jesteś kobietą</small>{e(r['nombres'][0])}</div><div><small>Jeśli jesteś mężczyzną</small>{e(r['nombres'][1])}</div></div>
<h3>Dług, który został otwarty</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Zapis {n}'))
        P.append(pagina(f"""
<div class="kick">Liczba karmiczna {n} · ciąg dalszy</div>
<h3 style="margin-top:0">Gdzie odzywa się dziś</h3><ul class="cobro">{cobro}</ul>
<h3>Kto szedł obok ciebie</h3><p>{e(r['quien_hoy'])}</p>
<h3>Twój znak</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Gest, który zamyka ten dług:</b> {GESTY[n]}</div>
""", f'Zapis {n}'))
    P.append(pagina("""
<div class="kick">Po spłacie</div><h2>Twoja droga, dzień po dniu</h2>
<div class="caja"><h3 style="margin-top:0">Pierwsze noce</h3><p>Słuchasz nagrania i pozwalasz ciału odpocząć. Leżysz i oddychasz spokojniej. Nic więcej nie trzeba.</p>
<h3>Pierwszy tydzień</h3><p>Czytasz swój zapis, najlepiej więcej niż raz. Zaczynasz zauważać to, co się powtarza: te same sytuacje, te same myśli.</p>
<h3>Kolejne tygodnie</h3><p>Robisz gest ze swojego zapisu i prowadzisz dziennik znaków. Wystarczy jedno zdanie dziennie.</p>
<h3>Po trzydziestu dniach</h3><p>Wracasz do pierwszej strony dziennika i porównujesz. Co widzisz dziś inaczej? Co przestało ciążyć?</p></div>
<p class="small">Każdy idzie własnym tempem. To droga w głąb siebie, a nie obietnica pieniędzy ani wydarzeń. Jeśli któregoś dnia nie masz siły, odłóż Mapę i wróć do niej, kiedy zechcesz.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Twój dziennik znaków</div><h2>Zapisz, co się dzieje</h2>
<p class="small">Data i to, co się wydarzyło. Nawet jeśli wygląda na przypadek.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Na zakończenie</div><h2>Co powiedział mi mistrz Salim</h2>
<p>Tej nocy, kiedy zamknął się mój własny dług, mistrz Salim powiedział mi coś, czego nigdy nie zapomnę:</p>
<p class="senal">„To, co zabiera komornik, nie odbiera ci wartości. Twoja wartość zawsze tu była. Była tylko zasłonięta”.</p>
<p style="margin-top:3mm">Życia nie zmienia kartka papieru. Zmienia się ono wtedy, kiedy patrzysz na swoją historię inaczej i przestajesz dźwigać to, co można odłożyć.</p>
<p>Zachowaj tę Mapę. Wracaj do niej, kiedy masz wątpliwości.</p>
<div class="firma">Z serdecznością, Elias</div>
<div class="caja" style="margin-top:6mm"><b>Gwarancja jak uścisk dłoni.</b> Jeśli w ciągu 30 dni poczujesz, że to nie dla ciebie, odpowiedz na e-mail z potwierdzeniem zakupu, a zwrócimy ci każdy grosz. Bez pytań. Trzy prezenty i tak zostają u ciebie.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTY = {
1: "w tym tygodniu oddaj komuś jedną sprawę, którą zawsze załatwiasz po swojemu, i pozwól, żeby zrobił ją na swój sposób.",
2: "powiedz jednej osobie, spokojnie i jednym zdaniem, to, co zwykle przemilczasz.",
3: "zrób coś, co wychodzi spod twojej ręki, i podpisz to swoim imieniem. Pokaż jednej osobie.",
4: "przez jeden dzień nie bierz na siebie cudzych spraw. Na każdą prośbę odpowiedz: „zastanowię się i dam ci znać”.",
5: "zadzwoń do kogoś, kto kiedyś na ciebie czekał. Bez powodu. Tylko po to, żeby zapytać, co słychać.",
6: "poproś kogoś o jedną drobną rzecz dla siebie i przyjmij ją bez tłumaczenia się.",
7: "podziel się z kimś czymś, co wiesz i co może mu się przydać, nawet jeśli nikt o to nie pyta.",
8: "odpuść jeden mały rachunek: przysługę, żal albo rację w dawnym sporze. Zapisz, jak się z tym czujesz.",
9: "pożegnaj się z czymś, co skończyło się bez słowa: napisz list, którego nie musisz wysyłać.",
}

TIPOS = {
 'Lustro': ("Nosicie tę samą liczbę: jedno widzi się w drugim. Dlatego rozumiecie się bez słów… i dlatego iskrzy, choć nie wiadomo dlaczego.", "Długiem lustra jest duma: nikt nie chce ustąpić pierwszy.", "Ustąp raz, w drobnej sprawie, i nie proś o nic w zamian."),
 'Dopełnienie': ("Wasze liczby dają razem dziesięć: dopełniacie się. To, czego brakuje jednej osobie, wnosi druga.", "Długiem dopełnienia jest zależność: jedno dźwiga to, czego nie robi drugie.", "Niech każde z was weźmie z powrotem swoją część, nawet jeśli na początku jest trudno."),
 'Towarzysze drogi': ("Wasze liczby sąsiadują ze sobą: w innym życiu idziecie ramię w ramię, w tym samym fachu albo w tej samej rodzinie.", "Długiem towarzyszy drogi jest rywalizacja: kto zaszedł dalej, kto zrobił więcej.", "Powiedz tej osobie na głos jedną rzecz, która dobrze jej wychodzi."),
 'Dług opieki': ("W poprzednim wcieleniu jedno z was opiekuje się drugim i oddaje wszystko. Dlatego dziś jest między wami czułość, ale bywa też żal.", "Długiem opieki jest wyrzut: „po tym wszystkim, co dla ciebie zrobiłam”.", "Podziękuj za to, co masz od tej osoby, i odpuść to, co od ciebie dostała. Co dane, to dane."),
 'Mistrz i uczeń': ("Jedno z was ma czegoś nauczyć drugie. Nie zawsze uczy starsze: czasem mistrzem jest to młodsze.", "Długiem mistrza i ucznia jest dystans: jedno czuje, że drugie nie słucha.", "Zapytaj tę osobę, czego nauczyła się od ciebie, i powiedz, czego ty uczysz się od niej."),
}
def tipo(a, b):
    if a == b: return 'Lustro'
    if a + b == 10: return 'Dopełnienie'
    if abs(a - b) == 1: return 'Towarzysze drogi'
    if (a + b) % 3 == 0: return 'Dług opieki'
    return 'Mistrz i uczeń'
ABREV = {'Lustro': 'L', 'Dopełnienie': 'D', 'Towarzysze drogi': 'T', 'Dług opieki': 'O', 'Mistrz i uczeń': 'M'}
VINCULOS = 'Mapa Więzi Karmicznych'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Prezent 2', 'Mapa Więzi<br><i>Karmicznych</i>', 'Kto z twojej rodziny niesie razem z tobą stary dług')]
    P.append(pagina("""
<div class="kick">Po co ten prezent</div><h2>Kiedy dług dotyka też innych</h2>
<p>Czasem stary dług nie zostaje przy jednej osobie: <b>dotyka też tych, którzy są blisko</b>. Są w rodzinie ludzie, którzy niosą go razem z tobą, i stąd bierze się ten dystans, to napięcie albo smutek, którego nikt nie umie wytłumaczyć.</p>
<p>Pomyśl o Monice, o której mówię w nagraniu. To tylko przykład, ale może znasz kogoś takiego: syn od prawie dwóch lat do niej nie zagląda. W takich liczbach najcięższy bywa dług wobec najbliższych. Wtedy zaczyna się właśnie od niego.</p>
<p>Z tą Mapą zobaczysz, osoba po osobie, <b>jaka więź karmiczna was łączy</b>, jaki dług najczęściej zostaje między wami otwarty i <b>jaki jeden gest może go poluzować</b>.</p>
<div class="caja violeta"><b>Czego potrzebujesz:</b> swojej liczby karmicznej (masz ją w Mapie Poprzednich Wcieleń) oraz daty urodzenia i imienia drugiej osoby.</div>
""", F))
    P.append(pagina("""
<div class="kick">Krok 1</div><h2>Oblicz liczbę drugiej osoby</h2>
<p>Dokładnie tak samo jak swoją:</p>
<p><b>Droga:</b> wszystkie cyfry daty urodzenia, sprowadzone do jednej.<br><b>Dzień:</b> dzień urodzenia, sprowadzony do jednej cyfry.<br><b>Karmiczna:</b> droga + dzień + liczba liter imienia, sprowadzona do jednej cyfry.</p>
<div class="caja"><b>Przykład:</b> Łukasz, urodzony 2 września 1991.<br>Droga: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Dzień: <b>2</b> · Karmiczna: 4 + 2 + 6 liter = 12 → <b>3</b></div>
<p>Wpisz tu osoby, które są dla ciebie najważniejsze:</p>
<table><tr><th>Osoba</th><th>Liczba karmiczna</th><th>Więź</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Krok 2</div><h2>Znajdź waszą więź w tabeli</h2>
<p>Znajdź swoją liczbę w lewej kolumnie, a liczbę drugiej osoby w górnym wierszu. Litera wskaże więź, która was łączy.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>L</b> Lustro · <b>D</b> Dopełnienie · <b>T</b> Towarzysze drogi · <b>O</b> Dług opieki · <b>M</b> Mistrz i uczeń</p>
<div class="caja">Nie ma „złej” więzi. Każda wnosi coś pięknego i każda może mieć swój dług. Wiedzieć, jaki to dług, to połowa pracy. Druga połowa to gest, który znajdziesz przy każdej więzi.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Więź · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Co was łączy</h3><p>{e(que)}</p>
<h3>Dług, który często zostaje otwarty</h3><p>{e(cuenta)}</p>
<h3>Gest, który go luzuje</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Na co zwrócić uwagę:</b> czy rozmawia się wam trochę dłużej, czy tematy, które zawsze kończyły się kłótnią, dają się spokojnie poruszyć i jak ty czujesz się po takiej rozmowie.</div>
<h3>Moje notatki</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Dla każdej więzi</div><h2>List, którego nie wysyłasz</h2>
<p>Kiedy coś między wami utknęło i nie wiesz, od czego zacząć, zacznij od tego.</p>
<p><b>1.</b> W spokojny wieczór napisz do tej osoby list, ręcznie i bez upiększania: co cię boli, za czym tęsknisz, czego nigdy nie udało się powiedzieć.</p>
<p><b>2.</b> Na końcu napisz: <em>„To, co zostało między nami otwarte, w tym życiu albo w innym, dziś pozwalam zamknąć”.</em></p>
<p><b>3.</b> Nie wysyłaj go. Złóż na trzy i schowaj w kopercie na siedem dni.</p>
<p><b>4.</b> Siódmego dnia przeczytaj go jeszcze raz. Jeśli jest w nim coś, co naprawdę chcesz powiedzieć, powiedz to własnymi słowami. Jeśli nie, podrzyj go.</p>
<div class="caja violeta">Nie mamy wpływu na to, co zrobi druga osoba. Mamy wpływ na to, z czym idziemy do tej rozmowy. Często to wystarcza, żeby zadzwonić.</div>
<p class="small" style="margin-top:4mm">Jeśli relacja cię krzywdzi, nie musisz jej naprawiać. Twoje bezpieczeństwo jest najważniejsze. {LEGAL}</p>
""", F))
    portada(f'Prezent 2 - {VINCULOS}', P[0]); a_pdf('wiezi.html', f'Prezent 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Styczeń', 'Luty', 'Marzec', 'Kwiecień', 'Maj', 'Czerwiec', 'Lipiec', 'Sierpień', 'Wrzesień', 'Październik', 'Listopad', 'Grudzień']
ANIO = 2027
def numero_del_dia(d): return red(sum(int(c) for c in d.strftime('%Y%m%d')))
def _dias(k):
    out = {m: [] for m in range(1, 13)}; d = datetime.date(ANIO, 1, 1)
    while d.year == ANIO:
        if numero_del_dia(d) == k: out[d.month].append(d.day)
        d += datetime.timedelta(days=1)
    return out
def dias_fuerza(n): return _dias(n)
def dias_cierre(n): return _dias(n - 1 if n > 1 else 9)
QUE_HACER = {1: "zaczynać coś nowego, przedstawić pomysł, zrobić pierwszy krok", 2: "negocjować, prosić, godzić się z kimś",
             3: "pokazać, co robisz, i zabierać głos", 4: "porządkować domowe rachunki i papiery",
             5: "ruszyć w drogę, zmienić kierunek, odważyć się", 6: "rodzina i dom: zadbać o innych i pozwolić zadbać o siebie",
             7: "uczyć się, decydować z jasną głową, prosić o radę", 8: "upomnieć się o swoje i zamykać sprawy pieniężne",
             9: "zamykać etapy, żegnać to, co już minęło, wybaczać"}
CALENDARIO = 'Kalendarz Twoich Najsilniejszych Dni'

def calendario_():
    F = f'Kalendarz {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Prezent 3 · {ANIO}', 'Kalendarz<br><i>Twoich<br>Najsilniejszych<br>Dni</i>', 'Cały rok, obliczony z twojej liczby')]
    P.append(pagina(f"""
<div class="kick">Jak z niego korzystać</div><h2>Nie wszystkie dni są takie same</h2>
<p>Są w miesiącu dni, które według numerologii sprzyjają ci bardziej niż inne. To te, w których <b>liczba dnia jest taka sama jak twoja liczba karmiczna</b>.</p>
<p>W tym kalendarzu masz na cały rok {ANIO}:</p>
<div class="caja"><p><b>✦ Twoje najsilniejsze dni.</b> Na to, co ważne: prosić, zaczynać, decydować.</p>
<p style="margin:0"><b>○ Twoje dni zamykania.</b> Na odpuszczanie: kończyć zaległe sprawy, wybaczać, żegnać to, co już minęło.</p></div>
<h3>Jak obliczyć liczbę dnia</h3>
<p>Dodaj wszystkie cyfry daty i sprowadź do jednej. Na przykład 15 marca {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Przejdź do strony swojej liczby karmicznej (masz ją w Mapie Poprzednich Wcieleń) i zaznacz swoje dni w zwykłym kalendarzu. Nie musisz niczego przewracać do góry nogami: po prostu zostaw na te dni to, na czym ci zależy.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Liczba karmiczna {n} · {ANIO}</div><h2>Twoje najsilniejsze dni</h2>
<p class="small" style="max-width:92mm">Dobry czas na to, by: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Miesiąc</th><th>✦ Najsilniejsze</th><th style="width:30%">○ Zamykania</th></tr>{filas}</table>
""", f'{F} · liczba {n}'))
    P.append(pagina(f"""
<div class="kick">Rada od Eliasa</div><h2>Jak dobrze wykorzystać swój dzień</h2>
<p><b>Wieczorem dzień wcześniej:</b> zapisz na kartce jedną rzecz, którą chcesz ruszyć z miejsca.</p>
<p><b>Tego dnia:</b> zadzwoń, napisz, poproś. Zrób to, co odkładasz od dawna.</p>
<p><b>Wieczorem:</b> zapisz w dzienniku znaków, co się wydarzyło, nawet jeśli to drobiazg.</p>
<div class="caja">W dni zamykania niczego nie zaczynaj. Wykorzystaj je, żeby skończyć: oddać coś pożyczonego, załatwić zaległą sprawę, przeprosić albo wybaczyć.</div>
<p>A jeśli coś pilnego wypada w zwykły dzień? Zrób to. Kalendarz ma ci pomagać, a nie zatrzymywać cię w miejscu.</p>
<p class="small" style="margin-top:4mm">Decyzji o zdrowiu i pieniądzach nie odkładaj ze względu na kalendarz. {LEGAL}</p>
""", F))
    portada(f'Prezent 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('kalendarz.html', f'Prezent 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_()
