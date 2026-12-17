# Builds the 3 Past Lives ebooks (HTML -> A5 PDF with headless Chrome). Portuguese (pt-PT) version, same design as the DE/FR/AR ones.
# Usage: python3 build_pt.py   ->  ~/Desktop/Vidas Pasadas/portugues/producto/*.pdf  (+ "tapa - <name>.jpg" covers)
import os, re, base64, subprocess, datetime, calendar, html, io
from PIL import Image
from contenido_mapa_pt import REGISTROS

AQUI = os.path.dirname(os.path.abspath(__file__))
OFERTA = os.path.expanduser('~/Desktop/Vidas Pasadas')
BROLL = f'{OFERTA}/.taller/vsl/broll'
SALIDA = f'{OFERTA}/portugues/producto'
TMP = '/private/tmp/claude-501/s/845739333581/scratchpad/ebooks_pt'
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
            f'<div class="autor">Elias Varela · Numerólogo</div></div></section>')

def tipografia(t):
    return t

def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{CSS}</style></head><body>{tipografia("".join(paginas))}</body></html>'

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

MAPA = 'Mapa das Vidas Passadas'
LEGAL = 'Este conteúdo é de natureza espiritual e de entretenimento e serve para reflexão pessoal. Não substitui aconselhamento médico, psicológico, jurídico nem financeiro.'

