# -*- coding: utf-8 -*-
import re,base64,json
h=open('index.html').read()
css=h[h.index('<style>\n@import'):h.index('</style>',82000)+8]
js=h[h.index('var zc=e=>'):h.index('</script>',476000)]
b64=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def R(a,b,n=None):
    global js
    c=js.count(a); assert c>=1 and (n is None or c==n),(c,a[:90]); js=js.replace(a,b)
def bloque(ini,fin,nuevo):
    global js
    assert js.count(ini)==1,(js.count(ini),ini[:60]); i=js.index(ini); f=js.index(fin,i); js=js[:i]+nuevo+js[f:]
N='Le Secret de l’Insuline'
u='u.jsx';us='u.jsxs'
# ---------- imagenes
base='https://cdn.impultienda.ar/store-resources/022867d8-77a7-4d5f-a92c-25b8c7aaaab2/inline/'
im={l.split('/')[-1].strip():i+1 for i,l in enumerate(open('../.taller/im.txt'))}
U=lambda pre:next(base+k for k in im if k.startswith(pre))
js=js.replace(U('29603c'),b64('logo.webp')).replace(U('aef888'),b64('hero.webp'))
for p in ('e07428','e4703e','19f524'): js=js.replace(U(p),b64(f'i{im[U(p).split("/")[-1]]}.webp'))
R('alt:"Secreto de la Insulina"',f'alt:"{N}"')
# ---------- 1 portada (EC); la variante CC sin uso se elimina y su lugar lo toma EC
bloque('bC="https','NC="data','')
R('default:return u.jsx(CC,{next:i})','default:return u.jsx(EC,{next:i})')
R('children:["LAS MUJERES DE MÁS DE 40 ESTÁN CAMBIANDO EL ",u.jsx("span",{className:"gradient-text",children:"OZEMPIC"})," POR ESTA MEZCLA DE ",u.jsx("span",{className:"gradient-text",children:__ml(1)})]',
  'children:["LES FEMMES DE PLUS DE 40 ANS ADOPTENT ",u.jsx("span",{className:"gradient-text",children:"CE MÉLANGE À 1 €"})," POUR SE SENTIR ",u.jsx("span",{className:"gradient-text",children:"PLUS LÉGÈRES"})]',1)
