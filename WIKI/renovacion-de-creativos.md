# Renovación de creativos

> Un ganador no muere: se satura su segmento de público. El cuerpo validado no se toca y se renueva el hook de 4 maneras, en volumen de 20 a 50 variantes. (fuente: RAW/2026-10-10-wiki-previa/renovacion-de-creativos.md)

## Por qué muere un anuncio ganador

El diagnóstico es la parte más valiosa de esta lección, porque cambia qué hay que arreglar:

> **No es que el creativo deje de vender. Es que el segmento de público donde cae se satura.**

Síntomas medibles: **CPC sube, CPM sube, CTR baja**.

Y la consecuencia práctica: un creativo que metió 200, 300 o 500 ventas es una **comunicación validada** — el guion y la psicología visual funcionan. Eso es lo difícil de encontrar. Tirarlo es un desperdicio; hay que oxigenarlo.

## La anatomía: hook + cuerpo

Toda la técnica se apoya en separar el creativo en dos:

- **Hook** — primeros 5–10 segundos
- **Cuerpo** — el resto

> **El cuerpo está validado. No se toca.** Solo se varía el hook.

Es la misma lógica modular de [[guiones-de-video-ads]] (pasos 1–2 variables, 3–7 fijos), aplicada aquí a video ya editado.


## Skill «renovacion-creativos» (instalada el 2026-12-07)

Motor del método de Santiago Bilbao, en `~/.claude/skills/renovacion-creativos/`. Lee los 7 días por anuncio, detecta winners y cuerpos, elige la regla 70/30 (ROAS ≥ 1,8) o 50/50 (ROAS < 1,8, fatiga o comoditización), investiga competidores directos, indirectos y orgánico, arma el calendario de 7 días (5-10 renovaciones por día) y produce por ApiMart + ffmpeg.
- Un anuncio tiene 6 componentes (formato, guion, hook, cuerpo, CTA y avatar) y cada variación cambia solo uno. El hook tiene 4 aristas: verbal, visual, musical y palabra clave.
- Nomenclatura `C<cuerpo>_<TIPO>_<detalle>_<AAMMDD>` (HV, HVIS, KW, FH, FV, CB, ED, AV, CU, CTA, NEW) para que la semana siguiente agrupe sola.
- Comandos: «renovaciones de la semana de <oferta>», «hacé las renovaciones de hoy», arrastrar un winner + «¿qué le hago?», «buscame ideas nuevas para <oferta>», «se me cae la oferta».
- Le agregué una sección «Ajustes del segundo cerebro» que hace mandar sus reglas (WIKI y memoria) sobre las de la skill. Guarda en `~/Desktop/<oferta>/renovaciones/`.
- Falta configurar: `APIMART_API_KEY` en `~/.zshrc` para que corran sus scripts. El token de Meta es opcional porque está el conector.
(fuente: ~/Downloads/skill-renovacion-creativos.zip)

## Registro 2026-11-26 · Cuándo una renovación NO cambia la edición

