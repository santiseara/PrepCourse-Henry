"""Quiz Pilates con Maria AR. uso: python3 armar.py  (si existe panda.txt, pone el VSL)"""
import re,os,io,json,base64,sys
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/';W=os.path.dirname(D[:-1])+'/';O=W+'quiz-orig/assets/'
s=open(O+'js/app.js',encoding='utf-8').read()
def corta(a,b,r=''):
    global s;i=s.index(a);j=s.index(b,i);s=s[:i]+r+s[j:]
def c(a,b,n=1):
    global s;assert s.count(a)>=1,a[:70];s=s.replace(a,b)
corta('  /* ----------------- Régua de arrastar','  var root = document','  var rulerInitQueue = [];\n')
corta('  /* ----------------- Voltar do navegador','  function primaryButton','''  var historia=false;
  function armBackTrap(){ if(historia||state.index<1)return; historia=true; try{history.pushState({q:1},"",location.href);}catch(e){} }
  window.addEventListener("popstate",function(){ if(state.index>0){ historia=false; if(state.index>1||true){back();} armBackTrap(); } });

''')
corta('  /* ---- Player VSL feito com vídeo do YouTube','  function ctaButton','''  function vslPlayer(){
    var box=el("div","vsl"),t=document.getElementById("vsl-template"),h=t?t.innerHTML.trim():"";
    if(h) box.innerHTML='<div style="position:relative;padding-top:177.78%;background:#0b1f4d;border-radius:14px;overflow:hidden">'+h+'</div>';
    else box.innerHTML='<div class="vsl-falta"><span>▶</span><b>Acá va el video de la Maestra Caro</b></div>';
    return box;
  }

''')
corta('  /* ----------------- Rodapé','  /* ----------------- Lista de opções','''  function footer(){ return el("div","footer","Este contenido acompaña hábitos saludables y no reemplaza la consulta con un profesional de la salud. Los resultados varían en cada persona."); }

''')
corta('  function priceCard()','  function titulo(','''  function priceCard() {
    var c = el("div", "price-card");
    c.innerHTML = '<img src="'+img("mockup")+'" alt="La aplicación Pilates con María en el celular y la tablet" class="mock">' +
      '<p style="font-weight:800;font-size:17px">Acceso completo a Pilates con María</p>' +
      '<p class="muted small" style="margin-top:.5rem">Valor de todo junto: <s>'+CONFIG.precioTotal+'</s></p>' +
      '<p class="price-now"><small>hoy </small>'+CONFIG.precioFinal+'</p>' +
      '<p style="margin-top:.35rem;font-size:14px;font-weight:700;color:var(--primary)">Un solo pago. Sin cuota mensual. Tuyo para siempre.</p>';
    return c;
  }
  function seguro(){ return el("p","text-center muted",'<span style="font-size:13px">🔒 Pago seguro · 30 días de garantía</span>'); }

''')
i=s.index('  function offerPage()');j=s.index('  /* ----------------- Render')
s=s[:i]+open(D+'oferta.js',encoding='utf-8').read()+'\n'+s[j:]
corta('    // Marca a etapa no Clarity','    root.innerHTML = "";')
corta('    } else if (step.kind === "intro") {\n      if (step.image) {','    } else if (step.kind === "single" && step.layout')
corta('  /* Prévia:','  render();\n','''  if(/[?&]previa=oferta/.test(location.search)){ state.index=visibleSteps().length-1; CONFIG.segundosParaLiberarOferta=0; }
''')
T=[('["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]','["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]'),
('"abaixo do peso"','"bajo peso"'),('"sobrepeso"','"sobrepeso"'),('return "obeso"','return "peso alto"'),('aria-label="Diminuir"','aria-label="Bajar"'),('"Aumentar"','"Subir"'),('aria-label="Valor"','aria-label="Valor"'),
('Índice de Massa Corporal (IMC)','Índice de Masa Corporal (IMC)'),('"Você · "','"Vos · "'),('<span>Abaixo</span><span>Normal</span><span>Sobrepeso</span><span>Obeso</span>','<span>Bajo</span><span>Normal</span><span>Sobrepeso</span><span>Alto</span>'),
('imc.toFixed(1)','imc.toFixed(1).replace(".",",")'),('Projeção de perda de peso','Camino hacia tu objetivo de peso'),('Com o Pilates com Maria você continua evoluindo; sem mudanças, o resultado estagna','Con Pilates con María seguís avanzando; sin cambios, todo queda igual'),
('>Você</text>','>Vos</text>'),('Com o Pilates com Maria</text>','Con Pilates con María</text>'),('Sem mudanças</text>','Sin cambios</text>'),('Pilates com Maria" width','Pilates con María" width'),('assets/images/logo.png?v=1','"+img("logo")+"'),
('"Maria Clara, professora de pilates"','"Maestra Caro, profesora de pilates"'),('"Quão confiante você está em chegar ao seu objetivo até o dia " + metaExtenso() + "?"','"¿Qué confianza te tenés para completar tus 33 días el *" + metaExtenso() + "*?"'),
('"Toque em pelo menos uma opção acima 👆"','"Tocá al menos una opción 👆"'),('"CONTINUAR"','"Continuar"'),('Não precisa ser exato. Um valor aproximado já serve.','No hace falta que sea exacto. Un valor aproximado ya sirve.'),('"Próximo passo"','"Siguiente paso"'),
('"Qual é a sua idade?"','"¿Cuál es tu edad exacta?"'),('{ "35 – 44 anos": 40, "45 – 54 anos": 50, "55 – 64 anos": 60, "+65 anos": 67 }','{ "35 a 44 años": 40, "45 a 54 años": 50, "55 a 64 años": 60, "65 o más": 67 }'),('unit: "anos"','unit: "años"'),
('Perguntamos sua idade para adaptar cada movimento ao seu corpo. Depois dos 40, a queda hormonal muda a forma como o corpo guarda gordura, e o seu plano leva isso em conta.','Después de los 40, los cambios hormonales pueden modificar cómo se siente y cómo responde el cuerpo. Por eso cada movimiento tiene una versión más suave.'),
('"Aguarde, estamos montando o seu plano de 33 dias..."','"Esperá un momento, estamos preparando tu plan de 33 días..."'),('slideImg.alt = "Pilates com Maria"','slideImg.alt = "Pilates con María"'),('Pilates + terço, 20 minutos por dia.','Pilates + Rosario, 20 minutos por día.'),
('"É assim que a sua transformação pode ser"','"Así puede ser *tu camino*"'),('"Pelas suas respostas, você está entre as mulheres com mais chances de chegar ao objetivo!"','"Lo que más cambia el resultado es la constancia. Y vos la vas a apoyar en algo que ya es parte de tu vida: la oración."'),
('"O último plano de que você vai precisar para ficar em forma"','"Un plan que *sí podés sostener*"'),('Rumo aos <b','Rumbo a los <b'),('com o seu <b>plano de 33 dias</b>','empezando por tu <b>plan de 33 días</b>'),('>Sem \' + (i + 1)','>\' + ["Hoy","","","Objetivo"][i]'),
('Sua Consagração do Corpo está quase pronta!','¡Tu Consagración del Cuerpo está casi lista!'),('Pelas suas respostas, você está pronta para ver os primeiros resultados nos 33 dias do programa.','El gráfico es ilustrativo: el tiempo que lleva depende de cada mujer. Los 33 días son para arrancar y no soltar.'),
('"Intermediário"','"Intermedio"'),('"Iniciante"','"Principiante"'),('"Sim"','"Sí"'),('"Não"','"No"'),('"Em resistência, difícil queimar gordura"','"Puede necesitar más movimiento y constancia"'),('"Responsivo, pronto para acelerar"','"En buen punto para tonificar"'),('"Seu perfil está pronto"','"Tu perfil está *listo*"'),
('<span class="alert-icon">⚠️</span>','<span class="alert-icon">💡</span>'),('Alerta de Bloqueio:','Qué puede estar pasando:'),
('Seu metabolismo entrou em modo de resistência. Com a queda hormonal, as fibras profundas dos seus músculos adormeceram, e é por isso que o peso não sai mesmo quando você se esforça. O caminho é a ativação das fibras profundas pelo pilates: movimentos lentos, sem impacto, feitos enquanto você reza o terço, 20 minutos por dia.','Con los años y los cambios hormonales, los músculos profundos que sostienen la panza y la postura suelen perder fuerza. El camino es volver a activarlos con pilates: movimientos lentos, sin impacto, que hacés mientras rezás el Rosario, 20 minutos por día.'),
('"Estilo de vida"','"Tu objetivo"'),('pr.rotina]','state.answers.objetivo || "Sentirme mejor"]'),('"Nível de condicionamento"','"Nivel de pilates"'),('"Vida de oração"','"Vida de oración"'),('"Quero começar a rezar"','"Quiero empezar a rezarlo"'),('"Metabolismo"','"Cuerpo"'),
('"Resumo do seu perfil"','"Resumen de *tu perfil*"'),('>Agora</span>','>Hoy</span>'),('Seu objetivo','Tu objetivo'),('Seu corpo agora','Imagen ilustrativa de hoy'),('Peso atual','Peso actual'),('Gordura corporal</p><p class="stat-value" style="text-transform:capitalize">','Índice de masa corporal</p><p class="stat-value" style="text-transform:capitalize">'),('Gordura corporal</p><p class="stat-value">Normal','Cómo te querés sentir</p><p class="stat-value">Más liviana'),('((v - minV) / span)','((maxV - v) / span)'),('Nível de pilates','Nivel de pilates'),('Peso desejado','Peso deseado'),('>Avançado<','>Avanzado<'),
('Foco da sua Consagração:','Tu motivo:'),('"Voltar a me reconhecer no espelho."','"Volver a reconocerme en el espejo."'),('Intenção dos 33 dias:','Intención de tus 33 días:'),('"Pela minha família"','"Por mi familia"'),('A sua constância na oração vai acelerar a ativação das fibras profundas. O seu 33º dia será ','Si empezás hoy, tu día 33 va a ser el <b>'),('" + metaExtenso() + ".";','" + metaExtenso() + "</b>.";'),('Método <b>sem impacto</b>, de pé ou na cadeira: seguro para qualquer idade','Método <b>sin impacto</b>, de pie o en la silla, a tu ritmo'),
('"Sedentário"','""'),('Quero começar os meus 33 dias','Quiero empezar mis 33 días')]
for a,b in T: c(a,b)
c("el(\"div\", \"logo\", '<img class=\"brand-img\" src=\"\"+img(\"logo\")+\"\"","el(\"div\", \"logo\", '<img class=\"brand-img\" src=\"'+img(\"logo\")+'\"")
# «ninguna de estas» excluye a las demas
c('''      var i = current.indexOf(option.label);
      if (i > -1) current.splice(i, 1);
      else current.push(option.label);''','''      var i = current.indexOf(option.label), solos=(step.options||[]).filter(function(o){return o.solo;}).map(function(o){return o.label;});
      if (i > -1) current.splice(i, 1);
      else if (option.solo) current=[option.label];
      else { current=current.filter(function(l){return solos.indexOf(l)<0;}); current.push(option.label); }''')
