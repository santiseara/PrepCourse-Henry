# Builds the 3 Past Lives ebooks (HTML -> A5 PDF with headless Chrome, isolated profile). Ukrainian (uk-UA) version, same design as the CS one.
# Font change vs CS: Fraunces has NO Cyrillic -> headings use Literata (Google Fonts, cyrillic + cyrillic-ext, opsz, 800 + italic). Body stays Inter (has Cyrillic).
# Usage: python3 build_uk.py   ->  ~/Desktop/Vidas Pasadas/ucraniano/producto/*.pdf  (+ "tapa - <name>.jpg" covers)
import os, re, base64, subprocess, datetime, html, io
from PIL import Image
from contenido_mapa_uk import REGISTROS

AQUI = os.path.dirname(os.path.abspath(__file__))
OFERTA = os.path.expanduser('~/Desktop/Vidas Pasadas')
BROLL = f'{OFERTA}/.taller/vsl/broll'
SALIDA = f'{OFERTA}/ucraniano/producto'
TMP = f'{OFERTA}/ucraniano/.taller/producto/build'
os.makedirs(SALIDA, exist_ok=True); os.makedirs(TMP, exist_ok=True)
CHROME_PERFIL = '/private/tmp/claude-501/s/817963289701/scratchpad/chrome_uk'  # isolated headless profile, never his Chrome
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
            f'<div class="autor">Ілля Варченко · Нумеролог</div></div></section>')

MESES_GEN = 'січня|лютого|березня|квітня|травня|червня|липня|серпня|вересня|жовтня|листопада|грудня'
def tipografia(t):
    # Ukrainian typography: no one-letter word (в, у, з, і, й, а, о, я) at line end; keep "15 березня" and "XVIII століття" together; no dash at line start
    t = re.sub(r'(?<=[\s>(«])([вВуУзЗіІйЙаАоОяЯ]) (?=\S)', r'\1&nbsp;', t)
    t = re.sub(r'(\d+) (?=(' + MESES_GEN + r')\b)', r'\1&nbsp;', t)
    t = re.sub(r'\b([IVX]+) (?=століття)', r'\1&nbsp;', t)
    return t.replace(' — ', '&nbsp;— ')

def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{CSS}</style></head><body>{tipografia("".join(paginas))}</body></html>'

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


MAPA = 'Карта минулих життів'
LEGAL = 'Цей матеріал має духовний і розважальний характер та призначений для особистих роздумів. Він не замінює медичної, психологічної, юридичної чи фінансової консультації.'

