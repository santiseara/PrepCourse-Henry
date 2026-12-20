# Builds the 3 Past Lives ebooks (HTML -> A5 PDF with headless Chrome). Slovak (sk-SK) version, same design as the PT/DE/PL ones.
# Usage: python3 build_sk.py   ->  ~/Desktop/Vidas Pasadas/eslovaco/producto/*.pdf  (+ "tapa - <name>.jpg" covers)
import os, re, base64, subprocess, datetime, calendar, html, io
from PIL import Image
from contenido_mapa_sk import REGISTROS

AQUI = os.path.dirname(os.path.abspath(__file__))
OFERTA = os.path.expanduser('~/Desktop/Vidas Pasadas')
BROLL = f'{OFERTA}/.taller/vsl/broll'
SALIDA = f'{OFERTA}/eslovaco/producto'
TMP = '/private/tmp/claude-501/s/850497655323/scratchpad/ebooks_sk'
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
p,li{hyphens:auto}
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
            f'<div class="autor">Eliáš Varga · Numerológ</div></div></section>')

def tipografia(t):
    # Slovak typography: no single-letter preposition/conjunction at line end; keep "15. marca" together
    t = re.sub(r'(?<=[\s>(])([vVkKsSzZoOuUaAiI]) (?=\S)', r'\1&nbsp;', t)
    return re.sub(r'(\d+\.) (?=(januára|februára|marca|apríla|mája|júna|júla|augusta|septembra|októbra|novembra|decembra|storoči[ea])\b)', r'\1&nbsp;', t)

def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="sk"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{CSS}</style></head><body>{tipografia("".join(paginas))}</body></html>'

def a_pdf(nombre_html, nombre_pdf, doc, carpeta=SALIDA):
    h = f'{TMP}/{nombre_html}'; open(h, 'w', encoding='utf-8').write(doc)
    out = f'{carpeta}/{nombre_pdf}'
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                    f'--user-data-dir={TMP}/chrome', f'--print-to-pdf={out}', f'file://{h}'],
                   capture_output=True, check=True)
    print('ok', out, os.path.getsize(out) // 1024, 'KB')
    return out

def portada(nombre, pagina_tapa):
    pdf = a_pdf(f'tapa_{abs(hash(nombre))}.html', f'_tapa_{abs(hash(nombre))}.pdf', documento(nombre, [pagina_tapa]), TMP)
    jpg = f'{SALIDA}/tapa - {nombre}.jpg'
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', '-Z', '1748', pdf, '--out', jpg],
                   capture_output=True, check=True)
    print('ok', jpg)


MAPA = 'Mapa minulých životov'
LEGAL = 'Tento obsah má duchovnú a zábavnú povahu a slúži na osobné zamyslenie. Nenahrádza lekárske, psychologické, právne ani finančné poradenstvo.'