c('stepTitle(title, step.subtitle)','stepTitle(title, step.subtitle)')
s=re.sub(r'/\*[\s\S]*?\*/','',s);s=re.sub(r'(?m)^\s*//.*\n','',s)
css=open(O+'css/style.css',encoding='utf-8').read()+open(D+'extra.css',encoding='utf-8').read()
css=re.sub(r'/\*[\s\S]*?\*/','',css);css=re.sub(r'\s+',' ',css)
def web(p,w,q=76,crop=None,fondo=None):
    im=Image.open(p)
    im=im.convert('RGBA') if im.mode in('P','RGBA','LA') else im.convert('RGB')
    if fondo and im.mode=='RGBA': b=Image.new('RGBA',im.size,fondo);b.alpha_composite(im);im=b.convert('RGB')
    if crop: a,b_,c_,d=crop;im=im.crop((int(a*im.width),int(b_*im.height),int(c_*im.width),int(d*im.height)))
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    f=io.BytesIO();im.save(f,'WEBP',quality=q,method=6);return f.getvalue()
I=O+'images/';M={}
for k in 'papada bracos costas barriga joelhos quadril bumbum coxa'.split(): M['z-'+k]=web(I+f'zonas/z-{k}.jpg',320,70)
for k in 'barriga quadril pernas postura bracos costas'.split(): M['a-'+k]=web(I+f'areas/a-{k}.jpg',320,70)
for k in 'magra-sem-firmeza barriga-saliente pouco-acima bem-acima'.split(): M['c-'+k]=web(I+f'corpo/c-{k}.jpg',320,70)
for k in 'mais-magra firme desinchada postura curvas natural'.split(): M['s-'+k]=web(I+f'sonho/s-{k}.jpg',320,70)
for k,e in(('costas','webp'),('joelhos','webp'),('quadril','webp'),('ombros','png'),('panturrilhas','webp')): M['dif-'+k]=web(I+f'dificuldades/dif-{k}.{e}',150,74)
C=W+'caro/'
M['agua']=web(I+'hero/woman-drinking-water.webp',680,68,fondo='#f3f2f5');M['dormir']=web(I+'hero/woman-sleeping-mobile.webp',680,66)
M['rezando']=web(C+'caro_REZ.png',420,80,(.11,.01,.9,.995));M['sentada']=web(C+'caro_SEN.png',560,78);M['grupo']=web(C+'caro_GRU.png',680,68)
M['rosario']=web(C+'caro_V.png',600,72,(0,.19,1,.94));M['caro']=web(C+'caro_A.png',600,72,(0,.03,1,.62))
M['antes']=web(I+'transformacoes/maria-antes.jpg',320,72);M['despues']=web(I+'transformacoes/maria-depois.jpg',320,72)
M['logo']=web(D+'logo.png',500,84);M['mockup']=web(W+'img/mock.png',620,74);M['garantia']=web(I+'oferta/garantia-maria.png',240,76)
for n,(a,b) in enumerate(((.012,.345),(.336,.662),(.648,.988))): M[f'reg{n}']=web(W+'img/regalos.png',320,76,(a,.225,b,.8))
for k,f in(('app1','home'),('app2','play'),('app3','listo'),('app4','comi')):
    im=Image.open(W+f'app/{f}.png').convert('RGB').crop((0,0,720,1280));im.save(D+k+'.png');M[k]=web(D+k+'.png',380,72)
