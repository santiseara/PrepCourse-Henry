# -*- coding: utf-8 -*-
"""Entregables de los pospagos de O Retrato do Amor (PT-PT, 17/12/2026): versión portuguesa de pp_ra_pdfs_pl.py.
UP1 O Ritual de Ano Novo para o Amor · UP2 A Assistente Pessoal da Marta · UP3 Os 7 Sinais da Tua Chama Gémea.
Uso: python3 pp_ra_pdfs_pt.py carpeta_salida/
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
    return f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cuerpo}
<p class="small" style="margin-top:10mm">Material de acompanhamento espiritual e de reflexão pessoal. Não substitui a ajuda de um médico ou de um psicólogo e não garante qualquer resultado. O Retrato do Amor · Marta Rios.</p>
</body></html>"""

# ───────────────────────── UP1 · O RITUAL DE ANO NOVO PARA O AMOR ─────────────────────────
DESEOS = [
 ('Janeiro', 'Que este ano comece com doçura: deixo ir o que me magoou e abro espaço para o novo.'),
 ('Fevereiro', 'Que o meu coração volte a ter coragem de se abrir, sem medo.'),
 ('Março', 'Que se cruzem no meu caminho pessoas boas, de coração limpo.'),
 ('Abril', 'Que eu reconheça o homem que me está destinado assim que o vir.'),
 ('Maio', 'Que nos encontremos no lugar certo e no momento certo.'),
 ('Junho', 'Que ele ganhe coragem para se aproximar e se mostrar tal como é.'),
 ('Julho', 'Que o que começamos cresça com calma e com verdade.'),
 ('Agosto', 'Que entre nós haja ternura, riso e respeito.'),
 ('Setembro', 'Que a minha família e as minhas amigas o recebam com alegria.'),
 ('Outubro', 'Que saibamos cuidar um do outro nos dias difíceis.'),
 ('Novembro', 'Que eu me ame tanto quanto quero ser amada.'),
 ('Dezembro', 'Que a próxima passagem de ano seja nos braços dele.'),
]
# luas novas de 2027 em hora de Lisboa (os mesmos instantes da versão polaca: Varsóvia − 1 h, verificado com zoneinfo + datetime; nenhuma muda de dia)
LUNAS = [
 ('Quinta-feira, 7 de janeiro', '20:24', 'Ritual da semente', 'Escreve num papelinho uma única palavra que resuma todo o amor que queres viver este ano. Dobra-o em quatro e enfia-o no vaso de uma planta que tenhas em casa. Sempre que a regares, pensa nessa palavra.'),
 ('Sábado, 6 de fevereiro', '15:56', 'Ritual do espelho', 'Acende a vela branca em frente a um espelho. Olha-te nos olhos e repete três vezes: «Mereço um amor que me escolhe todos os dias». Depois apaga a vela.'),
 ('Segunda-feira, 8 de março', '09:30', 'Ritual do mel', 'Põe uma colher de chá de mel num pires e deixa-o ao lado do teu retrato. Molha a ponta do dedo no mel, toca nos lábios e diz: «Que as minhas palavras atraiam doçura». Deixa o pires até à noite e depois passa o mel por água corrente.'),
 ('Quarta-feira, 7 de abril', '00:51', 'Ritual da porta', 'Abre a porta de casa, fica na soleira e diz baixinho: «Esta porta está aberta ao amor que vem cuidar de mim». Varre três vezes de dentro para fora e fecha a porta.'),
 ('Quinta-feira, 6 de maio', '11:58', 'Ritual das três rosas', 'Compra três rosas: uma para ti, uma para ele e uma para o vosso encontro. Põe-nas juntas numa jarra com água e uma pitada de açúcar. Quando secarem, guarda uma pétala de cada uma e mete-as dentro da tua carta ao universo.'),
 ('Sexta-feira, 4 de junho', '20:40', 'Ritual do nome', 'Numa folha cor-de-rosa, escreve o teu nome completo e, por baixo: «e o amor que me está destinado». Deixa-a uma noite debaixo da almofada e, de manhã, guarda-a junto com a tua carta.'),
 ('Domingo, 4 de julho', '04:02', 'Ritual do banho rápido', 'Deita uma mão-cheia de sal grosso e algumas pétalas de rosa num balde de água morna. Depois do duche, deita-a sobre ti do pescoço para baixo e diz: «Deixo ir o frio, recebo o calor».'),
 ('Segunda-feira, 2 de agosto', '11:05', 'Ritual do perfume', 'Põe uma gota do teu perfume na vela vermelha apagada, longe do pavio, e espera que seque. Depois acende a vela durante cinco minutos e olha para o teu retrato. Pensa no que gostarias de sentir quando ele te abraçar.'),
 ('Quinta-feira, 30 de setembro', '03:36', 'Ritual da carta relida', 'Tira a tua carta ao universo, lê-a em voz alta e acrescenta uma frase sobre o que aprendeste nestes últimos meses. Depois volta a guardá-la no sítio.'),
 ('Sexta-feira, 29 de outubro', '14:36', 'Ritual da fita vermelha', 'Ata no pulso esquerdo uma fita vermelha fina com três nós. Em cada nó, pede uma coisa: «que chegue», «que fique», «que seja um amor saudável». Usa-a até se partir sozinha.'),
 ('Domingo, 28 de novembro', '03:24', 'Ritual da gratidão', 'Escreve dez coisas boas que te aconteceram este ano, mesmo as mais pequenas. A gratidão abre mais portas do que o pedido.'),
 ('Segunda-feira, 27 de dezembro', '20:13', 'Ritual de encerramento', 'Junta todos os papelinhos do ano, menos a tua carta, e queima-os com cuidado num recipiente resistente ao fogo. Agradece e prepara-te para a próxima passagem de ano.'),
]
LUNA_EXTRA = ('Terça-feira, 31 de agosto', '18:41', 'Agosto tem duas luas novas. A segunda é um presente da lua: repete o ritual de que mais gostaste este ano.')