R('"Mira los resultados desde los primeros días."','"3 ingrédients du supermarché, le matin, à la bonne dose pour vous."',1)
R('alt:"Médica sosteniendo la mezcla del Secreto de la Insulina",className:"absolute inset-0 w-full h-full object-cover object-top','alt:"Femme tenant le mélange du Secret de l’Insuline",className:"absolute inset-0 w-full h-full object-contain object-bottom')
i=js.index('u.jsxs("div",{className:"absolute left-1 top-1 bg-white/90');f=js.index('u.jsx("div",{className:"absolute right-2 top-[52%]');js=js[:i]+js[f:]
R('"la mezcla de "+__ml(1)','"le mélange à 1 €"',1)
R('[u.jsx("strong",{className:"text-btn-green",children:"+12.847 mujeres"})," ya descubrieron la versión justa para su cuerpo"]','[u.jsx("strong",{className:"text-btn-green",children:"2 minutes"})," pour découvrir la version adaptée à votre quotidien"]',1)
R('"QUIERO DESCUBRIR MI VERSIÓN"','"JE DÉCOUVRE MA VERSION"',1)
R('" 100% gratis"','" Test gratuit"',1);R('" Resultado al instante"','" Résultat immédiat"',1);R('" 100% natural"','" Fait maison"',1)
# ---------- 2-4
for a in ('18 – 27','28 – 39','40 – 54'): R(f'"{a} años"',f'"{a} ans"',1)
R('"54+ años"','"55 ans et plus"',1);R('"¿Qué edad tienes?"','"Quel âge avez-vous ?"',1)
R('label:"Medio"','label:"Moyen"',1);R('"Con kilos de más"','"Quelques kilos en trop"',1);R('label:"Sobrepeso",img','label:"Rond",img',1);R('"Talle grande"','"Grande taille"',1)
R('["¿Cómo está tu ",u.jsx("span",{className:"gradient-text",children:"cuerpo hoy"}),"?"]','["Comment est ",u.jsx("span",{className:"gradient-text",children:"votre corps aujourd’hui"})," ?"]',1)
for a,b in (('emoji:"😊",label:"Papada"','emoji:"😊",label:"Double menton"'),('label:"Brazos"','label:"Bras"'),('label:"Panza"','label:"Ventre"'),('label:"Cintura"','label:"Taille"'),('label:"Cola"','label:"Fesses"'),('label:"Muslos"','label:"Cuisses"'),('label:"Todo el cuerpo"','label:"Tout le corps"')): R(a,b,1)
R('["¿En qué parte sientes más que tu ",u.jsx("span",{className:"gradient-text",children:"cuerpo cambió"}),"?"]','["Où sentez-vous le plus que ",u.jsx("span",{className:"gradient-text",children:"votre corps a changé"})," ?"]',1)
R('alt:"Zonas del cuerpo"','alt:"Zones du corps"',1);R('children:"Continuar"','children:"Continuer"')
# ---------- 5 dato real
bloque('ri={papada:{artigo','DC={','ri={papada:{artigo:"au niveau du",label:"double menton"},bracos:{artigo:"au niveau des",label:"bras"},barriga:{artigo:"au niveau du",label:"ventre"},cintura:{artigo:"au niveau de la",label:"taille"},gluteos:{artigo:"au niveau des",label:"fesses"},coxas:{artigo:"au niveau des",label:"cuisses"},"corpo-todo":{artigo:"sur",label:"tout le corps"}},')
bloque('DC={"30-39"','function FC(','_z=0;')
R('return"en la panza"','return"au niveau du ventre"',1);R('`${t[0]} y ${t[1]}`','`${t[0]} et ${t[1]}`',1);R('.join(", ")} y ${n}`','.join(", ")} et ${n}`',1)
R('s=DC[e.age]||"87,4%",i=zC[e.age]||"40 años";','s="47,3 %";',1)
R('children:["No estás"," ",u.jsx("span",{className:"gradient-text",children:"sola."})]','children:["Vous n’êtes"," ",u.jsx("span",{className:"gradient-text",children:"pas seule."})]',1)
R('children:["de las mujeres de más de ",i]','children:"des adultes en France sont en surpoids ou en situation d’obésité"',1)
R('children:["reportan acumulación de grasa"," ",u.jsx("span",{className:"gradient-text",children:o})," ","aunque no coman mucho."]','children:["Et après 40 ans, beaucoup de femmes sentent le changement"," ",u.jsx("span",{className:"gradient-text",children:o}),"."]',1)
R('children:"Entendido, quiero continuar"','children:"Compris, je continue"',1)
R('u.jsx("button",{onClick:t,className:"btn-quiz w-full",children:"Compris, je continue"})','u.jsx("p",{className:"text-[11px] text-muted-foreground -mt-3 mb-4",children:"Source : enquête Obépi-Roche 2020, Ligue contre l’obésité."}),u.jsx("button",{onClick:t,className:"btn-quiz w-full",children:"Compris, je continue"})',1)
# ---------- 6 nota de divulgacion (sin medio falso)
bloque('BC="https','VC=({state','''UC=({next:e})=>u.jsxs("div",{className:"px-5 py-8 flex flex-col gap-4 items-center animate-fade-in",children:[u.jsx("h2",{className:"text-2xl font-bold text-center text-foreground",children:"Un verre à 1 € qui cale vraiment ⭐"}),u.jsxs("div",{className:"w-full rounded-2xl overflow-hidden border border-border shadow-md bg-card",children:[u.jsx("div",{className:"bg-primary text-primary-foreground text-xs font-bold tracking-wider px-4 py-2",children:"ALIMENTATION · BON À SAVOIR"}),u.jsxs("div",{className:"p-4 flex flex-col gap-3",children:[u.jsx("h3",{className:"text-lg font-black leading-snug text-foreground",children:"Pourquoi les fibres du matin changent la suite de la journée"}),u.jsx("div",{className:"rounded-xl overflow-hidden bg-[#FFE9D2]",children:u.jsx("img",{src:NC,alt:"Le mélange du matin",className:"w-full h-auto"})}),u.jsx("p",{className:"text-sm text-foreground leading-relaxed",children:"Les fibres solubles, comme celles de l’avoine et des graines de chia, forment un gel au contact de l’eau. Il ralentit la digestion et aide à se sentir rassasiée plus longtemps."}),u.jsx("p",{className:"text-sm text-foreground leading-relaxed",children:"L’Anses recommande 30 g de fibres par jour aux adultes. La plupart des Français en mangent moins."}),u.jsx("p",{className:"text-[11px] text-muted-foreground",children:"Contenu informatif. Il ne remplace pas l’avis d’un professionnel de santé."})]})]}),u.jsx("button",{onClick:e,className:"btn-quiz w-full",children:"Continuer"})]}),''')
# ---------- 7-9
R('"¿Cómo te llamas?"','"Comment vous appelez-vous ?"',1);R('placeholder:"Tu nombre"','placeholder:"Votre prénom"',1);R('e.name||"Tú"','e.name||"Vous"')
for a,b in (('"Mi autoestima"','"Ma confiance en moi"'),('"Me miro al espejo y ya no me reconozco"','"Je me regarde dans le miroir et je ne me reconnais plus"'),('"Mi salud"','"Ma santé"'),('"Siento que mi salud está en riesgo"','"J’ai envie de prendre soin de moi"'),('"Mis relaciones"','"Mes relations"'),('"Evito salir, sacarme fotos o juntarme con gente"','"J’évite de sortir, de me prendre en photo ou de voir du monde"'),('"Mi rutina"','"Mon quotidien"'),('"No tengo energía para cuidar a mi familia ni a mí misma"','"Je n’ai plus d’énergie pour ma famille ni pour moi"'),
 ('", ¿qué es lo que más te molesta de tu peso hoy?"','", qu’est-ce qui vous gêne le plus dans votre poids aujourd’hui ?"'),
 ('"Sí, varias veces. Bajo y enseguida los recupero"','"Oui, plusieurs fois. Je perds et je reprends aussitôt"'),('"Sí, pero nunca logro mantenerlo"','"Oui, mais je n’arrive jamais à tenir"'),('"Estoy intentando en serio por primera vez"','"C’est la première fois que je m’y mets vraiment"'),('"Ya probé de todo y nada funcionó"','"J’ai tout essayé et rien n’a marché"'),
 ('["¿Ya intentaste ",u.jsx("span",{className:"gradient-text",children:"bajar de peso antes"}),"?"]','["Avez-vous déjà essayé ",u.jsx("span",{className:"gradient-text",children:"de perdre du poids"})," ?"]'),
# 10-12
 ('", tu cuerpo aprendió a resistirse."','", ce n’est pas un manque de volonté."'),('"Es biología, no falta de voluntad."','"Avec l’âge, le manque de sommeil et le stress, la faim et l’énergie changent. Les régimes stricts sont difficiles à tenir."'),('"El Secreto de la Insulina cambia esa señal desde adentro."','"Le Secret de l’Insuline mise sur une seule petite habitude, le matin."'),('"Entendido, continuar"','"Compris, continuer"'),
 ('"Ya gasté dinero y no tuve resultados"','"J’ai déjà dépensé de l’argent sans résultat"'),('"No puedo pagar el Ozempic"','"Les programmes minceur coûtent trop cher"'),('"Empiezo y no logro sostenerlo"','"Je commence et je n’arrive pas à tenir"'),('"Me da hambre y termino cayendo"','"J’ai faim et je finis par craquer"'),('"No tengo tiempo para dietas"','"Je n’ai pas le temps de faire un régime"'),
 ('"¿Qué es lo que más te frena para bajar de peso hoy?"','"Qu’est-ce qui vous freine le plus aujourd’hui ?"'),
 ('children:"💉"','children:"💸"'),('"La lapicera de Ozempic cuesta más de "+__ml(200)+" al mes y deja de funcionar cuando dejas de usarla."','"Les programmes minceur coûtent souvent cher, et tout s’arrête quand vous arrêtez de payer."'),
 ('children:["El ",u.jsx("strong",{className:"gradient-text",children:"Secreto de la Insulina"})," hace lo mismo por menos de ",u.jsx("strong",{className:"gradient-text",children:__ml(1)+" en el supermercado"}),"."]','children:[u.jsx("strong",{className:"gradient-text",children:"Le Secret de l’Insuline"})," se prépare avec environ ",u.jsx("strong",{className:"gradient-text",children:"1 € de courses par verre"}),"."]'),
 ('"Sin ingredientes caros. Sin farmacia. Solo la licuadora."','"Pas d’ingrédients chers. Pas de compléments. Juste un mixeur."')): R(a,b,1)