def mapa():
    P = [tapa('03', 'Твій кармічний запис', 'Карта<br><i>минулих<br>життів</i>', 'З якого життя походить твій борг і як його закрити')]
    P.append(pagina("""
<div class="kick">Перш ніж почати</div><h2>Лист для тебе</h2>
<p>Якщо ти тримаєш цю Карту в руках, ти робиш те, що багато хто відкладає все життя: <b>уважно дивишся на те, що повторюється</b>.</p>
<p>Роками ти віддаєш усе: працюєш, заощаджуєш, дбаєш про інших. І все одно завжди є щось, що забирає те, що мало прийти до тебе. Річ не в тому, що ти мало стараєшся. У кармічній нумерології це називають старим боргом: чимось, що лишилося відкритим в іншому житті й озивається в теперішньому.</p>
<p>На цих сторінках ти дізнаєшся, що приховують твої числа: <b>ким ти була в тому житті</b>, <b>яке ім’я ти носиш</b>, <b>скільки життів у тобі ще відлунює</b> і яке з них залишило найважчий борг, <b>хто з твого теперішнього життя вже йшов поруч із тобою</b>, а також твій <b>знак</b>.</p>
<p>Читай повільно, краще в тиху хвилину, з чимось теплим у чашці. Щось відгукнеться одразу, а щось набуде сенсу з часом.</p>
<p>Тобі не треба нічого вміти чи повторювати. Твоє завдання — читати й записувати свої знаки.</p>
<div class="firma">Ілля Варченко</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">Карта є частиною Ритуалу кармічного розрахунку. Разом із нею ти отримуєш три подарунки: <i>Полегшення першої ночі</i> (аудіо), <i>Карту кармічних зв’язків</i> і <i>Календар твоїх найсильніших днів</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Крок 1</div><h2>Знайди свої три числа</h2>
<p>Вони походять із твоєї дати народження та твого імені — тих самих даних, які ти ввела в тесті:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · Число твого шляху</h3>
<p>Додай <b>усі цифри</b> своєї дати народження. Якщо вийде більше ніж 9, додавай далі, доки не залишиться одна цифра.</p>
<h3>2 · Число твого дня</h3>
<p>Візьми лише <b>день</b>, коли ти народилася, і зроби те саме (23 дає 2 + 3 = 5).</p>
<h3>3 · Твоє кармічне число</h3>
<p>Додай число шляху, число дня та <b>кількість літер свого імені</b> (так, як ти написала його в тесті, разом із пробілами) і зведи все до однієї цифри. <b>Це число, яке в тесті ще було закрите.</b></p></div>
<div class="caja violeta"><b>Приклад:</b> Марія, народилася 14 квітня 1968 року.<br>
Шлях: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
День: 14 → 1+4 = <b>5</b><br>
Кармічне: 6 + 5 + 5 літер (М-а-р-і-я) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Запиши свої:</b></p>
<div class="fila"><div class="casillero"><small>Шлях</small><div class="v"></div></div><div class="casillero"><small>День</small><div class="v"></div></div><div class="casillero"><small>Кармічне</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Крок 2</div><h2>Як працює твій розрахунок</h2>
<img class="fotito" src="{img('52')}">
<p>Ритуал кармічного розрахунку має три кроки, завжди в тому самому порядку:</p>
<p><b>1. Знайти борг.</b> Тест показує одне життя — те, що сьогодні тисне на тебе найбільше. Але такий борг рідко приходить сам, тому Карта містить усі.</p>
<p><b>2. Закрити кожен борг, один за одним.</b> Це дія, яку рід Майстра Саліма зберігає поколіннями. У ній немає жодної чорної магії й нічого проти твоєї віри.</p>
<p><b>3. Мати все чорним по білому.</b> Саме це і є ця Карта: ким ти була в тому житті, який борг лишився відкритим і який жест допомагає його закрити.</p>
<div class="caja"><b>Твоя частина:</b> спокійно прочитай свій запис, сьогодні ввечері послухай аудіо <i>Полегшення першої ночі</i>, а в наступні дні записуй свої знаки (місце для цього знайдеш наприкінці Карти).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Дев’ять записів</div><h2>Перш ніж прочитаєш своє число</h2>
<p>Кожне кармічне число несе один запис: життя, яке залишило такий глибокий слід, що він пройшов крізь час. У кожному ти знайдеш:</p>
<ul class="cobro">
<li><b>Ким ти була в тому житті:</b> епоху, місце і свою роль.</li>
<li><b>Ім’я, яке ти носиш:</b> три варіанти. Залиш те, що торкнеться тебе всередині, коли читатимеш.</li>
<li><b>Борг, що лишився відкритим</b>, і <b>скільки життів у тобі ще відлунює</b>.</li>
<li><b>Де він озивається сьогодні:</b> у грошах, у коханні, у здоров’ї чи в спокої. Зверни увагу на сферу, яку ти обрала в тесті.</li>
<li><b>Хто йшов поруч із тобою:</b> хтось із твого теперішнього життя.</li>
<li><b>Твій знак:</b> мить, коли варто зупинитися.</li>
</ul>
<div class="caja violeta">Спершу прочитай свій власний запис. Потім, якщо хочеш, і записи людей, яких любиш: у <i>Карті кармічних зв’язків</i> я покажу тобі, як обчислити їхні числа.</div>
<p class="small">Епохи й місця — це спосіб, яким твої числа описують те життя. Тобі не треба нічого «згадувати». Звертай увагу на те, що відчуваєш сьогодні.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Кармічне число {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Ким ти була в тому житті</h3><p>{e(r['quien'])}</p>
<h3>Ім’я, яке ти носиш</h3>
<div class="nombres"><div><small>Якщо ти жінка</small>{e(r['nombres'][0])}</div><div><small>Якщо ти чоловік</small>{e(r['nombres'][1])}</div></div>
<h3>Борг, що лишився відкритим</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Запис {n}'))
        P.append(pagina(f"""
<div class="kick">Кармічне число {n} · продовження</div>
<h3 style="margin-top:0">Де він озивається сьогодні</h3><ul class="cobro">{cobro}</ul>
<h3>Хто йшов поруч із тобою</h3><p>{e(r['quien_hoy'])}</p>
<h3>Твій знак</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>Жест, який закриє цей борг:</b> {GESTOS[n]}</div>
""", f'Запис {n}'))
    P.append(pagina("""
<div class="kick">Після розрахунку</div><h2>Твій шлях, день за днем</h2>
<div class="caja"><h3 style="margin-top:0">Перші ночі</h3><p>Ти слухаєш аудіо й даєш тілу відпочити. Лягаєш і дихаєш спокійніше. Більше нічого не потрібно.</p>
<h3>Перший тиждень</h3><p>Ти читаєш свій запис, краще кілька разів. Починаєш помічати, що повторюється: ті самі ситуації, ті самі думки.</p>
<h3>Наступні тижні</h3><p>Ти робиш жест зі свого запису й ведеш щоденник знаків. Досить одного речення на день.</p>
<h3>Через тридцять днів</h3><p>Повертаєшся до першої сторінки щоденника й порівнюєш. Що ти сьогодні бачиш інакше? Що вже не тисне на тебе?</p></div>
<p class="small">Кожна йде у своєму темпі. Це шлях до себе, а не обіцянка грошей чи подій. Якщо колись забракне сил, відклади Карту й повернися до неї, коли захочеш.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Твій щоденник знаків</div><h2>Записуй, що відбувається</h2>
<p class="small">Дата і що сталося. Навіть якщо це схоже на випадковість.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Наостанок</div><h2>Що сказав мені Майстер Салім</h2>
<p>Тієї ночі, коли закрився мій власний борг, Майстер Салім сказав мені те, чого я ніколи не забуду:</p>
<p class="senal">«Те, що забирає колектор, не відбирає твоєї цінності. Твоя цінність була тут завжди. Вона лише була прихована».</p>
<p style="margin-top:3mm">Аркуш паперу не змінить життя. Життя змінюється, коли ти по-іншому дивишся на свою історію й перестаєш носити те, що можеш покласти.</p>
<p>Збережи цю Карту. Повертайся до неї щоразу, коли засумніваєшся.</p>
<div class="firma">З любов’ю, Ілля</div>
<div class="caja" style="margin-top:6mm"><b>Гарантія, як рукостискання.</b> Якщо будь-коли протягом 30 днів відчуєш, що це не для тебе, дай відповідь на лист із підтвердженням покупки, і ми повернемо тобі всі гроші до копійки. Без запитань. Три подарунки залишаться в тебе в будь-якому разі.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Цього тижня передай комусь справу, яку завжди робиш ти, і дозволь зробити її по-своєму.",
2: "Скажи одній людині, спокійно й одним реченням, те, про що зазвичай мовчиш.",
3: "Зроби щось власними руками й підпиши своїм ім’ям. Покажи це одній людині.",
4: "Один день не неси чужих турбот. На кожне прохання відповідай: «Я подумаю і скажу тобі».",
5: "Зателефонуй комусь, хто колись на тебе чекав. Без приводу. Просто запитай, як справи.",
6: "Попроси когось про дрібницю для себе й прийми її, не виправдовуючись.",
7: "Поділися тим, що знаєш і що може комусь знадобитися, навіть якщо тебе ніхто не питає.",
8: "Відпусти один невеликий борг: послугу, стару образу чи правоту в давній суперечці. Запиши, що ти при цьому відчуваєш.",
9: "Попрощайся з тим, що закінчилося без слів: напиши лист, який не мусиш надсилати.",
}

TIPOS = {
 'Дзеркало': ("У вас однакове число: кожен бачить себе в іншому. Тому ви розумієте одне одного без слів… і тому між вами часом іскрить, хоча ніхто не знає чому.", "Борг дзеркала — гордість: ніхто не хоче поступитися першим.", "Одного разу поступися в чомусь дрібному й нічого не вимагай натомість."),
 'Дві половинки': ("Ваші числа разом дають десять: ви доповнюєте одне одного. Чого бракує одному, те приносить інший.", "Борг половинок — залежність: один несе те, чого не робить інший.", "Кожен забирає назад свою частину, навіть якщо спочатку це дається нелегко."),
 'Супутники': ("Ваші числа стоять поруч: в іншому житті ви йдете разом, в одному ремеслі чи в одній родині.", "Борг супутників — суперництво: хто зайшов далі, хто зробив більше.", "Скажи цій людині вголос одну річ, яку вона робить добре."),
 'Узи турботи': ("У минулому житті один із вас дбає про іншого й віддає йому все. Тому сьогодні між вами є ніжність, але часом і образа.", "Борг турботи — докори: «Після всього, що я для тебе зробила».", "Подякуй за те, що отримала від цієї людини, і відпусти те, що вона отримала від тебе. Що віддано, те віддано."),
 'Учитель і учень': ("Один із вас має чогось навчити іншого. Це не обов’язково старший: часом учителем стає молодший.", "Борг учителя й учня — відстань: одному здається, що інший його не слухає.", "Запитай цю людину, чого вона навчилася від тебе, і скажи, чого вчишся від неї ти."),
}
def tipo(a, b):
    if a == b: return 'Дзеркало'
    if a + b == 10: return 'Дві половинки'
    if abs(a - b) == 1: return 'Супутники'
    if (a + b) % 3 == 0: return 'Узи турботи'
    return 'Учитель і учень'
ABREV = {'Дзеркало': 'Д', 'Дві половинки': 'П', 'Супутники': 'С', 'Узи турботи': 'Т', 'Учитель і учень': 'У'}
VINCULOS = 'Карта кармічних зв’язків'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Подарунок 2', 'Карта<br><i>кармічних<br>зв’язків</i>', 'Хто з твоєї родини несе з тобою старий борг')]
    P.append(pagina("""
<div class="kick">Для чого цей подарунок</div><h2>Коли борг торкається й інших</h2>
<p>Іноді старий борг не залишається лише в однієї людини: <b>він торкається й тих, хто поруч</b>. У родині є люди, які несуть його разом із тобою, — звідси та відстань, та напруга чи той смуток, якого ніхто не може пояснити.</p>
<p>Згадай Віру, про яку я розповідаю у відео. Це лише приклад, але, можливо, ти знаєш когось такого: її син не озивався майже два роки. За таких чисел найважчим часто буває борг перед найближчими. Тож починати варто саме з нього.</p>
<p>З цією Картою ти побачиш, людина за людиною, <b>який кармічний зв’язок вас поєднує</b>, який борг між вами найчастіше лишається відкритим і <b>який жест може його пом’якшити</b>.</p>
<div class="caja violeta"><b>Що тобі потрібно:</b> твоє кармічне число (знайдеш його в Карті минулих життів), а також дата народження та ім’я іншої людини.</div>
""", F))
    P.append(pagina("""
<div class="kick">Крок 1</div><h2>Обчисли число іншої людини</h2>
<p>Точнісінько так само, як своє:</p>
<p><b>Шлях:</b> усі цифри дати народження, зведені до однієї.<br><b>День:</b> день народження, зведений до однієї цифри.<br><b>Кармічне:</b> шлях + день + кількість літер імені, зведені до однієї цифри.</p>
<div class="caja"><b>Приклад:</b> Андрій, народився 2 вересня 1991 року.<br>Шлях: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · День: <b>2</b> · Кармічне: 4 + 2 + 6 літер = 12 → <b>3</b></div>
<p>Запиши сюди людей, які для тебе найважливіші:</p>
<table><tr><th>Ім’я</th><th>Кармічне число</th><th>Зв’язок</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Крок 2</div><h2>Знайди ваш зв’язок у таблиці</h2>
<p>Знайди своє число в лівому стовпчику, а число іншої людини — у верхньому рядку. Літера покаже, який зв’язок вас поєднує.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>Д</b> Дзеркало · <b>П</b> Дві половинки · <b>С</b> Супутники · <b>Т</b> Узи турботи · <b>У</b> Учитель і учень</p>
<div class="caja">«Поганих» зв’язків не буває. Кожен приносить щось гарне, і кожен може мати свій борг. Знати, про який борг ідеться, — це пів шляху. Друга половина — жест, який ти знайдеш біля кожного зв’язку.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Зв’язок · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>Що вас поєднує</h3><p>{e(que)}</p>
<h3>Борг, який зазвичай лишається відкритим</h3><p>{e(cuenta)}</p>
<h3>Жест, який його пом’якшить</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Що ти можеш помітити:</b> чи ви розмовляєте трохи довше, чи теми, які завжди закінчувалися сваркою, вже можна обговорити спокійно, і як ти почуваєшся після такої розмови.</div>
<h3>Мої нотатки</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Для кожного зв’язку</div><h2>Лист, який ти не надішлеш</h2>
<p>Якщо між вами щось застрягло і ти не знаєш, з чого почати, почни звідси.</p>
<p><b>1.</b> Одного спокійного вечора напиши цій людині лист — від руки й без прикрас: що тебе болить, чого тобі бракує, чого так і не можна було сказати.</p>
<p><b>2.</b> Наприкінці напиши: <em>«Те, що лишилося між нами відкритим, у цьому житті чи в іншому, сьогодні може закритися».</em></p>
<p><b>3.</b> Не надсилай його. Склади його втричі й на сім днів сховай у конверт.</p>
<p><b>4.</b> Сьомого дня перечитай його. Якщо в ньому є щось, що ти справді хочеш сказати, скажи це своїми словами. Якщо ні — порви його.</p>
<div class="caja violeta">Ми не можемо вирішувати, що зробить інша людина. Але можемо вирішити, з яким настроєм почнемо розмову. Часто цього досить, щоб узяти телефон до рук.</div>
<p class="small" style="margin-top:4mm">Якщо якісь стосунки завдають тобі болю, ти не мусиш їх налагоджувати. Твоя безпека на першому місці. {LEGAL}</p>
""", F))
    portada(f'Подарунок 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Подарунок 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Січень', 'Лютий', 'Березень', 'Квітень', 'Травень', 'Червень', 'Липень', 'Серпень', 'Вересень', 'Жовтень', 'Листопад', 'Грудень']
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
QUE_HACER = {1: "почати щось нове, запропонувати ідею, зробити перший крок", 2: "домовлятися, про щось попросити, помиритися з кимось",
             3: "показати, що ти робиш, і взяти слово", 4: "упорядкувати домашні рахунки й папери",
             5: "вирушити в дорогу, змінити напрям, ризикнути", 6: "родина й дім: дбати про інших і дозволити подбати про себе",
             7: "вчитися, вирішувати з холодною головою, попросити поради", 8: "попросити свою частку й закрити грошові питання",
             9: "завершувати етапи, прощатися з минулим, пробачати"}
CALENDARIO = 'Календар твоїх найсильніших днів'

def calendario_():
    F = f'Календар {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Подарунок 3 · {ANIO}', 'Календар<br><i>твоїх<br>найсильніших<br>днів</i>', 'Цілий рік, розрахований за твоїм числом')]
    P.append(pagina(f"""
<div class="kick">Як ним користуватися</div><h2>Не всі дні однакові</h2>
<p>У кожному місяці є дні, які, згідно з нумерологією, сприятливіші для тебе за інші. Це ті, коли <b>число дня збігається з твоїм кармічним числом</b>.</p>
<p>У цьому календарі ти знайдеш на весь {ANIO} рік:</p>
<div class="caja"><p><b>✦ Свої найсильніші дні.</b> Для важливого: попросити, почати, вирішити.</p>
<p style="margin:0"><b>○ Свої дні завершення.</b> Щоб відпускати: закінчити те, що лишилося незробленим, пробачити, попрощатися з минулим.</p></div>
<h3>Як обчислити число дня</h3>
<p>Додай усі цифри дати й зведи їх до однієї. Наприклад, 15 березня {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Відкрий сторінку свого кармічного числа (знайдеш його в Карті минулих життів) і познач свої дні у звичайному календарі. Не треба нічого перевертати догори дриґом: просто залиш на ці дні те, що для тебе найважливіше.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Кармічне число {n} · {ANIO}</div><h2>Твої найсильніші дні</h2>
<p class="small" style="max-width:92mm">Слушний час, щоб <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Місяць</th><th>✦ Сильні дні</th><th style="width:30%">○ Завершення</th></tr>{filas}</table>
""", f'{F} · Число {n}'))
    P.append(pagina(f"""
<div class="kick">Порада від Іллі</div><h2>Як добре використати свій день</h2>
<p><b>Напередодні ввечері:</b> запиши на папері одну справу, яку хочеш зрушити з місця.</p>
<p><b>Того дня:</b> зателефонуй, напиши, попроси. Зроби те, що вже давно відкладаєш.</p>
<p><b>Увечері:</b> запиши в щоденник знаків, що сталося, навіть якщо це дрібниця.</p>
<div class="caja">У дні завершення не починай нічого нового. Використай їх, щоб завершувати: повернути те, що позичила, залагодити те, що лишилося незробленим, попросити пробачення чи пробачити.</div>
<p>А якщо щось нагальне випадає на звичайний день? Тоді зроби це. Календар має тобі допомагати, а не гальмувати тебе.</p>
<p class="small" style="margin-top:4mm">Не відкладай через календар рішень щодо здоров’я чи грошей. {LEGAL}</p>
""", F))
    portada(f'Подарунок 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Подарунок 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Подарунок 1 - Полегшення першої ночі', tapa('47', 'Подарунок 1 · Аудіопрактика з провідником', 'Полегшення<br><i>першої ночі</i>', 'Десять хвилин, щоб скласти борг і заснути'))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_(); presente1()