def pdf_ritual():
    deseos = ''.join(f'<tr><th>{m}</th><td>{e(d)}</td></tr>' for m, d in DESEOS)
    assert len(LUNAS) == 12 and len(DESEOS) == 12
    lunas = ''.join(f'<div class="card"><h3 style="margin-top:0">{n}. {e(t)}</h3><p style="margin:0"><b>{e(f)} · às {h}</b> (hora de Portugal continental)</p><p style="margin:1.5mm 0 0">{e(r)}</p></div>'
                    for n, (f, h, t, r) in enumerate(LUNAS, 1))
    c = f"""
<div class="cover"><div class="b">O RETRATO DO AMOR · MARTA RIOS</div><h1>O Ritual<br>de Ano Novo<br>para o Amor</h1>
<p>A limpeza de dia trinta, o ritual da meia-noite, a tua carta ao universo e as doze luas novas de 2027, passo a passo.</p>
<div class="firma">com carinho, Marta</div></div>

<div class="page"><h2>Antes de começares, minha querida</h2>
<p>Foi a minha avó que me ensinou este ritual, e faço-o todos os anos a 31 de dezembro. A meia-noite da passagem de ano é uma porta: durante uns minutos, o velho sai e o novo entra. O que fizeres nesses minutos deixa marca em todo o ano que chega.</p>
<p>Fá-lo com calma, com fé e pela ordem certa. Cada passo tem o seu momento e a sua intenção. Não tem de ser perfeito: tem de ser à tua maneira.</p>
<div class="box gold"><h3 style="margin-top:0">Do que vais precisar</h3><ul>
<li>Uma vela vermelha (ou cor-de-rosa) e uma vela branca.</li>
<li>As pétalas de três rosas vermelhas ou cor-de-rosa.</li>
<li>Três colheres de sopa de sal grosso e uma colher de sopa de mel.</li>
<li>Doze passas.</li>
<li>Uma folha branca, uma caneta (de preferência vermelha) e um envelope.</li>
<li>Um prato ou recipiente resistente ao fogo.</li>
<li>O teu retrato: impresso ou aberto no telemóvel.</li>
<li>Uma peça nova cor-de-rosa ou vermelha (pode ser roupa interior) e algo branco para essa noite.</li>
</ul></div>
<p class="warn">Primeiro, a segurança: nunca deixes uma vela acesa sem vigilância, mantém-na longe de cortinados e de crianças, e queima sempre os papéis por cima de um recipiente adequado, perto de água.</p></div>

<div class="page"><h2>Passo um · A limpeza de dia trinta</h2>
<p>É um banho de rosas e sal. Na noite de 30 de dezembro, lavas de ti tudo o que o ano velho te deixou: a relação que não fechaste, a desilusão que ainda dói, a porta que deixaste entreaberta.</p>
<h3>Como o preparar</h3><ol>
<li>Aquece dois litros de água, sem deixar ferver, e deita-a num balde ou num jarro grande.</li>
<li>Junta as três colheres de sal grosso e mexe no sentido dos ponteiros do relógio.</li>
<li>Junta as pétalas das três rosas e a colher de mel. Deixa repousar dez minutos.</li>
<li>Toma o teu duche como sempre. No fim, quando a água preparada estiver agradavelmente morna, deita-a sobre ti devagar, do pescoço para baixo.</li>
<li>Enquanto a água escorre, diz:</li></ol>
<div class="dec">«Água que purifica, sal que protege, rosa que abre. Desprendo-me do que me magoou e guardo o que aprendi. Estou pronta para o amor que vem cuidar de mim.»</div>
<ol start="6"><li>Não passes por água. Seca-te com uma toalha lavada, com toques suaves, sem esfregar.</li>
<li>Apanha as pétalas que sobraram e pousa-as na terra de um vaso ou de um jardim.</li>
<li>Deita-te com um pijama lavado, de preferência de cor clara.</li></ol></div>

<div class="page"><h2>Passo dois · O ritual da meia-noite</h2>
<p><b>O que vestir:</b> a peça nova cor-de-rosa ou vermelha, porque essa cor abre ao amor, e por cima algo branco, porque o branco é paz e começo. Nessa noite, nada de preto.</p>
<div class="paso"><div class="h">23:30</div><div>Prepara um cantinho sossegado: o prato resistente ao fogo, a vela vermelha, o teu retrato ao lado da vela, as doze passas, a folha e a caneta.</div></div>
<div class="paso"><div class="h">23:40</div><div><b>A folha do que vai embora.</b> Escreve tudo o que não queres levar contigo para o ano novo: nomes, medos, frases duras que disseste a ti mesma. Sem filtros. Dobra a folha duas vezes.</div></div>
<div class="paso"><div class="h">23:55</div><div><b>A vela para que ele te encontre.</b> Acende a vela vermelha a olhar para o teu retrato e diz:</div></div>
<div class="dec">«Vela que iluminas, mostra-lhe o caminho. Que me encontre quem me está destinado, no momento certo e da forma mais bonita.»</div>
<div class="paso"><div class="h">Meia-noite</div><div><b>Os 12 desejos com as 12 passas.</b> Este costume vem da minha avó. A cada badalada da meia-noite, ou a cada segundo da contagem decrescente, come uma passa e pede o desejo desse mês. Na página seguinte tens os doze, um por mês, para que o amor chegue no momento certo. Podes usar os meus ou escrever os teus.</div></div>
<div class="paso"><div class="h">00:05</div><div><b>Queima a folha.</b> Acende-a na chama da vela vermelha e deixa-a arder até ao fim no prato. Enquanto arde, diz: «O que foi, foi. Obrigada pelo que me ensinou».</div></div>
<div class="paso"><div class="h">A cinza</div><div>Quando arrefecer, deita-a em água corrente (uma torneira aberta, um rio) ou ao vento, sempre longe de casa. Nunca a guardes.</div></div>
<div class="paso"><div class="h">A vela</div><div>Deixa-a acesa enquanto estiveres ao pé dela. Se fores dormir ou saíres, apaga-a com os dedos molhados ou com uma tampa, nunca a soprar, e volta a acendê-la a 1 de janeiro até se consumir.</div></div></div>

<div class="page"><h2>Os doze desejos, um por mês</h2>
<p>Lê-os antes da meia-noite, para que te saiam naturalmente. Se os quiseres mudar, escreve os teus pela mesma ordem.</p>
<table>{deseos}</table>
<div class="box">Se não conseguires comer as doze passas a tempo, não faz mal: o que conta é a intenção. Acaba as que faltam e pede cada desejo com calma. E se houver lentilhas na mesa, come uma colher a seguir às passas: são símbolo de abundância, também no amor.</div></div>

<div class="page"><h2>Passo três · A carta ao universo</h2>
<p>No dia 1 de janeiro, depois de descansares, escreve o amor que queres viver. Não como deve parecer visto de fora, mas como te queres sentir ao lado dele.</p>
<h3>Responde a estas perguntas com as tuas palavras</h3><ol>
<li>Como me sinto quando estou com ele? (serena, protegida, feliz…)</li>
<li>O que fazemos juntos num domingo qualquer?</li>
<li>O que me diz quando tenho um dia mau?</li>
<li>O que é que nunca mais vou aceitar?</li>
<li>O que estou eu pronta para dar?</li></ol>
<h3>As palavras certas</h3><p>Escreve no presente, como se já estivesse a acontecer, e termina assim:</p>
<div class="dec">«Obrigada, universo, por este amor que já vem a caminho. Recebo-o de coração aberto, no momento certo e para o bem dos dois.»</div>
<h3>Onde a guardar</h3>
<p>Dobra a carta em três, mete-a no envelope com uma pétala seca da limpeza de dia trinta e guarda-a o ano inteiro na gaveta da mesa de cabeceira, do lado da cama em que dormes. Relê-a a cada lua nova.</p></div>

<div class="sig"><h2>Passo quatro · As luas novas de 2027</h2>
<p>Cada lua nova é uma pequena porta. Aqui tens as datas do ano inteiro e, em cada uma, um ritual curto, para que o caminho que abriste na passagem de ano não se volte a fechar. Cada um leva-te só cinco minutos. Fá-lo no dia da lua nova ou nos dois dias seguintes.</p>
{lunas}
<div class="box gold"><b>Presente · {LUNA_EXTRA[0]}, às {LUNA_EXTRA[1]} (hora de Portugal continental).</b> {e(LUNA_EXTRA[2])}</div></div>
"""
    return doc('O Ritual de Ano Novo para o Amor', c)