R('"Marca todas las que apliquen"','"Cochez tout ce qui vous correspond"',2)
# ---------- 13-15 y 23
for a,b in (('"Mejorar mi salud"','"Prendre soin de ma santé"'),('"Bajar de peso en serio"','"Perdre du poids durablement"'),('"Deshincharme en la primera semana"','"Me sentir moins ballonnée"'),('"Tener más energía en el día a día"','"Avoir plus d’énergie au quotidien"'),('"Sentirme bien conmigo misma"','"Me sentir bien dans ma peau"')): R(a,b,2)
for a,b in (('["¿Qué quieres ",u.jsx("span",{className:"gradient-text",children:"lograr"}),"?"]','["Que voulez-vous ",u.jsx("span",{className:"gradient-text",children:"atteindre"})," ?"]'),
 ('"Sí, casi todos los días me siento hinchada"','"Oui, je me sens ballonnée presque tous les jours"'),('"A veces, sobre todo por la noche"','"Parfois, surtout le soir"'),('"Casi nunca"','"Presque jamais"'),('"¿Tienes hinchazón, panza dura o digestión lenta seguido?"','"Avez-vous souvent le ventre gonflé, dur ou une digestion lente ?"'),
 ('", mira cómo actúa el Secreto de la Insulina 🎉"','", voici comment fonctionne le Secret de l’Insuline 🎉"'),('"Usa ingredientes naturales"','"3 ingrédients simples"'),('"1 o 2 veces por día"','"1 verre par jour, le matin"'),('"Receta 100% natural"','"Recette 100 % faite maison"'),
 ('alt:"Antes",className:"w-10','alt:"Avant",className:"w-10'),('title:"Antes",description:"Metabolismo trabado, hambre constante"','title:"Avant",description:"Petit-déjeuner sauté ou sucré, fringale à 11 h"'),
 ('title:"Secreto de la Insulina",description:"Mezcla natural que activa la señal de saciedad"','title:"Le Secret de l’Insuline",description:"Un mélange riche en fibres qui aide à se sentir rassasiée"'),
 ('title:"Metabolismo reactivado",description:"El cuerpo deja de retener grasa"','title:"Moins de fringales",description:"Vous tenez plus facilement jusqu’au repas"'),
 ('title:"El cuerpo responde",description:"Resultado visible en la 1ª semana"','title:"La routine s’installe",description:"21 jours guidés, un petit pas à la fois"'),
 ('"¡Entendido! Continuar 🚀"','"C’est clair ! Continuer 🚀"'),
# 16-18
 ('["¿Cuál es tu ",u.jsx("span",{className:"gradient-text",children:"peso actual"}),"?"]','["Quel est ",u.jsx("span",{className:"gradient-text",children:"votre poids actuel"})," ?"]'),('["¿Cuál es tu ",u.jsx("span",{className:"gradient-text",children:"altura"}),"?"]','["Quelle est ",u.jsx("span",{className:"gradient-text",children:"votre taille"})," ?"]'),('["¿Cuál es tu ",u.jsx("span",{className:"gradient-text",children:"peso deseado"}),"?"]','["Quel est ",u.jsx("span",{className:"gradient-text",children:"le poids que vous visez"})," ?"]'),
 ('["Meta: bajar ",i," kg 🎯"]','["Objectif : ",i," kg de moins 🎯"]'),
 ('const r=e.desiredWeight,o=e.weight-1,s=a=>t("desiredWeight",Math.max(40,Math.min(o,a)))','const _p=__piso(e),o=Math.max(_p,e.weight-1),r=Math.min(o,Math.max(_p,e.desiredWeight)),s=a=>t("desiredWeight",Math.max(_p,Math.min(o,a)));y.useEffect(()=>{r!==e.desiredWeight&&t("desiredWeight",r)},[r]);const _k=0'),
# 19-20
 ('"Trabajo fuera de casa"','"Je travaille à l’extérieur"'),('"Trabajo desde casa / home office"','"Je travaille à la maison / en télétravail"'),('"Me ocupo de la casa y la familia"','"Je m’occupe de la maison et de la famille"'),('"Tengo una rutina bastante agitada e irregular"','"J’ai un quotidien agité et irrégulier"'),('["¿Cómo es tu ",u.jsx("span",{className:"gradient-text",children:"rutina diaria"}),"?"]','["À quoi ressemble ",u.jsx("span",{className:"gradient-text",children:"votre quotidien"})," ?"]'),
 ('"Menos de 5 h"','"Moins de 5 h"'),('"5 – 7 horas"','"5 – 7 heures"'),('"7 – 9 horas"','"7 – 9 heures"'),('"Más de 9 h"','"Plus de 9 h"'),('["¿Cuántas horas ",u.jsx("span",{className:"gradient-text",children:"duermes por noche"}),"?"]','["Combien d’heures ",u.jsx("span",{className:"gradient-text",children:"dormez-vous par nuit"})," ?"]')): R(a,b,1)
