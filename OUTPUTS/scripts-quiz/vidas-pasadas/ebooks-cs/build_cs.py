# Builds the 3 Past Lives ebooks (HTML -> A5 PDF with headless Chrome). Czech (cs-CZ) version, same design as the PT/DE/PL ones.
# Usage: python3 build_cs.py   ->  ~/Desktop/Vidas Pasadas/checo/producto/*.pdf  (+ "tapa - <name>.jpg" covers)
import os, re, base64, subprocess, datetime, calendar, html, io
from PIL import Image
from contenido_mapa_cs import REGISTROS

AQUI = os.path.dirname(os.path.abspath(__file__))
OFERTA = os.path.expanduser('~/Desktop/Vidas Pasadas')
BROLL = f'{OFERTA}/.taller/vsl/broll'
SALIDA = f'{OFERTA}/checo/producto'
TMP = '/private/tmp/claude-501/s/085022201984/scratchpad/ebooks_cs'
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
            f'<div class="autor">Elias Varela · Numerolog</div></div></section>')

def tipografia(t):
    # Czech typography: no single-letter preposition/conjunction at line end; keep "15. března" together
    t = re.sub(r'(?<=[\s>(])([vVkKsSzZoOuUaAiI]) (?=\S)', r'\1&nbsp;', t)
    return re.sub(r'(\d+\.) (?=(ledna|února|března|dubna|května|června|července|srpna|září|října|listopadu|prosince|století)\b)', r'\1&nbsp;', t)

def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{CSS}</style></head><body>{tipografia("".join(paginas))}</body></html>'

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


MAPA = 'Mapa minulých životů'
LEGAL = 'Tento obsah má duchovní a zábavní povahu a slouží k osobnímu zamyšlení. Nenahrazuje lékařské, psychologické, právní ani finanční poradenství.'

