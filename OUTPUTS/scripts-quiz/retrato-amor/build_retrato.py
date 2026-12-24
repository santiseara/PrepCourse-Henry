# -*- coding: utf-8 -*-
"""Retrato del Amor (AR): el quiz de retrato-amor.vercel.app clonado sobre SU documento,
con Marta Rios en lugar de Edna, textos en rioplatense y el checkout de ImpulTienda.
Uso: python3 build_retrato.py <orig/index.html> <salida/index.html>"""
import sys, json, re

SRC, OUT = sys.argv[1], sys.argv[2]
LEGF = '/private/tmp/claude-501/s/221717872305/scratchpad/retrato/voz/leg.json'
d = open(SRC, encoding='utf-8').read()
L = d.split('\n')

def linea(pref):
    i = [k for k, l in enumerate(L) if l.startswith(pref)]
    assert len(i) == 1, (pref, i); return i[0]

# ---------- 1) cortar el checkout propio (Pix + CPF + servidor) y la entrega por app ----------
a = linea("const R$=v=>"); b = linea("const ic=(k,cls)=>")
c = linea("const PIXSVG="); e = linea("/* recuperação quando ela volta do checkout")
f = linea("/* ===== entrega pelo APLICATIVO"); g = linea("/* imagens: carrega todas")
L = L[:a] + ["const R$=v=>'$'+Math.round(v).toLocaleString('es-AR');"] + L[a+1:c] + ["/*CHECKOUT_AR*/"] + L[e:f] + L[g:]
d = '\n'.join(L)

# ---------- 2) cabecera: sin utmify, sin px.js, sin precos.js ----------
d = re.sub(r'<script src="https://cdn\.utmify[^\n]*\n', '', d)
d = re.sub(r'<script>window\.(pixelId|tikTokPixelId)=[^\n]*\n', '', d)
assert d.count('<script src="/px.js" async></script>') == 1
d = d.replace('<script src="/px.js" async></script>', '<!--PIXEL-->')
d = d.replace('<script src="/precos.js?v=37"></script>\n', '')

CONFIG = r'''/* ===== CONFIG (lo único que se toca para salir al aire) ===== */
const CONFIG={
  CHECKOUT:'https://retrato-del-amor.impultienda.ar/checkout',         /* ImpulTienda (3/12) */
  CHECKOUT_SALIDA:'https://retrato-del-amor.impultienda.ar/checkout',  /* la salida usa el mismo checkout hasta que haya uno propio */
  PRECIO:16990,                    /* precio del retrato */
  PRECIO_SALIDA:11490,             /* oferta de salida: el mismo 67 % del original (24,90 / 37) */
  CARTAS_PCT:100,                  /* % que arranca por el abanico de 10 cartas; el resto, por "¿Cómo está tu corazón?" (igual que ellos) */
  PIXEL_ID:''                      /* pixel de Meta (opcional) */
};
'''