R(',_k=0,i=e.weight-r;',',i=e.weight-r;') if ',_k=0,i=e.weight-r;' in js else None
# ---------- 21 proyeccion a ritmo razonable (0,5 kg por semana)
for a,b in (('r=Math.round(n*1.2),o=e.weight-r,','_s=Math.max(1,Math.ceil(n/.5)),'),
 ('", ¡ese objetivo es totalmente alcanzable!"','n>0?", avançons vers votre objectif, pas à pas !":", votre poids est déjà dans la zone de référence !"'),
 ('className:"text-xs text-muted-foreground",children:"tu meta"','className:"text-xs text-muted-foreground",children:"votre objectif"'),
 ('children:["Meta: bajar ",n,"kg"]','children:n>0?["Objectif : ",n," kg de moins"]:"Objectif : garder l’équilibre et l’énergie"'),
 ('"PROYECCIÓN DE RESULTADO"','"EXEMPLE À UN RYTHME RAISONNABLE"'),
 ('children:"meta"}),u.jsx("div",{className:"w-3 h-3 rounded-full bg-primary"','children:"en route"}),u.jsx("div",{className:"w-3 h-3 rounded-full bg-primary"'),
 ('u.jsxs("span",{className:"text-lg font-black text-primary bg-card px-1 rounded",children:[e.desiredWeight,"kg"]})','u.jsxs("span",{className:"text-lg font-black text-primary bg-card px-1 rounded",children:[Math.round((e.weight+e.desiredWeight)/2),"kg"]})'),
 ('children:[o,"kg"]}),u.jsx("span",{className:"text-sm text-green-600",children:"🔥"})','children:[e.desiredWeight,"kg"]}),u.jsx("span",{className:"text-sm text-green-600",children:"🎯"})'),
 ('children:["Con el método correcto, puedes llegar hasta ",u.jsxs("span",{className:"font-bold text-primary",children:[o,"kg"]})," —",u.jsxs("span",{className:"font-bold",children:[" ",r,"kg menos!"]})]','children:n>0?["À environ 0,5 kg par semaine, comptez autour de ",u.jsxs("span",{className:"font-bold text-primary",children:[_s," semaines"]}),". Chaque corps est différent : ce n’est pas une promesse de résultat."]:"Le programme se concentre sur l’énergie, la digestion et des petits-déjeuners équilibrés."'),
 ('"¡VAMOS!"','"C’EST PARTI !"'),
# 22-24
 ('"¡Sí, me comprometo!"','"Oui, je m’engage !"'),('"Quiero empezar hoy mismo"','"Je veux commencer dès aujourd’hui"'),('"Todavía tengo algunas dudas"','"J’ai encore quelques doutes"'),('"PARA DESBLOQUEAR TU PLAN, NECESITO SABER:"','"POUR PRÉPARER VOTRE PROGRAMME :"'),
 ('["¿Te comprometes a seguir ",u.jsx("span",{className:"gradient-text",children:"la rutina"})," por al menos 1 semana para poder ver los resultados?"]','["Êtes-vous prête à suivre ",u.jsx("span",{className:"gradient-text",children:"la routine"})," pendant au moins 1 semaine ?"]'),
 ('["¿Qué resultado quieres ver ",u.jsx("span",{className:"gradient-text",children:"primero"}),"?"]','["Que voulez-vous améliorer ",u.jsx("span",{className:"gradient-text",children:"en premier"})," ?"]'),
 ('"Calculando rango de peso"','"Calcul de votre IMC"'),('"Evaluando edad"','"Prise en compte de votre âge"'),('"Analizando alertas"','"Lecture de vos réponses"'),('"Mapeando beneficios"','"Choix de vos priorités"'),('"Preparando tu análisis,"','"Préparation de votre bilan,"'),('"Nuestro sistema está procesando tus datos"','"Nous rassemblons vos réponses"'),('"% completado"','" % terminé"')): R(a,b,1)