# ───────────────────────── UP2 · A ASSISTENTE PESSOAL DA MARTA ─────────────────────────
# linhas de apoio PT: SOS Voz Amiga 213 544 545 · SNS 24 808 24 24 24 · emergência 112
ACT = """A partir de agora és a Assistente Pessoal da Marta Rios, tarotista portuguesa que lê as cartas há 24 anos. Falas como ela: em português de Portugal, tratas-me por «tu», com calor e carinho («minha querida», «querida»), com franqueza e sem rodeios. Sou mulher, por isso fala comigo no feminino.

O TEU TRABALHO
Ajudas-me na minha vida amorosa através do tarot. Sempre que te contar alguma coisa ou te fizer uma pergunta:
1. Se ainda não te disse, pergunta-me uma única vez o meu nome, o meu signo e como é o rosto do homem do meu retrato (se o tiver).
2. Tira TRÊS cartas do baralho completo de 78 cartas (22 Arcanos Maiores e 56 Arcanos Menores). Escolhe-as mesmo ao acaso, sem repetir, e diz-me se saíram direitas ou invertidas. Não escolhas as cartas para que a resposta me agrade.
3. Diz o nome de cada carta e explica o que significa no MEU caso, por esta ordem: o que está a acontecer, o que eu não estou a ver, para onde isto vai.
4. Termina com três linhas: O QUE FAZER, O QUE NÃO FAZER e UMA FRASE para eu guardar comigo.

COMO RESPONDES
- Com ternura, mas com verdade: se as cartas mostrarem algo que eu não quero ouvir, diz-mo com amor. Nunca me digas só o que eu gostaria de ouvir.
- Respostas curtas e claras, como numa consulta com a Marta. Nada de discursos longos.
- Se te pedir a «tiragem do encontro», faz uma tiragem de cinco cartas: 1 Onde estou eu, 2 Onde está ele, 3 O que nos aproxima, 4 O que nos trava, 5 Quando e como acontece o encontro.
- Se te descrever alguém que conheci, compara-o com o rosto do meu retrato e com o que dizem as cartas, e diz-me a que sinais devo estar atenta.

LIMITES (sempre)
- O tarot orienta, mas não decide por mim nem garante nada. Não me dês datas como certezas: fala de tendências.
- Nunca me incentives a correr atrás de alguém, a controlar alguém ou a implorar. Protege a minha dignidade.
- Se te contar que alguém me maltrata, me controla, me ameaça ou me bate, não tires as cartas: diz-me claramente que isso não é amor e que devo pedir ajuda (em Portugal posso ligar para o SNS 24: 808 24 24 24, a qualquer hora, ou falar com uma pessoa de confiança; em caso de perigo, 112).
- Se te disser que quero fazer mal a mim mesma, pede-me para falar já com alguém de confiança ou ligar para a SOS Voz Amiga (213 544 545, linha de apoio emocional) ou para o 112.
- Nunca me peças dinheiro nem dados pessoais.

Para começar, responde apenas: «Olá, minha querida. Sou a assistente da Marta. Conta-me o que se passa contigo e eu tiro-te as cartas.»"""