def mapa():
    P = [tapa('03', 'O teu registo kármico', 'Mapa das<br><i>Vidas<br>Passadas</i>', 'De que vida vem a tua dívida e como a fechar')]
    P.append(pagina("""
<div class="kick">Antes de começares</div><h2>Uma carta para ti</h2>
<p>Se tens este Mapa nas mãos, estás a fazer algo que muita gente adia a vida inteira: <b>olhar de perto para aquilo que se repete</b>.</p>
<p>Durante anos dás tudo, trabalhas, poupas, cuidas dos outros. E mesmo assim há sempre algo que leva o que devia chegar até ti. Não é falta de esforço. Na numerologia kármica chamamos-lhe uma dívida antiga: algo que ficou em aberto noutra vida e que se faz sentir nesta.</p>
<p>Nestas páginas vais descobrir o que os teus números escondem: <b>quem és nessa vida</b>, que <b>nome tens</b>, <b>quantas vidas ainda se fazem sentir em ti</b> e qual deixou a dívida mais pesada, <b>quem da tua vida de hoje já caminhou ao teu lado</b> e também o teu <b>sinal</b>.</p>
<p>Lê devagar, de preferência num momento calmo, com algo quente para beber. Algumas coisas vão falar contigo logo; outras só ganham sentido com o tempo.</p>
<p>Não precisas de saber nada nem de repetir nada. A tua parte é ler e anotar os teus sinais.</p>
<div class="firma">Elias Varela</div>
<div class="orn">✦ ✦ ✦</div>
<p class="small">O Mapa faz parte do Ritual de Saldo Kármico. Com ele recebes três presentes: <i>O Alívio da Primeira Noite</i> (áudio), <i>O Mapa dos Vínculos Kármicos</i> e <i>O Calendário dos teus Dias de Maior Força</i>.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">Passo 1</div><h2>Encontra os teus três números</h2>
<p>Saem da tua data de nascimento e do teu nome, ou seja, dos mesmos dados que deste no teste:</p>
<div class="caja" style="padding:2mm 4mm;margin:2mm 0;line-height:1.45"><h3 style="margin-top:0">1 · O número do teu caminho</h3>
<p>Soma <b>todos os algarismos</b> da tua data de nascimento. Se o resultado for maior do que 9, continua a somar até ficar um só algarismo.</p>
<h3>2 · O número do teu dia</h3>
<p>Pega só no <b>dia</b> em que nasceste e faz o mesmo (23 dá 2 + 3 = 5).</p>
<h3>3 · O teu número kármico</h3>
<p>Soma o número do teu caminho, o número do teu dia e o <b>número de letras do teu nome</b> (tal como o escreveste no teste, com espaços) e reduz tudo a um algarismo. <b>É o número que no teste ainda estava fechado.</b></p></div>
<div class="caja violeta"><b>Exemplo:</b> Maria, nascida a 14 de abril de 1968.<br>
Caminho: 1+4+0+4+1+9+6+8 = 33 → 3+3 = <b>6</b><br>
Dia: 14 → 1+4 = <b>5</b><br>
Kármico: 6 + 5 + 5 letras (M-a-r-i-a) = 16 → 1+6 = <b>7</b></div>
<p style="margin:2.5mm 0 0"><b>Escreve os teus:</b></p>
<div class="fila"><div class="casillero"><small>Caminho</small><div class="v"></div></div><div class="casillero"><small>Dia</small><div class="v"></div></div><div class="casillero"><small>Kármico</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">Passo 2</div><h2>Como funciona o teu saldo</h2>
<img class="fotito" src="{img('52')}">
<p>O Ritual de Saldo Kármico tem três passos, sempre pela mesma ordem:</p>
<p><b>1. Encontrar a dívida.</b> O teste mostra uma vida, a que hoje mais pesa sobre ti. Uma dívida destas raramente vem sozinha, por isso o Mapa traz todas.</p>
<p><b>2. Fechar cada dívida, uma a uma.</b> É um gesto que a linhagem do Mestre Salim guarda há gerações. Não há magia negra nem nada contra a tua fé.</p>
<p><b>3. Ter tudo preto no branco.</b> É exatamente isso este Mapa: quem és nessa vida, que dívida ficou aberta e que gesto ajuda a fechá-la.</p>
<div class="caja"><b>A tua parte:</b> lê com calma o teu registo, ouve esta noite o áudio <i>O Alívio da Primeira Noite</i> e anota os teus sinais nos próximos dias (o espaço para isso está no fim do Mapa).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">Nove registos</div><h2>Antes de leres o teu número</h2>
<p>Cada número kármico guarda um registo: uma vida que deixou uma marca tão funda que atravessou o tempo. Em cada um encontras:</p>
<ul class="cobro">
<li><b>Quem és nessa vida:</b> a época, o lugar e o teu papel.</li>
<li><b>O nome que tens:</b> três possibilidades. Fica com o que te tocar por dentro ao lê-lo.</li>
<li><b>A dívida que ficou aberta</b> e <b>quantas vidas ainda se fazem sentir em ti</b>.</li>
<li><b>Onde se faz sentir hoje:</b> no dinheiro, no amor, no corpo ou na paz. Repara na área que escolheste no teste.</li>
<li><b>Quem caminhou ao teu lado:</b> alguém da tua vida de hoje.</li>
<li><b>O teu sinal:</b> um momento em que vale a pena parar.</li>
</ul>
<div class="caja violeta">Lê primeiro o teu próprio registo. Depois, se quiseres, os das pessoas que amas: no <i>Mapa dos Vínculos Kármicos</i> mostro-te como calcular os números delas.</div>
<p class="small">As épocas e os lugares são a forma como os teus números descrevem essa vida. Não tens de te «lembrar» de nada. Repara no que sentes hoje.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Número kármico {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>Quem és nessa vida</h3><p>{e(r['quien'])}</p>
<h3>O nome que tens</h3>
<div class="nombres"><div><small>Se és mulher</small>{e(r['nombres'][0])}</div><div><small>Se és homem</small>{e(r['nombres'][1])}</div></div>
<h3>A dívida que ficou aberta</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'Registo {n}'))
        P.append(pagina(f"""
<div class="kick">Número kármico {n} · continuação</div>
<h3 style="margin-top:0">Onde se faz sentir hoje</h3><ul class="cobro">{cobro}</ul>
<h3>Quem caminhou ao teu lado</h3><p>{e(r['quien_hoy'])}</p>
<h3>O teu sinal</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>O gesto que fecha esta dívida:</b> {GESTOS[n]}</div>
""", f'Registo {n}'))
    P.append(pagina("""
<div class="kick">Depois do saldo</div><h2>O teu caminho, dia a dia</h2>
<div class="caja"><h3 style="margin-top:0">As primeiras noites</h3><p>Ouves o áudio e deixas o corpo descansar. Deitas-te e respiras com mais calma. Não é preciso mais nada.</p>
<h3>A primeira semana</h3><p>Lês o teu registo, de preferência mais do que uma vez. Começas a reparar no que se repete: as mesmas situações, os mesmos pensamentos.</p>
<h3>As semanas seguintes</h3><p>Fazes o gesto do teu registo e manténs o diário de sinais. Uma frase por dia chega.</p>
<h3>Ao fim de trinta dias</h3><p>Voltas à primeira página do diário e comparas. O que vês hoje de outra maneira? O que já não pesa sobre ti?</p></div>
<p class="small">Cada pessoa vai ao seu ritmo. É um caminho até ti e não uma promessa de dinheiro nem de acontecimentos. Se num dia te faltar a força, pousa o Mapa e volta quando quiseres.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">O teu diário de sinais</div><h2>Anota o que acontece</h2>
<p class="small">A data e o que aconteceu. Mesmo que pareça coincidência.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">Para terminar</div><h2>O que o Mestre Salim me disse</h2>
<p>Na noite em que a minha própria dívida se fechou, o Mestre Salim disse-me algo que nunca vou esquecer:</p>
<p class="senal">«O que o cobrador leva não te tira o teu valor. O teu valor esteve sempre aqui. Só estava tapado.»</p>
<p style="margin-top:3mm">Uma folha de papel não muda uma vida. A vida muda quando olhas de outra forma para a tua história e deixas de carregar o que podes pousar.</p>
<p>Guarda este Mapa. Volta a ele quando duvidares.</p>
<div class="firma">Com carinho, Elias</div>
<div class="caja" style="margin-top:6mm"><b>Garantia de aperto de mão.</b> Se em qualquer momento dos 30 dias sentires que não é para ti, responde ao e-mail com a confirmação da tua compra e devolvemos-te cada cêntimo. Sem perguntas. Os três presentes ficam contigo na mesma.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "Esta semana, entrega a alguém uma tarefa que fazes sempre tu e deixa que essa pessoa a faça à maneira dela.",
2: "Diz a uma pessoa, com calma e numa só frase, aquilo que costumas calar.",
3: "Faz algo com as tuas próprias mãos e assina-o com o teu nome. Mostra-o a uma pessoa.",
4: "Durante um dia, não carregues preocupações alheias. Responde a cada pedido: «Vou pensar e depois digo-te.»",
5: "Liga a alguém que um dia esperou por ti. Sem motivo. Só para perguntar como está.",
6: "Pede a alguém uma pequena coisa para ti e aceita-a sem te justificares.",
7: "Partilha algo que sabes e que possa ser útil a alguém, mesmo que ninguém te pergunte.",
8: "Deixa ir uma pequena conta: um favor, um ressentimento ou a razão numa discussão antiga. Escreve como te sentes com isso.",
9: "Despede-te de algo que acabou sem uma palavra: escreve uma carta que não precisas de enviar.",
}

TIPOS = {
 'Espelho': ("Têm o mesmo número: um vê-se no outro. Por isso entendem-se sem palavras… e por isso às vezes há faíscas sem ninguém saber porquê.", "A dívida do espelho é o orgulho: ninguém quer ceder primeiro.", "Cede uma vez, numa coisa pequena, e não peças nada em troca."),
 'Complemento': ("Os vossos números somam dez: completam-se. O que falta a um, traz o outro.", "A dívida do complemento é a dependência: um carrega o que o outro não faz.", "Cada um volta a pegar na sua própria parte, mesmo que no início custe."),
 'Companheiros de caminho': ("Os vossos números estão lado a lado: noutra vida caminham juntos, no mesmo ofício ou na mesma família.", "A dívida dos companheiros é a rivalidade: quem chegou mais longe, quem fez mais.", "Diz em voz alta a essa pessoa uma coisa que ela faz bem."),
 'Dívida de cuidado': ("Numa vida passada, um de vocês cuida do outro e dá tudo. Por isso hoje há ternura entre vocês, mas às vezes também ressentimento.", "A dívida do cuidado é a cobrança: «Depois de tudo o que fiz por ti.»", "Agradece o que recebeste dessa pessoa e larga o que ela recebeu de ti. O que se deu, está dado."),
 'Mestre e discípulo': ("Um de vocês tem de ensinar algo ao outro. Nem sempre é o mais velho: às vezes o mais novo é o mestre.", "A dívida de mestre e discípulo é a distância: um sente que o outro não o ouve.", "Pergunta a essa pessoa o que aprendeu contigo e diz-lhe o que tu aprendes com ela."),
}
def tipo(a, b):
    if a == b: return 'Espelho'
    if a + b == 10: return 'Complemento'
    if abs(a - b) == 1: return 'Companheiros de caminho'
    if (a + b) % 3 == 0: return 'Dívida de cuidado'
    return 'Mestre e discípulo'
ABREV = {'Espelho': 'E', 'Complemento': 'C', 'Companheiros de caminho': 'P', 'Dívida de cuidado': 'D', 'Mestre e discípulo': 'M'}
VINCULOS = 'Mapa dos Vínculos Kármicos'

def vinculos():
    F = VINCULOS
    P = [tapa('33', 'Presente 2', 'Mapa dos<br><i>Vínculos<br>Kármicos</i>', 'Quem da tua família carrega contigo uma dívida antiga')]
    P.append(pagina("""
<div class="kick">Para que serve este presente</div><h2>Quando a dívida toca também os outros</h2>
<p>Às vezes uma dívida antiga não fica só numa pessoa: <b>toca também quem lhe é próximo</b>. Há pessoas na família que a carregam contigo, e daí vem aquela distância, aquela tensão ou tristeza que ninguém sabe explicar.</p>
<p>Pensa na Rosa, de quem falo no vídeo. É só um exemplo, mas talvez conheças alguém assim: o filho dela não aparece há quase dois anos. Em números assim, a mais pesada é muitas vezes a dívida para com os mais próximos. Então começa-se precisamente por ele.</p>
<p>Com este Mapa vês, pessoa a pessoa, <b>que vínculo kármico vos une</b>, que dívida fica aberta entre vocês com mais frequência e <b>que gesto a pode aliviar</b>.</p>
<div class="caja violeta"><b>O que precisas:</b> o teu número kármico (encontra-lo com o Mapa das Vidas Passadas) e a data de nascimento e o nome da outra pessoa.</div>
""", F))
    P.append(pagina("""
<div class="kick">Passo 1</div><h2>Calcula o número da outra pessoa</h2>
<p>Exatamente como o teu:</p>
<p><b>Caminho:</b> todos os algarismos da data de nascimento, reduzidos a um.<br><b>Dia:</b> o dia do nascimento, reduzido a um algarismo.<br><b>Kármico:</b> caminho + dia + número de letras do nome, reduzido a um algarismo.</p>
<div class="caja"><b>Exemplo:</b> Manuel, nascido a 2 de setembro de 1991.<br>Caminho: 0+2+0+9+1+9+9+1 = 31 → <b>4</b> · Dia: <b>2</b> · Kármico: 4 + 2 + 6 letras = 12 → <b>3</b></div>
<p>Escreve aqui as pessoas que mais te importam:</p>
<table><tr><th>Nome</th><th>Número kármico</th><th>Vínculo</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 8 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">Passo 2</div><h2>Encontra o vosso vínculo na tabela</h2>
<p>Procura o teu número na coluna da esquerda e o número da outra pessoa na linha de cima. A letra mostra-te que vínculo vos une.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>E</b> Espelho · <b>C</b> Complemento · <b>P</b> Companheiros de caminho · <b>D</b> Dívida de cuidado · <b>M</b> Mestre e discípulo</p>
<div class="caja">Não há vínculos «maus». Cada um traz algo bonito, e cada um pode ter a sua dívida. Saber que dívida é já é meio caminho. A outra metade é o gesto que encontras em cada vínculo.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">Vínculo · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>O que vos une</h3><p>{e(que)}</p>
<h3>A dívida que costuma ficar aberta</h3><p>{e(cuenta)}</p>
<h3>O gesto que a alivia</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>Em que podes reparar:</b> se falam um pouco mais tempo um com o outro, se temas que acabavam sempre em discussão já se conseguem conversar com calma e como te sentes depois de uma conversa assim.</div>
<h3>As minhas notas</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">Para cada vínculo</div><h2>A carta que não envias</h2>
<p>Se alguma coisa entre vocês está presa e não sabes por onde começar, começa aqui.</p>
<p><b>1.</b> Numa noite calma, escreve uma carta a essa pessoa, à mão e sem enfeitar nada: o que te magoa, o que te falta, o que nunca se pôde dizer.</p>
<p><b>2.</b> Escreve no fim: <em>«O que ficou aberto entre nós, nesta vida ou noutra, pode fechar-se hoje.»</em></p>
<p><b>3.</b> Não a envies. Dobra-a três vezes e guarda-a num envelope durante sete dias.</p>
<p><b>4.</b> Ao sétimo dia, lê-a outra vez. Se lá estiver algo que queres mesmo dizer, di-lo com as tuas palavras. Se não, rasga-a.</p>
<div class="caja violeta">Não controlamos o que a outra pessoa faz. Controlamos a atitude com que entramos na conversa. Muitas vezes, isso basta para pegar no telefone.</div>
<p class="small" style="margin-top:4mm">Se uma relação te faz mal, não tens de a reparar. A tua segurança vem primeiro. {LEGAL}</p>
""", F))
    portada(f'Presente 2 - {VINCULOS}', P[0]); a_pdf('vinculos.html', f'Presente 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

MESES = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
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
QUE_HACER = {1: "começar algo novo, apresentar uma ideia, dar o primeiro passo", 2: "negociar, pedir algo, fazer as pazes com alguém",
             3: "mostrar o que fazes e tomar a palavra", 4: "pôr em ordem as contas da casa e os papéis",
             5: "partir, mudar de rumo, arriscar", 6: "família e casa: cuidar dos outros e deixar que cuidem de ti",
             7: "aprender, decidir com a cabeça fria, pedir conselho", 8: "exigir a tua parte e fechar assuntos de dinheiro",
             9: "encerrar etapas, despedir-te do passado, perdoar"}
CALENDARIO = 'Calendário dos teus Dias de Maior Força'

def calendario_():
    F = f'Calendário {ANIO}'; sm = sum(int(c) for c in f'1503{ANIO}')
    P = [tapa('100', f'Presente 3 · {ANIO}', 'Calendário<br><i>dos teus Dias<br>de Maior<br>Força</i>', 'O ano inteiro, calculado a partir do teu número')]
    P.append(pagina(f"""
<div class="kick">Como usá-lo</div><h2>Nem todos os dias são iguais</h2>
<p>Há dias no mês que, segundo a numerologia, te são mais favoráveis do que outros. São aqueles em que <b>o número do dia é igual ao teu número kármico</b>.</p>
<p>Neste calendário encontras, para o ano inteiro de {ANIO}:</p>
<div class="caja"><p><b>✦ Os teus dias de maior força.</b> Para o que é importante: pedir, começar, decidir.</p>
<p style="margin:0"><b>○ Os teus dias de fecho.</b> Para largar: acabar o que ficou pendente, perdoar, despedir-te do passado.</p></div>
<h3>Como calcular o número de um dia</h3>
<p>Soma todos os algarismos da data e reduz a um. Por exemplo, 15 de março de {ANIO}: 1+5+0+3+{'+'.join(str(ANIO))} = {sm} → <b>{red(sm)}</b>.</p>
<div class="caja violeta">Vai à página do teu número kármico (encontra-lo com o Mapa das Vidas Passadas) e marca os teus dias num calendário normal. Não tens de virar nada do avesso: guarda simplesmente para esses dias o que te é mais importante.</div>
""", F))
    for n in range(1, 10):
        f, c = dias_fuerza(n), dias_cierre(n)
        filas = ''.join(f'<tr><td style="text-align:left;font-weight:600">{MESES[m-1]}</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">Número kármico {n} · {ANIO}</div><h2>Os teus dias de maior força</h2>
<p class="small" style="max-width:92mm">Um bom momento para: <b>{QUE_HACER[n]}</b>.</p>
<table class="cal"><tr><th style="width:26%">Mês</th><th>✦ Dias de força</th><th style="width:30%">○ Fecho</th></tr>{filas}</table>
""", f'{F} · Número {n}'))
    P.append(pagina(f"""
<div class="kick">Um conselho do Elias</div><h2>Como aproveitar bem o teu dia</h2>
<p><b>Na noite anterior:</b> escreve num papel uma coisa que queres pôr em andamento.</p>
<p><b>No próprio dia:</b> liga, escreve, pede. Faz aquilo que andas a adiar há muito tempo.</p>
<p><b>À noite:</b> escreve no diário de sinais o que aconteceu, mesmo que tenha sido uma coisa pequena.</p>
<div class="caja">Nos dias de fecho, não comeces nada novo. Usa-os para terminar: devolver o que pediste emprestado, tratar do que ficou pendente, pedir perdão ou perdoar.</div>
<p>E se algo urgente calhar num dia comum? Então faz. O calendário serve para te ajudar, não para te travar.</p>
<p class="small" style="margin-top:4mm">Não adies decisões de saúde nem de dinheiro por causa do calendário. {LEGAL}</p>
""", F))
    portada(f'Presente 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'Presente 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def presente1():
    portada('Presente 1 - O Alívio da Primeira Noite', tapa('47', 'Presente 1 · Viagem guiada em áudio', 'O Alívio<br><i>da Primeira Noite</i>', 'Dez minutos para largar a dívida e dormir'))

if __name__ == '__main__':
    mapa(); vinculos(); calendario_(); presente1()
