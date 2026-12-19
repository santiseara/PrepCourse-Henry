# -*- coding: utf-8 -*-
# Builds the 3 Past Lives ebooks (HTML -> A5 PDF with headless Chrome, isolated profile). Bulgarian (bg-BG) version, same design as the CS one.
# Font change vs CS: Fraunces has NO Cyrillic -> headings use Literata (Google Fonts, cyrillic + cyrillic-ext, opsz, 800 + italic). Body stays Inter (has Cyrillic).
# Usage: python3 build_bg.py   ->  ~/Desktop/Vidas Pasadas/bulgaro/producto/*.pdf  (+ "tapa - <name>.jpg" covers)
import os, re, base64, subprocess, datetime, html, io
from PIL import Image
from contenido_mapa_bg import REGISTROS

AQUI = os.path.dirname(os.path.abspath(__file__))
OFERTA = os.path.expanduser('~/Desktop/Vidas Pasadas')
BROLL = f'{OFERTA}/.taller/vsl/broll'
SALIDA = f'{OFERTA}/bulgaro/producto'
TMP = f'{OFERTA}/bulgaro/.taller/producto/build'
os.makedirs(SALIDA, exist_ok=True); os.makedirs(TMP, exist_ok=True)
CHROME_PERFIL = '/private/tmp/claude-501/s/442579873255/scratchpad/chrome_bg'  # isolated headless profile, never his Chrome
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
@import url('https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;0,7..72,800;1,7..72,500&family=Inter:wght@400;500;600;700&display=swap');
@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Inter,sans-serif;color:#2B2236;font-size:10.4pt;line-height:1.55;background:#F8F2E8}
.pg{width:148mm;height:210mm;padding:17mm 15mm 16mm;position:relative;page-break-after:always;overflow:hidden;background:#F8F2E8}
.pg:last-child{page-break-after:auto}
.pg::after{content:"";position:absolute;inset:7mm;border:0.5pt solid rgba(160,120,50,.35);border-radius:3mm;pointer-events:none}
.folio{position:absolute;bottom:9.5mm;left:0;right:0;text-align:center;font-size:7.5pt;letter-spacing:.18em;color:#A58A5A;text-transform:uppercase}
h1,h2,h3{font-family:Literata,serif;color:#3B1F5C;line-height:1.15}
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
.tapa .sub{font-size:10pt;color:#E8DCC4;margin-bottom:7mm;font-family:Literata,serif;font-style:italic}
.tapa .autor{font-size:8.5pt;letter-spacing:.24em;text-transform:uppercase;color:#E9C476}
.tapa .marco{position:absolute;inset:6mm;border:0.6pt solid rgba(233,196,118,.55);border-radius:3mm}
/* cajas */
.caja{background:#FFFDF8;border:0.6pt solid #E5D3AE;border-radius:3mm;padding:4mm 4.5mm;margin:3mm 0}
.caja.violeta{background:#3B1F5C;border:none;color:#F3E8D2}
.caja.violeta b,.caja.violeta h3{color:#E9C476}
.fila{display:flex;gap:3mm;margin:2mm 0}
.casillero{flex:1;border:0.8pt solid #C9A24E;border-radius:2.5mm;padding:2.5mm;text-align:center;background:#FFFDF8}
.casillero small{display:block;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:#A58A5A;margin-bottom:1mm}
.casillero .v{font-family:Literata,serif;font-size:17pt;font-weight:800;color:#3B1F5C;height:6mm}
.linea{border-bottom:0.6pt solid #D9C59C;height:7mm}
ul.cobro{list-style:none}
ul.cobro li{margin:1.6mm 0;padding-left:4mm;position:relative}
ul.cobro li::before{content:"✦";position:absolute;left:0;color:#C9A24E;font-size:8pt;top:.5mm}
.num-grande{position:absolute;top:13mm;right:14mm;font-family:Literata,serif;font-size:56pt;font-weight:800;color:rgba(201,162,78,.28);line-height:1}
.nombres{display:flex;gap:3mm}
.nombres div{flex:1;background:#FFFDF8;border:0.6pt solid #E5D3AE;border-radius:2.5mm;padding:2.4mm 3mm;font-size:9.5pt}
.nombres small{display:block;font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;color:#A58A5A}
.senal{border-left:2pt solid #C9A24E;padding:1mm 0 1mm 3.5mm;font-family:Literata,serif;font-style:italic;color:#3B1F5C;font-size:10.6pt}
.fotito{width:100%;height:44mm;object-fit:cover;border-radius:3mm;margin:2mm 0 3mm}
table{width:100%;border-collapse:collapse;font-size:8.6pt}
td,th{border:0.5pt solid #E0CDA4;padding:1.3mm 1mm;text-align:center}
th{background:#3B1F5C;color:#F3E8D2;font-weight:600}
table.cal{font-size:10pt;margin-top:3mm}
table.cal td{padding:2.6mm 1mm}
.small{font-size:8.6pt;color:#6A5C78}
.firma{font-family:Literata,serif;font-style:italic;font-size:13pt;color:#3B1F5C;margin-top:4mm}
"""

def pagina(cuerpo, folio=None, clase=''):
    f = f'<div class="folio">{e(folio)}</div>' if folio else ''
    return f'<section class="pg {clase}">{cuerpo}{f}</section>'

def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">Илия Василев · Нумеролог</div></div></section>')

MESES_GEN = 'януари|февруари|март|април|май|юни|юли|август|септември|октомври|ноември|декември'
def tipografia(t):
    # Bulgarian typography: no one-letter word (в, у, з, і, й, а, о, я) at line end; keep "15 березня" and "XVIII век" together; no dash at line start
    t = re.sub(r'(?<=[\s>(«])([вВсСиИаАоОуУ]) (?=\S)', r'\1&nbsp;', t)
    t = re.sub(r'(\d+) (?=(' + MESES_GEN + r')\b)', r'\1&nbsp;', t)
    t = re.sub(r'\b([IVX]+) (?=век)', r'\1&nbsp;', t)
    return t.replace(' — ', '&nbsp;— ')

def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="bg"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{CSS}</style></head><body>{tipografia("".join(paginas))}</body></html>'

def a_pdf(nombre_html, nombre_pdf, doc, carpeta=SALIDA):
    h = f'{TMP}/{nombre_html}'; open(h, 'w', encoding='utf-8').write(doc)
    out = f'{carpeta}/{nombre_pdf}'
    if os.path.exists(out): os.remove(out)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                    f'--user-data-dir={CHROME_PERFIL}', f'--print-to-pdf={out}', f'file://{h}'],
                   capture_output=True)   # Chrome sometimes exits !=0 on teardown after writing the PDF: check the file instead
    assert os.path.exists(out) and os.path.getsize(out) > 0, out
    print('ok', out, os.path.getsize(out) // 1024, 'KB')
    return out

def portada(nombre, pagina_tapa):
    pdf = a_pdf(f'tapa_{abs(hash(nombre))}.html', f'_tapa_{abs(hash(nombre))}.pdf', documento(nombre, [pagina_tapa]), TMP)
    jpg = f'{SALIDA}/tapa - {nombre}.jpg'
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', '-Z', '1748', pdf, '--out', jpg],
                   capture_output=True, check=True)
    print('ok', jpg)


MAPA = 'Карта на миналите животи'
LEGAL = 'Този материал има духовен и развлекателен характер и е предназначен за лични размисли. Той не замества медицинска, психологическа, правна или финансова консултация.'

def mapa():
    P = [tapa('03', 'Твоят кармичен запис', 'Карта на<br><i>миналите<br>животи</i>', 'От кой живот идва твоят дълг и как да го затвориш')]
    P.append(pagina("""
<div class="kick">Преди да започнеш</div><h2>Писмо за теб</h2>
<p>Щом държиш тази Карта в ръцете си, правиш нещо, което мнозина отлагат цял живот: <b>вглеждаш се в това, което се повтаря</b>.</p>
<p>С години даваш всичко от себе си: работиш, спестяваш, грижиш се за другите. И въпреки това винаги има нещо, което ти отнема онова, което е трябвало да дойде при теб. Не е защото не се стараеш достатъчно. В кармичната нумерология това се нарича стар дълг: нещо, което е останало отворено в друг живот и се обажда в сегашния.</p>
<p>На тези страници ще разбереш какво крият числата ти: <b>коя си била в онзи живот</b>, <b>какво име носиш</b>, <b>колко живота още отекват в теб</b> и кой от тях е оставил най-тежкия дълг, <b>кой от сегашния ти живот вече е вървял до теб</b>, както и твоя <b>знак</b>.</p>
<p>Чети бавно, най-добре в тих момент, с нещо топло в чашата. Едно ще те докосне веднага, а друго ще придобие смисъл с времето.</p>
<p>Не е нужно да умееш или да повтаряш нищо. От теб се иска само да четеш и да записваш своите знаци.</p>
<div class="firma">Илия Василев</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Картата е част от Ритуала за кармично изчистване. Заедно с нея получаваш три подаръка: <i>Облекчението на първата нощ</i> (аудио), <i>Карта на кармичните връзки</i> и <i>Календар на твоите най-силни дни</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Стъпка 1</div><h2>Намери своите три числа</h2>
<p>Те идват от датата ти на раждане и от името ти, същите данни, които въведе в теста:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Числото на твоя път</h3>
<p>Събери <b>всички цифри</b> от датата си на раждане. Ако се получи повече от 9, събирай отново, докато остане една цифра.</p>
<h3>2 · Числото на твоя ден</h3>
<p>Вземи само <b>деня</b>, в който си родена, и направи същото (23 дава 2 + 3 = 5).</p>
<h3>3 · Твоето кармично число</h3>
<p>Събери числото на пътя, числото на деня и <b>броя на буквите в името си</b> (така, както го написа в теста, заедно с интервалите) и сведи всичко до една цифра. <b>Това е числото, което в теста още беше заключено.</b></p></div>
<div class="caja violeta"><b>Пример:</b> Мария, родена на 14 април 1968 г.<br>
Път: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Ден: 14 → 1+4 = <b>5</b><br>
Кармично: 6 + 5 + 5 букви (М-а-р-и-я) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Запиши своите:</b></p>
<div class="fila"><div class="casillero"><small>Път</small><div class="v"></div></div><div class="casillero"><small>Ден</small><div class="v"></div></div><div class="casillero"><small>Кармично</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Стъпка 2</div><h2>Как действа твоето изчистване</h2>
<img class="fotito" src="{img('52')}">
<p>Ритуалът за кармично изчистване има три стъпки, винаги в един и същ ред:</p>
<p><b>1. Да се намери дългът.</b> Тестът показва един живот, онзи, който днес ти тежи най-много. Но такъв дълг рядко идва сам, затова Картата съдържа всичките.</p>
<p><b>2. Да се затвори всеки дълг, един по един.</b> Това е умение, което родът на Учителя Салим пази от поколения. В него няма никаква черна магия и нищо против вярата ти.</p>
<p><b>3. Да имаш всичко черно на бяло.</b> Точно това е тази Карта: коя си била в онзи живот, кой дълг е останал отворен и кой жест помага да го затвориш.</p>
<div class="caja"><b>От теб се иска:</b> да прочетеш спокойно своя запис, тази вечер да чуеш аудиото <i>Облекчението на първата нощ</i>, а през следващите дни да записваш своите знаци (място за това има в края на Картата).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Деветте записа</div><h2>Преди да прочетеш своето число</h2>
<p>Всяко кармично число носи един запис: живот, оставил толкова дълбока следа, че тя е преминала през времето. Във всеки ще намериш:</p>
<ul class="cobro">
<li><b>Коя си била в онзи живот:</b> епохата, мястото и твоята роля.</li>
<li><b>Името, което носиш:</b> три варианта. Задръж онова, което те докосне отвътре, докато четеш.</li>
<li><b>Дълга, който е останал отворен</b>, и <b>колко живота още отекват в теб</b>.</li>
<li><b>Къде се обажда днес:</b> в парите, в любовта, в здравето или в спокойствието. Обърни внимание на областта, която избра в теста.</li>
<li><b>Кой е вървял до теб:</b> някой от сегашния ти живот.</li>
<li><b>Твоя знак:</b> мига, в който си струва да спреш.</li>
</ul>
<div class="caja violeta">Първо прочети своя собствен запис. После, ако искаш, и записите на хората, които обичаш: в <i>Картата на кармичните връзки</i> ще ти покажа как да изчислиш техните числа.</div>
<p class="small">Епохите и местата са начинът, по който числата ти описват онзи живот. Не е нужно да си „спомняш“ нищо. Обърни внимание на това, което усещаш днес.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Кармично число {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Коя си била в онзи живот</h3><p>{e(r['quien'])}</p>
<h3>Името, което носиш</h3>
<div class="nombres"><div><small>Ако си жена</small>{e(r['nombres'][0])}</div><div><small>Ако си мъж</small>{e(r['nombres'][1])}</div></div>
<h3>Дългът, който е останал отворен</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Запис {n}'))
        P.append(pagina(f"""
<div class="kick">Кармично число {n} · продължение</div>
<h3 style="margin-top:0">Къде се обажда днес</h3><ul class="cobro">{cobro}</ul>
<h3>Кой е вървял до теб</h3><p>{e(r['quien_hoy'])}</p>
<h3>Твоят знак</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Жестът, който затваря този дълг:</b> {GESTOS[n]}</div>
""", f'Запис {n}'))
    P.append(pagina("""
<div class="kick">След изчистването</div><h2>Твоят път, ден след ден</h2>
<div class="caja"><h3 style="margin-top:0">Първите нощи</h3><p>Слушаш аудиото и оставяш тялото си да си почине. Лягаш и дишаш по-спокойно. Повече не е нужно.</p>
<h3>Първата седмица</h3><p>Четеш своя запис, най-добре няколко пъти. Започваш да забелязваш какво се повтаря: същите ситуации, същите мисли.</p>
<h3>Следващите седмици</h3><p>Правиш жеста от своя запис и водиш дневника на знаците. Стига едно изречение на ден.</p>
<h3>След трийсет дни</h3><p>Връщаш се на първата страница на дневника и сравняваш. Какво днес виждаш по друг начин? Какво вече не ти тежи?</p></div>
<p class="small">Всяка жена върви със свое темпо. Това е път към себе си, а не обещание за пари или събития. Ако някой ден нямаш сили, остави Картата и се върни към нея, когато поискаш.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Твоят дневник на знаците</div><h2>Записвай какво се случва</h2>
<p class="small">Дата и какво се е случило. Дори да прилича на съвпадение.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">За финал</div><h2>Какво ми каза Учителят Салим</h2>
<p>В нощта, когато се затвори моят собствен дълг, Учителят Салим ми каза нещо, което никога няма да забравя:</p>
<p class="senal">«Онова, което събирачът взима, не отнема твоята стойност. Твоята стойност винаги е била тук. Просто е била скрита».</p>
<p style="margin-top:3mm">Един лист хартия не променя живота. Животът се променя, когато погледнеш по друг начин на своята история и спреш да носиш онова, което можеш да оставиш.</p>
<p>Запази тази Карта. Връщай се към нея всеки път, когато се усъмниш.</p>
<div class="firma">С обич, Илия</div>
<div class="caja" style="margin-top:6mm"><b>Гаранция с ръкостискане.</b> Ако по което и да е време през тези 30 дни усетиш, че не е за теб, отговори на имейла с потвърждението на покупката и ще ти върнем всичко до последния цент. Без въпроси. Трите подаръка остават при теб във всички случаи.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Тази седмица предай на някого задача, която винаги вършиш ти, и го остави да я свърши по своя начин.",
2: "Кажи на един човек, спокойно и с едно изречение, нещо, за което обикновено мълчиш.",
3: "Направи нещо със собствените си ръце и го подпиши с името си. Покажи го на един човек.",
4: "Един ден не носи чужди грижи. На всяка молба отговаряй: «Ще помисля и ще ти кажа».",
5: "Обади се на някого, който някога те е чакал. Без повод. Просто попитай как е.",
6: "Помоли някого за нещо малко за себе си и го приеми, без да се оправдаваш.",
7: "Сподели нещо, което знаеш и което може да е полезно на някого, дори никой да не те пита.",
8: "Прости един малък дълг: услуга, стара обида или правотата в някой отдавнашен спор. Запиши какво усещаш.",
9: "Сбогувай се с нещо, което е свършило без думи: напиши писмо, което не си длъжна да изпратиш.",
}

TIPOS = {
 'Огледало': ("Имате еднакво число: всеки вижда себе си в другия. Затова се разбирате без думи… и затова понякога между вас прехвърчат искри, без никой да знае защо.", "Дългът на огледалото е гордостта: никой не иска да отстъпи пръв.", "Веднъж отстъпи в нещо малко и не искай нищо в замяна."),
 'Две половинки': ("Числата ви заедно дават десет: допълвате се. Каквото липсва на единия, го носи другият.", "Дългът на половинките е зависимостта: единият носи онова, което другият не върши.", "Всеки си взима обратно своята част, дори в началото да не е лесно."),
 'Спътници': ("Числата ви стоят едно до друго: в друг живот вървите заедно, в един занаят или в едно семейство.", "Дългът на спътниците е съперничеството: кой е стигнал по-далеч, кой е направил повече.", "Кажи на този човек на глас едно нещо, което прави добре."),
 'Връзка на грижата': ("В минал живот единият от вас се грижи за другия и му дава всичко. Затова днес между вас има нежност, но понякога и обида.", "Дългът на грижата са упреците: «След всичко, което направих за теб».", "Благодари за това, което си получила от този човек, и пусни онова, което той е получил от теб. Даденото си е дадено."),
 'Учител и ученик': ("Единият от вас трябва да научи другия на нещо. Не е задължително да е по-възрастният: понякога учителят е по-младият.", "Дългът между учител и ученик е дистанцията: на единия му се струва, че другият не го слуша.", "Попитай този човек какво е научил от теб и му кажи какво учиш ти от него."),
}
def tipo(a, b):
    if a == b: return 'Огледало'
    if a + b == 10: return 'Две половинки'
    if abs(a - b) == 1: return 'Спътници'
    if (a + b) % 3 == 0: return 'Връзка на грижата'
    return 'Учител и ученик'
ABREV = {'Огледало': 'О', 'Две половинки': 'П', 'Спътници': 'С', 'Връзка на грижата': 'Г', 'Учител и ученик': 'У'}
VINCULOS = 'Карта на кармичните връзки'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Подарък 2', 'Карта на<br><i>кармичните<br>връзки</i>', 'Кой от семейството ти носи стар дълг заедно с теб')]
    P.append(pagina("""
<div class="kick">За какво е този подарък</div><h2>Когато дългът засяга и другите</h2>
<p>Понякога един стар дълг не остава само у един човек: <b>той засяга и хората около теб</b>. В семейството има хора, които го носят заедно с теб, и оттам идва онази дистанция, онова напрежение или онази тъга, която никой не може да обясни.</p>
<p>Помисли си за Вера, за която разказвам във видеото. Това е само пример, но може би познаваш някой такъв: синът ѝ не се е обаждал почти две години. При такива числа най-тежък често е дългът към най-близките. Затова си струва да се започне точно с него.</p>
<p>С тази Карта ще видиш, човек по човек, <b>каква кармична връзка ви свързва</b>, кой дълг най-често остава отворен между вас и <b>кой жест може да го смекчи</b>.</p>
<div class="caja violeta"><b>Какво ти трябва:</b> твоето кармично число (ще го намериш в Картата на миналите животи), както и датата на раждане и името на другия човек.</div>
""", F))
    P.append(pagina("""
<div class="kick">Стъпка 1</div><h2>Изчисли числото на другия човек</h2>
<p>Точно така, както изчисли своето:</p>
<p><b>Път:</b> всички цифри от датата на раждане, сведени до една.<br><b>Ден:</b> денят на раждане, сведен до една цифра.<br><b>Кармично:</b> път + ден + броя на буквите в името, сведени до една цифра.</p>
<div class="caja"><b>Пример:</b> Андрей, роден на 2 септември 1991 г.<br>Път: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Ден: <b>2</b> · Кармично: 4 + 2 + 6 букви = 12 → <b>3</b></div>
<p>Запиши тук хората, които са най-важни за теб:</p>
<table><tr><th>Име</th><th>Кармично число</th><th>Връзка</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Стъпка 2</div><h2>Намери връзката ви в таблицата</h2>
<p>Намери своето число в лявата колона, а числото на другия човек на горния ред. Буквата ще ти покаже каква връзка ви свързва.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>О</b> Огледало · <b>П</b> Две половинки · <b>С</b> Спътници · <b>Г</b> Връзка на грижата · <b>У</b> Учител и ученик</p>
<div class="caja">«Лоши» връзки няма. Всяка носи нещо хубаво и всяка може да има свой дълг. Да знаеш какъв е дългът, е половината път. Другата половина е жестът, който ще намериш при всяка връзка.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Връзка · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Какво ви свързва</h3><p>{e(que)}</p>
<h3>Дългът, който обикновено остава отворен</h3><p>{e(cuenta)}</p>
<h3>Жестът, който го смекчава</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Какво можеш да забележиш:</b> дали разговаряте малко по-дълго, дали темите, които винаги са свършвали с кавга, вече могат да се обсъдят спокойно, и как се чувстваш след такъв разговор.</div>
<h3>Моите бележки</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">За всяка връзка</div><h2>Писмото, което няма да изпратиш</h2>
<p>Ако между вас нещо е заседнало и не знаеш откъде да започнеш, започни оттук.</p>
<p><b>1.</b> В някоя спокойна вечер напиши на този човек писмо, на ръка и без украси: какво те боли, какво ти липсва, какво така и не си успяла да кажеш.</p>
<p><b>2.</b> Накрая напиши: <em>«Онова, което е останало отворено между нас, в този живот или в друг, днес може да се затвори».</em></p>
<p><b>3.</b> Не го изпращай. Сгъни го на три и го прибери в плик за седем дни.</p>
<p><b>4.</b> На седмия ден го прочети отново. Ако в него има нещо, което наистина искаш да кажеш, кажи го със свои думи. Ако няма, скъсай го.</p>
<div class="caja violeta">Не можем да решаваме какво ще направи другият човек. Но можем да решим с какво настроение ще започнем разговора. Често това е достатъчно, за да вдигнеш телефона.</div>
<p class="small" style="margin-top:4mm">Ако някоя връзка ти причинява болка, не си длъжна да я поправяш. Твоята безопасност е на първо място. {LEGAL}</p>
""", F))
    portada(f'Подарък 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Подарък 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Януари', 'Февруари', 'Март', 'Април', 'Май', 'Юни', 'Юли', 'Август', 'Септември', 'Октомври', 'Ноември', 'Декември']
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
QUE_HACER = {1: "да започнеш нещо ново, да предложиш идея, да направиш първата крачка", 2: "да се договориш, да помолиш за нещо, да се сдобриш с някого",
             3: "да покажеш какво правиш и да вземеш думата", 4: "да подредиш домашните сметки и документи",
             5: "да тръгнеш на път, да смениш посоката, да рискуваш", 6: "за семейството и дома: да се погрижиш за другите и да оставиш да се погрижат за теб",
             7: "да учиш, да решаваш с хладна глава, да поискаш съвет", 8: "да поискаш своя дял и да приключиш парични въпроси",
             9: "да завършваш етапи, да се сбогуваш с миналото, да прощаваш"}
CALENDARIO = 'Календар на твоите най-силни дни'

def calendario_():
    F = f'Календар {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Подарък 3 · {ANIO}', 'Календар на<br><i>твоите<br>най-силни<br>дни</i>', 'Цялата година, изчислена по твоето число')]
    P.append(pagina(f"""
<div class="kick">Как да го използваш</div><h2>Не всички дни са еднакви</h2>
<p>Във всеки месец има дни, които според нумерологията са по-благоприятни за теб от другите. Това са дните, в които <b>числото на деня съвпада с твоето кармично число</b>.</p>
<p>В този календар ще намериш за цялата {ANIO} година:</p>
<div class="caja"><p><b>✦ Своите най-силни дни.</b> За важното: да помолиш, да започнеш, да решиш.</p>
<p style="margin:0"><b>○ Своите дни за приключване.</b> За да пускаш: да довършиш недовършеното, да простиш, да се сбогуваш с миналото.</p></div>
<h3>Как се изчислява числото на деня</h3>
<p>Събери всички цифри от датата и ги сведи до една. Например 15 март {ANIO} г.: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Отвори страницата на своето кармично число (ще го намериш в Картата на миналите животи) и отбележи дните си в обикновен календар. Не е нужно да преобръщаш нищо: просто остави за тези дни онова, което е най-важно за теб.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Кармично число {n} · {ANIO}</div><h2>Твоите най-силни дни</h2>
<p class="small" style="max-width:92mm">Подходящо време {'' if n == 6 else ''}<b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Месец</th><th>✦ Силни дни</th><th style="width:30%">○ Приключване</th></tr>{filas}</table>
""", f'{F} · Число {n}'))
    P.append(pagina(f"""
<div class="kick">Съвет от Илия</div><h2>Как да използваш добре своя ден</h2>
<p><b>Вечерта преди това:</b> запиши на лист едно нещо, което искаш да помръдне от мястото си.</p>
<p><b>През деня:</b> обади се, пиши, помоли. Направи онова, което отдавна отлагаш.</p>
<p><b>Вечерта:</b> запиши в дневника на знаците какво се е случило, дори да е дреболия.</p>
<div class="caja">В дните за приключване не започвай нищо ново. Използвай ги, за да завършваш: да върнеш взето на заем, да уредиш недовършеното, да поискаш прошка или да простиш.</div>
<p>А ако нещо спешно се падне в обикновен ден? Тогава го направи. Календарът трябва да ти помага, а не да те спира.</p>
<p class="small" style="margin-top:4mm">Не отлагай заради календара решения за здравето или парите си. {LEGAL}</p>
""", F))
    portada(f'Подарък 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Подарък 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Подарък 1 - Облекчението на първата нощ', tapa('47', 'Подарък 1 · Водена аудиопрактика', 'Облекчението<br><i>на първата<br>нощ</i>', 'Десет минути, за да оставиш дълга и да заспиш'))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_(); presente1()
