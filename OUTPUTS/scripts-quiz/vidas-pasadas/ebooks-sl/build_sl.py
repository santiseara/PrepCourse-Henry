# Builds the 3 Past Lives ebooks (HTML -> A5 PDF with headless Chrome). Slovenian (sl-SI) version, same design as the PT/DE/PL ones.
# Usage: python3 build_sl.py   ->  ~/Desktop/Vidas Pasadas/esloveno/producto/*.pdf  (+ "tapa - <name>.jpg" covers)
import os, sys, tempfile, re, base64, subprocess, datetime, calendar, html, io
from PIL import Image
from contenido_mapa_sl import REGISTROS

AQUI = os.path.dirname(os.path.abspath(__file__))
OFERTA = os.path.expanduser('~/Desktop/Vidas Pasadas')
BROLL = f'{OFERTA}/.taller/vsl/broll'
SALIDA = f'{OFERTA}/esloveno/producto'
TMP = '/private/tmp/claude-501/s/796817280579/scratchpad/ebooks_sl'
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
            f'<div class="autor">Elijas Vrhovec · Numerolog</div></div></section>')

def tipografia(t):
    # Slovenian typography: no single-letter preposition/conjunction at line end; keep "15. marca" together
    t = re.sub(r'(?<=[\s>(])([vVkKsSzZoOaAhH]) (?=\S)', r'\1&nbsp;', t)
    return re.sub(r'(\d+\.) (?=(januarja|februarja|marca|marec|aprila|maja|junija|julija|avgusta|septembra|oktobra|novembra|decembra|stoletj[ea])\b)', r'\1&nbsp;', t)

def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="sl"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{CSS}</style></head><body>{tipografia("".join(paginas))}</body></html>'

def a_pdf(nombre_html, nombre_pdf, doc, carpeta=SALIDA):
    h = f'{TMP}/{nombre_html}'; open(h, 'w', encoding='utf-8').write(doc)
    out = f'{carpeta}/{nombre_pdf}'
    if os.path.exists(out): os.remove(out)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                    f'--user-data-dir={tempfile.mkdtemp(prefix="c_", dir=TMP)}', f'--print-to-pdf={out}', f'file://{h}'],
                   capture_output=True)
    import pypdf; n = len(pypdf.PdfReader(out).pages); assert n == doc.count('<section class="pg'), (out, n)   # Chrome 159 a veces sale con 2 aunque el PDF este completo
    print('ok', n, 'pags', out, os.path.getsize(out) // 1024, 'KB')
    return out

def portada(nombre, pagina_tapa):
    pdf = a_pdf(f'tapa_{abs(hash(nombre))}.html', f'_tapa_{abs(hash(nombre))}.pdf', documento(nombre, [pagina_tapa]), TMP)
    jpg = f'{SALIDA}/tapa - {nombre}.jpg'
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', '-Z', '1748', pdf, '--out', jpg],
                   capture_output=True, check=True)
    print('ok', jpg)


MAPA = 'Zemljevid preteklih življenj'
LEGAL = 'Ta vsebina je duhovne in razvedrilne narave ter je namenjena osebnemu razmisleku. Ne nadomešča zdravstvenega, psihološkega, pravnega ali finančnega svetovanja.'

