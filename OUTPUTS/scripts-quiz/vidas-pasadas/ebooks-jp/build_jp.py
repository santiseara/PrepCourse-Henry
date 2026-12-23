# Ebooks japoneses (ja-JP) de Vidas Pasadas: base de build_sk.py (CSS y PDF) con tipografía japonesa. Uso: python3 build_jp.py mapa|enishi|calendario|tokuten1
import os, re, sys, subprocess
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, A + '/../ebooks-sk']
import build_sk as B
from contenido_mapa_jp import REGISTROS
B.SALIDA = f'{B.OFERTA}/japones/producto'
B.TMP = os.environ.get('TMPDIR', '/tmp').rstrip('/') + '/ebooks_jp_' + (sys.argv[1] if len(sys.argv) > 1 else 'x')
os.makedirs(B.SALIDA, exist_ok=True); os.makedirs(B.TMP, exist_ok=True)
e, img, red, pagina, portada = B.e, B.img, B.red, B.pagina, B.portada
MIN = "'Hiragino Mincho ProN','Noto Serif JP',serif"; GOT = "'Hiragino Sans','Hiragino Kaku Gothic ProN','Noto Sans JP',sans-serif"
B.CSS = (B.CSS.split("&display=swap');", 1)[1].replace('Fraunces,serif', MIN).replace('Inter,sans-serif', GOT)
         .replace('font-style:italic', 'font-style:normal').replace('text-transform:uppercase', '').replace('hyphens:auto', 'hyphens:none')) + """
body{font-size:10.2pt;line-height:1.76;line-break:strict;word-break:normal;overflow-wrap:anywhere;font-feature-settings:"palt" 0}
p,li{text-align:justify}
p,li,.caja,.senal{text-wrap:pretty}
table.cal td{padding:1.9mm 1mm}
.nombres div{word-break:keep-all;overflow-wrap:normal}
h1,h2,h3{word-break:auto-phrase;line-height:1.4;font-weight:600}
h2{font-size:17pt;font-weight:600;letter-spacing:.02em}
h3{font-size:11pt;margin:3.4mm 0 1mm}
p{margin-bottom:2.3mm}
i,em{font-style:normal}
em{font-weight:600}
b{font-weight:600}
.kick{letter-spacing:.12em;font-weight:600;font-size:7.8pt}
.folio{letter-spacing:.12em}
.orn{letter-spacing:.6em}
.senal{font-size:10.6pt;line-height:1.75}
.small{font-size:8.3pt;line-height:1.7}
.tapa h1{font-size:33pt;font-weight:600;line-height:1.3;letter-spacing:.06em}
.tapa h1 i{font-weight:600}
.tapa .sup{letter-spacing:.24em;font-size:8.6pt}
.tapa .sub{font-size:10.5pt;line-height:1.7;word-break:auto-phrase}
.tapa .autor{letter-spacing:.18em;font-size:9pt}
.casillero small,.nombres small{letter-spacing:.06em}
.nombres div{font-size:9pt}
.firma{text-align:right}
"""
def tapa(imagen, sup, titulo, sub):
    return (f'<section class="pg tapa"><img src="{B.img(imagen, 1100)}"><div class="velo"></div><div class="marco"></div>'
            f'<div class="txt"><div class="sup">{sup}</div><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="autor">数秘術師 瀬川宗一</div></div></section>')
B.tapa = tapa
ANCHO = str.maketrans({':': '：', '(': '（', ')': '）', '?': '？', '!': '！'})
def ancho(h):  # signos de ancho completo sólo en el texto visible, nunca dentro de las etiquetas
    return re.sub(r'>[^<]+<', lambda m: m[0].translate(ANCHO).replace('？ ', '？'), h)
def documento(titulo, paginas):
    return f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{B.CSS}</style></head><body>{ancho("".join(paginas))}</body></html>'