if '--img' in sys.argv:
    os.makedirs(W+'../imagenes',exist_ok=True)
    for k,v in M.items(): open(W+f'../imagenes/{k}.webp','wb').write(v)
J='var IMG='+json.dumps({k:'data:image/webp;base64,'+base64.b64encode(v).decode() for k,v in M.items()})+';'
vsl=open(D+'panda.txt',encoding='utf-8').read().strip() if os.path.exists(D+'panda.txt') else ''
H=f'''<!DOCTYPE html>
<html lang="es-AR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Pilates con María | Test de 1 minuto</title>
<meta name="description" content="Descubrí en 1 minuto tu plan de Pilates con María: 33 días de pilates en casa, sin impacto, mientras rezás el Rosario.">
<meta name="theme-color" content="#0f2a66">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<!-- VSL: pegar entre las dos etiquetas template el iframe de Panda -->
<template id="vsl-template">{vsl}</template>
<div id="app"></div>
<script>
{J}
{open(D+'datos.js',encoding='utf-8').read()}
{s}
</script>
</body>
</html>'''
open(D+'quiz.html','w',encoding='utf-8').write(H);print('KB',len(H.encode())//1024,'imagenes KB',sum(map(len,M.values()))//1024)
print(sorted(((len(v)//1024,k) for k,v in M.items()),reverse=True)[:10])
t=re.sub(r'base64,[^"]+','',H);print('portugues:',re.findall(r'[^\n]{0,25}(?:ção|ções|\bvocê\b|\bVocê\b|\bseu\b|\bsua\b|terço|Maria Clara|\bcom\b(?!["\']|/)|\bdias\b|R\$)[^\n]{0,25}',t)[:20])

P=H.replace("  render();\n})","  window.__s=state;window.__r=render;window.__n=visibleSteps().length;render();\n})")
assert P!=H
P=P.replace("CONFIG.segundosParaLiberarOferta || 0;\n    if(!lim)","0;\n    if(!lim)");open(D+'prueba.html','w',encoding='utf-8').write(P)