def mapa():
    P = [tapa('03', 'Tvoj karmični zapis', 'Zemljevid<br><i>preteklih<br>življenj</i>', 'Iz katerega življenja izvira tvoj dolg in kako ga zapreti')]
    P.append(pagina("""
<div class="kick">Preden začneš</div><h2>Pismo zate</h2>
<p>Če držiš ta Zemljevid v rokah, delaš nekaj, kar veliko ljudi odlaga vse življenje: <b>od blizu gledaš to, kar se ponavlja</b>.</p>
<p>Že leta daješ vse, delaš, varčuješ, skrbiš za druge. In vendar je vedno nekaj, kar odnese to, kar bi moralo priti k tebi. Ne zaradi premalo truda. V karmični numerologiji temu pravimo stari dolg: nekaj, kar je ostalo odprto v drugem življenju in se oglaša v sedanjem.</p>
<p>Na teh straneh odkriješ, kaj skrivajo tvoje številke: <b>kdo si v tistem življenju</b>, <b>katero ime nosiš</b>, <b>koliko življenj se v tebi še oglaša</b> in katero je pustilo najtežji dolg, <b>kdo iz tvojega današnjega življenja je že hodil ob tebi</b> in tudi svoje <b>znamenje</b>.</p>
<p>Beri počasi, najbolje v mirnem trenutku, s čim toplim za piti. Nekatere stvari te nagovorijo takoj, druge dobijo smisel šele s časom.</p>
<p>Ničesar ti ni treba znati in ničesar ponavljati. Tvoja naloga je, da bereš in si zapisuješ svoja znamenja.</p>
<div class="firma">Elijas Vrhovec</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Zemljevid je del Obreda karmične poravnave. Z njim dobiš tri darila: <i>Olajšanje prve noči</i> (zvočni posnetek), <i>Zemljevid karmičnih vezi</i> in <i>Koledar tvojih najmočnejših dni</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">1. korak</div><h2>Poišči svoja tri števila</h2>
<p>Izhajajo iz tvojega datuma rojstva in tvojega imena, torej iz istih podatkov, ki si jih vpisala v test:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Število tvoje poti</h3>
<p>Seštej <b>vse števke</b> svojega datuma rojstva. Če dobiš več kot 9, seštevaj naprej, dokler ne ostane ena sama števka.</p>
<h3>2 · Število tvojega dne</h3>
<p>Vzemi samo <b>dan</b>, ko si se rodila, in naredi enako (23 da 2 + 3 = 5).</p>
<h3>3 · Tvoje karmično število</h3>
<p>Seštej število poti, število dne in <b>število črk svojega imena</b> (tako, kot si ga vpisala v test, skupaj s presledki) in vse skrči na eno števko. <b>To je število, ki je bilo v testu še zaklenjeno.</b></p></div>
<div class="caja violeta"><b>Primer:</b> Marija, rojena 14. aprila 1968.<br>
Pot: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Dan: 14 → 1+4 = <b>5</b><br>
Karmično: 6 + 5 + 6 črk (M-a-r-i-j-a) = 17 → 1+7 = <b>8</b></div>
<p style="margin:2.5mm 0 0"><b>Zapiši si svoja:</b></p>
<div class="fila"><div class="casillero"><small>Pot</small><div class="v"></div></div><div class="casillero"><small>Dan</small><div class="v"></div></div><div class="casillero"><small>Karmično</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">2. korak</div><h2>Kako poteka tvoja poravnava</h2>
<img class="fotito" src="{img('52')}">
<p>Obred karmične poravnave ima tri korake, vedno v istem vrstnem redu:</p>
<p><b>1. Najti dolg.</b> Test pokaže eno življenje, tisto, ki te danes najbolj obremenjuje. Tak dolg pa le redko pride sam, zato Zemljevid vsebuje vsa.</p>
<p><b>2. Zapreti vsak dolg, enega za drugim.</b> To je dejanje, ki ga rod Mojstra Salima hrani iz roda v rod. V njem ni nobene črne magije in nič proti tvoji veri.</p>
<p><b>3. Imeti vse črno na belem.</b> Prav to je ta Zemljevid: kdo si v tistem življenju, kateri dolg je ostal odprt in katera gesta ga pomaga zapreti.</p>
<div class="caja"><b>Tvoj del:</b> v miru preberi svoj zapis, nocoj poslušaj posnetek <i>Olajšanje prve noči</i>, v naslednjih dneh pa si zapisuj svoja znamenja (prostor za to najdeš na koncu Zemljevida).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Devet zapisov</div><h2>Preden prebereš svoje število</h2>
<p>Vsako karmično število nosi en zapis: življenje, ki je pustilo tako globoko sled, da je prešla skozi čas. V vsakem najdeš:</p>
<ul class="cobro">
<li><b>Kdo si v tistem življenju:</b> čas, kraj in svojo vlogo.</li>
<li><b>Ime, ki ga nosiš:</b> tri možnosti. Obdrži tisto, ki se te ob branju dotakne v notranjosti.</li>
<li><b>Dolg, ki je ostal odprt</b>, in <b>koliko življenj se v tebi še oglaša</b>.</li>
<li><b>Kje se oglaša danes:</b> pri denarju, v ljubezni, pri zdravju ali v notranjem miru. Pozorna bodi na področje, ki si ga izbrala v testu.</li>
<li><b>Kdo je hodil ob tebi:</b> nekdo iz tvojega današnjega življenja.</li>
<li><b>Tvoje znamenje:</b> trenutek, ko se je vredno ustaviti.</li>
</ul>
<div class="caja violeta">Najprej preberi svoj zapis. Potem, če želiš, še zapise ljudi, ki jih imaš rada: v <i>Zemljevidu karmičnih vezi</i> ti pokažem, kako izračunaš njihova števila.</div>
<p class="small">Časi in kraji so način, kako tvoje številke opisujejo tisto življenje. Ničesar se ti ni treba „spominjati“. Pozorna bodi na to, kaj čutiš danes.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmično število {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Kdo si v tistem življenju</h3><p>{e(r['quien'])}</p>
<h3>Ime, ki ga nosiš</h3>
<div class="nombres"><div><small>Če si ženska</small>{e(r['nombres'][0])}</div><div><small>Če si moški</small>{e(r['nombres'][1])}</div></div>
<h3>Dolg, ki je ostal odprt</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Zapis {n}'))
        P.append(pagina(f"""
<div class="kick">Karmično število {n} · nadaljevanje</div>
<h3 style="margin-top:0">Kje se oglaša danes</h3><ul class="cobro">{cobro}</ul>
<h3>Kdo je hodil ob tebi</h3><p>{e(r['quien_hoy'])}</p>
<h3>Tvoje znamenje</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Gesta, ki zapre ta dolg:</b> {GESTOS[n]}</div>
""", f'Zapis {n}'))
    P.append(pagina("""
<div class="kick">Po poravnavi</div><h2>Tvoja pot, dan za dnem</h2>
<div class="caja"><h3 style="margin-top:0">Prve noči</h3><p>Poslušaš posnetek in pustiš telesu, da počiva. Uležeš se in mirneje dihaš. Več ni treba.</p>
<h3>Prvi teden</h3><p>Bereš svoj zapis, najbolje večkrat. Začneš opažati, kaj se ponavlja: iste situacije, iste misli.</p>
<h3>Naslednji tedni</h3><p>Opraviš gesto iz svojega zapisa in vodiš dnevnik znamenj. Dovolj je en stavek na dan.</p>
<h3>Po tridesetih dneh</h3><p>Vrneš se na prvo stran dnevnika in primerjaš. Kaj danes vidiš drugače? Kaj te ne teži več?</p></div>
<p class="small">Vsak gre s svojim tempom. To je pot k sebi, ne obljuba denarja ali dogodkov. Če ti kdaj zmanjka moči, odloži Zemljevid in se vrni k njemu, ko boš želela.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Tvoj dnevnik znamenj</div><h2>Zapiši si, kaj se dogaja</h2>
<p class="small">Datum in kaj se je zgodilo. Tudi če je videti kot naključje.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Za konec</div><h2>Kaj mi je rekel Mojster Salim</h2>
<p>Tisto noč, ko se je zaprl moj lastni dolg, mi je Mojster Salim rekel nekaj, česar ne bom nikoli pozabil:</p>
<p class="senal">„To, kar izterjevalec jemlje, ti ne jemlje tvoje vrednosti. Tvoja vrednost je bila vedno tukaj. Samo zakrita je bila.“</p>
<p style="margin-top:3mm">List papirja življenja ne spremeni. Življenje se spremeni, ko na svojo zgodbo pogledaš drugače in nehaš nositi to, kar lahko odložiš.</p>
<p>Ta Zemljevid shrani. Vrni se k njemu vsakič, ko podvomiš.</p>
<div class="firma">Z ljubeznijo, Elijas</div>
<div class="caja" style="margin-top:6mm"><b>Garancija kot stisk roke.</b> Če kadar koli v 30 dneh začutiš, da to ni zate, odgovori na e-sporočilo s potrdilom nakupa in vrnemo ti vsak cent. Brez vprašanj. Tri darila v vsakem primeru obdržiš.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Ta teden nekomu predaj nalogo, ki jo vedno opraviš ti, in pusti, da jo naredi po svoje.",
2: "Enemu človeku mirno in z enim samim stavkom povej to, kar običajno zamolčiš.",
3: "Izdelaj nekaj z lastnimi rokami in to podpiši s svojim imenom. Pokaži enemu človeku.",
4: "En dan ne nosi tujih skrbi. Na vsako prošnjo odgovori: „Premislila bom in ti potem sporočim.“",
5: "Pokliči nekoga, ki te je nekoč čakal. Brez razloga. Samo vprašaj, kako je.",
6: "Nekoga prosi za malenkost zase in jo sprejmi, ne da bi se opravičevala.",
7: "Deli nekaj, kar veš in kar lahko komu koristi, tudi če te nihče ne vpraša.",
8: "Izpusti en majhen dolg: uslugo, staro zamero ali svoj prav v starem prepiru. Zapiši si, kako se ob tem počutiš.",
9: "Poslovi se od nečesa, kar se je končalo brez besed: napiši pismo, ki ti ga ni treba odposlati.",
}

TIPOS = {
 'Ogledalo': ("Imata enako število: eden se vidi v drugem. Zato se razumeta brez besed… in zato se med vama včasih zaiskri, pa nihče ne ve, zakaj.", "Dolg ogledala je ponos: nihče noče popustiti prvi.", "Enkrat popusti, pri nečem majhnem, in v zameno ne zahtevaj ničesar."),
 'Dopolnitev': ("Vajini števili skupaj dasta deset: dopolnjujeta se. Kar manjka enemu, prinese drugi.", "Dolg dopolnitve je odvisnost: eden nosi to, česar drugi ne naredi.", "Vsak naj vzame nazaj svoj del, čeprav to na začetku stane nekaj truda."),
 'Sopotnika': ("Vajini števili ležita druga ob drugi: v drugem življenju gresta skupaj, v istem poklicu ali v isti družini.", "Dolg sopotnikov je tekmovanje: kdo je prišel dlje, kdo je naredil več.", "Temu človeku na glas povej eno stvar, ki jo dela dobro."),
 'Vez skrbi': ("V preteklem življenju eden od vaju skrbi za drugega in mu da vse. Zato je danes med vama nežnost, včasih pa tudi zagrenjenost.", "Dolg skrbi so očitki: „Po vsem, kar sem naredila zate.“", "Zahvali se za to, kar si od tega človeka dobila, in izpusti to, kar je on dobil od tebe. Kar je bilo dano, je dano."),
 'Mojster in učenec': ("Eden od vaju ima drugega nekaj naučiti. Ni nujno, da je to starejši: včasih je mojster mlajši.", "Dolg mojstra in učenca je razdalja: eden ima občutek, da ga drugi ne posluša.", "Tega človeka vprašaj, česa se je naučil od tebe, in mu povej, česa se ti učiš od njega."),
}
def tipo(a, b):
    if a == b: return 'Ogledalo'
    if a + b == 10: return 'Dopolnitev'
    if abs(a - b) == 1: return 'Sopotnika'
    if (a + b) % 3 == 0: return 'Vez skrbi'
    return 'Mojster in učenec'
ABREV = {'Ogledalo': 'O', 'Dopolnitev': 'D', 'Sopotnika': 'S', 'Vez skrbi': 'V', 'Mojster in učenec': 'M'}
VINCULOS = 'Zemljevid karmičnih vezi'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Darilo 2', 'Zemljevid<br><i>karmičnih<br>vezi</i>', 'Kdo iz tvoje družine s tabo nosi star dolg')]
    P.append(pagina("""
<div class="kick">Čemu služi to darilo</div><h2>Ko se dolg dotakne tudi drugih</h2>
<p>Včasih stari dolg ne ostane samo pri enem človeku: <b>dotakne se tudi tistih, ki so mu blizu</b>. V družini so ljudje, ki ga nosijo s tabo, in od tam izvira tista razdalja, napetost ali žalost, ki je nihče ne zna razložiti.</p>
<p>Pomisli na Marjeto, o kateri govorim v videu. To je samo primer, a morda koga takega poznaš: njen sin se ni oglasil že skoraj dve leti. Pri takih številkah je najtežji pogosto dolg do najbližjih. Zato se začne prav pri njem.</p>
<p>S tem Zemljevidom vidiš, za vsakega človeka posebej, <b>katera karmična vez vaju povezuje</b>, kateri dolg med vama najpogosteje ostane odprt in <b>katera gesta ga lahko omili</b>.</p>
<div class="caja violeta"><b>Kaj potrebuješ:</b> svoje karmično število (najdeš ga v Zemljevidu preteklih življenj) ter datum rojstva in ime drugega človeka.</div>
""", F))
    P.append(pagina("""
<div class="kick">1. korak</div><h2>Izračunaj število drugega človeka</h2>
<p>Popolnoma enako kot svoje:</p>
<p><b>Pot:</b> vse števke datuma rojstva, skrčene na eno.<br><b>Dan:</b> dan rojstva, skrčen na eno števko.<br><b>Karmično:</b> pot + dan + število črk imena, skrčeno na eno števko.</p>
<div class="caja"><b>Primer:</b> Martin, rojen 2. septembra 1991.<br>Pot: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Dan: <b>2</b> · Karmično: 4 + 2 + 6 črk = 12 → <b>3</b></div>
<p>Sem si zapiši ljudi, ki so ti najpomembnejši:</p>
<table><tr><th>Ime</th><th>Karmično število</th><th>Vez</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">2. korak</div><h2>Poišči vajino vez v tabeli</h2>
<p>Svoje število poišči v levem stolpcu, število drugega človeka pa v zgornji vrstici. Črka ti pokaže, katera vez vaju povezuje.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>O</b> Ogledalo · <b>D</b> Dopolnitev · <b>S</b> Sopotnika · <b>V</b> Vez skrbi · <b>M</b> Mojster in učenec</p>
<div class="caja">„Slabih“ vezi ni. Vsaka prinaša nekaj lepega in vsaka ima lahko svoj dolg. Vedeti, za kateri dolg gre, je polovica poti. Druga polovica je gesta, ki jo najdeš pri vsaki vezi.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Vez · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Kaj vaju povezuje</h3><p>{e(que)}</p>
<h3>Dolg, ki običajno ostane odprt</h3><p>{e(cuenta)}</p>
<h3>Gesta, ki ga omili</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Kaj lahko opaziš:</b> ali se pogovarjata malo dlje, ali se da o temah, ki so se vedno končale s prepirom, že mirno govoriti, in kako se počutiš po takem pogovoru.</div>
<h3>Moji zapiski</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Za vsako vez</div><h2>Pismo, ki ga ne odpošlješ</h2>
<p>Če se je med vama kaj zataknilo in ne veš, kje začeti, začni tukaj.</p>
<p><b>1.</b> V mirnem večeru temu človeku napiši pismo, na roko in brez olepševanja: kaj te boli, kaj pogrešaš, česa se nikoli ni dalo povedati.</p>
<p><b>2.</b> Na koncu zapiši: <em>„Kar je med nama ostalo odprto, v tem življenju ali v drugem, se danes lahko zapre.“</em></p>
<p><b>3.</b> Ne odpošlji ga. Trikrat ga prepogni in ga za sedem dni shrani v ovojnico.</p>
<p><b>4.</b> Sedmi dan ga znova preberi. Če je v njem kaj, kar res želiš povedati, povej s svojimi besedami. Če ne, ga raztrgaj.</p>
<div class="caja violeta">Kaj bo naredil drugi, ni v tvojih rokah. V tvojih rokah je, s kakšno držo stopiš v pogovor. Pogosto je to dovolj, da vzameš telefon v roke.</div>
<p class="small" style="margin-top:4mm">Če te kateri od odnosov rani, ti ga ni treba popravljati. Tvoja varnost je na prvem mestu. {LEGAL}</p>
""", F))
    portada(f'Darilo 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Darilo 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Januar', 'Februar', 'Marec', 'April', 'Maj', 'Junij', 'Julij', 'Avgust', 'September', 'Oktober', 'November', 'December']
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
QUE_HACER = {1: "začeti nekaj novega, predstaviti zamisel, narediti prvi korak", 2: "pogajati se, za kaj prositi, pobotati se s kom",
             3: "pokazati, kaj delaš, in vzeti besedo", 4: "urediti domače račune in papirje",
             5: "odpraviti se na pot, spremeniti smer, tvegati", 6: "družina in dom: skrbeti za druge in pustiti, da kdo poskrbi zate",
             7: "učiti se, odločati s trezno glavo, prositi za nasvet", 8: "prositi za svoj delež in zaključiti denarne zadeve",
             9: "zaključevati obdobja, poslavljati se od preteklosti, odpuščati"}
CALENDARIO = 'Koledar tvojih najmočnejših dni'

def calendario_():
    F = f'Koledar {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Darilo 3 · {ANIO}', 'Koledar<br><i>tvojih<br>najmočnejših<br>dni</i>', 'Vse leto, izračunano po tvojem številu')]
    P.append(pagina(f"""
<div class="kick">Kako ga uporabljati</div><h2>Niso vsi dnevi enaki</h2>
<p>V vsakem mesecu so dnevi, ki so ti po numerologiji naklonjeni bolj kot drugi. To so tisti, ko je <b>število dneva enako tvojemu karmičnemu številu</b>.</p>
<p>V tem koledarju najdeš za celo leto {ANIO}:</p>
<div class="caja"><p><b>✦ Svoje najmočnejše dni.</b> Za pomembne stvari: prositi, začeti, odločiti se.</p>
<p style="margin:0"><b>○ Svoje dni zapiranja.</b> Za izpuščanje: dokončati, kar je ostalo neurejeno, odpustiti, posloviti se od preteklosti.</p></div>
<h3>Kako izračunati število dneva</h3>
<p>Seštej vse števke datuma in jih skrči na eno. Na primer 15. marec {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Poišči stran svojega karmičnega števila (najdeš ga v Zemljevidu preteklih življenj) in si svoje dni označi v navadnem koledarju. Ničesar ti ni treba postavljati na glavo: za te dni si preprosto prihrani to, kar ti največ pomeni.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Karmično število {n} · {ANIO}</div><h2>Tvoji najmočnejši dnevi</h2>
<p class="small" style="max-width:92mm">Dober čas za to: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Mesec</th><th>✦ Močni dnevi</th><th style="width:30%">○ Zapiranje</th></tr>{filas}</table>
""", f'{F} · Število {n}'))
    P.append(pagina(f"""
<div class="kick">Elijasov nasvet</div><h2>Kako dobro izkoristiti svoj dan</h2>
<p><b>Večer prej:</b> na list papirja zapiši eno stvar, ki jo želiš premakniti.</p>
<p><b>Tisti dan:</b> pokliči, piši, prosi. Naredi to, kar že dolgo odlašaš.</p>
<p><b>Zvečer:</b> v dnevnik znamenj zapiši, kaj se je zgodilo, tudi če je malenkost.</p>
<div class="caja">V dneh zapiranja ne začenjaj nič novega. Izkoristi jih za dokončevanje: vrniti, kar si si sposodila, urediti, kar je ostalo neurejeno, prositi za odpuščanje ali odpustiti.</div>
<p>Kaj pa, če kaj nujnega pade na navaden dan? Potem to naredi. Koledar naj ti pomaga, ne pa te zavira.</p>
<p class="small" style="margin-top:4mm">Zaradi koledarja ne odlašaj z odločitvami o zdravju ali denarju. {LEGAL}</p>
""", F))
    portada(f'Darilo 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Darilo 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Darilo 1 - Olajšanje prve noči', tapa('47', 'Darilo 1 · Vodeno zvočno potovanje', 'Olajšanje<br><i>prve noči</i>', 'Deset minut, da odložiš dolg in zaspiš'))

if __name__ == '__main__':
    for f in (sys.argv[1:] or ['mapa', 'vinculos', 'calendario_', 'presente1']): globals()[f]()
