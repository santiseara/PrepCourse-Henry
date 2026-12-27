# -*- coding: utf-8 -*-
# Ebooks coreanos (ko-KR) de Vidas Pasadas: base de build_sk.py (CSS y PDF) con Noto KR incrustada.
# Uso: python3 build_ko.py mapa|inyeon|calendario|seonmul1
import os, re, sys, subprocess
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, A + '/../ebooks-sk']
import build_sk as B
from contenido_mapa_ko import REGISTROS
B.SALIDA = f'{B.OFERTA}/coreano/producto'
FUENTES = f'{B.OFERTA}/coreano/.taller/fonts'   # instancias estáticas 400/600 de las Noto KR variables
B.TMP = os.environ.get('TMPDIR', '/tmp').rstrip('/') + '/ebooks_ko_' + (sys.argv[1] if len(sys.argv) > 1 else 'x')
os.makedirs(B.SALIDA, exist_ok=True); os.makedirs(B.TMP, exist_ok=True)
e, img, red, pagina, portada = B.e, B.img, B.red, B.pagina, B.portada
SER = "'KSerif','Nanum Myeongjo',AppleMyungjo,serif"; SAN = "'KSans','Apple SD Gothic Neo',sans-serif"
CARAS = ''.join(f"@font-face{{font-family:'{n}';font-weight:{r};src:url('file://{FUENTES.replace(' ', '%20')}/{f}-{w}.ttf')}}\n"
                for n, f in (('KSerif', 'NotoSerifKR'), ('KSans', 'NotoSansKR')) for w, r in ((400, '100 500'), (600, '600 900')))