def mapa():
    P = [tapa('03', 'Tvůj karmický záznam', 'Mapa<br><i>minulých<br>životů</i>', 'Z jakého života pochází tvůj dluh a jak ho uzavřít')]
    P.append(pagina("""
<div class="kick">Než začneš</div><h2>Dopis pro tebe</h2>
<p>Pokud držíš tuhle Mapu v rukou, děláš něco, co spousta lidí odkládá celý život: <b>díváš se zblízka na to, co se opakuje</b>.</p>
<p>Léta dáváš všechno, pracuješ, šetříš, staráš se o druhé. A přesto je tu vždycky něco, co si odnese to, co mělo přijít k tobě. Není to nedostatkem snahy. V karmické numerologii tomu říkáme starý dluh: něco, co zůstalo otevřené v jiném životě a ozývá se v tom současném.</p>
<p>Na těchto stránkách zjistíš, co skrývají tvá čísla: <b>kým jsi v tom životě</b>, <b>jaké neseš jméno</b>, <b>kolik životů se v tobě ještě ozývá</b> a který zanechal nejtěžší dluh, <b>kdo z tvého dnešního života už kráčel po tvém boku</b> a také tvé <b>znamení</b>.</p>
<p>Čti pomalu, nejlépe v klidné chvíli, s něčím teplým na pití. Některé věci k tobě promluví hned, jiné dostanou smysl až časem.</p>
<p>Nemusíš nic umět ani nic opakovat. Tvým úkolem je číst a zapisovat si svá znamení.</p>
<div class="firma">Elias Varela</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Mapa je součástí Rituálu karmického vyrovnání. Spolu s ní dostáváš tři dárky: <i>Úlevu první noci</i> (audio), <i>Mapu karmických pout</i> a <i>Kalendář tvých nejsilnějších dní</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Krok 1</div><h2>Najdi svá tři čísla</h2>
<p>Vycházejí z tvého data narození a z tvého jména, tedy ze stejných údajů, které jsi zadala v testu:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Číslo tvé cesty</h3>
<p>Sečti <b>všechny číslice</b> svého data narození. Pokud vyjde víc než 9, sčítej dál, dokud nezůstane jediná číslice.</p>
<h3>2 · Číslo tvého dne</h3>
<p>Vezmi jen <b>den</b>, kdy ses narodila, a udělej totéž (23 dá 2 + 3 = 5).</p>
<h3>3 · Tvé karmické číslo</h3>
<p>Sečti číslo cesty, číslo dne a <b>počet písmen svého jména</b> (tak, jak jsi ho napsala v testu, i s mezerami) a vše zredukuj na jednu číslici. <b>Je to číslo, které bylo v testu ještě zamčené.</b></p></div>
<div class="caja violeta"><b>Příklad:</b> Marie, narozená 14. dubna 1968.<br>
Cesta: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Den: 14 → 1+4 = <b>5</b><br>
Karmické: 6 + 5 + 5 písmen (M-a-r-i-e) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Zapiš si ta svá:</b></p>
<div class="fila"><div class="casillero"><small>Cesta</small><div class="v"></div></div><div class="casillero"><small>Den</small><div class="v"></div></div><div class="casillero"><small>Karmické</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Krok 2</div><h2>Jak funguje tvé vyrovnání</h2>
<img class="fotito" src="{img('52')}">
<p>Rituál karmického vyrovnání má tři kroky, vždy ve stejném pořadí:</p>
<p><b>1. Najít dluh.</b> Test ukazuje jeden život, ten, který na tobě dnes leží nejvíc. Takový dluh ale málokdy přichází sám, a proto Mapa obsahuje všechny.</p>
<p><b>2. Uzavřít každý dluh, jeden po druhém.</b> Je to úkon, který rod Mistra Salima uchovává po generace. Není v tom žádná černá magie ani nic proti tvé víře.</p>
<p><b>3. Mít všechno černé na bílém.</b> Přesně to je tahle Mapa: kým jsi v tom životě, jaký dluh zůstal otevřený a jaké gesto ho pomáhá uzavřít.</p>
<div class="caja"><b>Tvůj díl:</b> v klidu si přečti svůj záznam, dnes večer si poslechni audio <i>Úleva první noci</i> a v dalších dnech si zapisuj svá znamení (místo na to najdeš na konci Mapy).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Devět záznamů</div><h2>Než si přečteš své číslo</h2>
<p>Každé karmické číslo nese jeden záznam: život, který zanechal tak hlubokou stopu, že prošla časem. V každém najdeš:</p>
<ul class="cobro">
<li><b>Kým jsi v tom životě:</b> dobu, místo a svou roli.</li>
<li><b>Jméno, které neseš:</b> tři možnosti. Ponech si to, které se tě při čtení dotkne uvnitř.</li>
<li><b>Dluh, který zůstal otevřený</b>, a <b>kolik životů se v tobě ještě ozývá</b>.</li>
<li><b>Kde se ozývá dnes:</b> v penězích, v lásce, ve zdraví nebo v klidu. Všimni si oblasti, kterou jsi zvolila v testu.</li>
<li><b>Kdo kráčel po tvém boku:</b> někdo z tvého dnešního života.</li>
<li><b>Tvé znamení:</b> chvíle, kdy stojí za to se zastavit.</li>
</ul>
<div class="caja violeta">Nejdřív si přečti svůj vlastní záznam. Potom, jestli chceš, i záznamy lidí, které máš ráda: v <i>Mapě karmických pout</i> ti ukážu, jak spočítat jejich čísla.</div>
<p class="small">Doby a místa jsou způsob, jakým tvá čísla popisují ten život. Nemusíš si na nic „vzpomínat“. Všímej si, co cítíš dnes.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmické číslo {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Kým jsi v tom životě</h3><p>{e(r['quien'])}</p>
<h3>Jméno, které neseš</h3>
<div class="nombres"><div><small>Jsi-li žena</small>{e(r['nombres'][0])}</div><div><small>Jsi-li muž</small>{e(r['nombres'][1])}</div></div>
<h3>Dluh, který zůstal otevřený</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Záznam {n}'))
        P.append(pagina(f"""
<div class="kick">Karmické číslo {n} · pokračování</div>
<h3 style="margin-top:0">Kde se ozývá dnes</h3><ul class="cobro">{cobro}</ul>
<h3>Kdo kráčel po tvém boku</h3><p>{e(r['quien_hoy'])}</p>
<h3>Tvé znamení</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Gesto, které tento dluh uzavře:</b> {GESTOS[n]}</div>
""", f'Záznam {n}'))
    P.append(pagina("""
<div class="kick">Po vyrovnání</div><h2>Tvá cesta, den po dni</h2>
<div class="caja"><h3 style="margin-top:0">První noci</h3><p>Poslechneš si audio a necháš tělo odpočinout. Lehneš si a dýcháš klidněji. Víc není potřeba.</p>
<h3>První týden</h3><p>Čteš svůj záznam, nejlépe víckrát. Začneš si všímat, co se opakuje: stejné situace, stejné myšlenky.</p>
<h3>Další týdny</h3><p>Uděláš gesto ze svého záznamu a vedeš si deník znamení. Stačí jedna věta denně.</p>
<h3>Po třiceti dnech</h3><p>Vrátíš se na první stránku deníku a porovnáš. Co dnes vidíš jinak? Co už na tobě neleží?</p></div>
<p class="small">Každý jde svým tempem. Je to cesta k sobě, ne slib peněz ani událostí. Když ti někdy dojdou síly, odlož Mapu a vrať se k ní, kdy budeš chtít.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Tvůj deník znamení</div><h2>Zapiš si, co se děje</h2>
<p class="small">Datum a co se stalo. I když to vypadá jako náhoda.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Na závěr</div><h2>Co mi řekl Mistr Salim</h2>
<p>Tu noc, kdy se uzavřel můj vlastní dluh, mi Mistr Salim řekl něco, na co nikdy nezapomenu:</p>
<p class="senal">„To, co si vymahač odnáší, ti nebere tvou hodnotu. Tvoje hodnota tu byla vždycky. Jen byla zakrytá.“</p>
<p style="margin-top:3mm">List papíru život nezmění. Život se mění, když se na svůj příběh podíváš jinak a přestaneš nosit to, co můžeš odložit.</p>
<p>Tuhle Mapu si schovej. Vrať se k ní, kdykoli zapochybuješ.</p>
<div class="firma">S láskou, Elias</div>
<div class="caja" style="margin-top:6mm"><b>Záruka jako podání ruky.</b> Pokud kdykoli během 30 dnů ucítíš, že to pro tebe není, odpověz na e-mail s potvrzením nákupu a vrátíme ti každou korunu. Bez otázek. Tři dárky si necháš tak jako tak.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Tento týden předej někomu úkol, který děláš vždycky ty, a nech ho, ať ho udělá po svém.",
2: "Řekni jednomu člověku, klidně a jedinou větou, to, co obvykle zamlčíš.",
3: "Vyrob něco vlastníma rukama a podepiš to svým jménem. Ukaž to jednomu člověku.",
4: "Jeden den nenos cizí starosti. Na každou prosbu odpověz: „Rozmyslím si to a pak ti řeknu.“",
5: "Zavolej někomu, kdo na tebe kdysi čekal. Bez důvodu. Jen se zeptej, jak se má.",
6: "Požádej někoho o maličkost pro sebe a přijmi ji, aniž by ses obhajovala.",
7: "Poděl se o něco, co víš a co může být někomu užitečné, i když se tě nikdo neptá.",
8: "Pusť jeden malý dluh: laskavost, starou křivdu nebo pravdu ve staré hádce. Napiš si, jak se s tím cítíš.",
9: "Rozluč se s něčím, co skončilo beze slova: napiš dopis, který nemusíš odeslat.",
}

TIPOS = {
 'Zrcadlo': ("Máte stejné číslo: jeden se vidí v druhém. Proto si rozumíte beze slov… a proto to mezi vámi občas jiskří, aniž by kdokoli věděl proč.", "Dluhem zrcadla je pýcha: nikdo nechce ustoupit jako první.", "Jednou ustup, v něčem malém, a nic za to nežádej."),
 'Doplnění': ("Vaše čísla dávají dohromady deset: doplňujete se. Co chybí jednomu, přináší druhý.", "Dluhem doplnění je závislost: jeden nese to, co druhý nedělá.", "Každý si vezme zpátky svůj vlastní díl, i když to zpočátku stojí námahu."),
 'Souputníci': ("Vaše čísla leží vedle sebe: v jiném životě jdete spolu, ve stejném řemesle nebo ve stejné rodině.", "Dluhem souputníků je soupeření: kdo došel dál, kdo udělal víc.", "Řekni tomu člověku nahlas jednu věc, kterou dělá dobře."),
 'Pouto péče': ("V minulém životě se jeden z vás stará o druhého a dává mu všechno. Proto je dnes mezi vámi něha, ale někdy i zášť.", "Dluhem péče jsou výčitky: „Po tom všem, co jsem pro tebe udělala.“", "Poděkuj za to, co jsi od toho člověka dostala, a pusť to, co dostal on od tebe. Co bylo dáno, je dáno."),
 'Mistr a žák': ("Jeden z vás má toho druhého něco naučit. Nemusí to být ten starší: někdy je mistrem ten mladší.", "Dluhem mistra a žáka je odstup: jeden má pocit, že ho druhý neposlouchá.", "Zeptej se toho člověka, co se naučil od tebe, a řekni mu, co se učíš ty od něj."),
}
def tipo(a, b):
    if a == b: return 'Zrcadlo'
    if a + b == 10: return 'Doplnění'
    if abs(a - b) == 1: return 'Souputníci'
    if (a + b) % 3 == 0: return 'Pouto péče'
    return 'Mistr a žák'
ABREV = {'Zrcadlo': 'Z', 'Doplnění': 'D', 'Souputníci': 'S', 'Pouto péče': 'P', 'Mistr a žák': 'M'}
VINCULOS = 'Mapa karmických pout'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Dárek 2', 'Mapa<br><i>karmických<br>pout</i>', 'Kdo z tvé rodiny s tebou nese starý dluh')]
    P.append(pagina("""
<div class="kick">K čemu je tento dárek</div><h2>Když se dluh dotkne i ostatních</h2>
<p>Někdy starý dluh nezůstane jen u jednoho člověka: <b>dotkne se i těch, kdo jsou mu blízko</b>. V rodině jsou lidé, kteří ho nesou s tebou, a odtud pochází ten odstup, to napětí nebo smutek, který nikdo nedokáže vysvětlit.</p>
<p>Vzpomeň si na Věru, o které mluvím ve videu. Je to jen příklad, ale možná někoho takového znáš: její syn se neozval skoro dva roky. U takových čísel je ten nejtěžší často dluh vůči nejbližším. Takže se začíná právě u něj.</p>
<p>S touto Mapou uvidíš, člověk po člověku, <b>jaké karmické pouto vás spojuje</b>, jaký dluh mezi vámi nejčastěji zůstává otevřený a <b>jaké gesto ho může zmírnit</b>.</p>
<div class="caja violeta"><b>Co potřebuješ:</b> své karmické číslo (najdeš ho v Mapě minulých životů) a datum narození a jméno toho druhého člověka.</div>
""", F))
    P.append(pagina("""
<div class="kick">Krok 1</div><h2>Spočítej číslo druhého člověka</h2>
<p>Úplně stejně jako to své:</p>
<p><b>Cesta:</b> všechny číslice data narození, zredukované na jednu.<br><b>Den:</b> den narození, zredukovaný na jednu číslici.<br><b>Karmické:</b> cesta + den + počet písmen jména, zredukované na jednu číslici.</p>
<div class="caja"><b>Příklad:</b> Martin, narozený 2. září 1991.<br>Cesta: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Den: <b>2</b> · Karmické: 4 + 2 + 6 písmen = 12 → <b>3</b></div>
<p>Zapiš si sem lidi, na kterých ti nejvíc záleží:</p>
<table><tr><th>Jméno</th><th>Karmické číslo</th><th>Pouto</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Krok 2</div><h2>Najdi vaše pouto v tabulce</h2>
<p>Najdi své číslo v levém sloupci a číslo druhého člověka v horním řádku. Písmeno ti ukáže, jaké pouto vás spojuje.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>Z</b> Zrcadlo · <b>D</b> Doplnění · <b>S</b> Souputníci · <b>P</b> Pouto péče · <b>M</b> Mistr a žák</p>
<div class="caja">Neexistují „špatná“ pouta. Každé přináší něco krásného a každé může mít svůj dluh. Vědět, o jaký dluh jde, je polovina cesty. Druhou polovinou je gesto, které najdeš u každého pouta.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Pouto · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Co vás spojuje</h3><p>{e(que)}</p>
<h3>Dluh, který obvykle zůstává otevřený</h3><p>{e(cuenta)}</p>
<h3>Gesto, které ho zmírní</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Čeho si můžeš všimnout:</b> jestli spolu mluvíte o trochu déle, jestli témata, která vždycky končila hádkou, už jde probrat v klidu, a jak se cítíš po takovém rozhovoru.</div>
<h3>Mé poznámky</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Pro každé pouto</div><h2>Dopis, který neodešleš</h2>
<p>Pokud je mezi vámi něco zaseknuté a nevíš, kde začít, začni tady.</p>
<p><b>1.</b> Jednoho klidného večera napiš tomu člověku dopis, rukou a bez přikrášlování: co tě bolí, co ti chybí, co se nikdy nemohlo říct.</p>
<p><b>2.</b> Na konec napiš: <em>„Co mezi námi zůstalo otevřené, v tomto životě nebo v jiném, se dnes může uzavřít.“</em></p>
<p><b>3.</b> Neodesílej ho. Přelož ho třikrát a na sedm dní ho schovej do obálky.</p>
<p><b>4.</b> Sedmý den si ho přečti znovu. Pokud je v něm něco, co opravdu chceš říct, řekni to svými slovy. Pokud ne, roztrhej ho.</p>
<div class="caja violeta">Nemáme v rukou, co udělá ten druhý. Máme v rukou, s jakým postojem do rozhovoru vstoupíme. Často to stačí k tomu, abychom vzali telefon do ruky.</div>
<p class="small" style="margin-top:4mm">Pokud ti nějaký vztah ubližuje, nemusíš ho napravovat. Tvoje bezpečí je na prvním místě. {LEGAL}</p>
""", F))
    portada(f'Dárek 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Dárek 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Leden', 'Únor', 'Březen', 'Duben', 'Květen', 'Červen', 'Červenec', 'Srpen', 'Září', 'Říjen', 'Listopad', 'Prosinec']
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
QUE_HACER = {1: "začít něco nového, předložit nápad, udělat první krok", 2: "vyjednávat, o něco požádat, usmířit se s někým",
             3: "ukázat, co děláš, a ujmout se slova", 4: "dát do pořádku domácí účty a papíry",
             5: "vyrazit, změnit směr, riskovat", 6: "rodina a domov: starat se o druhé a nechat se opečovávat",
             7: "učit se, rozhodovat s chladnou hlavou, požádat o radu", 8: "říct si o svůj podíl a uzavřít peněžní záležitosti",
             9: "uzavírat etapy, loučit se s minulostí, odpouštět"}
CALENDARIO = 'Kalendář tvých nejsilnějších dní'

def calendario_():
    F = f'Kalendář {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Dárek 3 · {ANIO}', 'Kalendář<br><i>tvých<br>nejsilnějších<br>dní</i>', 'Celý rok, spočítaný podle tvého čísla')]
    P.append(pagina(f"""
<div class="kick">Jak ho používat</div><h2>Ne všechny dny jsou stejné</h2>
<p>V každém měsíci jsou dny, které ti podle numerologie přejí víc než jiné. Jsou to ty, kdy <b>se číslo dne rovná tvému karmickému číslu</b>.</p>
<p>V tomto kalendáři najdeš pro celý rok {ANIO}:</p>
<div class="caja"><p><b>✦ Své nejsilnější dny.</b> Pro to důležité: požádat, začít, rozhodnout.</p>
<p style="margin:0"><b>○ Své dny uzavírání.</b> Pro pouštění: dokončit, co zůstalo nevyřízené, odpustit, rozloučit se s minulostí.</p></div>
<h3>Jak spočítat číslo dne</h3>
<p>Sečti všechny číslice data a zredukuj je na jednu. Například 15. března {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Nalistuj stránku svého karmického čísla (najdeš ho v Mapě minulých životů) a vyznač si své dny v běžném kalendáři. Nemusíš nic obracet vzhůru nohama: prostě si na ty dny nech to, na čem ti nejvíc záleží.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmické číslo {n} · {ANIO}</div><h2>Tvé nejsilnější dny</h2>
<p class="small" style="max-width:92mm">Dobrý čas na to: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Měsíc</th><th>✦ Silné dny</th><th style="width:30%">○ Uzavírání</th></tr>{filas}</table>
""", f'{F} · Číslo {n}'))
    P.append(pagina(f"""
<div class="kick">Rada od Eliase</div><h2>Jak svůj den dobře využít</h2>
<p><b>Večer předtím:</b> napiš si na papír jednu věc, kterou chceš rozhýbat.</p>
<p><b>V ten den:</b> zavolej, napiš, požádej. Udělej to, co už dlouho odkládáš.</p>
<p><b>Večer:</b> zapiš si do deníku znamení, co se stalo, i kdyby to byla maličkost.</p>
<div class="caja">Ve dnech uzavírání nezačínej nic nového. Využij je k dokončování: vrátit, co sis půjčila, vyřídit, co zůstalo nevyřízené, poprosit o odpuštění nebo odpustit.</div>
<p>A co když něco naléhavého připadne na obyčejný den? Pak to udělej. Kalendář ti má pomáhat, ne tě brzdit.</p>
<p class="small" style="margin-top:4mm">Neodkládej kvůli kalendáři rozhodnutí o zdraví ani o penězích. {LEGAL}</p>
""", F))
    portada(f'Dárek 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Dárek 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Dárek 1 - Úleva první noci', tapa('47', 'Dárek 1 · Audio cesta s průvodcem', 'Úleva<br><i>první noci</i>', 'Deset minut, abys odložila dluh a usnula'))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_(); presente1()
