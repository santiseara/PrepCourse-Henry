# -*- coding: utf-8 -*-
"""TSL portugueses (pt-PT) de O Retrato do Amor (17/12/2026): clon de RA_PL/RA_IT (UP1-3) + El Corte de Linaje (UP4, up4_retrato_1612.js).
Precios: tabla internacional fija 59,90/39,90/20,90/59,90 US$, tachado al doble. En Portugal las uvas de fin de año son 12 passas."""
from tsl_textos import P, linea, campos, incluye, O

PRECIOS_RA_PT = {1: (59.90, 119.80), 2: (39.90, 79.80), 3: (20.90, 41.80), 4: (59.90, 119.80)}

RA_PT = {
 1: dict(
  carga='A guardar o teu retrato…',
  relato=P('O teu retrato já está desenhado.', 'Mas as cartas mostraram-me mais uma coisa.', 'Há algo do ano que está a acabar que <em>ainda está agarrado a ti</em>.'),
  bajada='É isso que lhe abre o caminho até ti.',
  icono='🥂', ficha_small='A tua passagem de ano', producto='O Ritual de Ano Novo para o Amor',
  linea=linea(('Hoje', 'Tens o rosto dele'), ('31 de dezembro', 'Fazes o ritual'), ('2027', '12 luas novas guiam-no')),
  campos=campos(('A vela que o guia', 'vela %s acesa às %s, ao lado do teu retrato' % (O('cor-de-rosa'), O('23:47'))),
                ('O que libertas a 30 de dezembro', 'um banho com %s e %s, com as palavras que eu te dou' % (O('rosa'), O('sal grosso'))),
                ('A tua primeira lua nova', '%s, com um ritual de %s' % (O('7 de janeiro'), O('5 minutos')))),
  frases=['O teu ritual já está escrito…', 'Passo a passo, com as horas…', 'Só falta acrescentá-lo.'],
  argumento=P('O vosso encontro está perto, mas o caminho ainda não está totalmente aberto. Uma ligação que não fechaste, uma desilusão que ainda dói: enquanto isso estiver em ti, ele vem na tua direção, mas anda às voltas.',
              'E há uma noite no ano que é diferente: <b>a meia-noite da passagem de ano é como uma porta</b>. O que fizeres nesses minutos marca o tom dos doze meses que aí vêm.'),
  si='Sim, quero o meu ritual de passagem de ano',
  incluye=incluye(('A limpeza de 30 de dezembro', 'Um banho com rosa e sal grosso para te libertares do que o ano velho te deixou.'),
                  ('O ritual da meia-noite', 'O que vestir, 12 desejos com 12 passas, o papel para queimar e a vela para que ele te encontre.'),
                  ('A carta ao universo', 'Como escrever o amor que queres viver e onde guardá-la durante o ano.'),
                  ('As luas novas de 2027', 'As datas e um ritual de 5 minutos para cada mês, para que o caminho não se feche.')),
  remate='Tudo com coisas simples. Recebes em PDF, juntamente com o teu retrato.',
  cita='A minha avó fazia isto em todas as passagens de ano.<br>Quando todos brindavam, ela abria a porta.',
  mark='o caminho aberto para ele',
  pd='A passagem de ano está mesmo aí. A próxima noite assim só daqui a um ano. Juntamos o ritual ao teu retrato no mesmo e-mail, sem voltares a pôr o cartão.',
  no='Não, obrigada, passo o ano como sempre'),
 2: dict(
  carga='A guardar a tua encomenda…',
  relato=P('O teu retrato já está pronto.', 'Mas um dia vão aparecer as dúvidas.', 'E às duas da manhã <em>não vais ter a quem perguntar</em>.'),
  bajada='Com ela tens-me à mão sempre que o coração te bater mais forte.',
  icono='🔮', ficha_small='A tua leitura às duas da manhã', producto='A Assistente Pessoal da Marta',
  linea=linea(('Conheces alguém', 'Algo mexeu contigo'), ('Escreves', 'Com as tuas palavras'), ('Logo a seguir', 'Três cartas e o que fazer')),
  campos=campos(('O que lhe contas', '«É de %s, olha muito para mim, mas %s»' % (O('Virgem'), O('não diz nada'))),
                ('O que ela te responde', '%s, %s e o que fazer esta semana' % (O('O Eremita'), O('o Dois de Copas')))),
  frases=['A tua assistente já está preparada…', 'Lê as cartas como eu…', 'Só falta acrescentá-la.'],
  argumento=P('Vai acontecer: vais conhecer alguém e não vais saber se é ele. Ele vai escrever-te e não vais saber se respondes logo. Vai ficar dois dias calado e vais dar voltas à cabeça. Uma amiga vai dizer-te o que queres ouvir.',
              'Por isso a criei: <b>a minha forma de ler as cartas, no teu telemóvel, a qualquer hora</b>. Com carinho, mas sem te dizer só o que queres ouvir.'),
  si='Sim, quero ter-te no telemóvel',
  incluye=incluye(('A assistente, para sempre', 'Colas o meu texto uma única vez no ChatGPT ou no Gemini gratuitos. Sem assinaturas.'),
                  ('As 40 perguntas da Marta', 'As que melhor funcionam quando perguntas às cartas sobre o amor.'),
                  ('A minha tiragem do encontro', 'A que uso na minha mesa para ver quando duas pessoas se vão encontrar.')),
  remate='Meia hora de uma consulta pode custar mais do que isto.',
  cita='Uma boa pergunta poupa-te semanas.<br>Adivinhar sozinha cansa o coração.',
  mark='a certeza do que fazer quando tens dúvidas',
  pd='Juntamos ao teu retrato no mesmo e-mail, sem voltares a pôr o cartão. Fica no teu bolso o ano inteiro.',
  no='Não, obrigada, eu arranjo-me sozinha'),
 3: dict(
  carga='A guardar a tua encomenda…',
  relato=P('Já tens o rosto dele.', 'Mas a chama gémea quase nunca aparece como imaginas.', 'Muitas mulheres <em>cruzam-se com ele e nem dão por isso</em>.'),
  bajada='Com isto vais reconhecê-lo quando aparecer.',
  icono='💞', ficha_small='Quando ele aparecer', producto='Os 7 Sinais da Tua Chama Gémea',
  linea=linea(('Hoje', 'Tens o rosto dele'), ('O encontro', 'Aparecem os sinais'), ('1.ª semana', 'Sabes que é ele')),
  campos=campos(('O sinal dos olhos', 'o que acontece %s quando %s' % (O('no olhar dele'), O('te fala pela primeira vez'))),
                ('O número que se repete', 'vais começar a ver %s %s' % (O('11:11'), O('por todo o lado'))),
                ('O mais forte', 'o que sentes %s' % O('no peito antes de ele dizer o teu nome'))),
  frases=['Os 7 sinais já estão escritos…', 'Com o teste para saber se é mesmo ele…', 'Só falta acrescentá-los.'],
  argumento=P('Às vezes chega calado, um pouco frio, e parece um homem como outro qualquer. Se não souberes para onde olhar, vais tratá-lo como a todos e ele vai-se embora.',
              'Mas há sete sinais que se repetem sempre. <b>Quem os conhece, reconhece-o. Quem não os conhece, cruza-se com ele na rua</b>.'),
  si='Sim, quero reconhecê-lo',
  incluye=incluye(('Os 7 sinais', 'Entre eles, o dos olhos, o número, o sonho antes do encontro e o que sentes no peito.'),
                  ('As primeiras semanas', 'O que fazer e o que evitar para não o afastar.'),
                  ('O teste', 'Para saberes se é ele ou outra pessoa.')),
  remate='Recebes em PDF por e-mail, juntamente com o teu retrato.',
  cita='O rosto dele diz-te quem é.<br>Os sinais dizem-te que é agora.',
  mark='reconhecê-lo a tempo',
  pd='Juntamos ao teu retrato no mesmo e-mail, sem voltares a pôr o cartão.',
  no='Não, obrigada, sigo sem os sinais'),
 4: dict(
  carga='A guardar a tua encomenda…',
  relato=P('Olha para a tua mãe. Olha para a tua avó.', 'Vê se no amor não viveram o mesmo que tu.', 'Não é parecido: <em>é a mesma história</em>.'),
  bajada='É isto que faz com que esta história acabe em ti.',
  icono='✂️', ficha_small='O que te chegou pelo sangue', producto='O Corte de Linhagem',
  linea=linea(('Atrás de ti', 'O que nunca se fechou'), ('Hoje', 'Como se vê no amor'), ('O corte', 'Acaba em ti')),
  campos=campos(('O que te chegou', 'do lado da %s: %s' % (O('tua mãe'), O('o homem que se vai embora'))),
                ('Onde se corta', 'no %s, com %s' % (O('ponto exato'), O('um ritual em casa')))),
  frases=['O mapa da tua linhagem está à tua espera…', 'Com o ponto exato do corte…', 'Só falta acrescentá-lo.'],
  argumento=P('O homem que foi embora. O que nunca a escolheu. Ficar sozinha, criar os filhos, aguentar tudo. No amor, o que não se fecha passa pelo sangue, de mãe para filha. Foi assim que chegou até ti.',
              'O teu retrato mostra-te o homem. <b>Mas o que já está no teu sangue continua o seu caminho na mesma</b>, se ninguém o cortar.'),
  si='Sim, quero que acabe em mim',
  incluye=incluye(('O que te chegou', 'Como desenhar o mapa amoroso das mulheres da tua família.'),
                  ('Como se vê hoje', 'Os sinais na tua vida amorosa, agora.'),
                  ('O ponto exato do corte', 'Onde a história se repete, para a fechares aí.'),
                  ('O ritual para fazer em casa', 'Para a fechares com as tuas mãos, passo a passo.')),
  remate='Recebes em PDF por e-mail, juntamente com o teu retrato.',
  cita='Fá-lo por ti.<br>Mas sobretudo pelas que vêm depois de ti.',
  mark='o fim desta história',
  pd='Desta vez é mesmo a última página, prometo. Juntamos ao teu retrato no mesmo e-mail, sem voltares a pôr o cartão.',
  no='Não, obrigada, ir para o meu retrato'),
}