B.CSS = CARAS + (B.CSS.split("&display=swap');", 1)[1].replace('Fraunces,serif', SER).replace('Inter,sans-serif', SAN)
         .replace('font-style:italic', 'font-style:normal').replace('text-transform:uppercase', '').replace('hyphens:auto', 'hyphens:none')) + """
body{font-size:10.8pt;line-height:1.72;word-break:keep-all;overflow-wrap:anywhere;font-synthesis:none}
p,li,.caja,.senal{text-wrap:pretty}
h1,h2,h3{line-height:1.36;font-weight:600;text-wrap:balance}
h2{font-size:18pt;font-weight:600}
h3{font-size:12pt;margin:3.8mm 0 1mm}
p{margin-bottom:2.3mm}
i,em{font-style:normal}
em,b{font-weight:600}
.kick{letter-spacing:.02em;font-weight:600;font-size:8pt}
.folio{letter-spacing:.04em}
.senal{font-size:11.4pt;line-height:1.7}
.small{font-size:9pt;line-height:1.65}
.tapa h1{font-size:36pt;font-weight:600;line-height:1.28}
.tapa h1 i{font-weight:600}
.tapa .sup{letter-spacing:.08em;font-size:9.5pt}
.tapa .sub{font-size:11pt;line-height:1.65}
.tapa .autor{letter-spacing:.06em;font-size:9.5pt}
.casillero small,.nombres small{letter-spacing:.02em;font-size:7.4pt}
.nombres div{font-size:9.6pt}
table.cal td{padding:1.9mm 1mm}
.firma{text-align:right}
"""
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{B.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">수비학자 서정훈</div></div></section>')
B.tapa = tapa
def junta(h):  # la partícula que sigue a una comilla de cierre no se separa de ella («…게요”라고»)
    return re.sub(r'([^\s<>]{1,14}[”’][가-힣]+)', r'<span style="white-space:nowrap">\1</span>', h)
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{B.CSS}</style></head><body>{junta("".join(paginas))}</body></html>'
B.documento = documento
def _pdf(nombre_html, nombre_pdf, doc, carpeta=None):
    # Chrome a veces termina con código 2 al cerrar, con el PDF ya escrito: se controla el archivo, no el código de salida
    h = f'{B.TMP}/{nombre_html}'; open(h, 'w', encoding='utf-8').write(doc)
    out = f'{carpeta or B.SALIDA}/{nombre_pdf}'
    if os.path.exists(out): os.remove(out)
    r = subprocess.run([B.CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                        f'--user-data-dir={B.TMP}/chrome', f'--print-to-pdf={out}', f'file://{h}'], capture_output=True, text=True)
    assert os.path.exists(out) and b'%%EOF' in open(out, 'rb').read()[-64:], r.stderr[-500:]
    print('ok', out, os.path.getsize(out) // 1024, 'KB'); return out
B.a_pdf = _pdf
def a_pdf(h, p, d): return _pdf(h, p, d)

MAPA = '전생 지도'
LEGAL = '이 책은 영적인 즐거움과 자기 성찰을 위한 읽을거리입니다. 의료·심리·법률·재정 전문가의 조언을 대신하지 않습니다.'

def mapa():
    P = [tapa('03', '당신의 카르마 기록', '전생<br><i>지도</i>', '당신의 빚은 어느 생에서 왔는가,<br>그리고 어떻게 청산하는가')]
    P.append(pagina("""
<div class="kick">시작하기 전에</div><h2>당신에게 보내는 편지</h2>
<p>이 지도를 손에 든 당신은 많은 사람이 평생 미루기만 하는 일을 지금 시작하고 있습니다. <b>되풀이되는 것을 가까이에서 들여다보는 일</b>입니다.</p>
<p>오랜 세월 온 힘을 다해 일하고, 아끼고, 사람들을 돌보며 살아왔습니다. 그런데도 당신에게 와야 할 것을 늘 무언가가 가져가 버렸지요. 노력이 부족해서가 아닙니다. 카르마 수비학에서는 그것을 ‘오래된 빚’이라고 부릅니다. 다른 생에서 청산되지 않은 채 남아 지금의 생까지 울리고 있는 것입니다.</p>
<p>다음 장부터는 당신의 숫자에 숨어 있던 것을 알게 됩니다. <b>그 생에서 누구였는지</b>, <b>어떤 이름으로 불렸는지</b>, <b>몇 번의 생이 지금도 울리고 있는지</b>. 어느 생이 가장 무거운 빚을 남겼는지, <b>지금 곁에 있는 누가 그때도 함께 걸었는지</b>. 그리고 오직 당신만의 <b>징표</b>까지.</p>
<p>천천히 읽어 주세요. 조용한 시간에 따뜻한 차라도 한 잔 놓고서요. 곧바로 마음에 와닿는 대목도 있고, 시간이 지나야 뜻을 알게 되는 대목도 있을 겁니다.</p>
<p>미리 알아야 할 것도, 외워야 할 주문도 없습니다. 하실 일은 읽는 것, 그리고 징표를 적어 두는 것. 그것뿐입니다.</p>
<div class="firma">서정훈</div>
<p class="small" style="margin-top:4mm">이 지도는 ‘카르마 청산 의식’의 일부입니다. 세 가지 선물인 ‘오늘 밤의 평온’(음성), ‘카르마 인연 지도’, ‘힘이 모이는 날 달력’과 함께 보시면 좋습니다.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">1단계</div><h2>세 개의 숫자 찾기</h2>
<p>필요한 것은 생년월일과 이름입니다. 전생 테스트에 입력한 그대로 쓰시면 됩니다.</p>
<div class="caja" style="padding:2.4mm 4mm;margin:2mm 0;line-height:1.6"><h3 style="margin-top:0">1 · 운명수</h3>
<p>생년월일의 <b>모든 숫자</b>를 더합니다(양력으로 계산합니다). 9보다 크면 한 자리가 될 때까지 계속 더합니다.</p>
<h3>2 · 생일수</h3>
<p>태어난 <b>‘날’만</b> 가지고 똑같이 합니다(23일이면 2+3=5).</p>
<h3>3 · 카르마 수</h3>
<p style="margin-bottom:0">운명수와 생일수, 그리고 <b>테스트에 입력한 이름의 글자 수</b>를 더해 한 자리로 만듭니다. 성은 빼고 이름만 셉니다. ‘영숙’이면 두 글자입니다. <b>테스트에서 아직 밝혀지지 않았던 숫자가 바로 이것입니다.</b></p></div>
<div class="caja violeta" style="padding:3mm 4.5mm"><b>예:</b> 영숙 씨, 1968년 4월 14일생<br>
운명수: 1+9+6+8+4+1+4=33 → 3+3=<b>6</b><br>
생일수: 14 → 1+4=<b>5</b><br>
카르마 수: 6+5+2(영·숙, 두 글자)=13 → 1+3=<b>4</b></div>
<p style="margin:2mm 0 0"><b>당신의 숫자를 적어 보세요.</b></p>
<div class="fila"><div class="casillero"><small>운명수</small><div class="v"></div></div><div class="casillero"><small>생일수</small><div class="v"></div></div><div class="casillero"><small>카르마 수</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">2단계</div><h2>청산은 이렇게 이루어집니다</h2>
<img class="fotito" style="height:40mm" src="{img('52')}">
<p>카르마 청산 의식에는 세 단계가 있습니다. 순서는 언제나 같습니다.</p>
<p><b>1. 빚을 찾습니다.</b> 전생 테스트에서 보여 드린 것은 지금 가장 무겁게 누르고 있는 생 하나였습니다. 하지만 이런 빚이 하나만 오는 경우는 거의 없습니다. 그래서 지도에는 모두 담았습니다.</p>
<p><b>2. 빚을 하나씩 청산합니다.</b> 셀림 스승님의 가문이 여러 세대에 걸쳐 지켜 온 방법입니다. 굿이나 부적이 아니며, 당신의 신앙에 어긋나는 것도 아닙니다.</p>
<p><b>3. 모든 것을 또렷하게 글로 남깁니다.</b> 그것이 바로 이 지도입니다. 그 생에서 누구였는지, 어떤 빚이 남았는지, 무엇을 하면 청산에 도움이 되는지 적혀 있습니다.</p>
<div class="caja"><b>하실 일:</b> 내 기록을 천천히 읽습니다. 오늘 밤에는 음성 ‘오늘 밤의 평온’을 듣습니다. 그리고 앞으로 며칠 동안 징표를 적어 둡니다(적는 자리는 책 맨 뒤에 있습니다).</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">아홉 개의 기록</div><h2>내 숫자를 읽기 전에</h2>
<p>카르마 수마다 하나의 기록이 있습니다. 시간을 건너 남을 만큼 깊은 흔적을 새긴 생입니다. 각 기록에는 다음 내용이 담겨 있습니다.</p>
<ul class="cobro">
<li><b>그 생의 당신:</b> 시대와 장소, 그리고 맡았던 역할.</li>
<li><b>당신의 이름:</b> 세 가지 후보가 있습니다. 읽었을 때 마음에 닿는 것을 고르세요.</li>
<li><b>남겨진 빚</b>, 그리고 <b>지금도 울리고 있는 생의 수</b>.</li>
<li><b>지금 어디에서 나타나는가:</b> 돈, 사랑, 건강, 평온. 테스트에서 고르신 것을 특히 눈여겨보세요.</li>
<li><b>곁에서 함께 걷던 사람:</b> 지금 당신 가까이에 있는 누군가.</li>
<li><b>당신의 징표:</b> 잠시 멈춰 설 때.</li>
</ul>
<div class="caja violeta">먼저 내 기록부터 읽으세요. 그다음에 괜찮으시면 소중한 사람들의 기록도 읽어 보세요. 그분들의 숫자를 구하는 방법은 ‘카르마 인연 지도’에서 알려 드립니다.</div>
<p class="small">시대와 장소는 숫자가 그 생을 그려 내는 모습입니다. 무언가를 ‘기억해 낼’ 필요는 없습니다. 지금 무엇이 느껴지는지, 거기에 마음을 두세요.</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b> {e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">카르마 수 {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>그 생의 당신</h3><p>{e(r['quien'])}</p>
<h3>당신의 이름</h3>
<div class="nombres"><div><small>여성이라면</small>{e(r['nombres'][0]).replace(' · ', '&nbsp;· ')}</div><div><small>남성이라면</small>{e(r['nombres'][1]).replace(' · ', '&nbsp;· ')}</div></div>
<h3>남겨진 빚</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'기록 {n}'))
        P.append(pagina(f"""
<div class="kick">카르마 수 {n} · 이어서</div>
<h3 style="margin-top:0">지금 어디에서 나타나는가</h3><ul class="cobro">{cobro}</ul>
<h3>곁에서 함께 걷던 사람</h3><p>{e(r['quien_hoy'])}</p>
<h3>당신의 징표</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>이 빚을 청산하는 실천:</b> {GESTOS[n]}</div>
""", f'기록 {n}'))
    P.append(pagina("""
<div class="kick">청산, 그 후</div><h2>하루하루, 당신의 길</h2>
<div class="caja"><h3 style="margin-top:0">처음 며칠 밤</h3><p>음성을 들으며 몸을 쉬게 합니다. 누워서 평소보다 조용히 숨을 쉽니다. 그것만으로 충분합니다.</p>
<h3>처음 일주일</h3><p>내 기록을 읽습니다. 되도록 여러 번 읽어 보세요. 같은 장면, 같은 생각. 무엇이 되풀이되고 있는지 알아차리기 시작합니다.</p>
<h3>이어지는 몇 주</h3><p>기록에 적힌 실천을 하고 징표 일기를 씁니다. 하루에 한 줄이면 됩니다.</p>
<h3>삼십 일 뒤</h3><p style="margin-bottom:0">일기의 첫 장으로 돌아가 비교해 봅니다. 지금 다르게 보이는 것은 무엇인가요? 더는 무겁지 않은 것은 무엇인가요?</p></div>
<p class="small">걷는 속도는 사람마다 다릅니다. 이것은 나 자신에게 돌아가는 길이며, 돈이나 어떤 일이 일어날 것을 약속하지 않습니다. 가다가 지치면 지도를 덮어 두었다가 마음이 내킬 때 다시 펼치세요.</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">징표 일기</div><h2>일어난 일을 적어 두세요</h2>
<p class="small">날짜와 있었던 일을 적습니다. 우연처럼 보이는 일도 적어 두세요.</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">마치며</div><h2>셀림 스승님의 말씀</h2>
<p>제 빚이 청산되던 밤, 셀림 스승님은 잊지 못할 한마디를 해 주셨습니다.</p>
<p class="senal">“빚쟁이가 가져간 것은 정훈 씨의 가치가 아닙니다. 가치는 늘 여기 있었어요. 가려져 있었을 뿐입니다.”</p>
<p style="margin-top:3mm">종이 한 장이 인생을 바꾸지는 않습니다. 내 이야기를 다른 눈으로 바라보고, 내려놓아도 되는 것을 더는 짊어지지 않을 때 인생은 달라지기 시작합니다.</p>
<p>이 지도를 가까이에 두세요. 마음이 흔들릴 때면 언제든 다시 펼쳐 보세요.</p>
<div class="firma">마음을 담아, 서정훈</div>
<div class="caja" style="margin-top:6mm"><b>악수를 나누는 마음으로 드리는 약속.</b> 삼십 일 안에 언제든 나와 맞지 않는다고 느끼시면 구매 확인 메일에 답장해 주세요. 전액 돌려드립니다. 이유는 묻지 않습니다. 세 가지 선물은 그대로 가지셔도 됩니다.</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "늘 직접 하던 일 하나를 이번 주에는 다른 사람에게 맡기세요. 그 사람의 방식대로 하게 두세요.",
2: "평소 같으면 삼켰을 말을 한 사람에게, 차분하게, 딱 한마디만 전하세요.",
3: "내 손으로 무언가를 만들고 거기에 내 이름을 적으세요. 그리고 누구 한 사람에게 보여 주세요.",
4: "하루만 남의 걱정을 짊어지지 않고 지내세요. 부탁을 받으면 모두 “조금 생각해 보고 다시 말씀드릴게요”라고 대답합니다.",
5: "예전에 당신을 기다려 주었던 사람에게 전화를 거세요. 용건은 없어도 됩니다. “잘 지내?”라고 묻기만 하세요.",
6: "나를 위한 작은 일 하나를 누군가에게 부탁하세요. 그리고 미안하다는 말 없이 받으세요.",
7: "내가 아는 것 가운데 누군가에게 도움이 될 만한 것을 하나, 묻지 않아도 나누어 주세요.",
8: "받아야 할 작은 것을 하나 놓아주세요. 베풀었던 일, 묵은 서운함, 오래된 말다툼에서 ‘내가 옳았다’는 마음. 그리고 어떤 기분이 들었는지 적어 둡니다.",
9: "말 한마디 없이 끝나 버린 것에 작별을 고하세요. 편지를 씁니다. 부치지 않아도 됩니다.",
}

TIPOS = {
 '거울': ("두 사람의 숫자가 같습니다. 상대에게서 내 모습이 보입니다. 그래서 말하지 않아도 통하고, 또 그래서 까닭 없이 부딪치기도 합니다.", "거울의 빚은 고집입니다. 어느 쪽도 먼저 굽히고 싶어 하지 않습니다.", "한 번만, 작은 일에서 먼저 져 주세요. 돌아올 것은 바라지 말고요."),
 '서로를 채우는 인연': ("두 사람의 숫자를 더하면 십이 됩니다. 서로를 채워 주는 인연입니다. 한쪽에 없는 것을 다른 쪽이 가지고 있습니다.", "서로를 채우는 인연의 빚은 의존입니다. 한 사람이 하지 않는 일을 다른 한 사람이 떠안게 됩니다.", "각자 자기 몫을 되찾아 오세요. 처음에는 조금 힘들더라도요."),
 '함께 걷는 동행': ("두 사람의 숫자는 바로 이웃해 있습니다. 다른 생에서 같은 일을 하거나 한 가족으로 함께 걸었던 사이입니다.", "동행의 빚은 겨루는 마음입니다. 누가 더 멀리 갔는지, 누가 더 많이 했는지.", "그 사람이 잘하는 것을 하나, 소리 내어 말해 주세요."),
 '돌봄의 인연': ("전생에서 한 사람이 다른 한 사람을 돌보며 모든 것을 쏟았습니다. 그래서 지금 두 사람 사이에는 다정함이 있고, 때로는 원망도 있습니다.", "돌봄의 인연에 남는 빚은 탓하는 말입니다. “내가 너한테 어떻게 했는데.”", "그 사람에게서 받은 것에 고맙다고 말하세요. 그리고 그 사람에게 준 것은 놓아주세요. 준 것은 준 것입니다."),
 '스승과 제자': ("한 사람이 다른 한 사람에게 가르칠 것을 가지고 있습니다. 꼭 나이가 많은 쪽은 아닙니다. 젊은 쪽이 스승일 때도 있습니다.", "스승과 제자의 빚은 거리감입니다. 한쪽이 ‘내 말을 듣지 않는다’고 느낍니다.", "그 사람에게 “나한테서 배운 게 있다면 뭐야?”라고 물어보세요. 그리고 내가 그 사람에게서 배운 것도 말해 주세요."),
}
def tipo(a, b):
    if a == b: return '거울'
    if a + b == 10: return '서로를 채우는 인연'
    if abs(a - b) == 1: return '함께 걷는 동행'
    if (a + b) % 3 == 0: return '돌봄의 인연'
    return '스승과 제자'
ABREV = {'거울': '거울', '서로를 채우는 인연': '채움', '함께 걷는 동행': '동행', '돌봄의 인연': '돌봄', '스승과 제자': '스승'}
VINCULOS = '카르마 인연 지도'

def vinculos():
    F = VINCULOS
    P = [tapa('33', '선물 2', '카르마<br><i>인연 지도</i>', '가족 중 누가 당신과 함께<br>오래된 빚을 짊어지고 있는가')]
    P.append(pagina("""
<div class="kick">이 선물에 대하여</div><h2>빚이 가까운 사람에게도 닿을 때</h2>
<p>오래된 빚이 꼭 한 사람 안에만 머무는 것은 아닙니다. <b>가까운 사람에게도 닿을 때가 있습니다</b>. 가족 중에 당신과 함께 그 빚을 짊어진 사람이 있습니다. 아무도 설명하지 못하는 그 거리감과 팽팽한 공기, 서글픔은 거기에서 생겨납니다.</p>
<p>영상에서 이야기한 전주의 순자 씨를 떠올려 보세요. 하나의 예이지만 비슷한 분을 알고 계실지도 모릅니다. 아들에게서 벌써 이 년 가까이 소식이 없었습니다. 이런 숫자에서는 가까운 사람과의 빚이 가장 무거운 경우가 많습니다. 그럴 때는 거기서부터 시작합니다.</p>
<p>이 지도에서는 한 사람씩 살펴봅니다. <b>두 사람을 잇는 것은 어떤 카르마 인연인지</b>, 둘 사이에 어떤 빚이 남기 쉬운지, 그리고 <b>그것을 부드럽게 풀어 주는 실천</b>은 무엇인지.</p>
<div class="caja violeta"><b>준비할 것:</b> 내 카르마 수(‘전생 지도’에서 알 수 있습니다), 그리고 상대의 생년월일과 이름.</div>
""", F))
    P.append(pagina("""
<div class="kick">1단계</div><h2>상대의 숫자 구하기</h2>
<p>방법은 내 숫자를 구할 때와 똑같습니다.</p>
<p><b>운명수:</b> 생년월일의 숫자를 모두 더해 한 자리로 만듭니다.<br><b>생일수:</b> 태어난 날을 한 자리로 만듭니다.<br><b>카르마 수:</b> 운명수+생일수+이름의 글자 수(성은 빼고)를 더해 한 자리로 만듭니다.</p>
<div class="caja"><b>예:</b> 지훈 씨, 1991년 9월 2일생<br>운명수: 1+9+9+1+9+2=31 → 3+1=<b>4</b><br>생일수: <b>2</b><br>카르마 수: 4+2+2(지·훈, 두 글자)=<b>8</b></div>
<p>당신에게 소중한 사람들을 여기에 적어 보세요.</p>
<table><tr><th>이름</th><th>카르마 수</th><th>인연</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 7 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">2단계</div><h2>표에서 두 사람의 인연 찾기</h2>
<p>왼쪽 줄에서 내 숫자를, 맨 윗줄에서 상대의 숫자를 찾으세요. 두 줄이 만나는 칸에 적힌 말이 두 사람을 잇는 인연입니다.</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm">{' · '.join(f'<span style="white-space:nowrap"><b>{a}</b> {n}</span>' for n, a in ABREV.items() if n != a)}</p>
<div class="caja">‘나쁜’ 인연은 없습니다. 어떤 인연에든 아름다운 구석이 있고, 어떤 인연에든 빚이 있을 수 있습니다. 어떤 빚인지 알면 이미 절반은 온 셈입니다. 나머지 절반은 각 인연의 장에 적힌 실천입니다.</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">인연 · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>두 사람을 잇는 것</h3><p>{e(que)}</p>
<h3>남기 쉬운 빚</h3><p>{e(cuenta)}</p>
<h3>부드럽게 풀어 주는 실천</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>눈여겨볼 것:</b> 전보다 조금 더 오래 이야기를 나누는지. 늘 다툼이 되던 이야기를 차분하게 할 수 있는지. 그리고 이야기를 나눈 뒤 내 마음이 어떤지.</div>
<h3>적어 두기</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">모든 인연에</div><h2>부치지 않는 편지</h2>
<p>두 사람 사이에 굳어 버린 것이 있는데 무엇부터 시작해야 할지 모르겠다면, 여기에서 시작할 수 있습니다.</p>
<p><b>1.</b> 조용한 밤에 그 사람에게 편지를 씁니다. 손으로, 꾸미지 말고 쓰세요. 힘들었던 것, 그리운 것, 끝내 하지 못한 말을요.</p>
<p><b>2.</b> 마지막에 이렇게 적습니다. <em>“이번 생에서든 다른 생에서든 우리 사이에 남은 것이 오늘 청산되기를 바랍니다.”</em></p>
<p><b>3.</b> 부치지 말고 세 겹으로 접어 봉투에 넣은 뒤 일주일 동안 그대로 둡니다.</p>
<p><b>4.</b> 일주일이 지나면 다시 읽어 봅니다. 정말 전하고 싶은 말이 있으면 내 말로 직접 전하세요. 없다면 편지는 찢어 버려도 괜찮습니다.</p>
<div class="caja violeta">상대가 어떻게 할지는 우리가 정할 수 없습니다. 정할 수 있는 것은 내가 어떤 마음으로 말을 꺼내는가입니다. 전화기를 드는 데에는 그것만으로 충분할 때가 많습니다.</div>
<p class="small" style="margin-top:4mm">그 관계가 당신을 다치게 한다면 억지로 되돌릴 필요는 없습니다. 무엇보다 당신의 안전이 먼저입니다. {LEGAL}</p>
""", F))
    portada(f'선물 2 - {VINCULOS}', P[0]); a_pdf('inyeon.html', f'선물 2 - {VINCULOS}.pdf', documento(VINCULOS, P))

ANIO = 2027
QUE_HACER = {1: "새로운 일 시작하기, 생각 전하기, 첫걸음 떼기", 2: "의논하기, 부탁하기, 누군가와 화해하기",
             3: "내가 하는 일 보여 주기, 목소리 내기", 4: "살림과 서류 정리하기",
             5: "길 떠나기, 방향 바꾸기, 과감하게 해 보기", 6: "가족과 집안일, 남을 돌보고 나도 돌봄받기",
             7: "배우기, 차분하게 결정하기, 조언 구하기", 8: "내 몫 말하기, 돈 문제 매듭짓기",
             9: "마무리하기, 과거와 작별하기, 용서하기"}
CALENDARIO = '힘이 모이는 날 달력'

def calendario_():
    F = f'달력 {ANIO}'; sm = sum(int(c) for c in f'{ANIO}315')
    P = [tapa('100', f'선물 3 · {ANIO}', '힘이 모이는 날<br><i>달력</i>', '당신의 숫자로 계산한 꼬박 일 년 치')]
    P.append(pagina(f"""
<div class="kick">사용법</div><h2>모든 날이 똑같지는 않습니다</h2>
<p>수비학에는 한 달 중에 다른 날보다 당신에게 좋다고 보는 날이 있습니다. <b>그날의 숫자가 당신의 카르마 수와 같아지는 날</b>입니다.</p>
<p>이 달력에는 {ANIO}년 한 해 치가 모두 실려 있습니다.</p>
<div class="caja"><p><b>✦ 힘이 모이는 날.</b> 중요한 일을 위한 날입니다. 부탁하고, 시작하고, 결정하세요.</p>
<p style="margin:0"><b>○ 매듭짓는 날.</b> 놓아주기 위한 날입니다. 하다 만 일을 끝내고, 용서하고, 과거와 작별하세요.</p></div>
<h3>그날의 숫자 구하는 법</h3>
<p>날짜의 숫자를 모두 더해 한 자리로 만듭니다. 예를 들어 {ANIO}년 3월 15일이면 {'+'.join(str(ANIO))}+3+1+5={sm} → <b>{red(sm)}</b>입니다.</p>
<div class="caja violeta">내 카르마 수가 적힌 쪽을 펴고(숫자는 ‘전생 지도’에서 알 수 있습니다), 평소 쓰는 수첩이나 달력에 그날들을 옮겨 적으세요. 생활을 뒤집을 필요는 없습니다. 가장 중요한 볼일을 그날로 옮기기만 하면 됩니다.</div>
""", F))
    for n in range(1, 10):
        f, c = B.dias_fuerza(n), B.dias_cierre(n)
        filas = ''.join(f'<tr><td style="font-weight:600">{m}월</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">카르마 수 {n} · {ANIO}</div><h2>힘이 모이는 날</h2>
<p class="small" style="max-width:92mm">하기 좋은 일: <b>{QUE_HACER[n]}</b></p>
<table class="cal"><tr><th style="width:18%">월</th><th>✦ 힘이 모이는 날</th><th style="width:34%">○ 매듭짓는 날</th></tr>{filas}</table>
""", f'{F} · 카르마 수 {n}'))
    P.append(pagina(f"""
<div class="kick">서정훈의 조언</div><h2>그날을 잘 쓰려면</h2>
<p><b>전날 밤:</b> 움직이고 싶은 일을 딱 하나만 종이에 적습니다.</p>
<p><b>당일:</b> 전화하고, 쓰고, 부탁하세요. 오래 미뤄 둔 일을 하는 날입니다.</p>
<p><b>밤:</b> 있었던 일을 징표 일기에 적습니다. 아무리 작은 일이라도요.</p>
<div class="caja">매듭짓는 날에는 새로운 일을 시작하지 마세요. 끝내는 데 쓰는 날입니다. 빌린 것을 돌려주고, 하다 만 일을 정리하고, 사과하거나 용서하세요.</div>
<p>급한 일이 평범한 날에 생기면 어떻게 할까요? 그럴 때는 그냥 하세요. 달력은 당신을 돕기 위한 것이지, 발목을 잡기 위한 것이 아닙니다.</p>
<p class="small" style="margin-top:4mm">건강이나 돈에 관한 결정을 달력 때문에 미루지 마세요. {LEGAL}</p>
""", F))
    portada(f'선물 3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'선물 3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def seonmul1():
    portada('선물 1 - 오늘 밤의 평온', tapa('47', '선물 1 · 음성 안내', '오늘 밤의<br><i>평온</i>', '빚을 가만히 내려놓고<br>잠드는 10분'))

if __name__ == '__main__':
    {'mapa': mapa, 'inyeon': vinculos, 'calendario': calendario_, 'seonmul1': seonmul1}[sys.argv[1]]()