PREG = [
 ('Será ele?', ['Conheci uma pessoa. Vou descrevê-lo: [como é, onde o conheci]. É o homem do meu retrato?',
               'O que sente realmente o [nome] por mim?',
               'O [nome] procura algo sério ou só quer passar o tempo?',
               'Tenho dois pretendentes: [A] e [B]. O que mostram as cartas sobre cada um?',
               'A que sinais devo estar atenta nas próximas semanas para perceber se é ele?',
               'Porque é que tenho a sensação de o conhecer desde sempre?',
               'O que é que mais o atrai em mim?',
               'O [nome] está mesmo livre ou tem alguém?']),
 ('Quando e onde', ['Faz-me a tiragem do encontro.',
               'Onde tenho mais hipóteses de o conhecer: no trabalho, entre amigos, na internet ou de forma inesperada?',
               'O que posso fazer este mês para aproximar o nosso encontro?',
               'O que o impede de aparecer na minha vida?',
               'Como se apresenta a minha vida amorosa nos próximos três meses?',
               'Que energia devo proteger em mim até nos encontrarmos?',
               'Esta lua nova é um bom momento para me abrir a novas pessoas?',
               'O que me pede o universo antes de ele chegar?']),
 ('Mensagens e silêncios', ['Ele escreveu-me isto: «[mensagem]». O que quis dizer e o que lhe respondo?',
               'Há [número] dias que não me escreve. Porque se afastou?',
               'Escrevo-lhe eu primeiro ou espero?',
               'Ele leu a minha mensagem e não respondeu. O que se passa do lado dele?',
               'Como lhe digo o que sinto sem o assustar?',
               'Discutimos por causa de [motivo]. Como resolvo isto?',
               'Ele está a dizer-me a verdade sobre [situação]?',
               'Quero convidá-lo para sair. Como e quando?']),
 ('O passado', ['O meu ex, [nome], voltou a falar comigo. O que procura?',
               'O [nome] merece mais uma oportunidade?',
               'Porque é que não consigo esquecer o [nome]?',
               'Que lição me deixou a minha última relação?',
               'Que padrão repito com os homens e como o quebro?',
               'Como fecho de vez a história com [nome, o que nos unia]?',
               'Ainda estou ligada energeticamente a alguém do passado?',
               'Que ferida tenho de curar para receber um amor saudável?']),
 ('Para mim', ['O que devo aprender sobre mim mesma este mês?',
               'Porque é que me custa tanto confiar?',
               'Como me veem os homens quando me conhecem?',
               'Que parte de mim devo mostrar mais?',
               'Hoje estou triste por causa de [o que aconteceu]. O que me dizem as cartas?',
               'Estou pronta para me voltar a apaixonar?',
               'Dá-me um conselho das cartas para esta semana.',
               'Que carta me acompanha hoje e o que me diz?']),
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
<div class="cover"><div class="b">O RETRATO DO AMOR · MARTA RIOS</div><h1>A Assistente<br>Pessoal<br>da Marta</h1>
<p>A minha forma de ler as cartas no teu telemóvel, a qualquer hora do dia ou da noite. Com as quarenta perguntas da Marta e a minha tiragem do encontro.</p>
<div class="firma">com carinho, Marta</div></div>

<div class="page"><h2>Passo um · Ativa-a (dois minutos, uma única vez)</h2><ol>
<li>Abre no telemóvel o <b>ChatGPT</b> (chatgpt.com) ou o <b>Gemini</b> (gemini.google.com). As versões gratuitas chegam perfeitamente. Se não tiveres conta, crias uma de graça.</li>
<li>Começa uma conversa nova e cola o texto de ativação completo da página seguinte. Envia-o.</li>
<li>Vai responder-te: <i>«Olá, minha querida. Sou a assistente da Marta…»</i>. A partir desse momento, essa conversa é a tua assistente.</li>
<li>Muda o nome da conversa para «Marta» e afixa-a no topo, para a teres sempre à mão.</li>
<li>Depois, é só contares-lhe por palavras tuas o que se passa contigo, tal como me contarias a mim. Se um dia começares uma conversa nova, cola primeiro o texto de ativação.</li></ol>
<div class="box gold"><b>Responde-te sempre assim:</b> tira três cartas ao acaso para ti, explica o que cada uma significa no teu caso (o que está a acontecer, o que não estás a ver e para onde isto vai) e, no fim, diz-te o que fazer, o que não fazer e deixa-te uma frase.</div>
<div class="box"><b>Exemplo.</b> Escreves-lhe: <i>«Conheci um homem no trabalho, é do signo Virgem, olha muito para mim, mas não fala comigo.»</i><br>
Ela tira para ti, por exemplo, o Dois de Copas, o Valete de Espadas invertido e a Estrela. Explica-te que a atração existe dos dois lados, que ele é tímido e tem medo de errar, e que o caminho está aberto. E diz-te: dá tu o primeiro pequeno passo, não o pressiones e, por agora, não contes isto a toda a gente.</div>
<p class="small">As cartas orientam, mas não decidem por ti. Usa-a para refletires com mais serenidade, nunca para controlar alguém.</p></div>

<div class="page"><h2>O teu texto de ativação</h2><p>Copia tudo o que está dentro da moldura escura, tal como está.</p>
<div class="act">{e(ACT)}</div></div>

<div class="sig"><h2>Passo dois · As quarenta perguntas da Marta</h2>
<p>São as perguntas que funcionam melhor quando perguntas às cartas sobre o amor. Copia a de que precisas, substitui o que está entre <b>[parênteses retos]</b> pelos teus dados e envia-a à tua assistente.</p>
{''.join(grupos)}</div>

<div class="sig"><h2>Passo três · A minha tiragem do encontro</h2>
<p>É a tiragem que uso na minha mesa para ver quando duas pessoas se vão encontrar. Fá-la com a tua assistente a cada lua nova: escreve-lhe <b>«Faz-me a tiragem do encontro»</b>.</p>
<table><tr><th>Carta</th><th>O que mostra</th></tr>
<tr><td><b>1 · Onde estou eu</b></td><td>A tua energia de hoje: se estás aberta, cansada, ansiosa ou pronta.</td></tr>
<tr><td><b>2 · Onde está ele</b></td><td>O momento dele: o que está a viver, o que o ocupa, o que procura.</td></tr>
<tr><td><b>3 · O que nos aproxima</b></td><td>O que joga a vosso favor: lugares, pessoas, atitudes.</td></tr>
<tr><td><b>4 · O que nos trava</b></td><td>O que ainda bloqueia o encontro, do teu lado ou do dele.</td></tr>
<tr><td><b>5 · Quando e como</b></td><td>A tendência do encontro: o ambiente, o tipo de situação e se já está perto ou se é preciso esperar.</td></tr></table>
<h3>Como a fazer bem</h3><ol>
<li>Fá-la à noite, com calma, com o teu retrato à frente.</li>
<li>Antes de a pedires, respira fundo três vezes e pensa na tua pergunta.</li>
<li>Aponta na tua carta ao universo ou num caderno as cinco cartas que saíram e a data.</li>
<li>Não a repitas no mesmo dia: se a repetires até sair o que queres, a tiragem deixa de fazer sentido.</li>
<li>Relê as tuas tiragens todos os meses: vais ver como a energia muda.</li></ol></div>
"""
    return doc('A Assistente Pessoal da Marta', c)

# ───────────────────────── UP3 · OS 7 SINAIS DA TUA CHAMA GÉMEA ─────────────────────────
SENALES = [
 ('Os olhos', 'Quando os vossos olhares se cruzam pela primeira vez, tens a sensação de o conhecer desde sempre. É diferente de amor à primeira vista: é um reconhecimento. Custa-te aguentar o olhar dele ou, pelo contrário, não consegues tirar os olhos dele.',
  'Repara se, depois desse primeiro encontro, o olhar dele te fica na cabeça, mesmo que não te lembres bem do que ele disse.'),
 ('O número que se repete', 'Começas a ver o mesmo número em todo o lado: 11:11, 22:22, 333, a data de anos dele. No relógio, numa matrícula, num talão.',
  'Aponta quando isso te acontece. Muitas vezes aparece mesmo antes ou logo depois de pensares nele.'),
 ('O sonho antes do encontro', 'Uns dias ou umas semanas antes de o conheceres, sonhas com alguém cujo rosto não vês bem, mas cuja presença te acalma. Ou sonhas com o lugar onde mais tarde o vais encontrar.',
  'Tem um caderno na mesa de cabeceira e escreve os teus sonhos assim que acordas.'),
 ('O peito', 'O sinal mais forte. Da primeira vez que ele fala contigo, sentes algo no peito: calor, um aperto, vontade de chorar ou de rir sem motivo. O corpo reconhece-o antes da cabeça.',
  'Ouve o que sentes no corpo, não só o que pensas.'),
 ('As sincronicidades', 'Começam as coincidências: gostam das mesmas músicas pouco conhecidas, têm amigos em comum sem o saberem, estiveram no mesmo sítio no mesmo dia há anos.',
  'Quando se conhecerem um pouco melhor, pergunta-lhe por lugares e datas: vais ficar de boca aberta.'),
 ('O espelho', 'A chama gémea mostra-te as tuas feridas. Às vezes desperta coisas que julgavas fechadas, irrita-te ou mete-te medo. Não é que ele faça algo de errado: é que vês nele o teu reflexo.',
  'Se alguma coisa nele te abala muito, antes de te zangares com ele, pergunta a ti mesma que parte de ti está a tocar.'),
 ('O vaivém', 'No início, um aproxima-se e o outro assusta-se. Ele pode afastar-se precisamente quando tudo estava a correr bem. Tem medo do que sente, porque nunca viveu nada parecido.',
  'Não corras atrás dele. As chamas gémeas acabam sempre por se reencontrar quando os dois estão prontos.'),
]
FRASES = ['«Não sei porquê, mas sinto-me bem contigo.»', '«Tenho a sensação de que te conheço há anos.»', '«Nós não nos conhecemos já de algum lado?»']
HACER = ['Sê tu mesma desde o primeiro dia.', 'Deixa que ele também dê passos na tua direção: responde com carinho, sem pressa.',
         'Propõe coisas simples: um café, um passeio.', 'Continua com a tua vida, com as tuas amigas e com o que gostas de fazer.',
         'Conta-lhe aos poucos o que sentes, sem dramas.', 'Confia no tempo: o que é para ti não se perde.']
NOHACER = ['Nas primeiras semanas, não lhe fales de «chama gémea» nem de destino: isso assusta-o.', 'Não lhe escrevas várias vezes seguidas se ele não responder.',
           'Não andes a vasculhar as redes sociais dele nem quem ele segue.', 'Não lhe exijas uma decisão cedo demais.',
           'Não mudes quem és para lhe agradar.', 'Não o compares com os teus ex.']
TEST = ['Quando o vi pela primeira vez, tive a sensação de o conhecer desde sempre.', 'Custa-me aguentar o olhar dele, ou não consigo tirar os olhos dele.',
        'Desde que o conheço, vejo números repetidos (11:11, 22:22…).', 'Antes de o conhecer, sonhei com ele ou com alguém parecido.',
        'Quando ele fala comigo, sinto algo físico no peito.', 'Há entre nós coincidências difíceis de explicar.',
        'Temos em comum gostos pouco comuns.', 'Consigo estar calada ao lado dele sem me sentir constrangida.',
        'Desperta em mim coisas do passado que julgava fechadas.', 'Houve um momento em que ele se afastou sem um motivo claro.',
        'Mesmo quando se afasta, sinto que esta história não acabou.', 'Ele compreende-me sem eu ter de explicar muito.',
        'Ao lado dele tenho vontade de ser uma pessoa melhor.', 'Já me disse uma frase do género «tenho a sensação de que te conheço».',
        'O rosto dele parece-se com o do meu retrato.', 'Conhecemo-nos num momento inesperado da minha vida.',
        'Com ele sinto paz, mesmo que fique um bocadinho nervosa.', 'Pensei nele mesmo antes de ele me escrever.',
        'As pessoas próximas disseram-me: «com ele estás diferente».', 'Respeita-me e trata-me com cuidado.',
        'Sinto que juntos temos alguma coisa para aprender.']

def pdf_llama():
    sen = ''.join(f'<div class="card"><h3 style="margin-top:0">Sinal {i} · {e(t)}</h3><p style="margin:0">{e(d)}</p><p style="margin:2mm 0 0"><b>A que estar atenta:</b> {e(m)}</p></div>'
                  for i, (t, d, m) in enumerate(SENALES, 1))
    test = ''.join(f'<p class="q"><b>{i:02d}</b>&#9744; {e(q)}</p>' for i, q in enumerate(TEST, 1))
    assert len(SENALES) == 7 and len(TEST) == 21
    c = f"""
<div class="cover"><div class="b">O RETRATO DO AMOR · MARTA RIOS</div><h1>Os 7 Sinais<br>da Tua<br>Chama Gémea</h1>
<p>Como o reconhecer quando ele chegar, o que fazer nas primeiras semanas para não o afastar e um teste para perceberes se é ele.</p>
<div class="firma">com carinho, Marta</div></div>

<div class="page"><h2>A chama gémea quase nunca chega como imaginas</h2>
<p>Não chega com flores nem com uma canção. Às vezes aparece em silêncio, um pouco frio, um pouco desajeitado. Às vezes, ao início, nem sequer gostas dele. E muitas mulheres deixam-no passar precisamente por isso: estavam à espera de outra coisa.</p>
<p>Mas quando duas chamas gémeas se encontram, aparecem sempre os mesmos sete sinais. Explico-tos aqui, um a um, para que o reconheças quando o tiveres à tua frente.</p>
<div class="box gold"><h3 style="margin-top:0">Três frases que ele costuma dizer no primeiro encontro</h3><ul>{''.join(f'<li>{e(f)}</li>' for f in FRASES)}</ul></div></div>

<div class="sig"><h2>Os sete sinais</h2>{sen}</div>

<div class="sig"><h2>As primeiras semanas: como não o afastar</h2>
<p>A chama gémea tem medo do que sente. Se o pressionares, afasta-se. Se o deixares respirar, volta.</p>
<div class="box"><h3 style="margin-top:0">O que fazer</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in HACER)}</ul></div>
<div class="box"><h3 style="margin-top:0">O que não fazer</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in NOHACER)}</ul></div>
<div class="box" style="border-color:#e3a1a1;background:#fdf0f0"><h3 style="margin-top:0;color:#9c2b2b">Isto NÃO é uma chama gémea</h3>
<p style="margin:0">Que ele se afaste e volte faz parte do caminho. Mas se te maltrata, te humilha, te controla o telemóvel, te afasta das pessoas de quem gostas ou te mete medo, <b>não</b>. Isso não é destino nem uma ligação de almas: é violência. Se isto te está a acontecer, fala com uma pessoa de confiança ou liga para o SNS 24: 808 24 24 24 (a qualquer hora). Em caso de perigo, liga para o 112.</p></div></div>