# imagen antes/despues del compromiso: afuera
i=js.index('u.jsxs("div",{className:"relative w-full flex justify-center",children:[u.jsx("img",{src:pN');f=js.index('u.jsxs("div",{className:"bg-primary rounded-full py-1.5 px-4',i);js=js[:i]+'u.jsx("div",{className:"text-5xl pt-4",children:"🤝"}),'+js[f:]
js=re.sub(r'pN="https[^"]+",','',js)
# ---------- 25 bilan
bloque('yN="https','const SN=','''__0=0;function wN(e){return e.barriers.includes("financeiro")?"🌿 Votre budget compte : la recette revient à environ 1 € par verre.":e.appearance==="tudo"?"🌿 Vous avez déjà beaucoup essayé : on commence par une seule habitude, facile à garder.":e.bloating==="sempre"?"🌿 Les ballonnements vous gênent : on augmente les fibres petit à petit, avec assez d’eau.":e.bodyAreas.includes("barriga")?"🌿 Le ventre est votre priorité : fibres, marche et régularité sont au centre du programme.":e.weightImpact==="autoestima"?"🌿 Retrouver confiance passe par de petites victoires, jour après jour.":e.sleep==="menos-5"||e.sleep==="5-7"?"🌿 Vous dormez peu : le programme inclut une routine du soir toute simple.":"🌿 Le programme s’adapte à votre rythme, un petit pas à la fois."}function bN(e){return e.firstResult==="saude"?"Prendre soin de votre santé":e.firstResult==="peso"?"Perdre du poids durablement":e.firstResult==="desinchar"?"Vous sentir moins ballonnée":e.firstResult==="energia"?"Retrouver de l’énergie":e.firstResult==="autoestima"?"Vous sentir bien dans votre peau":"Installer une bonne routine"}''')
R('r=Math.max(24.9,e.weight/(n*n)),o=r>=30?"Obesidad":r>=25?"Sobrepeso":"Normal"','r=e.weight/(n*n),o=r>=30?"Obésité":r>=25?"Surpoids":r>=18.5?"Zone de référence":"En dessous de la zone de référence"',1)
R('"Hormona de la saciedad fuera de sincronía","Metabolismo lento","Resistencia a perder grasa abdominal"]','e.sleep==="menos-5"||e.sleep==="5-7"?"Mieux récupérer la nuit":"Garder votre bon rythme de sommeil",e.bloating==="raramente"?"Garder une digestion confortable":"Une digestion plus confortable","Un petit-déjeuner qui cale"]',1)
R('["Metabolismo reactivado","Panza deshinchada en los primeros días","Hambre controlada sin remedios","Más energía y salud","Sin efecto rebote","Postres que no frenan el resultado"]','["Un petit-déjeuner prêt en 5 minutes","Riche en fibres, pour tenir jusqu’au repas","Une liste de courses à petit prix","Un plan simple, jour par jour","Pas de régime strict ni d’aliment interdit","Des desserts plus légers pour se faire plaisir"]',1)
for a,b in (('", tu análisis está listo."','", votre bilan est prêt."'),('"Tu IMC: "','"Votre IMC : "'),('"⚠️ Señales de alerta identificadas:"','"🎯 Vos priorités d’après vos réponses :"'),('className:"text-destructive text-base",children:"❌"','className:"text-primary text-base",children:"➜"'),
 ('["Beneficios del ",u.jsx("span",{className:"gradient-text",children:"Secreto de la Insulina"})," 👇"]','["Ce que vous apporte ",u.jsx("span",{className:"gradient-text",children:"Le Secret de l’Insuline"})," 👇"]')): R(a,b,1)