# ---------- 3) pares de reemplazo (texto, cantidad esperada) ----------
P = [
 ('<html lang="pt-BR">', '<html lang="es-AR">', 1),
 ('<title>Retrato do Amor</title>', '<title>Retrato del Amor</title>', 1),
 ('i/w/edna-mesa.webp?v=3', 'i/w/marta-mesa.webp', 2),
 ("<b>Edna Soares</b><small>Retrato do Amor</small>", "<b>Marta Ríos</b><small>Retrato del Amor</small>", 1),
 # motor
 ("/* ===== PRODUÇÃO: tudo que o servidor faz passa por aqui ===== */\nconst API='/api/site-quiz';", CONFIG + "const API='';", 1),
 ("const P = window.PRECOS || {front:37,down:24.9,cheio:37,audio:'a/recado-64-37.mp3?v=1',legenda:'37',versao:'v2'};",
  "const P = {front:CONFIG.PRECIO,down:CONFIG.PRECIO_SALIDA,cheio:CONFIG.PRECIO,audio:'a/recado-64.mp3',legenda:'',versao:'ar1'};", 1),
 ("  try{ navigator.sendBeacon(API+'/evento',new Blob([JSON.stringify(d)],{type:'application/json'})); }catch(e){} }",
  "  try{ if(window.fbq&&nome==='vsl_preco') fbq('track','AddToCart'); }catch(e){} }", 1),
 ("const SB='https://saxaowkgmoaxtpuixvsw.supabase.co/storage/v1/object/public/entregas/funil-edna-b/';", "const SB='';", 1),
 ("{edna:'apresentacao-v1-20260920/edna-apresentacao.jpg',prova:'imagens/prova-social-mulher.jpg',borrado:'imagens/retrato-homem-borrada.jpg',nitida:'imagens/retrato-homem-nitida.jpg',\n olharLeque:'imagens/cartas/olhar-leque.png',olhar1:'imagens/cartas/olhar-01.png',olhar2:'imagens/cartas/olhar-02.png',olhar3:'imagens/cartas/olhar-03.png',\n seloLeque:'imagens/cartas/selo-leque.png',dataE:'imagens/papel-20261020/carta-data-esquerda.png',dataM:'imagens/papel-20261020/carta-data-meio.png',dataD:'imagens/papel-20261020/carta-data-direita.png',papel:'imagens/papel-20261020/papel-ficha.png'}", "{}", 1),
 ("const LOC={mesa:'i/w/marta-mesa.webp',prova:'i/w/prova.webp',edna:'i/w/edna-apres.webp',borrado:'i/w/borrado.webp',nitida:'i/w/nitida.webp',",
  "const LOC={mesa:'i/w/marta-mesa.webp',prova:'i/w/prova.webp',edna:'i/w/marta-apres.webp',borrado:'i/w/borrado.webp',", 1),
 ("if(P.legenda){ const wPreco=LEG.recado.find(w=>w.s===64.84); if(wPreco) wPreco.w=String(P.legenda); }\n", "", 1),
 ("$('avTop').src=I('mesa');", "$('avTop').src=I('mesa');\nif(CONFIG.PIXEL_ID){ !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js'); fbq('init',CONFIG.PIXEL_ID); fbq('track','PageView'); }", 1),
 # portada (el original hacía A/B desde su servidor)
 ("      const resposta=await fetch(API+'/config',{cache:'no-store'});\n      if(!resposta.ok) throw new Error(`config quiz ${resposta.status}`);\n      const config=await resposta.json(), percentual=Number(config.cartas_pct);",
  "      const percentual=Number(CONFIG.CARTAS_PCT);", 1),
 # 24/12: siempre arranca por las cartas, también quien ya tenía guardada la otra portada
 ("let variante=ORIGEM.variante_cartas;", "let variante='cartas'; ORIGEM.variante_cartas=variante;", 1),
 ("h(b,'Preparando a tua <em>leitura</em>');\n    sub(b,'Só um instante, meu amor.');", "h(b,'Preparando tu <em>lectura</em>');\n    sub(b,'Un segundito, mi amor.');", 1),
 # ---- textos
 ("<p>Meu amor, se agora tá apertado, não tem problema. Eu faço o teu retrato por <b>${R$(P.down)}</b>, e o resto eu completo do meu bolso. 🤍</p>",
  "<p>Mi amor, si ahora estás justa, no pasa nada. Te hago tu retrato por <b>${R$(P.down)}</b>, y el resto lo pongo yo de mi bolsillo. 🤍</p>", 1),
 ("`Fazer o meu sim de ${R$(P.down)}`", "`Dar mi sí por ${R$(P.down)}`", 2),
 ("`Não, quero continuar com ${R$(P.front)}`", "`No, quiero seguir con ${R$(P.front)}`", 1),
 ("alt=\"Edna\"", "alt=\"Marta\"", 2),
 ("im.alt='Edna'", "im.alt='Marta'", 2),
 ("foto.alt='Edna Soares'", "foto.alt='Marta Ríos'", 1),
 ("const ECO1={'Tô sozinha':['Você está sozinha, e não é por falta de quem apareça. É porque você já se entregou pra quem não soube te dar valor.','Na verdade, meu amor, você não está sozinha: você está cansada de esperar. E disso eu cuido.'],\n 'Tenho alguém':['Você tem alguém, e mesmo assim sente que falta um pedaço. Quem olha de fora acha que está tudo certo.','Isso não é culpa tua. É a tua alma avisando que você ainda não foi escolhida por inteiro.'],\n 'Acabei de terminar':['Acabou faz pouco tempo, e ainda tem momentos do teu dia que são dessa pessoa.','Isso não é fraqueza. É o teu corpo aprendendo a soltar o que a tua alma já soltou.']};",
  "const ECO1={'Estoy sola':['Estás sola, y no es porque no aparezca nadie. Es porque ya te entregaste a quien no supo valorarte.','En realidad, mi amor, no estás sola: estás cansada de esperar. Y de eso me ocupo yo.'],\n 'Tengo a alguien':['Tenés a alguien, y aun así sentís que te falta un pedazo. El que mira de afuera cree que está todo bien.','Eso no es culpa tuya. Es tu alma avisándote que todavía no te eligieron por completo.'],\n 'Recién terminé':['Terminó hace poco, y todavía hay momentos de tu día que son de esa persona.','Eso no es debilidad. Es tu cuerpo aprendiendo a soltar lo que tu alma ya soltó.']};", 1),
 ("const P2Q={'Tô sozinha':'Quando você procura um <em>amor</em>, como você costuma ir atrás?','Tenho alguém':'Antes dessa pessoa, como você costumava buscar um <em>amor</em>?','Acabei de terminar':'Antes desse relacionamento, como você costumava ir atrás de um <em>amor</em>?'};",
  "const P2Q={'Estoy sola':'Cuando buscás un <em>amor</em>, ¿cómo solés salir a buscarlo?','Tengo a alguien':'Antes de esa persona, ¿cómo solías buscar un <em>amor</em>?','Recién terminé':'Antes de esa relación, ¿cómo solías salir a buscar un <em>amor</em>?'};", 1),
 ("const P2F={'Pela internet':['Pela internet aparece gente demais, e ninguém escolhe ninguém de verdade. A pessoa manda um oi, dá uma curtida e depois some.','Isso não é azar teu. Já estava escrito no céu do dia em que você nasceu.'],\n 'Espero acontecer':['Quem espera não está parada, meu amor. Quem espera está guardando o lugar pra pessoa certa.','E pra cada amor existe um tempo certo. Eu consigo enxergar o teu.'],\n 'Alguém apresenta':['Quando são os outros que apresentam alguém, vem uma pessoa que combina com eles, e não com você.','O amor que é teu chega quando você menos espera, e o teu mapa mostra isso.']};",
  "const P2F={'Por internet':['Por internet aparece demasiada gente, y nadie elige a nadie de verdad. Te mandan un hola, te dan un like y después desaparecen.','Eso no es mala suerte tuya. Ya estaba escrito en el cielo del día en que naciste.'],\n 'Espero que pase':['La que espera no está quieta, mi amor. La que espera le está guardando el lugar a la persona correcta.','Y cada amor tiene su momento justo. Yo puedo ver el tuyo.'],\n 'Me presentan a alguien':['Cuando son los otros los que te presentan a alguien, viene una persona que les cierra a ellos, y no a vos.','El amor que es tuyo llega cuando menos lo esperás, y tu mapa lo muestra.']};", 1),
 ("const MES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'];",
  "const MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];", 1),
 ("const z=[[1,20,'Capricórnio','Terra','♑'],[2,19,'Aquário','Ar','♒'],[3,20,'Peixes','Água','♓'],[4,20,'Áries','Fogo','♈'],[5,20,'Touro','Terra','♉'],[6,20,'Gêmeos','Ar','♊'],[7,22,'Câncer','Água','♋'],[8,22,'Leão','Fogo','♌'],[9,22,'Virgem','Terra','♍'],[10,22,'Libra','Ar','♎'],[11,21,'Escorpião','Água','♏'],[12,21,'Sagitário','Fogo','♐']];",
  "const z=[[1,20,'Capricornio','Tierra','♑'],[2,19,'Acuario','Aire','♒'],[3,20,'Piscis','Agua','♓'],[4,20,'Aries','Fuego','♈'],[5,20,'Tauro','Tierra','♉'],[6,20,'Géminis','Aire','♊'],[7,22,'Cáncer','Agua','♋'],[8,22,'Leo','Fuego','♌'],[9,22,'Virgo','Tierra','♍'],[10,22,'Libra','Aire','♎'],[11,21,'Escorpio','Agua','♏'],[12,21,'Sagitario','Fuego','♐']];", 1),
 ("const TRACO={Ar:'escuta o que você não consegue falar',Terra:'insiste do jeito certo, sem desistir no primeiro não',Fogo:'te escolhe na frente de todo mundo','Água':'pergunta se você tá bem antes de você abrir a boca'};",
  "const TRACO={Aire:'escucha lo que vos no te animás a decir',Tierra:'insiste de la forma correcta, sin rendirse al primer no',Fuego:'te elige delante de todo el mundo',Agua:'te pregunta si estás bien antes de que abras la boca'};", 1),
 ("const QUER={'Construir junto':'Você já construiu sozinha o que era pra ser feito a dois. Ele chega pra dividir o peso com você, e não pra ser mais um peso.','Ser escolhida':'Você já foi a segunda opção de alguém. Ele te escolhe na frente de todo mundo.','Ser entendida':'Companhia você já teve. Ele entende até o teu silêncio, e por isso demorou tanto pra chegar: gente assim é rara.'};",
  "const QUER={'Construir juntos':'Ya construiste sola lo que era para hacer de a dos. Él llega para cargar el peso con vos, y no para ser un peso más.','Que me elijan':'Ya fuiste la segunda opción de alguien. Él te elige delante de todo el mundo.','Que me entiendan':'Compañía ya tuviste. Él entiende hasta tus silencios, y por eso tardó tanto en llegar: la gente así es rara.'};", 1),
 ("const ABRE={'Lealdade':'Quem pede lealdade em primeiro lugar é porque já foi traída, de um jeito ou de outro.','Que seja destino':'Você já tentou do teu jeito, com toda a força, e não deu certo. O teu mapa tem a marca de um encontro.','Que não esfrie':'Você já teve alguém do teu lado que parou de te olhar como olhava no começo. No teu mapa tem um homem que vai te olhar do mesmo jeito daqui a dez anos.'};",
  "const ABRE={'Lealtad':'La que pide lealtad antes que nada es porque ya la traicionaron, de una forma o de otra.','Que sea destino':'Ya lo intentaste a tu manera, con todas tus fuerzas, y no se dio. Tu mapa tiene la marca de un encuentro.','Que no se enfríe':'Ya tuviste a alguien al lado que dejó de mirarte como te miraba al principio. En tu mapa hay un hombre que te va a mirar igual dentro de diez años.'};", 1),
 ("const PAD={'Dou e recebo pouco':'Você só queria que alguém fizesse por você metade do que você faz por todo mundo. Ele vai ser o primeiro a chegar pra cuidar de você.',\n 'Somem quando me abro':'O único erro que você comete é confiar. Ele é justamente o homem que fica depois que você se abre.',\n 'Não deixo chegar':'Ninguém consegue provar nada pra uma porta fechada. Ele não força a tua porta: ele espera, e você abre sem pressa.'};",
  "const PAD={'Doy y recibo poco':'Solo querías que alguien hiciera por vos la mitad de lo que vos hacés por todo el mundo. Él va a ser el primero en llegar para cuidarte.',\n 'Desaparecen cuando me abro':'El único error que cometés es confiar. Él es justamente el hombre que se queda después de que te abrís.',\n 'No dejo que se acerquen':'Nadie le puede demostrar nada a una puerta cerrada. Él no te fuerza la puerta: espera, y vos abrís sin apuro.'};", 1),
 ("const DEPO={'Dou e recebo pouco':['Uma mulher igualzinha a você deu tudo a vida inteira e nunca foi escolhida de volta.','Hoje ela está com o homem do desenho, e me disse chorando:','“Ele me escolhe todo dia, Edna. Sem eu precisar pedir.”'],\n 'Somem quando me abro':['Uma mulher me dizia que todo homem sumia na hora em que ela se abria. Quando ela viu o desenho, não reconheceu aquele rosto.','Três meses depois, ela me mandou uma foto, chorando de alegria. Era ele:','“Pela primeira vez foi alguém que ficou, Edna.”'],\n 'Não deixo chegar':['Uma mulher me disse que tinha desistido do amor, que o coração dela tinha secado. Eu fiz o desenho mesmo assim.','Um mês depois, ela cruzou com aquele rosto na vida real:','“Eu não tinha morrido por dentro, Edna. Só tava esperando ele chegar.”']};",
  "const DEPO={'Doy y recibo poco':['Una mujer igualita a vos dio todo la vida entera y nunca la eligieron de vuelta.','Hoy está con el hombre del dibujo, y me dijo llorando:','“Me elige todos los días, Marta. Sin que yo se lo tenga que pedir.”'],\n 'Desaparecen cuando me abro':['Una mujer me decía que todos los hombres desaparecían en el momento en que ella se abría. Cuando vio el dibujo, no reconoció esa cara.','Tres meses después, me mandó una foto, llorando de alegría. Era él:','“Por primera vez fue alguien que se quedó, Marta.”'],\n 'No dejo que se acerquen':['Una mujer me dijo que había bajado los brazos con el amor, que se le había secado el corazón. Igual le hice el dibujo.','Un mes después, se cruzó con esa cara en la vida real:','“No estaba muerta por dentro, Marta. Solo lo estaba esperando a él.”']};", 1),
 ("const CARTA_OLHO='A carta do Olho: no dia que ele te olhar, você vai sentir no peito que é ele. E ele não vai mais tirar os olhos de você.';",
  "const CARTA_OLHO='La carta del Ojo: el día que él te mire, vas a sentir en el pecho que es él. Y ya no te va a sacar los ojos de encima.';", 1),
 # portada clásica (la de botón)
 ("'O rosto do <em>homem da tua vida</em>, desenhado pelo teu mapa'", "'La cara del <em>hombre de tu vida</em>, dibujada por tu mapa'", 1),
 ("sub(b,'Me responde umas perguntas rápidas. Eu abro o teu mapa e desenho o rosto dele pra você.');", "sub(b,'Respondeme unas preguntas rápidas. Abro tu mapa y te dibujo la cara de él.');", 1),
 ("btn(b,'Começar',", "btn(b,'Empezar',", 1),
 ("el('div','foot','Leva cerca de 1 minuto')", "el('div','foot','Lleva más o menos 1 minuto')", 1),
 # portada A
 ("'<b>Edna Soares</b><small>Taróloga há 24 anos · vista na TV</small>'", "'<b>Marta Ríos</b><small>Tarotista hace 24 años</small>'", 2),
 ("'Eu vou desenhar o <em>rosto do homem</em> da tua vida'", "'Te voy a dibujar la <em>cara del hombre</em> de tu vida'", 1),
 ("sub(b,'Pelo teu mapa. São 3 perguntinhas e eu começo.');", "sub(b,'Con tu mapa. Son 3 preguntitas y arranco.');", 1),
 ("'Como tá o teu <em>coração</em> hoje?'", "'¿Cómo está tu <em>corazón</em> hoy?'", 2),
 ("[['🤍','Tô sozinha'],['💔','Tenho alguém'],['🥀','Acabei de terminar']]", "[['🤍','Estoy sola'],['💔','Tengo a alguien'],['🥀','Recién terminé']]", 2),
 ("el('div','foot','Toque numa resposta pra começar · leva 1 minuto')", "el('div','foot','Tocá una respuesta para empezar · lleva 1 minuto')", 1),
 # abanico de 10 cartas
 ("  ['XVII','A Estrela','✧','Esperança e Renovação'],\n  ['VI','Os Enamorados','♡','Amor e Escolha'],\n  ['XIV','A Temperança','⚖','Paciência e Equilíbrio'],\n  ['XIX','O Sol','☼','Alegria e Sucesso'],\n  ['III','A Imperatriz','♛','Amor-próprio'],\n  ['XVIII','A Lua','☾','Intuição e Mistério'],\n  ['II','Dois de Copas','♧','União e Troca'],\n  ['IX','O Eremita','✦','Reflexão Interior'],\n  ['X','A Roda da Fortuna','✷','Destino e Mudança'],\n  ['VIII','A Força','♌','Coragem e Paixão']",
  "  ['XVII','La Estrella','✧','Esperanza y Renovación'],\n  ['VI','Los Enamorados','♡','Amor y Elección'],\n  ['XIV','La Templanza','⚖','Paciencia y Equilibrio'],\n  ['XIX','El Sol','☼','Alegría y Éxito'],\n  ['III','La Emperatriz','♛','Amor propio'],\n  ['XVIII','La Luna','☾','Intuición y Misterio'],\n  ['II','Dos de Copas','♧','Unión e Intercambio'],\n  ['IX','El Ermitaño','✦','Reflexión Interior'],\n  ['X','La Rueda de la Fortuna','✷','Destino y Cambio'],\n  ['VIII','La Fuerza','♌','Coraje y Pasión']", 1),
 ("el('h1','cartas-tit','Escolha uma <em>carta</em> para começar')", "el('h1','cartas-tit','Elegí una <em>carta</em> para empezar')", 1),
 ("'Pense em alguém especial e toque na carta que mais chamar você.'", "'Pensá en alguien especial y tocá la carta que más te llame.'", 1),
 ("'Toque em uma carta para revelar a mensagem.'", "'Tocá una carta para revelar el mensaje.'", 1),
 ("'A tua carta revela: '", "'Tu carta revela: '", 1),
 ("grid.setAttribute('aria-label','Cartas de tarô');", "grid.setAttribute('aria-label','Cartas de tarot');", 1),
 ("`Escolher a carta ${i+1}`", "`Elegir la carta ${i+1}`", 1),
 ("'A tua leitura continua no mesmo mapa astral da Edna.'", "'Tu lectura sigue en el mismo mapa astral de Marta.'", 1),
 # presentación
 ("['Meu nome é Edna. Sou taróloga há 24 anos, e talvez você já tenha me visto na televisão.','Sabe quando a polícia precisa achar alguém que não tem foto? Uma pessoa vai contando como é o cabelo, os olhos, a boca, e o desenhista monta o rosto no papel sem nunca ter visto ninguém.','Comigo é igual. Você não precisa saber como ele é: você responde sobre você e sobre o teu amor, e cada resposta me dá um pedaço do rosto dele.','No final eu tenho o rosto inteiro, e o dia em que vocês vão se encontrar.']",
  "['Me llamo Marta. Hace 24 años que tiro las cartas.','¿Viste cuando la policía tiene que encontrar a alguien que no tiene foto? Una persona va contando cómo es el pelo, los ojos, la boca, y el dibujante arma la cara en el papel sin haber visto nunca a nadie.','Conmigo es igual. No necesitás saber cómo es él: vos respondés sobre vos y sobre tu amor, y cada respuesta me da un pedazo de su cara.','Al final tengo la cara entera, y el día en que se van a encontrar.']", 1),
 ("btn(b,'Vamos começar',q2)", "btn(b,'Empecemos',q2)", 1),
 ("[['📱','Pela internet'],['⏳','Espero acontecer'],['🤝','Alguém apresenta']]", "[['📱','Por internet'],['⏳','Espero que pase'],['🤝','Me presentan a alguien']]", 1),
 ("h(b,'Em que dia você <em>nasceu</em>?');", "h(b,'¿Qué día <em>naciste</em>?');", 1),
 ("'<option value=\"\">Dia</option>'", "'<option value=\"\">Día</option>'", 1),
 ("'<option value=\"\">Mês</option>'", "'<option value=\"\">Mes</option>'", 1),
 ("btn(b,'Abrir o meu mapa',", "btn(b,'Abrir mi mapa',", 1),
 ("const SIGNOS=['Áries','Touro','Gêmeos','Câncer','Leão','Virgem','Libra','Escorpião','Sagitário','Capricórnio','Aquário','Peixes'];\nconst REGENTE={'Áries':'Marte','Touro':'Vênus','Gêmeos':'Mercúrio','Câncer':'Lua','Leão':'Sol','Virgem':'Mercúrio','Libra':'Vênus','Escorpião':'Plutão','Sagitário':'Júpiter','Capricórnio':'Saturno','Aquário':'Urano','Peixes':'Netuno'};",
  "const SIGNOS=['Aries','Tauro','Géminis','Cáncer','Leo','Virgo','Libra','Escorpio','Sagitario','Capricornio','Acuario','Piscis'];\nconst REGENTE={'Aries':'Marte','Tauro':'Venus','Géminis':'Mercurio','Cáncer':'Luna','Leo':'Sol','Virgo':'Mercurio','Libra':'Venus','Escorpio':'Plutón','Sagitario':'Júpiter','Capricornio':'Saturno','Acuario':'Urano','Piscis':'Neptuno'};", 1),
 ("h(b,'Abrindo o teu <em>mapa astral</em>');", "h(b,'Abriendo tu <em>mapa astral</em>');", 1),
 ("[`☉ Posição do Sol em ${S.d} de ${MES[S.m-1]}…`,`☽ Lua em ${lua}`,`♀ Vênus em ${ven} · o jeito que você ama`,'Abrindo a Casa 7 · amor e uniões','Encontrei o teu signo ✨']",
  "[`☉ Posición del Sol el ${S.d} de ${MES[S.m-1]}…`,`☽ Luna en ${lua}`,`♀ Venus en ${ven} · tu forma de amar`,'Abriendo la Casa 7 · amor y uniones','Encontré tu signo ✨']", 1),
 ("b.querySelector('h2').innerHTML='O teu <em>mapa</em>';", "b.querySelector('h2').innerHTML='Tu <em>mapa</em>';", 1),
 ("${S.sg.e} · regente ${REGENTE[S.sg.s]} · ${S.d} de ${MES[S.m-1]}", "${S.sg.e} · regente ${REGENTE[S.sg.s]} · ${S.d} de ${MES[S.m-1]}", 1),
 ("['Por fora você é forte: resolve tudo, aguenta em silêncio, é o ombro de todo mundo.','Mas faz tempo que ninguém te pergunta como você tá. Não é você, meu amor. Você só deu o teu melhor pra quem nunca soube devolver metade.',`E a tua alma gêmea ${TRACO[S.sg.e]}. É por aí que você vai reconhecer.`]",
  "['Por fuera sos fuerte: resolvés todo, aguantás en silencio, sos el hombro de todo el mundo.','Pero hace rato que nadie te pregunta cómo estás. No sos vos, mi amor. Solo diste lo mejor de vos a quien nunca supo devolverte ni la mitad.',`Y tu alma gemela ${TRACO[S.sg.e]}. Por ahí lo vas a reconocer.`]", 1),
 ("h(b,'Eu <em>acertei</em> em você?');", "h(b,'¿Le <em>acerté</em> con vos?');", 1),
 ("[['✨','Acertou, Edna'],['🌙','Em parte']]", "[['✨','Le acertaste, Marta'],['🌙','En parte']]", 1),
 ("S.ac==='Acertou, Edna'?'Eu sabia. O mapa nunca mente pra mim.':'A parte que não bateu com você é a que você ainda vai viver.'",
  "S.ac==='Le acertaste, Marta'?'Lo sabía. El mapa nunca me miente.':'La parte que no coincidió con vos es la que todavía te falta vivir.'", 1),
 ("h(b,'De um grande amor, o que você <em>mais quer</em>?');", "h(b,'De un gran amor, ¿qué es lo que <em>más querés</em>?');", 1),
 ("[['🏡','Construir junto'],['👑','Ser escolhida'],['🫶','Ser entendida']]", "[['🏡','Construir juntos'],['👑','Que me elijan'],['🫶','Que me entiendan']]", 1),
 ("'Essa resposta me deu o sorriso dele.'", "'Esa respuesta me dio su sonrisa.'", 1),
 ("h(b,'E do que você <em>não abre mão</em>?');", "h(b,'¿Y a qué <em>no renunciás</em>?');", 1),
 ("[['🔒','Lealdade'],['⭐','Que seja destino'],['🔥','Que não esfrie']]", "[['🔒','Lealtad'],['⭐','Que sea destino'],['🔥','Que no se enfríe']]", 1),
 ("'Essa resposta me deu o cabelo e a testa dele.'", "'Esa respuesta me dio su pelo y su frente.'", 1),
 ("h(b,'Qual é o teu jeito de se <em>machucar</em> no amor?');", "h(b,'¿Cuál es tu forma de <em>lastimarte</em> en el amor?');", 1),
 ("sub(b,'A pessoa muda, mas a história sempre termina igual.');", "sub(b,'La persona cambia, pero la historia siempre termina igual.');", 1),
 ("[['🎁','Dou e recebo pouco'],['🚪','Somem quando me abro'],['🛡️','Não deixo chegar']]", "[['🎁','Doy y recibo poco'],['🚪','Desaparecen cuando me abro'],['🛡️','No dejo que se acerquen']]", 1),
 ("'Essa resposta me deu a expressão do rosto dele.'", "'Esa respuesta me dio la expresión de su cara.'", 1),
 ("h(b,'Escolhe a carta que te <em>chamar</em>');", "h(b,'Elegí la carta que te <em>llame</em>');", 1),
 ("'Toca na carta ou num dos botões'", "'Tocá la carta o uno de los botones'", 2),
 ("const nomes=['A da esquerda','A do meio','A da direita'];", "const nomes=['La de la izquierda','La del medio','La de la derecha'];", 1),
 ("btn(b,'Continuar',depo)", "btn(b,'Continuar',depo)", 1),
 ("h(b,'Isso aconteceu <em>de verdade</em>');", "h(b,'Esto pasó <em>de verdad</em>');", 1),
 ("['Eu não te conto isso pra te animar. Eu conto porque o teu mapa hoje tá igualzinho ao dela naquele dia.']", "['No te lo cuento para darte ánimo. Te lo cuento porque tu mapa hoy está igualito al de ella ese día.']", 1),
 ("btn(b,'Pode começar o meu desenho',avisoSom)", "btn(b,'Ya podés empezar mi dibujo',avisoSom)", 1),
 # dibujo
 ("h(b,'Tô <em>desenhando</em> o rosto dele');", "h(b,'Estoy <em>dibujando</em> su cara');", 1),
 ("'<span class=\"tag\"><i></i>minha mesa</span>'", "'<span class=\"tag\"><i></i>mi mesa</span>'", 1),
 ("const VOZ_PRONTO=4.5, LAPIS_INI=7.9, LAPIS_FIM=41.1, VOLTA=41.3;", "const VOZ_PRONTO=6.2, LAPIS_INI=10.4, LAPIS_FIM=50.6, VOLTA=51.2;", 1),
 ("const CORTE=5.83;", "const CORTE=7.70;", 1),
 ("a=new Audio('a/desenho5-64.mp3')", "a=new Audio('a/dibujo-64.mp3')", 1),
 ("['Olhar','Rosto','Sorriso','Cabelo','Contorno']", "['Mirada','Cara','Sonrisa','Pelo','Contorno']", 1),
 ("const t0=Date.now(), DUR=48000;", "const t0=Date.now(), DUR=58000;", 1),
 ("vv.currentTime=.79;", "vv.currentTime=0;", 1),
 ("h(b,'Aumenta o <em>volume</em>');", "h(b,'Subí el <em>volumen</em>');", 1),
 ("sub(b,'Eu vou falar com você enquanto desenho o rosto dele.');", "sub(b,'Te voy a ir hablando mientras dibujo su cara.');", 1),
 ("btn(b,'Aumentei, pode começar',desenho)", "btn(b,'Ya lo subí, podés empezar',desenho)", 1),
 ("h(b,'O rosto <em>dele</em>');", "h(b,'La cara <em>de él</em>');", 1),
 ("['Ainda tá borrado porque tá faltando mais uma coisa.','Do teu mapa eu já tirei as iniciais, o signo, a altura e o mês do encontro. Só falta o dia.']",
  "['Todavía está borrosa porque falta una cosa más.','De tu mapa ya saqué las iniciales, el signo, la altura y el mes del encuentro. Solo falta el día.']", 1),
 ("h(b,'Escolhe uma <em>carta</em>');", "h(b,'Elegí una <em>carta</em>');", 1),
 ("['Saiu a carta da Data. Era justamente o que faltava.','Ela me mostrou o dia do encontro de vocês. Deixa eu anotar tudo no papel, junto com o que o teu mapa já me deu.']",
  "['Salió la carta de la Fecha. Era justo lo que faltaba.','Me mostró el día en que se van a encontrar. Dejame anotar todo en el papel, junto con lo que ya me dio tu mapa.']", 1),
 ("btn(b,'Ver o que eu anotei',papel)", "btn(b,'Ver lo que anoté',papel)", 1),
 ("h(b,'Tô <em>anotando</em> pra você');", "h(b,'Te lo estoy <em>anotando</em>');", 1),
 ("b.querySelector('h2').innerHTML='O que o teu mapa <em>já me deu</em>';", "b.querySelector('h2').innerHTML='Lo que tu mapa <em>ya me dio</em>';", 1),
 ("['O encontro é dia 27 do próximo mês. Tá muito mais perto do que você imagina.','Antes de te mostrar o rosto dele, eu preciso te contar um recado urgente que apareceu no teu mapa.']",
  "['El encuentro es el día 27 del mes que viene. Está mucho más cerca de lo que te imaginás.','Antes de mostrarte su cara, tengo que darte un mensaje urgente que apareció en tu mapa.']", 1),
 ("btn(b,'▶ Ver o meu recado pra você',vsl)", "btn(b,'▶ Ver mi mensaje para vos',vsl)", 1),
 # recado
 ("h(b,'O meu <em>recado</em> pra você');", "h(b,'Mi <em>mensaje</em> para vos');", 1),
 ("'<b>▶</b>Toca pra ouvir'", "'<b>▶</b>Tocá para escuchar'", 1),
 ("const PRECO_T=64.8;", "const PRECO_T=71.4;", 1),
 ("'<b>O teu desenho tá pronto</b><ul class=\"ec\"><li>O rosto dele <em>sem borrão</em></li><li>O <em>lugar</em> onde ele vai te ver</li><li>O <em>nome</em> de quem te inveja</li></ul><span>Eu abro tudo assim que o teu sim chegar.</span><i>👇</i>'",
  "'<b>Tu dibujo está listo</b><ul class=\"ec\"><li>Su cara <em>sin borrones</em></li><li>El <em>lugar</em> donde te va a ver</li><li>El <em>nombre</em> de quien te envidia</li></ul><span>Te abro todo apenas llegue tu sí.</span><i>👇</i>'", 1),
 ("`<small>Tudo isso por apenas</small><b><sup>R$</sup>${P.front}</b><span>pagamento único · no Pix · entrega na hora</span>`",
  "`<small>Todo esto por solo</small><b><sup>$</sup>${Math.round(P.front).toLocaleString('es-AR')}</b><span>pago único · con Mercado Pago · entrega en el momento</span>`", 1),
 ("h(after,'Você aceita receber <em>o que já é teu</em>?');", "h(after,'¿Aceptás recibir <em>lo que ya es tuyo</em>?');", 1),
 ("aceito=btn(after,'Eu aceito, universo',", "aceito=btn(after,'Acepto, universo',", 1),
 # salida y guardado
 ("`<img src=\"${I('mesa')}\" alt=\"Marta\"><span><b>Edna</b>tá te esperando</span>`", "`<img src=\"${I('mesa')}\" alt=\"Marta\"><span><b>Marta</b>te está esperando</span>`", 1),
 ("h(b,'Espera, <em>meu amor</em>');", "h(b,'Esperá, <em>mi amor</em>');", 1),
 ("['Dinheiro apertado não é falta de fé. Isso eu sei bem, e o universo também sabe.','Então eu vou fazer uma coisa que eu não faço, e que fica só entre a gente.']",
  "['Estar corta de plata no es falta de fe. Eso lo sé bien, y el universo también lo sabe.','Así que voy a hacer algo que no hago nunca, y que queda solo entre nosotras.']", 1),
 ("const dv=Number(P.down).toFixed(2).replace('.',','); const [di,dc]=dv.split(',');", "", 1),
 ("<span class=\"tg\">O teu sim do teu tamanho</span>", "<span class=\"tg\">Tu sí, a tu medida</span>", 1),
 ("<div class=\"pr\"><s>${R$(P.front)}</s><b><sup>R$</sup>${di}<small>,${dc}</small></b></div>", "<div class=\"pr\"><s>${R$(P.front)}</s><b><sup>$</sup>${Math.round(P.down).toLocaleString('es-AR')}</b></div>", 1),
 ("<p>${metade?'Você manda a metade.':`Você manda <b>${R$(P.down)}</b>.`} <b>O resto eu completo do meu bolso.</b></p>", "<p>${metade?'Vos ponés la mitad.':`Vos ponés <b>${R$(P.down)}</b>.`} <b>El resto lo pongo yo de mi bolsillo.</b></p>", 1),
 ("<ul><li>O mesmo retrato inteiro, sem borrão</li><li>O lugar onde ele vai te ver</li><li>O nome de quem te inveja</li><li>Não muda uma linha</li></ul>", "<ul><li>El mismo retrato entero, sin borrones</li><li>El lugar donde te va a ver</li><li>El nombre de quien te envidia</li><li>No cambia ni una línea</li></ul>", 1),
 ("btn(b,`Fazer o meu sim de ${R$(P.down)}`,()=>checkout(P.down));", "btn(b,`Dar mi sí por ${R$(P.down)}`,()=>checkout(P.down));", 0),
 ("el('button','pular','Não quero o meu retrato')", "el('button','pular','No quiero mi retrato')", 1),
 ("h(b,'Tá <em>guardado</em>');", "h(b,'Queda <em>guardado</em>');", 1),
 ("['O teu desenho fica aqui comigo, meu amor. Eu não mostro pra mais ninguém.','Ele não pode ficar parado muito tempo. Quando você sentir no coração, volta e faz o teu sim.']",
  "['Tu dibujo se queda acá conmigo, mi amor. No se lo muestro a nadie más.','No puede quedar quieto mucho tiempo. Cuando lo sientas en el corazón, volvé y dame tu sí.']", 1),
 ("<div><i>✦</i><span>Rosto dele <b>pronto</b>, só falta tirar o borrão</span></div><div><i>✦</i><span>Lugar do encontro <b>anotado</b></span></div><div><i>✦</i><span>Nome de quem te inveja <b>guardado</b></span></div>",
  "<div><i>✦</i><span>Su cara <b>lista</b>, solo falta sacarle lo borroso</span></div><div><i>✦</i><span>Lugar del encuentro <b>anotado</b></span></div><div><i>✦</i><span>Nombre de quien te envidia <b>guardado</b></span></div>", 1),
 ("btn(b,`Voltar e fazer o meu sim · ${R$(S.preco||P.front)}`", "btn(b,`Volver y dar mi sí · ${R$(S.preco||P.front)}`", 1),
 # retoma: sin ck3 ni pago (ya no existen)
 ("const TELAS=['cartas','q1','apres','q2','nasc','mapa','quer','abre','padrao','olhar','virou','depo','avisoSom','desenho','borrado','data','papel','vsl','saida','guardado','checkout','ck3','pago'];",
  "const TELAS=['cartas','q1','apres','q2','nasc','mapa','quer','abre','padrao','olhar','virou','depo','avisoSom','desenho','borrado','data','papel','vsl','saida','guardado','checkout'];", 1),
 ("  if(t==='ck3') ckDev();\n", "  if(t==='checkout') t=(S.dsVista?'guardado':'saida');   /* volvió del checkout de ImpulTienda sin comprar: la oferta de salida, como en el original */\n", 1),
 ("const lista=['edna','prova',", "const lista=['edna','prova',", 1),
 # 3/12, pedido de Santiago: el quiz NO retoma donde quedó. Si cerrás o recargás, arranca de cero.
 # Única excepción: vuelve del checkout de ImpulTienda (pantalla 'checkout' guardada hace menos de
 # 30 min) → la oferta de salida, como en el original. Cualquier otra cosa se borra y va a la portada.
 ("function retoma(){ let g; try{ g=JSON.parse(localStorage.getItem(RET)); }catch(e){} if(!g||!window[g.tela]||Date.now()-g.quando>RET_DIAS*864e5) return false;",
  "function retoma(){ let g; try{ g=JSON.parse(localStorage.getItem(RET)); }catch(e){} if(!g||g.tela!=='checkout'||!window[g.tela]||Date.now()-g.quando>30*6e4){ try{ localStorage.removeItem(RET); }catch(e){} return false; }", 1),
 ("function preDesenho(){ preVid('v/desenho_ini.mp4','v/desenho_loop.mp4','v/desenho_volta.mp4','a/desenho5-64.mp3'); }", "function preDesenho(){ preVid('v/desenho_ini.mp4','v/desenho_loop.mp4','v/desenho_volta.mp4','a/dibujo-64.mp3'); }", 1),
]