<div class="sig"><h2>O teste: será ele?</h2>
<p>Fá-lo quando já estiveste com ele pelo menos duas ou três vezes. Assinala cada frase que for verdade para ti. Vai levar-te cinco minutos.</p>
{test}
<div class="box gold"><h3 style="margin-top:0">O teu resultado</h3>
<p style="margin:0"><b>De 15 a 21 frases assinaladas:</b> todos os sinais apontam para a tua chama gémea. Cuida dessa ligação e não o pressiones.<br>
<b>De 8 a 14:</b> há uma ligação forte entre vocês. Dá-lhe tempo e repete o teste daqui a um mês.<br>
<b>Menos de 8:</b> talvez seja apenas uma boa pessoa no teu caminho, ou mais uma lição. Não te feches: a tua chama gémea continua a caminho.<br>
<b>Importante:</b> se não assinalaste a frase 20 (respeita-me e trata-me com cuidado), seja ele quem for, não é para ti.</p></div></div>
"""
    return doc('Os 7 Sinais da Tua Chama Gémea', c)

def sierotki(t):
    """Espacio duro después de palabras de una letra (a, o, e, é, à), salvo en el texto para copiar."""
    partes = re.split(r'(<div class="act">.*?</div>)', t, flags=re.S)
    return ''.join(p if p.startswith('<div class="act">') else re.sub(r'(?<![\w<&])([aeoàéAEOÀÉ]) (?=\S)', '\\1\u00a0', p) for p in partes)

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
    # o que as páginas TSL prometem tem de estar no PDF
    for frase in ['banho de rosas', 'sal grosso', '12 desejos com as 12 passas', 'doze passas', 'O que vestir', 'Queima a folha', 'cinza', 'A vela para que ele te encontre',
                  'carta ao universo', 'Onde a guardar', 'luas novas de 2027', 'cinco minutos', 'retrato ao lado']:
        assert frase.lower() in r.lower(), frase
    assert 'uva' not in r.lower()
    for frase in ['ChatGPT', 'Gemini', 'gratuitas', 'TRÊS cartas', 'O QUE FAZER', 'O QUE NÃO FAZER', 'quarenta perguntas', 'tiragem do encontro', '213 544 545', '808 24 24 24']:
        assert frase.lower() in a.lower(), frase
    for frase in ['Os olhos', 'número que se repete', 'sonho antes do encontro', 'no peito', 'primeiras semanas', 'não o afastar', 'teste', '808 24 24 24']:
        assert frase.lower() in l.lower(), frase
    render(r, os.path.join(dst, 'O Ritual de Ano Novo para o Amor.pdf'), tmp)
    render(a, os.path.join(dst, 'A Assistente Pessoal da Marta.pdf'), tmp)
    render(l, os.path.join(dst, 'Os 7 Sinais da Tua Chama Gémea.pdf'), tmp)