def mapa():
    P = [tapa('03', 'Tvoj karmický záznam', 'Mapa<br><i>minulých<br>životov</i>', 'Z akého života pochádza tvoj dlh a ako ho uzavrieť')]
    P.append(pagina("""
<div class="kick">Skôr než začneš</div><h2>List pre teba</h2>
<p>Ak držíš túto Mapu v rukách, robíš niečo, čo veľa ľudí odkladá celý život: <b>pozeráš sa zblízka na to, čo sa opakuje</b>.</p>
<p>Roky dávaš všetko, pracuješ, šetríš, staráš sa o druhých. A predsa je tu vždy niečo, čo si odnesie to, čo malo prísť k tebe. Nie je to nedostatkom snahy. V karmickej numerológii tomu hovoríme starý dlh: niečo, čo zostalo otvorené v inom živote a ozýva sa v tom súčasnom.</p>
<p>Na týchto stránkach zistíš, čo skrývajú tvoje čísla: <b>kým si v tom živote</b>, <b>aké nesieš meno</b>, <b>koľko životov sa v tebe ešte ozýva</b> a ktorý zanechal najťažší dlh, <b>kto z tvojho dnešného života už kráčal po tvojom boku</b> a tiež tvoje <b>znamenie</b>.</p>
<p>Čítaj pomaly, najlepšie v pokojnej chvíli, s niečím teplým na pitie. Niektoré veci k tebe prehovoria hneď, iné dostanú zmysel až časom.</p>
<p>Nemusíš nič vedieť ani nič opakovať. Tvojou úlohou je čítať a zapisovať si svoje znamenia.</p>
<div class="firma">Eliáš Varga</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Mapa je súčasťou Rituálu karmického vyrovnania. Spolu s ňou dostávaš tri darčeky: <i>Úľavu prvej noci</i> (audio), <i>Mapu karmických pút</i> a <i>Kalendár tvojich najsilnejších dní</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Krok 1</div><h2>Nájdi svoje tri čísla</h2>
<p>Vychádzajú z tvojho dátumu narodenia a z tvojho mena, teda z tých istých údajov, ktoré si zadala v teste:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Číslo tvojej cesty</h3>
<p>Spočítaj <b>všetky číslice</b> svojho dátumu narodenia. Ak vyjde viac ako 9, sčítavaj ďalej, kým nezostane jediná číslica.</p>
<h3>2 · Číslo tvojho dňa</h3>
<p>Vezmi len <b>deň</b>, keď si sa narodila, a urob to isté (23 dá 2 + 3 = 5).</p>
<h3>3 · Tvoje karmické číslo</h3>
<p>Spočítaj číslo cesty, číslo dňa a <b>počet písmen svojho mena</b> (tak, ako si ho napísala v teste, aj s medzerami) a všetko zredukuj na jednu číslicu. <b>Je to číslo, ktoré bolo v teste ešte zamknuté.</b></p></div>
<div class="caja violeta"><b>Príklad:</b> Mária, narodená 14. apríla 1968.<br>
Cesta: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Deň: 14 → 1+4 = <b>5</b><br>
Karmické: 6 + 5 + 5 písmen (M-á-r-i-a) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Zapíš si tie svoje:</b></p>
<div class="fila"><div class="casillero"><small>Cesta</small><div class="v"></div></div><div class="casillero"><small>Deň</small><div class="v"></div></div><div class="casillero"><small>Karmické</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Krok 2</div><h2>Ako funguje tvoje vyrovnanie</h2>
<img class="fotito" src="{img('52')}">
<p>Rituál karmického vyrovnania má tri kroky, vždy v rovnakom poradí:</p>
<p><b>1. Nájsť dlh.</b> Test ukazuje jeden život, ten, ktorý na tebe dnes leží najviac. Taký dlh však málokedy prichádza sám, a preto Mapa obsahuje všetky.</p>
<p><b>2. Uzavrieť každý dlh, jeden po druhom.</b> Je to úkon, ktorý rod Majstra Salima uchováva po generácie. Nie je v tom žiadna čierna mágia ani nič proti tvojej viere.</p>
<p><b>3. Mať všetko čierne na bielom.</b> Presne to je táto Mapa: kým si v tom živote, aký dlh zostal otvorený a aké gesto ho pomáha uzavrieť.</p>
<div class="caja"><b>Tvoj diel:</b> v pokoji si prečítaj svoj záznam, dnes večer si vypočuj audio <i>Úľava prvej noci</i> a v ďalších dňoch si zapisuj svoje znamenia (miesto na to nájdeš na konci Mapy).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Deväť záznamov</div><h2>Skôr než si prečítaš svoje číslo</h2>
<p>Každé karmické číslo nesie jeden záznam: život, ktorý zanechal takú hlbokú stopu, že prešla časom. V každom nájdeš:</p>
<ul class="cobro">
<li><b>Kým si v tom živote:</b> dobu, miesto a svoju úlohu.</li>
<li><b>Meno, ktoré nesieš:</b> tri možnosti. Nechaj si to, ktoré sa ťa pri čítaní dotkne vnútri.</li>
<li><b>Dlh, ktorý zostal otvorený</b>, a <b>koľko životov sa v tebe ešte ozýva</b>.</li>
<li><b>Kde sa ozýva dnes:</b> v peniazoch, v láske, v zdraví alebo v pokoji. Všimni si oblasť, ktorú si zvolila v teste.</li>
<li><b>Kto kráčal po tvojom boku:</b> niekto z tvojho dnešného života.</li>
<li><b>Tvoje znamenie:</b> chvíľa, keď sa oplatí zastaviť.</li>
</ul>
<div class="caja violeta">Najskôr si prečítaj svoj vlastný záznam. Potom, ak chceš, aj záznamy ľudí, ktorých máš rada: v <i>Mape karmických pút</i> ti ukážem, ako vypočítať ich čísla.</div>
<p class="small">Doby a miesta sú spôsob, akým tvoje čísla opisujú ten život. Nemusíš si na nič „spomínať“. Všímaj si, čo cítiš dnes.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmické číslo {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Kým si v tom živote</h3><p>{e(r['quien'])}</p>
<h3>Meno, ktoré nesieš</h3>
<div class="nombres"><div><small>Ak si žena</small>{e(r['nombres'][0])}</div><div><small>Ak si muž</small>{e(r['nombres'][1])}</div></div>
<h3>Dlh, ktorý zostal otvorený</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Záznam {n}'))
        P.append(pagina(f"""
<div class="kick">Karmické číslo {n} · pokračovanie</div>
<h3 style="margin-top:0">Kde sa ozýva dnes</h3><ul class="cobro">{cobro}</ul>
<h3>Kto kráčal po tvojom boku</h3><p>{e(r['quien_hoy'])}</p>
<h3>Tvoje znamenie</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Gesto, ktoré tento dlh uzavrie:</b> {GESTOS[n]}</div>
""", f'Záznam {n}'))
    P.append(pagina("""
<div class="kick">Po vyrovnaní</div><h2>Tvoja cesta, deň po dni</h2>
<div class="caja"><h3 style="margin-top:0">Prvé noci</h3><p>Vypočuješ si audio a necháš telo odpočinúť. Ľahneš si a dýchaš pokojnejšie. Viac netreba.</p>
<h3>Prvý týždeň</h3><p>Čítaš svoj záznam, najlepšie viackrát. Začneš si všímať, čo sa opakuje: rovnaké situácie, rovnaké myšlienky.</p>
<h3>Ďalšie týždne</h3><p>Urobíš gesto zo svojho záznamu a vedieš si denník znamení. Stačí jedna veta denne.</p>
<h3>Po tridsiatich dňoch</h3><p>Vrátiš sa na prvú stránku denníka a porovnáš. Čo dnes vidíš inak? Čo už na tebe neleží?</p></div>
<p class="small">Každý ide svojím tempom. Je to cesta k sebe, nie sľub peňazí ani udalostí. Keď ti niekedy dôjdu sily, odlož Mapu a vráť sa k nej, kedy budeš chcieť.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Tvoj denník znamení</div><h2>Zapíš si, čo sa deje</h2>
<p class="small">Dátum a čo sa stalo. Aj keď to vyzerá ako náhoda.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Na záver</div><h2>Čo mi povedal Majster Salim</h2>
<p>V tú noc, keď sa uzavrel môj vlastný dlh, mi Majster Salim povedal niečo, na čo nikdy nezabudnem:</p>
<p class="senal">„To, čo vymáhač berie, ti neberie tvoju hodnotu. Tvoja hodnota tu bola vždy. Len bola zakrytá.“</p>
<p style="margin-top:3mm">List papiera život nezmení. Život sa mení, keď sa na svoj príbeh pozrieš inak a prestaneš nosiť to, čo môžeš odložiť.</p>
<p>Túto Mapu si schovaj. Vráť sa k nej vždy, keď zapochybuješ.</p>
<div class="firma">S láskou, Eliáš</div>
<div class="caja" style="margin-top:6mm"><b>Záruka ako podanie ruky.</b> Ak kedykoľvek do 30 dní pocítiš, že to pre teba nie je, odpovedz na e-mail s potvrdením nákupu a vrátime ti každý cent. Bez otázok. Tri darčeky si necháš tak či tak.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Tento týždeň odovzdaj niekomu úlohu, ktorú robíš vždy ty, a nechaj ho, nech ju urobí po svojom.",
2: "Povedz jednému človeku, pokojne a jedinou vetou, to, čo zvyčajne zamlčíš.",
3: "Vyrob niečo vlastnými rukami a podpíš to svojím menom. Ukáž to jednému človeku.",
4: "Jeden deň nenos cudzie starosti. Na každú prosbu odpovedz: „Premyslím si to a potom ti dám vedieť.“",
5: "Zavolaj niekomu, kto na teba kedysi čakal. Bez dôvodu. Len sa opýtaj, ako sa má.",
6: "Popros niekoho o maličkosť pre seba a prijmi ju bez toho, aby si sa ospravedlňovala.",
7: "Podeľ sa o niečo, čo vieš a čo môže byť niekomu užitočné, aj keď sa ťa nikto nepýta.",
8: "Pusť jeden malý dlh: láskavosť, starú krivdu alebo pravdu v starej hádke. Napíš si, ako sa s tým cítiš.",
9: "Rozlúč sa s niečím, čo sa skončilo bez slova: napíš list, ktorý nemusíš odoslať.",
}

TIPOS = {
 'Zrkadlo': ("Máte rovnaké číslo: jeden sa vidí v druhom. Preto si rozumiete bez slov… a preto to medzi vami občas iskrí a nikto nevie prečo.", "Dlhom zrkadla je pýcha: nikto nechce ustúpiť ako prvý.", "Raz ustúp, v niečom malom, a nič za to nežiadaj."),
 'Doplnenie': ("Vaše čísla dávajú dokopy desať: dopĺňate sa. Čo chýba jednému, prináša druhý.", "Dlhom doplnenia je závislosť: jeden nesie to, čo druhý nerobí.", "Každý si vezme späť svoj vlastný diel, aj keď to spočiatku stojí námahu."),
 'Spolupútnici': ("Vaše čísla ležia vedľa seba: v inom živote idete spolu, v tom istom remesle alebo v tej istej rodine.", "Dlhom spolupútnikov je súperenie: kto došiel ďalej, kto urobil viac.", "Povedz tomu človeku nahlas jednu vec, ktorú robí dobre."),
 'Puto starostlivosti': ("V minulom živote sa jeden z vás stará o druhého a dáva mu všetko. Preto je dnes medzi vami neha, ale niekedy aj zatrpknutosť.", "Dlhom starostlivosti sú výčitky: „Po tom všetkom, čo som pre teba urobila.“", "Poďakuj za to, čo si od toho človeka dostala, a pusť to, čo dostal on od teba. Čo bolo dané, je dané."),
 'Majster a žiak': ("Jeden z vás má toho druhého niečo naučiť. Nemusí to byť ten starší: niekedy je majstrom ten mladší.", "Dlhom majstra a žiaka je odstup: jeden má pocit, že ho druhý nepočúva.", "Opýtaj sa toho človeka, čo sa naučil od teba, a povedz mu, čo sa učíš ty od neho."),
}
def tipo(a, b):
    if a == b: return 'Zrkadlo'
    if a + b == 10: return 'Doplnenie'
    if abs(a - b) == 1: return 'Spolupútnici'
    if (a + b) % 3 == 0: return 'Puto starostlivosti'
    return 'Majster a žiak'
ABREV = {'Zrkadlo': 'Z', 'Doplnenie': 'D', 'Spolupútnici': 'S', 'Puto starostlivosti': 'P', 'Majster a žiak': 'M'}
VINCULOS = 'Mapa karmických pút'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Darček 2', 'Mapa<br><i>karmických<br>pút</i>', 'Kto z tvojej rodiny s tebou nesie starý dlh')]
    P.append(pagina("""
<div class="kick">Na čo je tento darček</div><h2>Keď sa dlh dotkne aj ostatných</h2>
<p>Niekedy starý dlh nezostane len pri jednom človeku: <b>dotkne sa aj tých, ktorí sú mu blízko</b>. V rodine sú ľudia, ktorí ho nesú s tebou, a odtiaľ pochádza ten odstup, to napätie alebo smútok, ktorý nikto nevie vysvetliť.</p>
<p>Spomeň si na Vieru, o ktorej hovorím vo videu. Je to len príklad, ale možno niekoho takého poznáš: jej syn sa neozval takmer dva roky. Pri takých číslach je ten najťažší často dlh voči najbližším. Takže sa začína práve pri ňom.</p>
<p>S touto Mapou uvidíš, človek po človeku, <b>aké karmické puto vás spája</b>, aký dlh medzi vami najčastejšie zostáva otvorený a <b>aké gesto ho môže zmierniť</b>.</p>
<div class="caja violeta"><b>Čo potrebuješ:</b> svoje karmické číslo (nájdeš ho v Mape minulých životov) a dátum narodenia a meno toho druhého človeka.</div>
""", F))
    P.append(pagina("""
<div class="kick">Krok 1</div><h2>Vypočítaj číslo druhého človeka</h2>
<p>Úplne rovnako ako to svoje:</p>
<p><b>Cesta:</b> všetky číslice dátumu narodenia, zredukované na jednu.<br><b>Deň:</b> deň narodenia, zredukovaný na jednu číslicu.<br><b>Karmické:</b> cesta + deň + počet písmen mena, zredukované na jednu číslicu.</p>
<div class="caja"><b>Príklad:</b> Martin, narodený 2. septembra 1991.<br>Cesta: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Deň: <b>2</b> · Karmické: 4 + 2 + 6 písmen = 12 → <b>3</b></div>
<p>Zapíš si sem ľudí, na ktorých ti najviac záleží:</p>
<table><tr><th>Meno</th><th>Karmické číslo</th><th>Puto</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Krok 2</div><h2>Nájdi vaše puto v tabuľke</h2>
<p>Nájdi svoje číslo v ľavom stĺpci a číslo druhého človeka v hornom riadku. Písmeno ti ukáže, aké puto vás spája.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>Z</b> Zrkadlo · <b>D</b> Doplnenie · <b>S</b> Spolupútnici · <b>P</b> Puto starostlivosti · <b>M</b> Majster a žiak</p>
<div class="caja">Neexistujú „zlé“ putá. Každé prináša niečo krásne a každé môže mať svoj dlh. Vedieť, o aký dlh ide, je polovica cesty. Druhou polovicou je gesto, ktoré nájdeš pri každom pute.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Puto · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Čo vás spája</h3><p>{e(que)}</p>
<h3>Dlh, ktorý zvyčajne zostáva otvorený</h3><p>{e(cuenta)}</p>
<h3>Gesto, ktoré ho zmierni</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Čo si môžeš všimnúť:</b> či sa spolu rozprávate o trochu dlhšie, či sa témy, ktoré sa vždy končili hádkou, už dajú prebrať v pokoji, a ako sa cítiš po takom rozhovore.</div>
<h3>Moje poznámky</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Pre každé puto</div><h2>List, ktorý neodošleš</h2>
<p>Ak je medzi vami niečo zaseknuté a nevieš, kde začať, začni tu.</p>
<p><b>1.</b> V jeden pokojný večer napíš tomu človeku list, rukou a bez prikrášľovania: čo ťa bolí, čo ti chýba, čo sa nikdy nedalo povedať.</p>
<p><b>2.</b> Na koniec napíš: <em>„Čo medzi nami zostalo otvorené, v tomto živote alebo v inom, sa dnes môže uzavrieť.“</em></p>
<p><b>3.</b> Neodosielaj ho. Prelož ho trikrát a na sedem dní ho schovaj do obálky.</p>
<p><b>4.</b> Na siedmy deň si ho prečítaj znova. Ak je v ňom niečo, čo naozaj chceš povedať, povedz to svojimi slovami. Ak nie, roztrhni ho.</p>
<div class="caja violeta">Nemáme v rukách, čo urobí ten druhý. Máme v rukách, s akým postojom do rozhovoru vstúpime. Často to stačí na to, aby sme vzali telefón do ruky.</div>
<p class="small" style="margin-top:4mm">Ak ti nejaký vzťah ubližuje, nemusíš ho naprávať. Tvoje bezpečie je na prvom mieste. {LEGAL}</p>
""", F))
    portada(f'Darček 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Darček 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Január', 'Február', 'Marec', 'Apríl', 'Máj', 'Jún', 'Júl', 'August', 'September', 'Október', 'November', 'December']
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
QUE_HACER = {1: "začať niečo nové, predložiť nápad, urobiť prvý krok", 2: "vyjednávať, o niečo požiadať, zmieriť sa s niekým",
             3: "ukázať, čo robíš, a ujať sa slova", 4: "dať do poriadku domáce účty a papiere",
             5: "vyraziť, zmeniť smer, riskovať", 6: "rodina a domov: starať sa o druhých a nechať sa opatrovať",
             7: "učiť sa, rozhodovať s chladnou hlavou, požiadať o radu", 8: "vypýtať si svoj podiel a uzavrieť peňažné záležitosti",
             9: "uzatvárať etapy, lúčiť sa s minulosťou, odpúšťať"}
CALENDARIO = 'Kalendár tvojich najsilnejších dní'

def calendario_():
    F = f'Kalendár {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Darček 3 · {ANIO}', 'Kalendár<br><i>tvojich<br>najsilnejších<br>dní</i>', 'Celý rok, vypočítaný podľa tvojho čísla')]
    P.append(pagina(f"""
<div class="kick">Ako ho používať</div><h2>Nie všetky dni sú rovnaké</h2>
<p>V každom mesiaci sú dni, ktoré ti podľa numerológie prajú viac ako iné. Sú to tie, keď <b>sa číslo dňa rovná tvojmu karmickému číslu</b>.</p>
<p>V tomto kalendári nájdeš na celý rok {ANIO}:</p>
<div class="caja"><p><b>✦ Svoje najsilnejšie dni.</b> Na to dôležité: požiadať, začať, rozhodnúť.</p>
<p style="margin:0"><b>○ Svoje dni uzatvárania.</b> Na púšťanie: dokončiť, čo zostalo nevybavené, odpustiť, rozlúčiť sa s minulosťou.</p></div>
<h3>Ako vypočítať číslo dňa</h3>
<p>Spočítaj všetky číslice dátumu a zredukuj ich na jednu. Napríklad 15. marca {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Nalistuj stránku svojho karmického čísla (nájdeš ho v Mape minulých životov) a vyznač si svoje dni v bežnom kalendári. Nemusíš nič obracať hore nohami: jednoducho si na tie dni nechaj to, na čom ti najviac záleží.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmické číslo {n} · {ANIO}</div><h2>Tvoje najsilnejšie dni</h2>
<p class="small" style="max-width:92mm">Dobrý čas na toto: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Mesiac</th><th>✦ Silné dni</th><th style="width:30%">○ Uzatváranie</th></tr>{filas}</table>
""", f'{F} · Číslo {n}'))
    P.append(pagina(f"""
<div class="kick">Rada od Eliáša</div><h2>Ako svoj deň dobre využiť</h2>
<p><b>Večer predtým:</b> napíš si na papier jednu vec, ktorú chceš rozhýbať.</p>
<p><b>V ten deň:</b> zavolaj, napíš, popros. Urob to, čo už dlho odkladáš.</p>
<p><b>Večer:</b> zapíš si do denníka znamení, čo sa stalo, aj keby to bola maličkosť.</p>
<div class="caja">V dňoch uzatvárania nezačínaj nič nové. Využi ich na dokončovanie: vrátiť, čo si si požičala, vybaviť, čo zostalo nevybavené, poprosiť o odpustenie alebo odpustiť.</div>
<p>A čo ak niečo naliehavé pripadne na obyčajný deň? Tak to urob. Kalendár ti má pomáhať, nie ťa brzdiť.</p>
<p class="small" style="margin-top:4mm">Neodkladaj kvôli kalendáru rozhodnutia o zdraví ani o peniazoch. {LEGAL}</p>
""", F))
    portada(f'Darček 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Darček 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Darček 1 - Úľava prvej noci', tapa('47', 'Darček 1 · Audio cesta so sprievodcom', 'Úľava<br><i>prvej noci</i>', 'Desať minút, aby si odložila dlh a zaspala'))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_(); presente1()