for old, new, n in P:
    k = d.count(old)
    if n == 0:
        continue
    assert k == n, (k, n, old[:90])
    d = d.replace(old, new)

# ---------- 4) el checkout: sale a ImpulTienda con UTMs y fbclid ----------
CK = r'''/* ===== checkout: ImpulTienda (el Pix con CPF del original no existe acá) ===== */
function ckFim(){ clearTimeout(dsT); document.querySelectorAll('.ds-sh,.ds-fundo').forEach(x=>x.remove()); }
function ckDev(){}
function destino(url){ const q=new URLSearchParams(location.search), o=new URLSearchParams();
  ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','fbclid','ttclid','gclid','src','sck','xcod'].forEach(k=>{ const v=q.get(k)||ORIGEM[k]; if(v) o.set(k,v); });
  const s=o.toString(); return s?url+(url.includes('?')?'&':'?')+s:url; }
let yendo=false;
function checkout(v){ if(yendo) return; yendo=true; setTimeout(()=>yendo=false,4000); S.preco=v; S.fueCk=1; regrava();
  ev('fazer_pedido',{valor:v}); try{ if(window.fbq) fbq('track','InitiateCheckout',{value:v,currency:'ARS'}); }catch(e){}
  const url=destino(v===P.down?CONFIG.CHECKOUT_SALIDA:CONFIG.CHECKOUT); if(window.__PRUEBA){ window.__DESTINO=url; return; } location.href=url; }
/* volvió con la flecha del celular desde el checkout (página guardada en memoria): oferta de salida, después "queda guardado" */
addEventListener('pageshow',e=>{ if(e.persisted&&S.fueCk&&!S.salidaVista){ S.salidaVista=1; run++; (S.dsVista?guardado:saida)(); } });'''
assert d.count('/*CHECKOUT_AR*/') == 1
d = d.replace('/*CHECKOUT_AR*/', CK)

# ---------- 5) leyendas palabra por palabra de las dos voces nuevas ----------
LEG = json.load(open(LEGF, encoding='utf-8'))
m = re.search(r'^const LEG=\{.*\};$', d, re.M); assert m
d = d[:m.start()] + 'const LEG={};' + d[m.end():]
for k, src in (('desenho', 'dibujo'), ('recado', 'recado')):
    m = re.search(r'^LEG\.' + k + r'=\[.*\];$', d, re.M); assert m, k
    d = d[:m.start()] + 'LEG.' + k + '=' + json.dumps(LEG[k], ensure_ascii=False, separators=(',', ':')) + ';' + d[m.end():]

open(OUT, 'w', encoding='utf-8').write(d)
print('OK', OUT, len(d))