DS_RA_PT = {
 1: ('Espera. Não deixes o dinheiro decidir.', 'A limpeza de 30 de dezembro, o ritual da meia-noite, a tua carta ao universo e as luas novas de 2027. Roda a roleta uma única vez e leva-o com desconto.', 'Não, obrigada, sigo sem o ritual'),
 2: ('Mais uma oportunidade, minha querida.', 'A minha forma de ler as cartas no teu telemóvel, a qualquer hora, com as 40 perguntas da Marta e a tiragem do encontro. Roda uma única vez.', 'Não, obrigada, sigo sem a assistente'),
 3: ('Antes de seguires: mais uma volta.', 'Os sete sinais que aparecem quando a tua chama gémea está a chegar, e um teste para saberes se é ele. Roda uma única vez.', 'Não, obrigada, sigo sem os sinais'),
 4: ('A última volta, prometo.', 'O Corte de Linhagem: o que te chegou das mulheres da tua família, como se vê hoje no amor e o ritual para que acabe em ti. Roda a roleta uma única vez.', 'Não, obrigada, ir para o meu retrato'),
}

# Descripción para la IA de Impul (UP4, el PDF lo escribe la IA como en FR/IT/PL/NL)
UP4_DESC = ('Um guia prático e carinhoso, escrito pela Marta, taróloga, para as mulheres que no amor repetem a mesma história da mãe e da avó. '
            'Tem quatro partes: 1) O que te chegou: como desenhar o mapa amoroso das mulheres da tua família (mãe, avós, tias) e reconhecer o padrão que se repete. '
            '2) Como se vê hoje na tua vida amorosa: os sinais concretos, com um questionário. 3) O ponto exato do corte: como encontrar onde a história se repete e a frase que a fecha. '
            '4) O ritual do corte para fazer em casa, passo a passo, com uma vela, um fio vermelho e uma carta, e o que fazer nos 21 dias seguintes. '
            'Português de Portugal, tratar por tu, tom doce e simbólico, sem promessas de resultados garantidos nem conselhos médicos.')