B.documento = documento
def _pdf(nombre_html, nombre_pdf, doc, carpeta=None):
    # Chrome a veces termina con código 2 al cerrar, con el PDF ya escrito: se controla el archivo, no el código de salida
    h = f'{B.TMP}/{nombre_html}'; open(h, 'w', encoding='utf-8').write(doc)
    out = f'{carpeta or B.SALIDA}/{nombre_pdf}'
    if os.path.exists(out): os.remove(out)
    r = subprocess.run([B.CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                        f'--user-data-dir={B.TMP}/chrome', f'--print-to-pdf={out}', f'file://{h}'], capture_output=True, text=True)
    assert os.path.exists(out) and b'%%EOF' in open(out, 'rb').read()[-64:], r.stderr[-500:]
    print('ok', out, os.path.getsize(out) // 1024, 'KB'); return out
B.a_pdf = _pdf
def a_pdf(h, p, d): return _pdf(h, p, d)

MAPA = '前世の地図'
LEGAL = '本書は、スピリチュアルな楽しみと、ご自身を見つめることを目的とした読みものです。医療・心理・法律・お金に関する専門家の助言に代わるものではありません。'

def mapa():
    P = [tapa('03', 'あなたのカルマの記録', '前世の<br><i>地図</i>', 'あなたの借りは、どの人生から来たのか。<br>そして、どう清算するのか')]
    P.append(pagina("""
<div class="kick">はじめる前に</div><h2>あなたへの手紙</h2>
<p>この地図を手にしたあなたは、多くの人が一生先延ばしにすることを、いま始めています。<b>くり返されるものを、近くで見つめること</b>です。</p>
<p>何年ものあいだ、力を尽くし、働き、節約し、人の世話をしてきました。それなのに、あなたに届くはずだったものを、いつも何かが持っていってしまう。努力が足りなかったからではありません。カルマの数秘術では、それを「古い借り」と呼びます。別の人生で清算されないまま残り、いまの人生に響いているものです。</p>
<p>このあとのページで、あなたの数字に隠されたものがわかります。<b>その人生で、あなたは誰だったのか</b>。<b>どんな名前だったのか</b>。<b>いくつの人生が、いまも響いているのか</b>。どの人生が、いちばん重い借りを残したのか。<b>いまのあなたのそばにいる誰が、かつて隣を歩いていたのか</b>。そして、あなただけの<b>しるし</b>。</p>
<p>どうぞ、ゆっくり読んでください。静かな時間に、温かい飲みものでも用意して。すぐに心に触れるところもあれば、時間がたってから意味がわかるところもあります。</p>
<p>何かを知っている必要も、唱える必要もありません。あなたがするのは、読むことと、しるしを書きとめること。それだけです。</p>
<div class="firma">瀬川宗一</div>
<p class="small" style="margin-top:4mm">この地図は「カルマ清算の儀式」の一部です。三つの特典、「はじめの夜のやすらぎ」(音声)、「カルマの縁の地図」、「力が高まる日のカレンダー」と一緒にお使いください。</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">ステップ 1</div><h2>三つの数字を見つける</h2>
<p>使うのは、生年月日とお名前。前世診断で入力したものと同じです。</p>
<div class="caja" style="padding:2.4mm 4mm;margin:2mm 0;line-height:1.65"><h3 style="margin-top:0">1 · 運命数</h3>
<p>生年月日の<b>すべての数字</b>を足します(西暦を使います)。9より大きければ、一桁になるまで足しつづけます。</p>
<h3>2 · 誕生日数</h3>
<p>生まれた<b>「日」だけ</b>を使って、同じようにします(23日なら 2+3=5)。</p>
<h3>3 · カルマ数</h3>
<p style="margin-bottom:0">運命数と誕生日数、そして<b>下のお名前をひらがなで書いたときの文字数</b>を足し、一桁にします。小さい「ゃ」「っ」も、のばす「ー」も一文字です。<b>前世診断で、まだ明かされていなかった数字がこれです。</b></p></div>
<div class="caja violeta" style="padding:3mm 4.5mm"><b>例:</b>和子さん、1968年4月14日生まれ<br>
運命数:1+9+6+8+4+1+4=33 → 3+3=<b>6</b><br>
誕生日数:14 → 1+4=<b>5</b><br>
カルマ数:6+5+3文字(か・ず・こ)=14 → 1+4=<b>5</b></div>
<p style="margin:2mm 0 0"><b>あなたの数字を書きこんでください。</b></p>
<div class="fila"><div class="casillero"><small>運命数</small><div class="v"></div></div><div class="casillero"><small>誕生日数</small><div class="v"></div></div><div class="casillero"><small>カルマ数</small><div class="v"></div></div></div>
""", MAPA))
    P.append(pagina(f"""
<div class="kick">ステップ 2</div><h2>清算は、こう進みます</h2>
<img class="fotito" style="height:40mm" src="{img('52')}">
<p>カルマ清算の儀式には、三つの段階があります。順番はいつも同じです。</p>
<p><b>1. 借りを見つける。</b>前世診断でお見せしたのは、いまいちばん重くのしかかっている人生ひとつ。けれど、こうした借りがひとつだけで来ることは、ほとんどありません。だから地図には、すべてを載せました。</p>
<p><b>2. それぞれの借りを、ひとつずつ清算する。</b>サリム老師の家系が、何世代にもわたって守ってきた行いです。黒魔術でもなければ、あなたの信仰に反するものでもありません。</p>
<p><b>3. すべてを、はっきり文字にする。</b>それが、この地図です。その人生であなたは誰だったのか、どんな借りが残ったのか、どんな行いが清算を助けるのかを記しています。</p>
<div class="caja"><b>あなたがすること:</b>自分の記録をゆっくり読む。今夜は音声「はじめの夜のやすらぎ」を聴く。そしてこれからの日々、しるしを書きとめる(書きこむ場所は、巻末にあります)。</div>
""", MAPA))
    P.append(pagina("""
<div class="kick">九つの記録</div><h2>自分の数字を読む前に</h2>
<p>カルマ数のひとつひとつに、ひとつの記録があります。時を越えて残るほど、深い跡を刻んだ人生です。それぞれの記録には、次のことが書かれています。</p>
<ul class="cobro">
<li><b>その人生のあなた:</b>時代、場所、そして役まわり。</li>
<li><b>あなたの名前:</b>三つの候補があります。読んだとき、心に触れるものを選んでください。</li>
<li><b>残された借り</b>と、<b>いまも響いている人生の数</b>。</li>
<li><b>いま、どこに現れているか:</b>お金、愛、健康、安らぎ。前世診断で選んだものに、特に目を向けてください。</li>
<li><b>隣を歩いていた人:</b>いまのあなたのそばにいる誰か。</li>
<li><b>あなたのしるし:</b>少し立ち止まるとき。</li>
</ul>
<div class="caja violeta">まずは自分の記録から。そのあとで、よろしければ、大切な人たちの記録も読んでみてください。その方たちの数字の出し方は、「カルマの縁の地図」でお伝えします。</div>
<p class="small">時代や場所は、数字がその人生を描き出すための姿です。何かを「思い出す」必要はありません。いま、何を感じるか。そこに目を向けてください。</p>
""", MAPA))
    for n, r in REGISTROS.items():
        cobro = ''.join(f'<li><b>{e(a)}:</b>{e(t)}</li>' for a, t in r['cobro'])
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">カルマ数 {n} · {e(r['epoca'])}</div><h2 style="max-width:95mm">{e(r['titulo'])}</h2>
<h3>その人生のあなた</h3><p>{e(r['quien'])}</p>
<h3>あなたの名前</h3>
<div class="nombres"><div><small>女性なら</small>{e(r['nombres'][0]).replace(' · ', '&nbsp;· ')}</div><div><small>男性なら</small>{e(r['nombres'][1]).replace(' · ', '&nbsp;· ')}</div></div>
<h3>残された借り</h3><p>{e(r['cuenta'])}</p>
<p><b>{e(r['vidas'])}</b></p>
""", f'記録 {n}'))
        P.append(pagina(f"""
<div class="kick">カルマ数 {n} · つづき</div>
<h3 style="margin-top:0">いま、どこに現れているか</h3><ul class="cobro">{cobro}</ul>
<h3>隣を歩いていた人</h3><p>{e(r['quien_hoy'])}</p>
<h3>あなたのしるし</h3><p class="senal">{e(r['senal'])}</p>
<div class="caja" style="margin-top:4mm"><b>この借りを清算する行い:</b>{GESTOS[n]}</div>
""", f'記録 {n}'))
    P.append(pagina("""
<div class="kick">清算のあとで</div><h2>一日ずつ、あなたの道</h2>
<div class="caja"><h3 style="margin-top:0">最初の数夜</h3><p>音声を聴いて、体を休ませます。横になって、いつもより静かに呼吸する。それだけで十分です。</p>
<h3>最初の一週間</h3><p>自分の記録を、できれば何度か読みます。同じ場面、同じ思い。何がくり返されているのかに、気づきはじめます。</p>
<h3>続く数週間</h3><p>記録にある「行い」をして、しるしの日記をつけます。一日ひとことで十分です。</p>
<h3>三十日後</h3><p style="margin-bottom:0">日記の最初のページに戻って、見比べてみます。いま、違って見えるものは何でしょう。もう重くないものは、何でしょう。</p></div>
<p class="small">歩く速さは人それぞれです。これは自分自身に帰る道であり、お金や出来事を約束するものではありません。途中で疲れたら、地図をしまって、また好きなときに戻ってきてください。</p>
""", MAPA))
    P.append(pagina("""
<div class="kick">しるしの日記</div><h2>起きたことを書きとめる</h2>
<p class="small">日付と、起きたこと。偶然に思えることも書いておきましょう。</p>
""" + '<div class="linea"></div>' * 19, MAPA))
    P.append(pagina(f"""
<div class="kick">おわりに</div><h2>サリム老師の言葉</h2>
<p>私自身の借りが清算された夜、サリム老師は、忘れられないひとことをくれました。</p>
<p class="senal">「取り立て人が持っていくものは、あなたの価値ではない。価値は、ずっとここにあった。覆われていただけだ」</p>
<p style="margin-top:3mm">一枚の紙が、人生を変えるわけではありません。自分の物語を違う目で見て、下ろせるものをもう背負わなくなったとき、人生は変わっていきます。</p>
<p>この地図を、手元に置いておいてください。迷ったときは、いつでも戻ってきてください。</p>
<div class="firma">心をこめて 瀬川宗一</div>
<div class="caja" style="margin-top:6mm"><b>握手を交わすような、お約束。</b>三十日のあいだに、いつでも、自分には合わないと感じたら、ご購入の確認メールに返信してください。全額お返しします。理由はお聞きしません。三つの特典は、そのままお持ちください。</div>
<p class="small" style="margin-top:4mm">{LEGAL}</p>
""", MAPA))
    portada(MAPA, P[0]); a_pdf('mapa.html', f'{MAPA}.pdf', documento(MAPA, P))

GESTOS = {
1: "いつも自分でやっていることを、今週ひとつ、誰かに任せてください。その人のやり方で、やってもらいます。",
2: "いつもなら黙っていることを、ひとりの人に、落ち着いて、ひとことだけ伝えてください。",
3: "自分の手で何かを作り、そこに自分の名前を入れてください。そして、誰かひとりに見せます。",
4: "一日だけ、人の心配ごとを背負わずに過ごしてください。頼まれごとには、すべて「少し考えて、またお返事しますね」と答えます。",
5: "かつてあなたを待っていてくれた人に、電話をかけてください。用事はいりません。「元気?」とたずねるだけです。",
6: "自分のための小さなことを、誰かにひとつお願いしてください。そして、謝らずに受け取ります。",
7: "あなたが知っていて、誰かの役に立ちそうなことを、聞かれなくてもひとつ分け合ってください。",
8: "小さな貸しを、ひとつ手放してください。してあげたこと、昔のわだかまり、古い言い争いで「自分が正しい」という思い。そして、どんな気持ちになったかを書きとめます。",
9: "言葉のないまま終わったものに、別れを告げてください。手紙を書きます。出さなくてかまいません。",
}

TIPOS = {
 '鏡': ("ふたりは同じ数字です。相手の中に、自分の姿が見えます。だから、言わなくてもわかり合える。そして、だからこそ、わけもなくぶつかることがあります。", "鏡の借りは、意地です。どちらも、先に折れたくありません。", "一度だけ、小さなことで先に折れてください。見返りは求めずに。"),
 '補い合うふたり': ("ふたりの数字を足すと、十になります。互いを補い合う縁です。一方に足りないものを、もう一方が持っています。", "補い合うふたりの借りは、寄りかかりです。ひとりがしないことを、もうひとりが背負ってしまいます。", "それぞれが、自分の分を引き取ります。はじめは少し大変でも。"),
 '旅の道連れ': ("ふたりの数字は、隣どうしです。別の人生では、同じ仕事や、同じ家族の中で、一緒に歩いていました。", "旅の道連れの借りは、張り合いです。どちらが遠くまで行ったか、どちらが多くやったか。", "その人が上手にしていることを、ひとつ、声に出して伝えてください。"),
 'いたわりの縁': ("前世で、どちらかがもう一方の世話をし、すべてを注ぎました。だからいま、ふたりのあいだには優しさがあり、ときには恨みごともあります。", "いたわりの縁の借りは、責める言葉です。「あなたのために、これだけしてきたのに」。", "その人からもらったものに、お礼を言ってください。そして、その人にあげたものは手放します。あげたものは、あげたもの。"),
 '師と弟子': ("どちらかが、もう一方に教えるものを持っています。年上とはかぎりません。若いほうが師であることもあります。", "師と弟子の借りは、距離です。一方が、聞いてもらえていないと感じています。", "その人に「私から何を学んだ?」とたずね、あなたがその人から学んだことも伝えてください。"),
}
def tipo(a, b):
    if a == b: return '鏡'
    if a + b == 10: return '補い合うふたり'
    if abs(a - b) == 1: return '旅の道連れ'
    if (a + b) % 3 == 0: return 'いたわりの縁'
    return '師と弟子'
ABREV = {'鏡': '鏡', '補い合うふたり': '補', '旅の道連れ': '旅', 'いたわりの縁': '労', '師と弟子': '師'}
VINCULOS = 'カルマの縁の地図'

def vinculos():
    F = VINCULOS
    P = [tapa('33', '特典 2', 'カルマの<br><i>縁の地図</i>', '家族の誰が、あなたと一緒に<br>古い借りを背負っているのか')]
    P.append(pagina("""
<div class="kick">この特典について</div><h2>借りが、身近な人にも触れるとき</h2>
<p>古い借りは、ひとりの中だけに留まるとはかぎりません。<b>身近な人にも触れることがあります</b>。家族の中に、あなたと一緒にそれを背負っている人がいる。誰にも説明できないあの距離、張りつめた空気、悲しみは、そこから生まれます。</p>
<p>動画でお話しした、節子さんを思い浮かべてみてください。ひとつの例ですが、似た方をご存じかもしれません。息子さんから、もう二年近く便りがありませんでした。こういう数字では、いちばん重いのは、身近な人への借りであることが多いのです。そんなときは、そこから始めます。</p>
<p>この地図では、ひとりずつ見ていきます。<b>どんなカルマの縁がふたりを結んでいるのか</b>。ふたりのあいだに、どんな借りが残りやすいのか。そして、<b>それをやわらげる行い</b>は何か。</p>
<div class="caja violeta"><b>用意するもの:</b>あなたのカルマ数(「前世の地図」でわかります)と、相手の方の生年月日、お名前。</div>
""", F))
    P.append(pagina("""
<div class="kick">ステップ 1</div><h2>相手の数字を出す</h2>
<p>やり方は、あなたの数字とまったく同じです。</p>
<p><b>運命数:</b>生年月日の数字をすべて足し、一桁にします。<br><b>誕生日数:</b>生まれた日を、一桁にします。<br><b>カルマ数:</b>運命数+誕生日数+下のお名前(ひらがな)の文字数を足し、一桁にします。</p>
<div class="caja"><b>例:</b>健一さん、1991年9月2日生まれ<br>運命数:1+9+9+1+9+2=31 → <b>4</b><br>誕生日数:<b>2</b><br>カルマ数:4+2+4文字(け・ん・い・ち)=10 → <b>1</b></div>
<p>あなたにとって大切な人たちを、ここに書いてください。</p>
<table><tr><th>お名前</th><th>カルマ数</th><th>縁</th></tr>""" + '<tr><td style="height:8mm"></td><td></td><td></td></tr>' * 7 + '</table>', F))
    filas = ''.join('<tr><th>%d</th>%s</tr>' % (a, ''.join(f'<td>{ABREV[tipo(a, b)]}</td>' for b in range(1, 10))) for a in range(1, 10))
    P.append(pagina(f"""
<div class="kick">ステップ 2</div><h2>表で、ふたりの縁を見つける</h2>
<p>左の列から自分の数字を、いちばん上の行から相手の数字を探します。交わったところの文字が、ふたりを結ぶ縁です。</p>
<table><tr><th></th>{''.join(f'<th>{b}</th>' for b in range(1, 10))}</tr>{filas}</table>
<p class="small" style="margin-top:3mm"><b>鏡</b> 鏡 · <b>補</b> 補い合うふたり · <b>旅</b> 旅の道連れ · <b>労</b> いたわりの縁 · <b>師</b> 師と弟子</p>
<div class="caja">「悪い」縁はありません。どの縁にも美しいところがあり、どの縁にも借りがあるかもしれません。どんな借りかを知れば、もう道の半分です。残りの半分は、それぞれの縁のページにある「行い」です。</div>
""", F))
    for nombre, (que, cuenta, gesto) in TIPOS.items():
        P.append(pagina(f"""
<div class="kick">縁 · {ABREV[nombre]}</div><h2>{e(nombre)}</h2>
<h3>ふたりを結ぶもの</h3><p>{e(que)}</p>
<h3>残りやすい借り</h3><p>{e(cuenta)}</p>
<h3>それをやわらげる行い</h3><p class="senal">{e(gesto)}</p>
<div class="caja" style="margin-top:4mm"><b>目を向けてみること:</b>前より少し長く話せているか。言い争いになっていた話題を、落ち着いて話せるか。そして、話したあと、どんな気持ちでいるか。</div>
<h3>書きとめておくこと</h3>""" + '<div class="linea"></div>' * 5, F))
    P.append(pagina(f"""
<div class="kick">すべての縁に</div><h2>出さない手紙</h2>
<p>ふたりのあいだに固まってしまったものがあり、何から始めればいいかわからない。そんなときは、ここから始められます。</p>
<p><b>1.</b> 静かな夜に、その人へ手紙を書きます。手書きで、飾らずに。つらかったこと、恋しいこと、とうとう言えなかったこと。</p>
<p><b>2.</b> 最後に、こう書きます。<em>「この人生で、あるいは別の人生で、ふたりのあいだに残ったものを、今日、清算できますように」</em></p>
<p><b>3.</b> 出さずに、三つに折って封筒に入れ、七日間置いておきます。</p>
<p><b>4.</b> 七日目に、読み返します。本当に伝えたいことがあれば、自分の言葉で伝えてください。なければ、手紙は破ってかまいません。</p>
<div class="caja violeta">相手がどうするかは、私たちには決められません。決められるのは、自分がどんな気持ちで話しはじめるか。電話を手に取るには、それで十分なことも多いのです。</div>
<p class="small" style="margin-top:4mm">その関係があなたを傷つけるものなら、無理に直す必要はありません。あなたの安全が、何より大切です。{LEGAL}</p>
""", F))
    portada(f'特典2 - {VINCULOS}', P[0]); a_pdf('enishi.html', f'特典2 - {VINCULOS}.pdf', documento(VINCULOS, P))

ANIO = 2027
QUE_HACER = {1: "新しいことを始める、考えを伝える、最初の一歩を踏み出す", 2: "話し合う、お願いをする、誰かと仲直りする",
             3: "自分のしていることを見せる、声をあげる", 4: "家計や書類を整える",
             5: "出かける、向きを変える、思いきってみる", 6: "家族と家のこと。人をいたわり、自分もいたわってもらう",
             7: "学ぶ、落ち着いて決める、助言を求める", 8: "自分の取り分を伝える、お金の用事を片づける",
             9: "区切りをつける、過去に別れを告げる、許す"}
CALENDARIO = '力が高まる日のカレンダー'

def calendario_():
    F = f'カレンダー {ANIO}'; sm = sum(int(c) for c in f'{ANIO}315')
    P = [tapa('100', f'特典 3 · {ANIO}', '力が高まる日の<br><i>カレンダー</i>', 'あなたの数字から出した、まる一年分')]
    P.append(pagina(f"""
<div class="kick">使い方</div><h2>どの日も同じ、ではありません</h2>
<p>数秘術では、ひと月の中に、ほかの日よりあなたに良いとされる日があります。<b>その日の数字が、あなたのカルマ数と同じになる日</b>です。</p>
<p>このカレンダーには、{ANIO}年のまる一年分が載っています。</p>
<div class="caja"><p><b>✦ 力が高まる日。</b>大切なことのために。お願いする、始める、決める。</p>
<p style="margin:0"><b>○ 区切りの日。</b>手放すために。やりかけを終わらせる、許す、過去に別れを告げる。</p></div>
<h3>その日の数字の出し方</h3>
<p>年月日の数字をすべて足し、一桁にします。たとえば{ANIO}年3月15日なら、{'+'.join(str(ANIO))}+3+1+5={sm} → <b>{red(sm)}</b>。</p>
<div class="caja violeta">自分のカルマ数のページを開き(数字は「前世の地図」でわかります)、いつも使っている手帳やカレンダーに、その日を書き写してください。暮らしをひっくり返す必要はありません。いちばん大切な用事を、その日に回すだけです。</div>
""", F))
    for n in range(1, 10):
        f, c = B.dias_fuerza(n), B.dias_cierre(n)
        filas = ''.join(f'<tr><td style="font-weight:600">{m}月</td><td>{" · ".join(map(str, f[m])) or "—"}</td><td class="small">{" · ".join(map(str, c[m])) or "—"}</td></tr>' for m in range(1, 13))
        P.append(pagina(f"""
<div class="num-grande">{n}</div>
<div class="kick">カルマ数 {n} · {ANIO}</div><h2>力が高まる日</h2>
<p class="small" style="max-width:92mm">向いていること:<b>{QUE_HACER[n]}</b></p>
<table class="cal"><tr><th style="width:18%">月</th><th>✦ 力が高まる日</th><th style="width:34%">○ 区切りの日</th></tr>{filas}</table>
""", f'{F} · カルマ数 {n}'))
    P.append(pagina(f"""
<div class="kick">宗一からの助言</div><h2>その日を生かすために</h2>
<p><b>前の晩:</b>動かしたいことを、ひとつだけ紙に書きます。</p>
<p><b>当日:</b>電話する、書く、お願いする。ずっと先延ばしにしてきたことを、してください。</p>
<p><b>夜:</b>起きたことを、しるしの日記に書きます。どんなに小さなことでも。</p>
<div class="caja">区切りの日には、新しいことを始めないでください。終わらせるために使います。借りたものを返す、やりかけを片づける、謝る、あるいは許す。</div>
<p>急ぎの用事が、ふつうの日に重なったら? そのときは、してください。カレンダーはあなたを助けるためのもので、足を止めるためのものではありません。</p>
<p class="small" style="margin-top:4mm">健康やお金についての判断を、カレンダーのために先延ばしにしないでください。{LEGAL}</p>
""", F))
    portada(f'特典3 - {CALENDARIO} {ANIO}', P[0]); a_pdf('calendario.html', f'特典3 - {CALENDARIO} {ANIO}.pdf', documento(CALENDARIO, P))

def tokuten1():
    portada('特典1 - はじめの夜のやすらぎ', tapa('47', '特典 1 · 音声ガイド', 'はじめの夜の<br><i>やすらぎ</i>', '借りをそっと下ろして、<br>眠りにつくための10分間'))

if __name__ == '__main__':
    {'mapa': mapa, 'enishi': vinculos, 'calendario': calendario_, 'tokuten1': tokuten1}[sys.argv[1]]()