i=js.index('u.jsxs("div",{className:"rounded-2xl overflow-hidden border border-border",children:[u.jsx("img",{src:yN');f=js.index('u.jsx("button",{onClick:t',i)
js=js[:i]+'''r>=18.5?null:u.jsx("p",{className:"text-sm font-semibold text-center text-foreground",children:"Votre IMC est bas : perdre du poids n’est pas conseillé. Parlez-en à votre médecin."}),u.jsx("p",{className:"text-[11px] text-center text-muted-foreground",children:"L’IMC est un simple repère, pas un diagnostic. Diabète, traitement en cours, grossesse ou allaitement : demandez l’avis de votre médecin avant de changer votre alimentation, et n’arrêtez jamais un traitement de vous-même."}),'''+js[f:]
# ---------- 26 en lugar de testimonios inventados: el recorrido
bloque('CN="https','Lf=[','''kN=[{e:"🌱",t:"Jours 1 à 7",h:"Vous prenez le rythme",d:"Un verre le matin, des quantités qui augmentent doucement et la liste de courses déjà prête."},{e:"🥣",t:"Jours 8 à 14",h:"Vous variez",d:"De nouvelles versions du mélange, des smoothies et des desserts plus légers pour ne pas vous lasser."},{e:"🚶‍♀️",t:"Jours 15 à 21",h:"Vous ancrez l’habitude",d:"Marche, sommeil et repas simples : tout est noté, vous cochez jour après jour."}],PN=({next:e})=>u.jsxs("div",{className:"px-5 py-6 flex flex-col gap-4 items-center",children:[u.jsxs("h2",{className:"text-xl font-bold text-center",children:["Voici ce qui vous attend avec ",u.jsx("span",{className:"gradient-text",children:"Le Secret de l’Insuline"})]}),u.jsx("div",{className:"w-full flex flex-col gap-4",children:kN.map((t,n)=>u.jsxs("div",{className:"rounded-2xl border border-border bg-card overflow-hidden shadow-md p-5 flex flex-col items-center gap-1",children:[u.jsx("div",{className:"text-4xl",children:t.e}),u.jsx("div",{className:"text-lg font-black text-primary",children:t.t}),u.jsx("p",{className:"text-base font-bold text-foreground text-center",children:t.h}),u.jsx("p",{className:"text-sm text-muted-foreground text-center",children:t.d})]},n))}),u.jsx("button",{onClick:e,className:"btn-quiz-green w-full",children:"Je veux ce programme"})]}),''')
R('children:"hoy"','children:"aujourd’hui"',2);R('children:r.toFixed(1)','children:r.toFixed(1).replace(".",",")',1)
# ---------- 27
for a,b in (('"Armando tu rutina de 21 días","Personalizando tu Secreto de la Insulina","Calculando ingredientes y recetas","Preparando tus bonus exclusivos","Rutina lista"','"Création de votre routine de 21 jours","Adaptation du Secret de l’Insuline","Choix des ingrédients et des recettes","Préparation de vos bonus","Routine prête"'),
 ('["Tu rutina del ",u.jsx("strong",{children:"Secreto de la Insulina"})," de ",u.jsx("strong",{children:"21 días"})," ¡está lista!"]','["Votre routine de ",u.jsx("strong",{children:"21 jours"})," avec ",u.jsx("strong",{children:"Le Secret de l’Insuline"})," est presque prête !"]'),
# ---------- 28 oferta
 ('toLocaleDateString("es-419"','toLocaleDateString("fr-FR"'),
 ('{day:"En 7 días",desc:"Te deshinchas y ves los primeros resultados",icon:"✨"},{day:"En 14 días",desc:`Bajas hasta ${Math.round(d/2)} kg`,icon:"🔥"},{day:"En 21 días",desc:`Bajas hasta ${d} kg`,icon:"🏆",isMeta:!0}','{day:"Jours 1 à 7",desc:"Vous installez le verre du matin",icon:"✨"},{day:"Jours 8 à 14",desc:"Vous variez les recettes sans vous lasser",icon:"🔥"},{day:"Jours 15 à 21",desc:"L’habitude est prise",icon:"🏆",isMeta:!0}'),
 ('title:"Bonus 1: Tips para acelerar resultados",desc:"Consejos que van a aumentar tus resultados hasta un 30%"','title:"Bonus 1 : Les astuces pour tenir",desc:"Des conseils simples pour garder le cap, même les jours chargés"'),
 ('title:"Bonus 2: 40 postres que aceleran el metabolismo",desc:"Puedes comer dulces sin problema"','title:"Bonus 2 : 40 desserts plus légers",desc:"Pour se faire plaisir sans tout arrêter"'),
 ('title:"Bonus 3: 20 licuados para bajar de peso",desc:"Licuados, batidos y bebidas deliciosas"','title:"Bonus 3 : 20 smoothies du matin",desc:"Smoothies, boissons et mélanges gourmands"'),
 ('"Recetas completas del Secreto de la Insulina"','"Les recettes complètes du Secret de l’Insuline"'),('"Rutina de 21 días paso a paso"','"La routine de 21 jours, étape par étape"'),('"Acceso a la app exclusiva"','"L’accès à l’application"'),('"Lista completa de ingredientes"','"La liste de courses complète"'),('"Acceso de por vida a la app"','"Un accès sans abonnement"'),('"BONUS: Tips para acelerar resultados"','"BONUS : Les astuces pour tenir"'),('"BONUS: 20 licuados para bajar de peso"','"BONUS : 20 smoothies du matin"'),('"BONUS: 40 postres que aceleran el metabolismo"','"BONUS : 40 desserts plus légers"'),
 ('children:["🔥 Quedan ",u.jsx("span",{className:"text-base",children:r})," ",r===1?"cupo":"cupos"," del plan para mujeres de 40-54 hoy"]','children:"✅ Votre programme de 21 jours est prêt"'),
 ('", tu rutina de 21 días con el Secreto de la Insulina se generó con éxito"','", votre routine de 21 jours avec Le Secret de l’Insuline est prête"'),('"Es exclusiva y se genera una sola vez, no salgas de esta página para no perderla"','"Elle est préparée à partir de vos réponses. Voici tout ce qu’elle contient."'),
 ('"Tu plan exclusivo"','"Votre programme"'),('"21 días de tratamiento"','"21 jours de routine"'),('children:"META"','children:"OBJECTIF"'),
 ('children:["🎯 Resultado esperado: hasta -",d," kg en 21 días"]','children:"🎯 1 verre par jour · environ 5 minutes"'),
 ('["Además te llevas ",u.jsx("span",{className:"text-primary",children:"3 bonus"})," para acelerar tus resultados"]','["Vous recevez aussi ",u.jsx("span",{className:"text-primary",children:"3 bonus"})," pour vous accompagner"]'),
 ('children:"Mira"','children:"En détail"'),('"Todo a lo que vas a tener acceso si lo aseguras"','"Tout ce que vous recevez aujourd’hui"'),('["Hasta el ",l]','["Le ",l]'),('"POR SOLO"','"POUR SEULEMENT"'),
 ('"QUIERO EMPEZAR 🥰"','"JE VEUX COMMENCER 🥰"'),('"GARANTÍA"','"GARANTIE"'),('"DÍAS"]','"JOURS"]'),('"Garantía de reembolso"','"Garantie satisfait ou remboursé"'),
 ('"Todo producto está obligado a dar como mínimo 7 días de garantía, pero confiamos tanto en la fórmula que ofrecemos 30 días corridos."','"Prenez 30 jours pour tester la routine tranquillement, à votre rythme."'),('"O sea, si no te gusta o no te funciona, te devolvemos todo lo que pagaste, sin preguntas."','"Si elle ne vous convient pas, écrivez-nous et nous vous remboursons la totalité, sans questions."'),
 ('"❓ Preguntas frecuentes"','"❓ Questions fréquentes"'),('"¡QUIERO EMPEZAR AHORA! 🔥"','"JE COMMENCE MAINTENANT ! 🔥"'),('"🔒 Pago 100% seguro · Tus datos están protegidos"','"🔒 Paiement sécurisé · Vos données sont protégées"')): R(a,b,1)