En [[mini-plaster-studio]] la tanda 1 llevaba **US$ 111 de gasto, 1.175 de alcance y frecuencia 1,26**.
Con esos números **no hay saturación**: el CPC no subió, el público ni se vio una vez y media. Es el
caso de la **forma nº 1** de esta página en su versión más barata — hook nuevo, cuerpo intacto, visual
nuevo al arranque — y **no** el de la regla del 27/10 de [[guiones-y-anuncios]] ("renovar también es
cambiar la edición"), que se aplica a un ganador **gastado**, con el segmento quemado.

El chequeo barato, antes de rehacer la estética: **si la frecuencia está por debajo de 2 y el CPC no
subió, lo que falta no es estética, es presupuesto.** Rehacer el montaje ahí es trabajo que no compra
nada, y encima pierde la comparación: si cambian el hook y la edición a la vez, el test no dice cuál
de los dos movió la aguja.

Lo que sí se varía, y es gratis: el **orden de los planos**. Los cuatro videos salen del mismo pool
con un `usage.json` compartido, que penaliza ×10 un recorte ya usado; así cuatro videos con el mismo
cuerpo no comparten un solo plano aunque la edición sea idéntica.

## Registro 2026-12-09 · Un clip aprobado en la tanda 1 puede tener una cara en otro tramo

Emergency Medicine (US), renovaciones R1-R5. El pool de TikTok había pasado el filtro de caras de la tanda 1, pero un clip era **el vlog de una paciente hablando a cámara con la máscara de oxígeno**: el filtro había aprobado ventanas sueltas (la pared, la almohada) y la renovación cayó en otra donde se le veía la cara entera. Y el clip de apertura «nuevo» (uno que la tanda 1 no había usado) traía un **logo ajeno quemado** en el borde.
- Una renovación reusa el pool, así que **hereda lo que se le escapó a la tanda 1**: la hoja de contactos de cada render se mira igual, aunque el pool ya esté «aprobado».
- Cuando un clip sale mal, se veta **el clip entero** (`VETO` en el editor) y se mira en qué ads de la tanda 1 cayó: acá estaba en AD01, el ganador, del segundo 2,5 al 4,5.
- Los clips que la tanda 1 no usó sirven como plano de apertura nuevo, pero que no se hayan usado no quiere decir que estén limpios: se revisan antes, igual que los demás.
(fuente: sesión del 2026-12-09)

## Registro 2026-12-10 (b) · Podcast con avatar: también a 1,20 y sin silencios

Santiago, sobre los AD11-15 de Vidas Pasadas: *"aumentale la velocidad y corta silencios"*. La regla vieja de [[guiones-y-anuncios]] dejaba el UGC con avatar a 1,08 y **sin** cortar silencios, para no romper el lipsync. En el formato podcast eso no pasa si **video y audio se cortan juntos**: cada pausa de más de 0,18 s (−26 dB) se saca dejando 0,06 s de aire de cada lado, y después se acelera todo junto (`setpts` + `atempo` 1,20). La boca sigue en sincro y el corte se lee como edición de podcast. Los videos bajaron de 49-59 s a 37-42 s (`apretar_vp.py`).
- **Bug que se coló en la primera entrega:** la última palabra de cada grupo de subtítulos quedaba 0,15 s más en pantalla y **se pisaba con el grupo siguiente** (*NACANIMAL DE PODER*). El fin de cada subtítulo se topa con el inicio del grupo siguiente. Se ve con una hoja del gancho a 4 cuadros por segundo: un cuadro cada 4 s no lo muestra.
- Cuando Whisper no oye el final (*"Apretá ahí"*), se transcribe la cola suelta con un segundo de silencio adelante antes de creer que se cortó.
(fuente: sesión del 2026-12-10)

## Registro 2026-12-10 · Hook nuevo con el avatar y la voz del ganador (wan por ApiMart)

Vidas Pasadas, AD11-15 sobre el podcast ganador. Se hizo hablar a la **misma señora** con `wan2.7-r2v` usando un cuadro **sin subtítulo** del ganador (hay que buscar uno entre palabras) y una muestra de 7-8 s de **su** voz. El tono salió en 174 Hz contra 180-205 Hz de ella: el empalme no se nota.
- **wan mastica las listas rápidas y a veces la primera frase.** *"Lobo, águila, búho, oso"* salió *"loboena, búhala"*, y en otra toma *"¿Vos sabés cuál es…?"* salió *"Wallsabog"*. Cada toma se transcribe antes de montar (con un segundo de silencio adelante, para descartar un error de Whisper), y las listas se dejan para el cuerpo.
- **Una toma con una parte mala se rescata** pegando sus tramos limpios con un *punch-in* (zoom de 1,14) en el corte, que en un podcast se lee como edición. Así se ahorra otra generación.
- **ApiMart no baja de catbox** (`media_download_failed`): `apimart.py subir()` de la skill ahora sube primero al hosting de ApiMart (`/v1/uploads/<tipo>`), igual que mini-novela.
- **Esta Mac no tiene un ffprobe real** (`~/.local/bin/ffprobe` es un shim que solo da la duración), así que `montar.py` de la skill falla. Se montó con ffmpeg directo (`montar_vp.py`).
- **wan tarda:** la primera toma estuvo unos 34 minutos en cola y el lote de 5 en paralelo, unos 4 minutos.
(fuente: sesión del 2026-12-10)

## Registro 2026-12-10 (c) · "Más originales con los videos": cambiar el FORMATO, no el cuerpo

Santiago, sobre Emergency Medicine US: *"tenemos que ser más originales con los videos y seguir respetando lo que funciona"*. Las AD11-15 del 9/12 cambiaban hook y plano de apertura, pero **se veían iguales que AD01** (b-roll, tarjetas, píldora). Para las AD16-20:
- **Lo que funciona va textual:** el cuerpo C01 completo, la voz Orus a 1,20, las tarjetas del cuerpo, el pool y el cierre $97 → $27.
- **La variable es el formato del video**, uno que la cuenta no haya corrido nunca, con un hook escrito *para* ese formato: chat de guardia (la duda entra como mensajes y el STOP es la respuesta), cuenta regresiva 01:30 que se congela en rojo en el «Stop.», monitor de signos vitales con trazo animado y los números cuando la voz los dice, respuesta a un comentario y pantalla dividida (lo que pide la mayoría tachado arriba, lo que lo salva abajo).
- Todo sale del editor y no gasta créditos: `em_gfx2.py` + `em_edit_renov2.py`. Una capa de formato por video, armada como secuencia de PNG con tiempos anclados a las palabras.
- 🐞 **Gemini 2.5 TTS puede cortar el audio a los 10 s y devolver el resto en silencio** (33 s de wav con 24 s mudos). Hay que chequear con `silencedetect d=1.5` que no haya huecos largos y reintentar con `TTS_TEMP=0.7`, que salió bien las 5 veces.
- La apertura no se repite entre los videos de la tanda, ni siquiera en la mitad de una pantalla dividida.
(fuente: sesión del 2026-12-10)

## Registro 2026-12-13 · Ganó el FORMATO, no el cuerpo: la tanda siguiente se queda en ese formato

Emergency Medicine US. El socio armó una campaña nueva con los ads renombrados (AD01-AD10), así que hubo que cruzar nombre por nombre contra nuestros archivos: **«AD03 - New message» es EM16, el chat de guardia del 10/12**, con 5 compras, CPA $9,42 y ROAS 2,87. Con el mismo cuerpo C01 textual, el monitor («Both arms») dio CPA $42 y el comentario («Every doctor») $37. **La única variable que cambiaba entre esos ads era el formato, así que lo validado es el formato.**
- La ronda siguiente (EM21-25) deja el chat fijo: 3 variaciones del **mensaje de entrada** con C01 (llamadas perdidas, el jefe que no atiende, grupo de la guardia) y **2 cuerpos nuevos dentro del chat** (cetoacidosis, ACV). Si los nuevos venden, el chat sirve para cualquier caso del libro y abre 180 cuerpos.
- Cuando el socio renombra en Meta, los nombres de la captura no coinciden con los nuestros: se cruza por el **hook** (el nombre del ad es la primera frase) antes de concluir quién lo hizo.
- Voces en AI Studio web (2.5 Flash TTS, Orus, mismo Style): F0 109 Hz contra 106 Hz del ganador. Una generación se colgó más de 2 min: se toca **Stop** y **Run** de nuevo, sin recargar.
- El pool «aprobado» volvió a traer **6 clips malos** en una sola tanda: texto quemado (*PARAMEDIC EDITION*), 3 con caras de pacientes o de una médica, uno que **se va a negro a mitad del plano** (cayó como apertura: el hook arrancaba en negro) y una mano con sangre. Los 6 quedaron en `veto_extra.txt`. Hizo falta mirar las hojas de las 5 renders **dos veces**, porque cada veto cambia el sorteo y puede traer un clip que antes no había salido. Al rehacer solo algunos videos, se pasan las aperturas de los otros (`EXCLUIR_APERTURA`) para que no se repitan.
(fuente: sesión del 2026-12-13)

## Las cuatro formas de renovar

### 1. Nuevos hooks del mismo ángulo

Variar solo los primeros segundos, manteniendo el ángulo de venta —que es lo que está validado— y el cuerpo intacto.

**Volumen necesario:** no 2 o 3 variantes. **20, 30, 40, 50.** El material es explícito en que quedarse en tres intentos y concluir que «no funcionó» es el error típico.

Se hace en CapCut. Hay clases en vivo en el canal de YouTube sobre variación de hooks en CapCut.

**La versión más barata de todas**, que ni siquiera toca el guion:

> Dejar el guion **exactamente igual** y añadir al comienzo **frases clave** + **nuevos visuales** que interrumpan el scroll.

Es la variación con menos trabajo por unidad, y sirve para producir volumen rápido sobre una comunicación ya validada.

### 2. Cambiar el formato del hook

Más agresivo que lo anterior: no solo otro hook, **otro formato de hook** pegado al mismo cuerpo.

Si el creativo es voz en off + visuales, arrancar los primeros 5–10 segundos con:

**UGC** · **Green screen** · **Formato de autoridad** · **UGC reacción** · **Entrevista** · **Emocional** · **Storytime**

### 3. Hooks de lo ya validado en el mercado

- **Videos virales de TikTok** del nicho — descargarlos y aplicarlos como hook del propio creativo
- **Hooks de competidores que están escalando**, en tu nicho o en otros
- **Hooks clickbait**

Es el mismo arbitraje que sostiene [[hooks]]: el contenido orgánico viral ya validó qué capta atención.

### 4. Hook delante del hook

La más contraintuitiva. Se pega **un hook nuevo delante del video completo**, sin quitar el original.

Santiago la atribuye a **afiliados de EE.UU. que corren nutracéuticos**, donde es práctica estándar para revivir creativos que vendieron muy bien y saturaron su audiencia.

## Qué se varía sobre una base ganadora

Los tres elementos, según la lección dedicada: **B-rolls, hooks y guiones**.

## Cómo encaja en el sistema

| Situación | Acción |
|---|---|
| Creativo nuevo sin validar | Testeo normal ([[testeo-de-creativos]]) |
| Ganador con CPA subiendo y CTR bajando | **Renovar el hook**, no matar el creativo |
| Ganador estable | Escalar ([[escalado-en-meta-ads]]) |
| Ángulo entero agotado | Buscar ángulo nuevo ([[angulos-publicitarios]]) |

## Cómo se entrega una renovación (regla de Santiago, 2026-10-26)

> **Una renovación se entrega como 6 guiones completos, no como una lista de 20 a 50 hooks sueltos.**

Santiago, sobre una entrega de 40 hooks numerados para Herrero de Finde: *"Porque pusiste muchos números, son 6 renovaciones las que hay que hacer. Dame 6 guiones."*

- El volumen de 20 a 50 que pide la formación es **cuántas variantes termina habiendo**, no cuántas se entregan de una. La tanda sigue siendo de **6 como máximo** ([[como-trabajar-con-santiago]]).
- Cada renovación se entrega **completa y lista para grabar**: hook nuevo + el cuerpo validado pegado abajo, con el formato de guion de siempre (`Guion N` y nada más). Que él tenga que armar el guion pegando un hook con un cuerpo es trabajo que no corresponde pasarle.
- El resto de los hooks va al **banco al final del archivo**, en una línea cada uno, sin convertirlos en guiones.
- El cuerpo se copia **textual** del guion que está corriendo, sin retocarlo. Si hay algo del cuerpo que conviene cambiar, se avisa aparte y lo decide él.


## Una renovación que no mueve nada se diagnostica así (2026-10-27)

Herrero de Finde: seis renovaciones del V7 (V22–V27) no movieron el CPA. Santiago: *"no funcionaron las que hicimos, hay que hacer mejores"*. Lo que estaba mal, y queda como checklist antes de entregar una renovación:

- **Cuatro de las seis eran el mismo hook con otro objeto** (electrodos, flete, media chapa, careta: todas "un consumible del taller cuesta más que esto"). Cambiar el objeto no es cambiar el hook. **En una tanda de 6 renovaciones van 6 formatos distintos** de los de arriba (declaración, demo de pantalla, pregunta del cliente, lista, ROI, escalera), no seis versiones del formato que ya corría.
- **La edición era la misma del ganador.** Si el video se ve igual, el segmento saturado lo vuelve a recibir igual. Una renovación en serio cambia también **la estética**: paleta, placas, ritmo de corte y tipo de material (acá entraron clips de pantalla del producto). Vale la regla de [[guiones-y-anuncios]]: iterar solo el hook sube el CPM.
- **El ad y la landing tienen que prometer lo mismo.** El cuerpo validado vendía una herramienta barata de taller y la landing abría con "Hacé tu primer $1.000.000": dos niveles de conciencia distintos y un `landing → checkout` de 9,21 %. Cuando la renovación no mueve el CPA, mirar el **message match** antes de escribir otro hook ([[diagnostico-de-checkout]], [[herrero-de-finde]]).
- **El cuerpo "no se toca" vale mientras el ganador siga vendiendo.** Si ya se renovó una vez sin resultado, el siguiente paso es apuntar el cuerpo a la promesa de la landing, escribir cada guion con sus propias palabras y avisarlo.

## Dónde termina el hook y empieza el cuerpo (2026-10-30)

Herrero de Finde, variables V49-V51 sobre los tres cuerpos que vendieron el 30/10.

- **El hook no son "los primeros 5 segundos" contados con cronómetro: es la apertura completa**, incluida la frase que la explica. En el V46 el hook era *"los planos gratis de internet se cortan justo en el paso difícil"* **más** *"el dibujo llega hasta la mitad y la unión que no sabés hacer queda afuera"*: la segunda frase solo existe para sostener la primera, y si se deja pegada a un hook nuevo queda hablando de algo que nadie dijo.
- **El cuerpo validado arranca donde arranca el producto**, que en esta oferta es la ficha del trabajo ("Esta es una cochera a un agua de tres por cinco metros…"). De ahí al CTA se copia **textual**.
- **La frase bisagra se mira siempre.** El V48 abría con la garantía y seguía con *"con eso en la mano, mirá lo que hay adentro"*: esa bisagra se va con el hook viejo. Si una variable obliga a tocar más de la bisagra, se avisa aparte.

## Una renovación se ve distinta aunque no bajes un clip nuevo (2026-11-03)

Atlas de Cortes, V49–V51. El checklist del 27/10 pide cambiar también la **estética**, y la tentación es dar eso por imposible cuando el pool ya está armado. No lo es: el clip principal de esa oferta dura **8:21** y solo se usaban los primeros 2:33. Revisando a **1 cuadro por segundo** aparecieron 15 recortes nuevos y limpios en tres de los clips que ya estaban (y tres tramos vetados por texto quemado, un frasco de producto y una placa final en vietnamita). El pool pasó de 87 a 102 recortes y los tres videos salieron con planos que no estaban en la tanda anterior, sin descargar nada.
- **Regla: antes de bajar material nuevo, mirar cuánto queda sin usar de los clips que ya pasaron la revisión.** Es más rápido y el material ya está validado.
- La revisión fina es a 1 cuadro por segundo, no a 1 cada 2 s: los carteles quemados duran 2 o 3 segundos y la hoja gruesa los saltea.

## Ampliar el pool es gratis, pero hay que revisarlo (2026-11-09)

DanceGo, tanda del 9/11. La regla del 3/11 dice mirar lo que queda sin usar antes de bajar material nuevo. La forma más barata de hacerlo es **correr la ventana de muestreo**: los mismos clips, con un offset de +2 s y un tope de 9 recortes por clip en vez de 5, dieron 228 recortes en lugar de 130, con claves que no coinciden con las del `usage.json` — así el editor elige planos frescos solo.

- **Lo que entra ampliando no está revisado.** Hay que mirar el pool entero (2 cuadros por recorte alcanzan, en hojas de contactos de 45) antes de renderizar. En DanceGo apareció un salón con una piñata colgando que nadie habría elegido a mano.
- **El texto quemado de un clip no siempre es motivo de veto:** si el recorte lleva `zoom` con `ybias 1.0`, el crop sale de abajo y el cartel de arriba se va solo. Vetar solo lo que el zoom no tapa.
- **La palabra que ancla la placa final se elige entre las que aparecen una sola vez en el guion.** Un hook que repite una palabra del cierre ("Mirá cómo es por dentro" / "mirá el plan") adelanta la placa de cierre al segundo 6 y tapa el video entero. Se verifica con un cuadro a mitad de video, siempre.

## Renovar con el material que ya está, incluidos los propios ads (2026-11-11)

Piedras, renovaciones para Brasil. Santiago: *"Variables de los que ya hicimos, utilizá visuales de piedras que ya tengas"*. No se bajó un solo clip nuevo y aun así los tres videos salieron con planos que nadie vio en Brasil.

- **Los ads propios que ya corren son un pool.** Los ocho que corren en portugués son 100 % b-roll de piedras: unos 360 segundos de material ya validado. Lo único que estorba son los **subtítulos quemados** del ad original.
- **El subtítulo se saca con zoom, no con inpaint.** Se mide en un cuadro grande a qué altura arranca el texto y se calcula `zoom = 1/fracción` con `ybias 0` (recorte desde arriba): la franja queda fuera del encuadre y no hay ni un píxel borroneado. En esta tanda dio 1,45 a 1,70 según el ad. El que tenía la píldora arrancando en el 48 % del alto pedía zoom 2,1 y **se vetó entero**.
- **Regalo colateral: la estética cambia sola.** Los mismos clips con un recorte más cerrado, otro orden, cortes de 1,9 a 2,9 s y subtítulos nuevos no se parecen al ad que el segmento ya vio, que es justamente lo que pide el checklist del 27/10.
- **El OCR encuentra texto; la moneda hay que mirarla.** En el render de la tanda apareció un **billete de dólar** apoyado en un cajón, dentro de un B-roll de feria, en tres anuncios para Brasil. No es texto legible, así que ningún OCR lo marca: salió en la hoja de contactos del video terminado. En un mercado que no es Estados Unidos, el pase de revista incluye **billetes, monedas, banderas, carteles de precio y enchufes**, y se hace a ojo.
- **El OCR va sobre el encuadre final, no sobre el clip crudo.** Con zoom, la mitad del texto del clip ya no está en cuadro: escanear el original hace vetar tramos que estaban limpios. Al revés también: en estos clips apareció una **tarjeta explicativa en español** ("Piedra difusora… Colocá unas gotas") dentro de dos ads en inglés, y un **"STORYTIME!"** en los primeros cinco segundos de otro. Un cartel en otro idioma invalida el plano aunque el ad de origen sea nuestro.

## Un plano limpio de texto puede seguir contradiciendo la oferta (2026-11-12)

Displays de papel, renovaciones R1-R3. La hoja de contactos de los tres renders terminados saco
tres planos que ningun OCR habria marcado, y uno de ellos estaba en el hook:

- Un **envase en otro idioma** no es un cartel: la bolsa naranja "SUPORTE PARA BALAO - MEDIO" ocupaba
  un tercio del cuadro en portugues, dentro de un ad para LATAM en espanol. El OCR de la tanda 1 no
  la habia marcado. **Los envases, las etiquetas y los paquetes del fondo se miran a ojo**, igual que
  los billetes y las banderas (registro del 11/11).
- **Un plano puede mostrar justo lo que decimos que no es.** El clip del futbolista termina con una
  silueta de **MDF pelada** en la mano, y el hook de R3 abre con "no es carton, no es madera". Antes
  de aprobar un plano hay que leerlo contra la frase que se escucha encima, no solo contra la oferta.
- Mismo caso con el **carton de marca** usado de base en otro clip: no hay texto prohibido, pero
  contradice "son hojas".
- Practico: los vetos van a un dict `VETO = {clave: [(ini, fin)]}` dentro del generador de planes, no
  recortando la ventana del pool, asi el resto del clip se sigue usando y el veto queda documentado.

## Complementos prácticos

- **Al relanzar un anuncio que ya vendió:** sin post ID se trata como fresco; con post ID conserva interacciones y prueba social. Las dos prácticas se usan según el caso.
- Otro ejemplo de cambio de formato de hook: de un hook estático o de música de fondo a UGC, entrevista, green screen, storytime o reacción.

Relacionado: [[hooks]] · [[testeo-de-creativos]] · [[guiones-de-video-ads]] · [[angulos-publicitarios]]

## Conexiones con tu operación actual
- **Plan para cuando se cansen los 3 ganadores de [[scented-stones]]:** el cuerpo no se toca. Se producen **20 a 50 hooks nuevos** del mismo ángulo, se prueba otro formato de hook (UGC, entrevista, storytime, la contadora como formato de autoridad) y el "hook delante del hook".
- **Esto termina de resolver el choque del body.** "El body validado no se toca" vale para **renovar un ganador**. "Los bodies tienen que variar" ([[guiones-y-anuncios]]) vale para **variables nuevas** que buscan otro concepto. Ver [[guiones-de-video-ads]].
- **La señal para renovar es que suban el CPC y el CPM y baje el CTR.** No es lo mismo que matar el creativo.

## Fuentes
- RAW/2026-10-10-wiki-previa/renovacion-de-creativos.md (página de la wiki previa, actualizada el 2026-08-10)
- Fuentes originales citadas (todavía no están en este cerebro): RAW/formacion/lecciones/como-revivir-un-anuncio-winner-que-dejo-de-vender.md, RAW/formacion/lecciones/variaciones-de-lo-que-ya-funciona-brools-hooks-guiones.md, RAW/formacion/lecciones/apalancate-de-lo-que-ya-funciona.md