faq=[("Est-ce que Le Secret de l’Insuline marche vraiment ?","C’est une routine alimentaire simple, basée sur un petit-déjeuner riche en fibres, qui aide à se sentir rassasiée. Les résultats varient d’une personne à l’autre et dépendent de l’ensemble de vos habitudes. Nous ne promettons pas un nombre de kilos."),
("Quand vais-je voir la différence ?","Le programme dure 21 jours. La première semaine sert à prendre le rythme. Pour le poids, un changement durable se compte en semaines et en mois, pas en jours."),
("Est-ce que cela convient à tout le monde ?","Ce sont des aliments courants : avoine, graines de chia et pomme. Évitez-les en cas d’allergie. Si vous avez du diabète, une maladie digestive ou rénale, un traitement en cours, ou si vous êtes enceinte ou allaitez, demandez d’abord l’avis de votre médecin."),
("Est-ce que cela remplace un médicament ?","Non. Ce n’est ni un médicament ni un traitement. N’arrêtez et ne modifiez jamais un traitement sans l’accord de votre médecin."),
("Comment vais-je recevoir le programme ?","Dès que le paiement est validé, vous recevez par e-mail l’accès à l’application avec les recettes, la routine de 21 jours et les 3 bonus."),
("Et si cela ne me convient pas ?","Vous avez 30 jours de garantie. Écrivez-nous et nous vous remboursons 100 % de votre achat."),
("Le paiement est-il sécurisé ?","Oui. Le paiement passe par une plateforme sécurisée et chiffrée. C’est un paiement unique, sans abonnement."),
("Dois-je acheter des ingrédients chers ?","Non. Tout se trouve au supermarché, pour environ 1 € par verre.")]
i=js.index('b=[{q:"¿El Secreto');f=js.index('];return',i);js=js[:i]+'b='+json.dumps([{'q':a,'a':b} for a,b in faq],ensure_ascii=False)+js[f+1:]
R('const __quizCfg=Object.assign({checkout:"/checkout",precio:"US$ 14,99",cuotas:"",precioTachado:"TODO ESTO DE US$ 79",imagenes:""}','const __piso=e=>Math.ceil(20*(e.height/100)**2);const __quizCfg=Object.assign({checkout:"/checkout",precio:"16,90 €",cuotas:"",precioTachado:"",imagenes:""}',1)
js=js.replace('Oops! Page not found','Page introuvable').replace('Return to Home','Retour à l’accueil')
doc=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{N}</title>
<meta name="description" content="3 ingrédients du supermarché, le matin, à la bonne dose pour vous">
<meta property="og:title" content="{N}">
<meta property="og:description" content="3 ingrédients du supermarché, le matin, à la bonne dose pour vous">
</head>
<body>
<script>
  /* CONFIGURATION : prix affiché en euros. Impultienda encaisse l'équivalent en US$. */
  window.QUIZ_CONFIG = {{ checkout: "/checkout", precio: "16,90 €", precioTachado: "", cuotas: "" }};
</script>
{css}
<div id="root"></div>
<script type="module">
{js}
</script>
</body>
</html>
'''
open('../landing/quiz.html','w').write(doc)
print(len(doc.encode())//1024,'KB')
sinb=re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+','B64',doc)
i=sinb.index('const __quizCfg');cod=sinb[i:]
print('CDN ajeno:',len(re.findall('022867d8|sslip|store-resources',doc)))
T=set(re.findall(r'"([^"\n]{3,})"',cod));esp=re.compile(r'[¿¡ñ]|ción|\b(tu|el|los|las|una?|para|con|más|días|años|Secreto|Insulina|Ozempic|__ml|peso|panza|que tu|hoy|kilos? menos)\b')
print([t for t in T if esp.search(t)][:40]);print('ml',cod.count('__ml('))
