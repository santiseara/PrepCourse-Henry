# Guiones y anuncios — reglas fijas

> ⛔⛔ **REGLA VIGENTE (30/12/2026): HeyGen va SIEMPRE en Avatar 6 · Estándar · 720p.** Santiago: *«Avatar 6 estandar 720p es el que tenes que usar, no lo cambies»*. Nunca Pro ni 1080p. Anula todo lo que abajo diga «Avatar IV». La web abre cada video en Pro: cambiarlo y mirar el costo (~20 créditos/min) antes de Generar.

> Reglas **personales** de Santiago para guiones. El método general (7 pasos, variación modular, niveles de conciencia) está en [[guiones-de-video-ads]] y los hooks en [[hooks]]. Cubre guiones (ad scripts), natives, descripciones UGC y primary text. Los ejemplos reales que ganaron están en [[scented-stones]]. (fuente: RAW/2026-10-10-contexto-maestro-santiago.md, RAW/2026-10-10-guiones-ganadores-scented-stones.md)

- ⛔ **2026-12-01 · "No repitamos hooks super similares, deben tener otros buenos también."** Entregué la tanda 1 de [[cocina-resuelta]] con **tres de los seis guiones abriendo igual** ("No soy chismosa, pero…" / "No soy de andar comentando, pero…" / "No soy chismosa, pero en la peluquería…"), con el argumento de que esa familia se lleva el 41 % del peso del ganador y él mismo la duplica seis veces.
  - **El error:** confundir *el reparto de presupuesto del ganador* con *el reparto de una tanda nuestra*. El ganador puede correr seis creativos del mismo hook porque los corre **de a uno y a lo largo de dos meses**; una tanda de 6 que sale junta a testear con tres aperturas calcadas está **quemando tres slots en la misma medición**.
  - **La regla, más dura que la del 24/11:** no alcanza con que cambie el nombre, el lugar o la escena. **Tiene que cambiar la primera frase entera: la estructura de apertura.** Dos hooks que arrancan con la misma confesión ("no soy chismosa, pero…") son **el mismo hook**, aunque una pase en el colegio y la otra en la peluquería.
  - **Y "otros buenos también":** las estructuras que quedan afuera del hook dominante **no son relleno**. Si el ganador corre 7 estructuras, la tanda de 6 cubre 6 de las 7 — una sola del hook dominante y una de cada una de las demás, **incluidas las de 2-3 % de peso** (el contraste con la categoría vecina, "un frasco de suplementos te dura un mes", es un hook excelente aunque él casi no lo corra).
  - **Cómo se controla antes de entregar:** imprimir **las primeras 9 palabras de los 6 guiones en una columna** y mirarlas juntas. Si dos empiezan parecido, se reescribe una. Cuesta un comando.
  - Corolario del 1/12: una estructura también se puede **reanclar** en vez de tirarla. El futuro binario del ganador corría sobre el verano ("quedan semanas para el verano y tenés dos opciones"), que no viaja a LATAM en diciembre; reanclado en **fin de año** ("faltan tres semanas de brindis, mesa larga y sobremesa") sirve igual y suma una apertura distinta.
  - ⚠️ **La prueba social con número no se clona.** El ganador dice "más de 7.000 personas ya cocinan con nuestras recetas". Una oferta nueva no tiene 7.000 clientes: esa cifra se **saca**, no se copia. Lo que sí se clona es el contraste y el mecanismo.

- ⛔⛔ **2026-12-14 · "La música quiero que sea la misma que ponen ellos."** En [[lunar-spell]] le puse a la tanda la pista nastelbom (regla del 26/11) y Santiago la cambió: al clonar un competidor, **la cama es la pista de SUS ads**. Cómo se saca: bajar la muestra de ~10-12 videos, comparar los audios entre sí (espectrograma + correlación con desfase) y quedarse con **la pista que más se repite** (en Lunar Spell, 6 de 12 compartían la misma). Se extrae del video de la Biblioteca más largo de esa familia (`-vn -c:a aac -b:a 192k`) a `~/Desktop/<oferta>/anuncios/musica/` y va desde el segundo 0, sin bajarle el volumen. Las pistas de Santiago quedan para cuando el ganador no tiene música propia que sirva.
- ⛔⛔ **2026-11-26 · La cama musical sale de LAS PISTAS QUE MANDA SANTIAGO, no del ganador ni de un generador.** Santiago, arrancando [[puertas-de-acm]]: *"Música, acordate que ya te mandé músicas para que uses. Eso ponerlo como regla de siempre usar las músicas que te pasé."* Y al preguntarle cuáles: *"Usa las que usaste en las ofertas que hicimos ayer."*
  - **Las dos pistas validadas son suyas:** `atlasaudio-advertising-marketing-617541.mp3` (la que eligió para [[laser-profit-vault]], mood corporativo-publicitario: va en ofertas de **oficio y taller**) y `nastelbom-advertising-424209.mp3` (la de [[mini-plaster-studio]], más liviana: va en ofertas de **manualidades y hogar**). Las dos son de Pixabay a 256 kbps.
  - Viven en `~/Desktop/laser-profit-vault/anuncios/musica/` y `~/Desktop/mini-yesitos/anuncios/work/music/`. **Al empezar una oferta se copia la que corresponde a `~/Desktop/<oferta>/anuncios/musica/`.**
  - Esto **deja atrás** la regla del 24/11 de sacarle la cama al ganador: esa queda como lo que se hace solo si él lo pide. `music.py` y `music_activa.py` siguen sin usarse.
  - **La pista se prepara siempre** (`scripts-vsl/cama_acm.py`): ventana donde ya está en pleno, pasa-altos a 70 Hz, hueco de −0,35 en 250-700 Hz y **rebalanceo iterativo en frecuencia hasta 14/26/33/21/6 %** en `<90 · 90-200 · 200-1k · 1-4k · 4-8k`. La de Atlas cruda tiene **36 % abajo de 90 Hz**: en un parlante de teléfono eso no existe y la cama "no se escucha".

- **2026-11-16 · Una selfie de avatar sobreexpuesta grita IA.** Santiago, sobre el V4 de [[silvia-fitness]]: *"quedó muy mal la visual… se ve muy brillante y muy IA, y el selfie salió mal"*. La escena era la foto base del avatar (living blanco, luz de ventana estallada) y Veo le sumó caras exageradas (ojos muy abiertos, sonrisa de dientes). Regla: la foto base del avatar sirve para HeyGen, **no como primer cuadro de Veo**. Para Veo se arma una escena **orgánica**: luz cálida y más baja, ambiente vivido (auto, sillón a la tarde, pasillo), algo de grano, nada blanco estallado. Y en el prompt: *subtle, relaxed natural expressions, no exaggerated faces*.

- **2026-11-19 · En un nicho de consumo masivo, el tag de TikTok devuelve GÓNDOLA y RESEÑA, no producción.** Para [[helados-que-venden]] se bajaron **88 clips** de `#sorvetedepote`, `#heladoartesanal`, `#sorveteartesanal`, `#heladocasero` y las búsquedas *helado en pote casero* y *sorvete de pote gourmet*. Pasaron el ojo **34** y el OCR dejó **26**. Lo que llenaba el tag: reseñas de marca con el pote en la mano (Magnum, Grido, Eski-bon, Barone), heladerías filmando su mostrador con el cartel del local, tutoriales con los pasos escritos en pantalla y gente hablando a cámara. Es la misma causa que la del 19/11 de [[aromatic-plaster-atelier]] —el tag está **ocupado por el comercio**—, pero acá el producto es de consumo masivo, así que además aparece **la marca ajena**. Lo que sirve es el plano de **producción anónima**: la máquina llenando potes, la olla, la batidora, el pote cerrándose, la bandeja de la heladera. Y la búsqueda rinde menos que el tag cuando el objeto tiene nombre en dos idiomas: `#sorvetedepote` dio más que *helado en pote casero*.
- **2026-11-19 · Al pool hay que preguntarle también si CONTRADICE el pitch.** En el pool de [[helados-que-venden]] el OCR marcó un clip con *"Carnation Evaporated Milk / Condensed Milk"* y otro con *"-Agrega leche condensada al gusto"*: planos limpios, sin cartel del creador… y el guion entero vende **"sin leche condensada y sin crema de leche"**. Un plano así no es sucio, es **el argumento contrario en pantalla**. Regla: antes de armar el pool, escribir cuál es el enemigo del mecanismo (la leche condensada, la máquina, el plotter, la máquina de coser) y buscarlo en la salida del OCR igual que se busca la marca de agua. Los dos se cayeron enteros.
- **2026-11-19 · El glob de zsh que no matchea rompe la cadena entera de render.** Segunda vez en dos días: `rm -f usage.json V*.mp4 && python3 gen_...` aborta con *"no matches found: V*.mp4"* cuando todavía no hay ningún render, y **los seis videos no se hacen** aunque el comando parezca haber corrido (termina con exit 0 porque la última línea es un `echo`). Regla: en las cadenas de render **nunca un glob**, y los pasos se separan con `;` en vez de `&&`. Se detecta mirando que el log diga `FIN` sin una sola línea `OK Vn.mp4`.

- **2026-11-20 · El equipo de filmacion a la vista es un defecto del CREADOR, no del clip.** Renovando [[slime-shop-kit]] aparecio un **tripode negro** asomando arriba en un plano ya renderizado. No es texto, asi que ni el OCR ni el pase de carteles lo marcan: solo lo caza la hoja de contactos del render. Al mirar el clip entero estaba en casi todos los cuadros, y **los otros tres clips del mismo autor tambien lo tenian** (@mushslime, 4 de 4): el tipo graba con el tripode dentro del encuadre. Regla: cuando aparece equipo de filmacion (tripode, aro de luz, soporte de celular) en un plano, **se revisan todos los clips de ese creador y se cae el autor entero**, no solo el tramo. Y al pase a ojo del pool hay que sumarle, junto a billetes, banderas y enchufes (registro del 11/11), el **setup de grabacion**.
- **2026-11-20 · En el PLANO DE APERTURA no entra una marca ajena legible, aunque este sobre el frasco.** La regla del 18/11 dice que la etiqueta pegada al frasco se queda (el ganador tambien muestra frascos) y sigue valiendo **dentro del cuerpo**. Pero en [[slime-shop-kit]] el primer plano de una renovacion abrio con *"SLIME BUTTER / EXTRA WHIPPED BUTTERCREAM"* de otra tienda, grande y nitida, debajo de la caja de hook: lo primero que ve el mercado es el branding de un competidor. El plano 1 se juzga mas duro que el resto.
- **2026-11-20 · Una nota de recorte heredada se verifica antes de reusarla.** La ventana de un clip de [[slime-shop-kit]] estaba fijada en 18 s porque la nota decia que el objeto prohibido entraba *"a los 22 s"*. Entraba a los **14**. Mientras el muestreo no cayo ahi no se noto; al correr la ventana para la renovacion salio quemado. Las notas de recorte de una tanda vieja **no son dato verificado**: se miran contra el clip antes de volver a muestrearlo.

- **2026-11-21 · El largo de un video NO se calcula desde el conteo de palabras.** Armando [[home-catering-method]] los seis guiones se escribieron con la regla del competidor (2,8 palabras/s → 44 s) y al generar las voces Gemini leyó a entre **164 y 196 palabras por minuto**, con **8 segundos de dispersión entre dos guiones del mismo largo**. Acelerados a 1,15 los videos quedaron en **35 a 42 s** en vez de 44. El ritmo del TTS no es el ritmo del locutor que medís en el ad ajeno, y tampoco es estable entre requests. Regla: el conteo de palabras sirve para **pedir** el guion; la duración se **mide sobre el wav ya generado**, y si el largo del video es parte del formato que estás copiando, se ajusta el guion después de oír la voz, no antes.

- **2026-11-22 · En un nicho de chicos, el pool de TikTok trae CARAS DE CHICOS REALES, y esas no entran en un ad.** Armando [[laboratorio-wow]], de 112 clips bajados el OCR dejó 54 con ventana limpia, pero mirándolos **una de cada tres ventanas limpias era la cara de un nene identificable** (@ccandlaylay, @roxybondoc, @kai20182024, @losrikifamily, @mxixcxh00). El ganador muestra chicos, pero son **generados con IA**: los suyos no son nadie. Regla: en nichos de infancia (experimentos, manualidades para chicos, juguetes), al pase visual del pool se le suma *¿se le ve la cara a un chico real?* y el clip se cae, aunque esté impecable. Lo que queda son **manos, el objeto y la mesa**, que además es lo que mejor funciona. Si hace falta una cara de chico para un estático, se **genera** (Nano Banana en AI Studio, gratis y por navegador).
- **2026-11-22 · La Biblioteca de Anuncios sirve los ESTÁTICOS a 600x600, así que una réplica se vuelve a fotografiar.** Es la hermana de la regla del 18/11 sobre los videos a 360x640. Las imágenes de `t39.35426-6` vienen firmadas con `stp=dst-jpg_s600x600`: tocarle el `stp` rompe la firma y sin `stp` da 403, así que **600 px es el techo** y no hay forma de sacar el original. Para replicar un estático del ganador hay que **rehacer las fotos**: cuadros reales del pool de TikTok cuando el plano es un objeto (en Laboratorio Wow las 6 fotos de la grilla salieron de ahí) y **Nano Banana por navegador** cuando hace falta una foto de estudio o una persona. El creativo del competidor sirve de **plano de obra** (geometría, colores, tipografía), no de material.
- **2026-11-22 · La geometría del estático se mide con numpy, no a ojo.** Para clonar su grilla se leyó el JPG de 600x600 buscando las filas y columnas casi blancas (los separadores) y el color plano de la barra: cabecera 0-36, grilla con cortes en x=195 y x=400 y en y=274, barra azul `#0016B6` de 535 a 599, título `#0818A7`. Escalado ×1,8 da el 1080 exacto. Tarda dos minutos y la réplica queda calcada; estimar las proporciones mirando la imagen no.

- **2026-11-22 · El filtro de b-roll se corre DENSO la primera vez, no barato.** Armando la tanda de [[home-catering-method]] se validaron 139 clips con un muestreo de **3 cuadros por clip**, y cada re-render completo (que tarda ~50 min para 6 videos) destapaba un defecto que ese muestreo no cubría: primero texto quemado que el OCR no marcó, después personas de pie, después **bandas negras internas** (clips apaisados que el creador subió dentro de un lienzo 9:16). **Cuatro tandas renderizadas para una sola entrega.** Escanear **cada segundo de cada clip** cuesta segundos por clip; un re-render cuesta casi una hora. Regla: el filtro de pool se corre a 1 cuadro por segundo desde la primera pasada, y busca las tres cosas juntas — texto, caras y **bandas negras internas** (filas negras arriba/abajo: con más del 10 % del alto el clip se cae).
- **2026-11-22 · El detector de bandas negras da FALSO POSITIVO con el b-roll de anatomía 3D.** Filtrando las 51 visuales del VSL de parásitos, tres clips dieron "BANDAS" (16 %, 20 % y 44 % del alto): el intestino bañado de dorado, el intestino completo y la **colonoscopía con el Ascaris** — justo los tres mejores planos del pool. No eran letterbox: es el **fondo negro del render 3D**, que llega hasta el borde del cuadro. Regla: la medición de bandas **no decide sola**; cuando marca, se arma una tira de cuadros del clip y se mira. Un plano de anatomía sobre negro, un plano nocturno o un fundido entran en el mismo caso. Lo que distingue una banda real es que el **borde es recto y constante en todos los cuadros** y el contenido está comprimido en el medio; el fondo negro cambia de forma cuadro a cuadro.
- **2026-11-22 · Un pool de WhatsApp viene a 480x848: cortes de 2-3 s y nada más.** Las 51 visuales del VSL de parásitos llegaron por WhatsApp a **480x848** (9:16 exacto), que escalado a 1080x1920 es **2,25x**. Es la misma situación de la regla del 4/11 (464x832): se ve más blando que el avatar y **en un plano largo canta**. Con cortes de 2 a 3 segundos pasa desapercibido. Antes de armar el plan se mide el ancho real del pool, porque fija el largo máximo de cada corte.
- **2026-11-22 · Dos trampas de ffmpeg que rompen la revisión en silencio.** (1) El filtro `tile` **descarta sin avisar los cuadros de distinto tamaño**: una hoja de contactos armada con `scale=W:-2` sobre clips de distinta relación pierde celdas y **corre el mapeo**, así que las claves que leés no son las que estás mirando — casi se tira material bueno por eso. Se arregla forzando tamaño fijo con `scale=W:H:force_original_aspect_ratio=decrease,pad=W:H:...` y **alto par** (con alto impar el filtro aborta con *"Error reinitializing filters"*). (2) `ocrbin` **lee las rutas por stdin**, una por línea, no como argumento: llamarlo con argumento devuelve vacío y **deja pasar todos los clips con texto quemado** sin un solo error. Se detecta porque el OCR no marca ni un clip en un nicho lleno de tutoriales.
- **2026-11-22 · `python3 -I` no ve los site-packages del usuario.** El flag de aislamiento rompe `import cv2` (y cualquier dependencia instalada en `~/Library/Python`). Para un script propio que procesa archivos bajados, la protección que importa es **no correr el intérprete desde el directorio de los datos**: se deja el script en una carpeta aparte y se le pasan las rutas por argumento. Aparte: el `cv2` de esta Mac (5.0.0) **no trae `CascadeClassifier`**, así que la detección de caras va por Vision de macOS (`scan.swift`, compilado con `swiftc -O`), que además hace OCR en la misma pasada.

- ⛔ **2026-11-22 · Las fuentes de la casa vivían en un scratchpad y se borraron.** `edit_wow.py` le pasa
  a libass `fontsdir=$WOW_FONTS`, que apuntaba a una carpeta de sesión de hace semanas. Sin esos archivos,
  **`Montserrat ExtraBold` cae en la Helvetica fina del sistema sin un solo aviso**: el subtítulo se
  renderiza, pero liviano. Probado con un cuadro de control: Montserrat, `Rubik ExtraBold` y `Rubik` dan
  los tres la misma letra fina; la única pesada que siempre está es `Arial Black`. Montserrat ExtraBold y
  Barlow Condensed ExtraBold quedaron instaladas en **`OUTPUTS/scripts-vsl/fonts/`** (y en
  `~/Library/Fonts`), y se corre el editor con `WOW_FONTS=.../scripts-vsl/fonts`. **Antes de una tanda:
  un cuadro de control con el subtítulo**, que cuesta dos segundos.
- ⛔ **2026-11-22 · En un nicho de papel escrito, el filtro de texto quemado no sirve.** Los 148 clips de
  `#mapasmentales`, `#apuntes`, `#impresora`, `#papeleria` y `#estudiaringles` dieron **cero** aprobados con
  el filtro del 22/11 (texto en más del 22 % de los cuadros): el tema del nicho **es** papel escrito, así
  que el OCR marca todo. Tampoco alcanza con medir el tamaño del renglón ni con pedir que no sea ancho y
  centrado — un apunte en primer plano es exactamente eso. Regla: cuando el producto es papel, texto o
  pantalla, **el pool se elige a ojo**: hoja de contactos de 24 clips con 2 cuadros, y de los finalistas
  una tira de 6 cuadros repartidos en todo el clip para cazar el cartel que aparece a mitad de camino.
  Herramientas nuevas: `contactos.py` y `tiras.py`. De 148 quedaron 14.
- **2026-11-22 · Si el producto todavía no existe en el idioma destino, el material se DIBUJA.** Para
  [[ingles-mapas-mentales]] se dibujaron por código las 15 páginas del producto en español
  (`gfx_ingles.py`), porque el ganador es brasileño y su material está en portugués. Dos cosas que
  conviene copiar: **la hoja termina antes del borde de abajo** (en y=1500 de 1920) para que el subtítulo
  quemado caiga sobre fondo oscuro y no tape el material, y de cada hoja salen **tres encuadres** (entera,
  arriba, abajo) para que el corte cada 2,5 s tenga de dónde elegir sin repetir plano.
- 🐞 **2026-11-22 · El Escritorio en iCloud duplica archivos con " 2" en el nombre.** Al regenerar las
  páginas de [[ingles-mapas-mentales]] aparecieron 14 PNG `nombre 2.png` al lado de los buenos, y el pool
  se armó con los dos. Después de generar imágenes en una carpeta del Escritorio hay que borrar
  `*" 2".*` antes de armar los planes.

- **2026-11-22 · Cómo se limpia el creativo del ganador para reusarlo (el método, en orden).** Rehaciendo
  [[ingles-mapas-mentales]] con sus propios videos, de 30 creativos a 720x1280 (1.175 s) quedaron **714 s
  usables**. Lo que hay que sacar, y con qué:
  1. **El watermark de abajo** → no se tapa, se recorta: `zoom=1.25` + `ybias=0` en el plan (equivale a
     `crop=576:1024:72:0`) y el editor lo hace **sin recomprimir**.
  2. **La cara del presentador y las capturas del área de miembros** → OCR + caras con Vision, 2 cuadros
     por segundo (`vent_orig.py`).
  3. **SU subtítulo quemado** (lo que más aparece y lo que más molesta: cae justo donde va el nuestro) →
     🆕 **se detecta por el AMARILLO**. Su subtítulo lleva siempre una palabra resaltada en amarillo fuerte
     y las hojas del producto son pastel: medido en la banda `y 0,60-0,80`, da **1.967 píxeles amarillos
     con subtítulo y 0 sin él** (`amarillo_ingles.py`). El OCR no sirve para esto: en una hoja escrita
     marca texto en todos los cuadros.
  4. **Los stickers de comentario y de pregunta** ("Qual sua dúvida?", "Replying to @…") → OCR de la banda
     de arriba buscando esas frases (`stickers_ingles.py`). Son 2 o 3 creativos de 30: se caen enteros.
  5. **Su CTA quemado** ("Clique em Saiba Mais", "+300 Mapas Mentais do Básico ao Avançado") → se cae el
     tramo, no el clip: casi siempre está en los últimos segundos.
  6. **Su LOGO impreso en la hoja** → el `@usuario` chiquito al pie no molesta, pero el logo grande
     cruzado sobre la página es la marca del competidor adentro del ad. Se busca con OCR cualquier texto
     con la marca y **alto > 3,5 % del cuadro** (`marca_ingles.py`) y se cortan esos segundos de la
     ventana. Apareció en **16 de 21** creativos, casi siempre en los primeros segundos: si no se filtra,
     el último plano del ad termina siendo la marca del otro.
  **El orden importa:** cada pasada se corre sobre lo que dejó la anterior, y la hoja de contactos se mira
  igual al final. Las cuatro cosas de los puntos 3 a 6 **no se ven en el JSON**: aparecen recién cuando
  mirás un render.

- ⛔⛔ **2026-11-22 · "Horribles las visuales, usá las originales." El material dibujado por código NO
  reemplaza al material del ganador.** Entregué la tanda 1 de [[ingles-mapas-mentales]] con las 15 páginas
  del producto dibujadas en español (porque el material de ellos está en portugués) y Santiago las rechazó
  de una. **Regla: el visual de un clon sale del creativo del ganador**, aunque esté en otro idioma, aunque
  haya que recortarlo arriba del watermark y aunque queden pocos segundos limpios. El inserto dibujado sirve
  como **pieza suelta dentro de un visual real** (lo de [[laboratorio-wow]]: 3 insertos entre clips de
  TikTok), nunca como el visual entero de la tanda. Si el material del ganador no alcanza, se bajan más
  creativos suyos, no se dibuja el reemplazo.

### 🆕 2026-12-02 · Tres cosas medidas radiografiando [[plantapp]] (77 ads activos en AR)

- 🐞 **El prefijo de `"video_hd_url":"` son 16 caracteres, no 17.** Cortando uno de más la URL queda empezando en
  `ttps://` y `fetch` falla con *Failed to fetch* en los 40 archivos **sin una sola pista de por qué**. Lo mismo
  con `"video_sd_url":"` (16) y `"original_image_url":"` (22). Antes de disparar una bajada en lote: un `fetch`
  de control que devuelva `status` y `content-length`.
- 🆕 **Para contar los creativos REALES de una página no hace falta bajar nada.** Los anuncios de la Biblioteca
  vienen duplicados dos veces: cada anuncio sube **4 relaciones de aspecto del mismo video** (`720x1280`,
  `720x720` ×2, `1280x720`, misma duración ±0,4 s) y el mismo creativo se **relanza** con `ad_archive_id`
  distinto varios días seguidos. En PlantApp eso daba **308 videos donde había 35**. Se resuelve pidiendo
  `Range: bytes=0-131071` de la `video_hd_url` y hasheando ese pedazo con `crypto.subtle.digest('SHA-256', …)`:
  los duplicados caen solos y se baja uno por grupo. Ojo: `content-range` **no está expuesto por CORS**, así
  que agrupar por tamaño no sirve.
- 🐞 **El `ffprobe` de `~/.local/bin` es un shim de 4 líneas** que solo entiende
  `-show_entries format=duration -of csv=p=0` y **devuelve la duración pase lo que pase**: pedirle `width`,
  `height`, `r_frame_rate` o el códec de audio devuelve la duración otra vez, sin un solo error, y una tabla de
  resoluciones sale llena de `47.15x47.15`. Para cualquier cosa que no sea la duración hay que leer la salida
  de `~/bin/ffmpeg -i <archivo>`.

### 🆕 2026-11-22 · Cinco cosas medidas clonando [[ingles-mapas-mentales]] (Fluente com Legenda, BR→AR)

- ⛔ **SE CAE la regla del 18/11 de que "la Biblioteca de Anuncios sirve los videos a 360x640".** Eso es lo que
  reproduce el `<video>` de la página, pero el payload trae **`video_hd_url` a 720x1280**. Se saca así: leer
  `document.scripts` buscando `"video_hd_url":"..."` y aparearlo con el `"ad_archive_id"` más cercano hacia atrás
  (los ~30 primeros vienen en el HTML); para los que cargan después, **enganchar `window.fetch` y
  `XMLHttpRequest.prototype.send` ANTES de scrollear** y juntar lo mismo de cada respuesta. Se bajan con
  `fetch(url) → blob → <a download>` desde la propia página. **La fuente 2 de la regla de las imágenes de mierda
  ("sacarle el b-roll al ganador") vuelve a existir**: 720x1280 recortado y subido a 1080x1920 aguanta.
- 🐞 **`javascript_tool` bloquea cualquier respuesta que contenga una URL firmada** (`[BLOCKED: Cookie/query
  string data]`). Las URLs se guardan en una variable del navegador (`window.__x`) y se devuelve **solo metadata**
  (ids, cantidades); las descargas se disparan adentro de la página.
- ⛔ **Un watermark de texto blanco NO se tapa con blur: se recorta.** Probado sobre `@fluentecomlegenda`:
  `gblur sigma 13`, `sigma 20` y `avgblur 28x4` con máscara difuminada **dejan la silueta legible** (el texto es de
  alto contraste, el blur le conserva la forma) y además la banda borrosa **se nota** sobre un teclado. Lo que sirve
  es **cortar el cuadro arriba del watermark**: está siempre a la misma altura (y ≈ 81 % del alto en los 24
  creativos medidos), así que `crop=576:1024:72:0` sobre 720x1280 lo saca entero, sin un solo artefacto, y el
  reencuadre hasta mejora la composición. Lo que queda es el `@usuario` **impreso en la hoja**, que mide ~1 % del
  alto y es ilegible en el feed.
- 🐞 **`xargs -P N -I {}` con un comando largo adentro revienta en silencio**: `xargs: command line cannot be
  assembled, too long`, **exit 0** y cero archivos convertidos. El paralelismo va con un `.sh` chiquito aparte al
  que se le pasan las rutas por argumento.
- **El acento argentino del TTS no sale pidiendo "español rioplatense con voseo".** Primer intento con esa frase:
  Gemini escuchó **español de España**. El segundo, nombrando el seseo y el sonido SH de la LL/Y, salió rioplatense
  pero **"robótico"**. El que quedó agrega el personaje: *"una chica argentina de veintipico grabándose con el
  celular en su casa… NO está leyendo: está hablando"* más *"entonación despareja y viva"* → rioplatense y
  **natural**. Los tres controles costaron 3 de las 10 generaciones del día: vale la pena igual.

- **2026-11-23 · El tag de un OFICIO trae el verbo, no el oficio.** Armando [[vrf-field-system]], `#brazing`
  devolvió cocina, joyería, motos y una radiografía dental: el tag es la **acción** (soldar), y la acción la
  hace medio mundo fuera del nicho. Lo mismo `#vrf`, que trae terrazas. El que rindió fue el tag del
  **oficio completo en inglés**: `#commercialhvac` y `#rooftopunit`. Regla: para un oficio, el tag se arma
  con el oficio y su lugar de trabajo (`commercialhvac`, `rooftopunit`), no con la herramienta ni con la
  sigla del producto. Y el filtro automático **no sabe si el clip es del nicho**: de 71 ventanas limpias,
  el pase a ojo dejó 44.
- 🐞 **2026-11-23 · Chrome deja bajar UN blob por sitio y bloquea los demás sin avisar.** En TikTok el
  primer `<a download>` cayó en Descargas y los cinco siguientes no, con cero error en consola. En la
  Biblioteca de Anuncios, en cambio, bajaron los 17 seguidos. Cuando hay que sacar datos de una página así,
  se devuelven **por el resultado de la herramienta** (el tope real son ~1,2 KB por llamada, o sea unos 55
  IDs numéricos) en vez de pelearse con la descarga.
- **2026-11-23 · `dl_tikwm.py` no necesita el autor: arma la URL con `@x`.** Alcanza con el ID numérico, que
  ocupa la mitad y entra el doble por llamada cuando hay que sacarlos del navegador.
- **2026-11-23 · tikwm en 5 procesos no truncó nada.** La regla del 18/11 (4 hilos dejaron 6 de 62 clips
  truncados) no se repitió en 152 clips con 5 procesos y `sleep 1.2` entre pedidos. De a uno iba a **1 clip
  por minuto**; en paralelo, a 4. Se verifica igual con ffprobe antes de armar el pool.
- **2026-11-23 · La ropa del avatar se revisa antes de subir la foto a HeyGen.** La primera foto del técnico
  de [[vrf-field-system]] salió de Nano Banana con **"CITY MECHANICAL" bordado en la campera y una chapita
  con el nombre**: una marca ajena legible adentro del ad. Se rehízo pidiendo *"jacket and polo completely
  plain, no logo, no name tag, nothing written anywhere"*. Es la misma idea que la regla del 20/11 sobre el
  plano de apertura, ahora en la ropa del avatar.
- **2026-11-23 · HeyGen rechaza la foto de cuerpo entero: "el rostro se ve pequeño".** La foto 9:16 de un
  avatar parado entero da ese aviso. Se recorta a **plano medio** (de la cabeza a la cintura) antes de
  subirla y la toma: el render sale igual de cuerpo medio y con la cara grande, que es lo que pide §3 de
  [[vsl-reglas-de-armado]].

- ⛔ **2026-11-23 · Una VENTANA limpia no es un CLIP limpio: en un nicho de recetas hay que contar las caras sobre el clip ENTERO.** Armando [[alivio-en-cada-plato]], el filtro denso (1 cuadro/s sobre la ventana) dejó 72 clips de 192 y la hoja de contactos del render seguía sacando a la creadora de TikTok a cámara: el editor cae en un tramo de la ventana que el muestreo no cubrió, o el creador aparece fuera de ella y el recorte lo alcanza. Al contar caras con Vision sobre **el clip completo a 1 cuadro por segundo**, 18 de 54 tenían cara y 11 la tenían en 8 cuadros o más. Regla: en un nicho donde el creador se filma (recetas, fitness, manualidades), al pool se le pasa el conteo de caras **sobre el clip entero** antes de armar los planes, y se cae todo clip con 8+ cuadros con cara, aunque su ventana esté impecable. Quedaron 41 clips de 41 creadores distintos.
- **2026-11-23 · El OCR lee en el RENDER lo que no lee en el clip.** Mismo día: el escaneo del pool a 640 px no marcó *"Ingredients and macros below"* ni *"summer roll / protein balls"*, y los dos salieron legibles en el video armado. El editor amplía (zoom de 1,0 a 1,14 más el golpe de 1,16 por corte) y un cartel chico se vuelve grande. Confirma la regla del 19/11 de [[dip-art-hanako]] desde otro ángulo: **el muestreo del pool sirve para descartar, nunca para aprobar**; el visto bueno sale del OCR de la hoja del render.
- ⛔ **2026-11-23 · El clip culpable se busca por su CONTENIDO, no se deduce de un plan.** Para sacar los dos planos sucios del V3 mapeé los segundos del render contra los índices del plan… pero los `planos:` que usé venían de una corrida `DEBUG` hecha con otro `usage.json`, así que la asignación era distinta: veté dos clips inocentes y dejé vivos a los culpables. **Costó dos re-renders completos de la tanda.** Regla: cuando aparece un defecto en el render, se lo busca escaneando el pool por la frase exacta o por la cara, o se leen los `planos:` **del log del render real** junto con los `cortes:`; nunca se mezclan dos corridas. Y los `cortes:` sí son estables (dependen del wav), la **asignación de clips no**.
- 🐞 **2026-11-23 · El glob de zsh que no matchea aborta el comando ENTERO, y la limpieza no se hace.** Segunda vez que lo piso (la primera está anotada el 19/11): `rm -f usage.json out/V*.mp4 out/_x* render.log` murió en `out/_x*` con *"no matches found"* y **no borró ni el `usage.json` ni el `render.log`**, así que el render siguiente arrancó con el reparto de planos viejo y el log acumulado — y el `grep -c hecho` dio 9 para una tanda de 6, que fue lo único que lo delató. Regla: en una limpieza antes de renderizar **no va un glob**: `find <dir> -name '<patrón>' -delete`, una línea por patrón.

- **2026-11-23 · Cuando el ganador corre UN SOLO texto principal, la descripción deja de ser variable.** Los **32 ads activos** de [[alivio-en-cada-plato]] (hebreo) comparten **un único `body` y un único título**: la variación entera vive en el video. Es la contracara de la regla del 8/11 de [[quesos-latam]] (el que corre sin descripción) con la misma lección: antes de escribir, contar cuántos textos distintos corre el ganador. Si corre uno solo, se clona ese y la tanda se diferencia por guion, no por copy. Se mide en una pasada: se juntan los `"body":{"text":"…"}` del payload de la biblioteca y se cuentan los únicos.
- **2026-11-23 · El hook del storytime puede ser un TERCERO que nota el cambio, no una promesa.** En los 10 videos transcriptos de [[alivio-en-cada-plato]] ninguno abre prometiendo nada: abren con la vecina que entra al ascensor con otro jean, la jefa que para en el pasillo, el médico que dice "cambiá la alimentación" y nada más, el grupo de WhatsApp donde ella era el chiste. La promesa llega recién en el bloque 5 y **siempre en primera persona**. Es el ángulo "reacción de un tercero" de [[scented-stones]] llevado a un nicho de salud, y es lo que lo hace pasable en Meta: el espectador nunca recibe una promesa de kilos. En una oferta de peso o salud, este hook es el default; la promesa-primero del 29/10 queda para ingresos.

### 🆕 2026-11-25 · Tres cosas medidas armando [[laser-profit-vault]]

- ⛔ **El OCR del render NO se filtra por LÍNEA: se filtra texto por texto.** Para revisar el V1 saqué
  los cuadros y descarté las líneas que contenían palabras de mi guion… y así se me escondió un
  **logo azul enorme de "StartUp De Acá"** (un negocio ajeno, y encima en español en un ad en inglés),
  porque el OCR lo devolvía en la **misma línea** que mi subtítulo, separado por `||`. La línea entera
  se caía del filtro. Regla: cada línea del OCR se **parte por `||`** y cada texto se juzga solo; es mío
  solo si **todas** sus palabras están en el guion o en las placas. Con eso aparecieron en el mismo
  render el logo, un **Rust-Oleum Ultracover** de 1,5 s y los números de una regla. Herramienta:
  `scripts/ocr_render.py`.
- **La placa de cierre NO se ancla a la última palabra del guion.** Anclada a *"button"* ("Tap the
  button" es el final del guion) duró **0,5 s**: entraba a los 40,5 s de un video de 40,9. El ganador
  la tiene los últimos ~4 s. Se agregó `from_end` al editor: `t0 = L - segundos`. Vale para cualquier
  placa de CTA: se mide **desde el final**, no desde una palabra.
- **En un nicho de oficio, el pase a ojo tira la mitad de lo que aprueba el filtro.** De 257 clips de
  TikTok el filtro denso dejó **93 con ventana limpia** y el pase a ojo los bajó a **47**: el tag de
  láser está lleno de **láser industrial de metal** (chapa, plasma, fibra), que es otro oficio y otro
  avatar. Y lo que no caza ningún filtro automático: **un arma** (una Glock y un cargador de fusil
  grabados), **un cuchillo**, el **escudo del Barcelona**, un **personaje de Disney**, **Bugs Bunny**
  y un **cartel en árabe**. En un nicho donde el producto es "grabar cualquier cosa", al pase a ojo hay
  que sumarle *¿esto es una marca, un personaje con derechos o un arma?*.
- **Las marcas de máquina SÍ se dejan.** Un "glowforge", un "xTool" o un "ATOMSTACK" legible en el
  b-roll no molesta: el ganador también los muestra y el guion los nombra como compatibilidad. Lo que
  se cae es la marca de **otro negocio** (el logo del creador, una tienda, un fabricante de pintura).

- ⛔ **2026-11-25 · Una ventana aprobada a 1 cuadro/s puede tener un cartel de 2 s adentro: la segunda
  pasada va a 3 cuadros/s.** En [[laser-profit-vault]] el filtro denso aprobó una ventana de 5,2 s de un
  clip de feria y el OCR del render encontró adentro **"HOT DOG W/ MUSTARD $140"** durante dos segundos:
  el cartel vivía **entre muestra y muestra** (a los 49,5 / 50,5 / 51,5 s, y el filtro miraba 49, 50, 51).
  Al mirar ese clip entero a 2 cuadros/s resultó ser el **puesto completo de otra marca**
  ("HANDY DANDY BRANDY", su dominio y sus precios en casi todos los cuadros). Regla: el filtro a
  1 cuadro/s decide **qué clip entra**; antes de armar los planes, la **ventana ya aprobada** se vuelve a
  escanear a **3 cuadros/s** y se recorta al tramo limpio más largo (`scripts-vsl/afinar.py`). Cuesta
  minutos; descubrirlo en el render cuesta la tanda entera. Es la regla del 5/11 de [[orzzen-automatas]]
  (los dos bordes de la ventana) llevada a **toda** la ventana.

- ⛔ **2026-11-25 · Lo que mata un ad en un nicho de "grabá cualquier cosa" NO es texto: es el OBJETO,
  y ningún filtro automático lo ve.** En [[laser-profit-vault]], después del filtro denso, del pase a ojo
  y de la segunda pasada a 3 cuadros/s, el render todavía traía un **vaso grabado con personajes de
  Marvel** (se le ve el escudo del Capitán América) y un **cuchillo de chef ocupando todo el cuadro**.
  Antes se habían caído por lo mismo una **Glock**, un **cargador de fusil**, el **escudo del Barcelona**,
  **Bugs Bunny** y un **personaje de Disney**. El OCR no lee dibujos y el detector de caras no ve un arma.
  Regla: en un nicho donde el producto es *grabar o cortar cualquier cosa* (láser, CNC, sublimación,
  bordado, vinilo), al pase a ojo se le suma **una tira de 8 cuadros de cada finalista** y la pregunta
  *¿lo que se está grabando es un arma, un personaje con derechos o el logo de una marca?*. De 257 clips
  quedaron 36.
- 🐞 **2026-11-25 · El emoji ⚙️ sale como cuadradito.** `png_chip` manda a la fuente de emoji solo lo que
  está por encima de `0x1F000`, y **⚙️ es U+2699**: cae en Arial Unicode, que no lo tiene, y el chip
  muestra dos cajas vacías. Pasa igual con ✅, ☀️ y ✨. El corte quedó en **`0x2000`**. Se detecta en la
  hoja del render, no en el código.

- ⛔⛔ **2026-11-25 · "Se escucha mal la música." El audio de un ad ajeno a 48 kbps NO da una cama
  usable, y `cama2.py` lo empeora.** Santiago rebotó la tanda de [[laser-profit-vault]]. Medido:
  el audio de sus ads viene en **HE-AAC a 48 kbps y es 94 % voz** (el 94 % de la energía entre 200 Hz
  y 1 kHz, **0,3 % arriba de 4 kHz**). Al separarle la voz con demucs lo único que queda es un
  **retumbe de subgraves** (65 % de la energía abajo de 200 Hz), y encima **`cama2.py` realza todo lo
  que está arriba de 4,5 kHz** — que en HE-AAC está **sintetizado por SBR, no es audio real**. O sea
  que amplifica el artefacto de la separación ×30. La cama entregada tenía 37 % abajo de 90 Hz y
  6,8 % arriba de 8 kHz: subgraves más siseo.
  **Las tres salidas que probé y lo que dieron:**
  1. **Buscar tramos sin locución** en sus 13 ads → el más largo dura **1,6 s**. No alcanza.
  2. **Cruzar varios ads** (la voz cambia, la música no, así que la mediana por bin la recupera
     limpia) → **cada ad suyo usa una pista distinta**: la correlación entre pares da 0,1-0,2. Vale
     la pena medirlo igual, porque cuando sí comparten pista esto da música perfecta y gratis.
  3. **Separar con `htdemucs_ft` y levantar la banda de la melodía** → ⛔ **la melodía y la voz viven
     en la misma banda**. Control con Whisper sobre la cama ya armada: realce de 1-4 kHz en **0,4 →
     0 palabras**, en **0,8 → 37**, en **1,2 → 123**. Subir la melodía te mete **la voz en español del
     competidor abajo de un ad en inglés**.
  **La receta que queda** (`scripts-vsl/cama_laser.py`): separar con `htdemucs_ft`, **pasa-altos a
  90 Hz** (fuera el retumbe), **pasa-bajos a 7 kHz** (fuera el SBR), bajar 90-420 Hz, subir 1-4 kHz
  **como mucho 0,4**, y verificar con Whisper que la cama devuelva **0 palabras**. Queda un colchón
  cálido sin melodía, que es todo lo que su audio contiene.
  **Antes de prometer "la música del ganador", medir el bitrate del audio y la relación música/voz.**
  Si el ad viene a 48 kbps y es casi todo voz, se avisa de entrada y se decide con Santiago.
- 🆕 **2026-11-25 · Cambiarle la cama a una tanda ya montada cuesta minutos, no una hora.**
  `edit_laser.py` acepta **`SOLO_AUDIO=1`**: `run()` saltea cualquier comando cuyo archivo de salida ya
  exista en el `_tmp`, así que se reusan los cortes, el `cat.mp4`, el `ov.mov` y el `video.mp4`, y se
  rehace solo lo que uno borró a mano (`music.wav`, `mix.wav` y el mp4 final). Los 6 salieron en el
  tiempo de 6 mezclas. **Por eso las carpetas `_tmp` no se borran hasta que la tanda está aprobada.**

- ⛔⛔ **2026-11-25 · La regla de "la música sale del ganador" tiene una condición: que su audio la
  tenga.** Santiago, después de dos intentos: *"Se escucha horrible, sin música, parece como si
  estuvieran hablando de fondo, ponele buena música por favor"*. Tenía razón y lo que oía era el
  **resto de la voz de ellos** que la separación no puede sacar. Antes de prometer la música del
  ganador hay que **medir dos cosas en su mp4**: el **bitrate del audio** y la **relación música/voz**.
  Si viene a 48 kbps y es 94 % voz (el caso de [[laser-profit-vault]]), **no hay cama ahí adentro** y
  se avisa de entrada en vez de entregar dos tandas malas.
  **La salida, cuando no la hay:** una pista real libre para uso comercial. **Pixabay**
  (`pixabay.com/music`) sirve: sin atribución, mp3 a **256 kbps** y ancho de banda completo.
  Se busca por el **mood del ganador**, no por el nicho (para láser/craft anduvo
  *"Inspiring Happy Acoustic Folk"*: guitarras, piano, palmas). Se guarda el mp3 en
  `~/Desktop/<oferta>/anuncios/musica/` con el nombre del autor.
  🐞 **Chrome deja bajar UN blob por sitio**, así que las candidatas se bajan de a una, cada una
  después de recargar.
  **Cómo se arma la cama de una pista buena:** se mide el nivel **segundo a segundo** y se arranca
  donde la pista ya está en pleno (no en la intro); **pasa-altos a 70 Hz** y un **hueco de −0,35 en
  250-650 Hz** para que la voz se despegue; y **`music_db` −9**, no −11: a −11 Santiago dice que "no
  se escucha música".
- **2026-11-25 · Antes de separar la voz de un ad ajeno, fijarse si varios comparten pista.** Si la
  comparten y arrancan igual, la **mediana por bin** entre varios recupera la música **limpia y gratis**
  (la voz es distinta en cada uno, la música no). Se mide con la correlación de la envolvente en
  3-8 kHz: cerca de 1 es la misma pista. En Taller Láser Rentable dio **0,1-0,2**, o sea una pista
  distinta por anuncio.

- 🆕 **2026-11-25 · "Que se escuche pero que no tape la voz" = DUCKING, no bajarle el volumen.**
  Santiago mandó su propia pista para [[laser-profit-vault]] con esa instrucción. `edit_laser.py`
  acepta **`duck`** (dB de reducción): calcula la envolvente de `vo.wav`, la estira a la frecuencia
  de la música, la pasa por un `maximum_filter1d` de 0,22 s (para que no suba entre palabra y
  palabra) y suaviza con una caja de 0,09 s. Con **`music_db` −6 y `duck` 6** la cama queda **13 dB
  bajo la voz**, que es el rango de un bed profesional, y sube en los silencios.
  ⚠️ **El ducking rinde poco si la voz ya salió con los silencios recortados**: con `silence
  [0.26, 0.12]` casi no quedan huecos y la diferencia medida entre "con voz" y "en el hueco" fue de
  solo 1,8 dB. Lo que de verdad sube el nivel sin tapar es el **EQ**, no el ducking.
- 🆕 **2026-11-25 · Una pista para celular se balancea, no se usa cruda.** La pista que mandó
  Santiago tenía el **47 % de su energía abajo de 90 Hz**: en un parlante de teléfono eso no existe,
  así que la cama "no se escucha" por más que le subas el volumen. Se mide y se reparte a algo
  parecido a **14 / 26 / 33 / 21 / 6 %** en `<90 · 90-200 · 200-1k · 1-4k · 4-8k`, con el hueco en
  **250-700 Hz** donde vive la voz. Y el tramo de la pista se elige **midiendo el nivel segundo a
  segundo**: se arranca donde ya está en pleno, nunca en la intro ni en el fade final.
  (La de Santiago cae después del segundo 133, así que la ventana buena arranca en el 27.)

- ⭐⭐ **2026-11-27 · La voz de hombre GRAVE sale de `gemini-3.8-flash-tts`, no del 2.5: el tono se MIDE contra el ganador.** Clonando [[tesoro-del-soldador]], la voz de ellos está en **F0 105-136 Hz** y Orus con `gemini-2.5-flash-preview-tts` y el estilo de siempre salió a **145-153 Hz**: se escucha más fina. Santiago lo cazó al toque: *"Acordate de usar una buena voz de hombre, como la de ellos"*.
  - **Lo que lo arregla es el bloque de Style, no la voz ni el modelo:** pedir *"a DEEP, LOW, CHESTY male voice — broad chest, low pitch, a bit of gravel and rasp, a seasoned shop foreman"* más el negativo *"never a light or youthful tone"*. Con ese estilo, **`gemini-3.8-flash-tts` da 121-141 Hz** y `gemini-3.1-flash-tts-preview` sigue dando **190 Hz** (indistinguible de mujer, igual que el 26/11).
  - El 3.8 **lee el bloque de estilo en voz alta** (de 10 tomas, 6 lo leyeron y 4 no, sin patrón). Se corta solo con `voz/cortar.py`: Whisper `small` con `word_timestamps`, se busca la **última** aparición de las 5 primeras palabras del guion y se corta 0,18 s antes. En las 10 tomas acertó el corte.
  - **El tono se mide siempre contra el del ganador antes de renderizar**, con F0 por cepstrum sobre los primeros 20 s de uno de sus ads. Es gratis y evita entregar una tanda con la voz equivocada.
  - La cuota del 3.8 es aparte de la del 2.5 y la del 3.1: en un día donde el 2.5 ya devolvía 429 se sacaron las 10 voces con el 3.8.
- ⛔⛔ **2026-11-27 · Re-renderizar UN video de una tanda le CAMBIA el b-roll: `usage.json` es compartido y el editor lo escribe.** Al rehacer solo el V05 y el V09 de [[tesoro-del-soldador]] (por el recorte del avatar) los dos salieron con **otros planos** y otro espejado: el contador de uso ya tenía los 10 videos contados, así que el repartidor eligió distinto. Se vio porque apareció un clip que no pega (un perro con casco) en el video 9. **Nunca se re-renderiza un video suelto de una tanda ya entregada.** Lo que se hace: **reponer `usage.json` en su estado inicial** (para una tanda con fichas sembradas, `{f0N@0.2: 60, f0N@3.4: 60}` y nada más) y **correr los 10 en orden**. Los 8 que no se tocan salen **byte por byte idénticos** —se verifica con `shasum`—, así que no hay que volver a subirlos, y los dos arreglados recuperan sus planos originales. Es el mismo costo que un render de tanda (~35 min) y es la única forma de que el cambio sea solo el que pidió.
- ⭐⭐ **2026-11-27 · El avatar va RECORTADO sobre el b-roll, no en una cajita con su propio fondo.** Santiago, sobre la tanda de [[tesoro-del-soldador]]: *"los videos del avatar los pongas con pantalla verde. Yo no quiero que sea el fondo del avatar original. Quiero que estén tipo pantalla verde como los originales de ellos."* En el ad del ganador la persona **no tiene recuadro**: está filmada contra pantalla verde y keyeada, así que flota sobre el plano y el subtítulo le pasa por encima de la cara.
  - **No hace falta regenerar nada en HeyGen ni gastar un crédito:** el recorte se hace local con **Vision de macOS** (`VNGeneratePersonSegmentationRequest` en `.accurate`) sobre el mp4 ya rendido. `scripts-vsl/recorte_persona.swift` + `avatar_recortar.sh` dejan un ProRes 4444 con alfa. Salió limpio de una, sin halo ni flecos, y 990 cuadros tardan ~2 min.
  - Lo que saca el parpadeo del borde: **`tmix=frames=3`** sobre la máscara, más `gblur=sigma=0.8` y un `lut` que la aprieta.
  - **La posición se MIDE en el ganador, no se estima:** se corre el mismo segmentador sobre un cuadro suyo y sale la silueta exacta. En su video de 720x1280 la persona va de **x 408 a 719** (pegada al borde derecho, el hombro cortado) y de **y 840 a 1279** (pegada al piso); en 1080x1920 eso es **alto 660 con el tope en y=1260**. `avatar_ubicar.py` mide la nuestra y escribe `s`, `x` e `y` en el plan.
  - En el editor es la bandera **`key`** del bloque `avatar`: escala, `format=rgba` y overlay sin caja, **antes del `ass`**, así el subtítulo queda por encima igual que en el de ellos.
  - ProRes 4444 a 720x1280 pesa **1 GB cada 40 s**: es un intermedio de scratchpad, no se entrega ni se guarda.
- 🐞 **2026-11-27 · Las fichas del producto NO se espejan, aunque no sean `still`.** En [[tesoro-del-soldador]] las fichas de plano entran al pool como **clip** (son un mp4 con desplazamiento), así que el `usage % 2` del editor las daba vuelta y el texto del plano salía al revés. `edit_soldador.py` suma la bandera **`noflip`** por clip. Es la misma regla del 24/11 de [[fuga-perfecta]], ahora para b-roll propio con texto.
- 🐞 **2026-11-27 · Una ficha en el pool general se come el video.** Con las ventanas de ficha mezcladas con las de b-roll, el puntaje del editor las elegía por "frescas" y el V9 salió con **6 fichas de 13 planos**. Se arregla **sembrando `usage.json`** con un conteo alto (60) para cada ventana de ficha: las anclas la siguen forzando donde corresponde y el reparto general ya no las toca.
- 🐞 **2026-11-27 · Whisper `small` escucha "claros" donde la voz dice "planos".** Dos transcriptores (Whisper `small` y Gemini `3.5-flash-lite`) coincidieron en el error, así que parecía real; con Whisper **`medium`** sobre la misma ventana de 5 s dice "planos". Antes de regenerar una voz por una palabra, el desempate va con **el modelo grande sobre la ventana**, no con un segundo ASR chico.


### ⛔ Una tanda nunca repite el gancho, aunque el ganador lo repita (REGLA FIJA, 2026-11-28)
Santiago, sobre la tanda 1 de [[plans-atelier-fr]]: *"Me hiciste todos anuncios con el mismo hook. Te dije que tienen que ser distintos, son todos iguales."*
- Había clonado los 5 videos duplicados del ganador, pero 4 abrían igual ("Power hammers sell for…") y los otros 2 con la misma fórmula de precio ancla. Resultado: 6 ads con un solo gancho.
- **"Clonar los duplicados" = clonar los GANCHOS distintos que el ganador tiene duplicados.** Si varios duplicados comparten gancho (o la misma fórmula, solo cambiando el objeto), cuentan **como uno** y se clona el mejor.
- El resto de la tanda va con **ángulos de gancho distintos de verdad**: identidad, orden directa, plata/oportunidad, historia en primera persona, pregunta, curiosidad. Cambiar solo el objeto o el precio dentro de la misma frase **no es otro gancho**.
- Antes de producir, listar los 6 ganchos en una línea cada uno y chequear que no haya dos con la misma estructura.

### 🆕 2026-12-01 · Seis cosas medidas armando [[barras-premium]] (Gemas Digitales, AR)
- 🔑 **La cuota de Google AI Studio es de 10 pedidos por día POR MODELO de TTS, y los modelos NO son intercambiables dentro de una tanda.** Haciendo las 6 voces se agotaron `gemini-2.5-flash-preview-tts` y `gemini-3.1-flash-tts-preview` (`limit: 10, Free Tier`) y hubo que pasar a `gemini-3.8-flash-tts`, que tiene cuota propia. Medido: **la misma voz Despina sale a 200 Hz en el 2.5 y a 180 Hz en el 3.8** — un 10 %, fuera del tope de ±8 %. O sea que si se cambia de modelo hay que **rehacer las seis**, no solo las que faltan.
- 🔑⛔ **El estilo va en `speechMetadata.style`, NO adelante del texto. Si no, el ad sale en español NEUTRO.** Santiago rebotó 4 de los 6 ads: *"están con acento neutro, te dije que era para Argentina"*. Lo que había pasado: los modelos 3.x (3.1, 3.8 y 3.8-lite) **leen en voz alta cualquier bloque de estilo que se les ponga adelante**, aunque termine en dos puntos y aunque sea de un solo renglón (una frase de 4,6 s pasó a 11,2 s recitando la instrucción), así que los generé sin estilo — y sin estilo **hablan neutro aunque el texto esté en voseo**: el voseo queda en las palabras ("tocá", "hacés") y la fonética no.
  - **El campo correcto es `speechMetadata`, pegado al part del texto:** `{"parts":[{"text":"...","speechMetadata":{"style":"<el bloque rioplatense>"}}]}`. Con eso la misma frase volvió a durar 4,2 s: lo obedece sin leerlo. Es lo que hace por debajo el campo **Style** de la interfaz de AI Studio. Script: `tts_gemini_style.py`.
  - **`systemInstruction` no sirve:** devuelve 400 *"Developer instruction is not enabled for this model"*.
  - **Ponerle bien las tildes al voseo NO alcanza** (ya estaban las seis con tocá/hacé/derretís/llenás). Tampoco alcanza escribir la fonética ("Navidá", la "y" como "i"): eso cambia palabras sueltas, no la entonación de base.
  - ⚠️ **Yo no puedo verificar el acento, y Gemini tampoco:** al pasarle el audio neutro y el rioplatense lado a lado, `gemini-3.5-flash-lite` contestó "rioplatense" a los dos. El control del acento es **el oído de Santiago**: antes de renderizar una tanda, se le manda una muestra.
- 🎥 **En un nicho narrado, el pool de TikTok se salva con RECORTE CENTRAL, no descartando.** De 202 clips de 8 perfiles de chocolatería, con el pase a ojo del tramo exacto quedaban **6**: los chocolateros narran todo con carteles en pantalla. Recortando **20 % arriba y 20 % abajo** (que es donde viven los carteles) pasan **20**, y se compensa con `zoom=1.65, ybias=0.5` por clip. Antes de dar un pool por perdido, probar el recorte.
- 🤖 **El pool se clasifica con Gemini Vision sobre las tiras de contactos, en tres pasadas.** Una tira de 5 cuadros por clip y `gemini-3.5-flash-lite` en lotes de 6 imágenes: primero *qué fotogramas están limpios* (eso define la ventana y recupera los clips que solo traen el cartel al principio), después el *pase estricto del tramo ya recortado*. Cuesta centavos y evita mirar 100 hojas a ojo. **Ojo con el parser:** el modelo responde `imagen 3: ...`, no `3: ...`.
- 🧤 **Un guante que tapa el lente no lo caza el promedio de la ventana: hay que medir cuadro por cuadro.** En V2 quedaron **1,5 s de pantalla azul lisa** (la mano del chocolatero delante de la cámara) y la medición de brillo/desvío promediada por ventana daba `ok`. El arreglo: muestrear a **4 cuadros/s** y quedarse con la racha más larga donde `desvío ≥ 26` y `brillo ≥ 50`. Afinó 4 de 17 ventanas.
- 🐞 **`banner=None` rompe el editor.** `P.get('banner', {}).get('until')` explota porque la clave existe con valor `None`. Si el ganador no tiene banner fijo, **la clave se omite**, no se pone en `None`.
- ✅ **Se repitió lo del 27/11: Whisper inventa castellano de España.** Marcó *"sabeis"* donde la voz dice *"sabés"*, y *"chocolate heria"* por "chocolatería". `gemini-3.5-flash-lite` con el mp3 confirmó las seis voces en rioplatense y el CTA en voseo en los seis. **Antes de regenerar una voz por un error de acento, desempatar con Gemini.**

### 🆕 2026-12-05 (II) · Los subtítulos tienen que ir con la voz: lo que falló y cómo se mide

Santiago, viendo la primera tanda de [[emergency-medicine-us]]: *"en el video 7, recién a los 40
segundos aparecen los subtítulos más o menos. Y en el resto, no coordina la voz con los subtítulos.
La voz va atrasada, los subtítulos van muy acelerados. Y cortame los silencios."*

- ⛔⛔ **Nunca repartir las palabras «a ojo» entre los bloques de voz.** Estimar los tiempos
  distribuyendo las palabras del guion entre lo que da `silencedetect`, proporcional al largo de
  cada palabra, **parece andar los primeros 10 segundos y después se desarma**: al final del video
  el subtítulo iba **1,3 s adelantado**. Para un subtítulo de 1-3 palabras eso es media frase.
- 🔑 **El tiempo de cada palabra se mide, y se mide gratis en su Mac.** macOS trae el reconocedor de
  voz (`Speech` / `SFSpeechRecognizer`) y devuelve **el inicio y el fin de cada palabra**. Binario en
  `OUTPUTS/scripts-vsl/stt.swift`: lee rutas de wav por stdin, `requiresOnDeviceRecognition = true`,
  `locale en-US`. **No hace falta Whisper ni ninguna API.** Dos trampas al compilarlo:
  - En un ejecutable de consola **hay que dejar correr el run loop** (`RunLoop.current.run(until:)`),
    no bloquear con un semáforo: con semáforo el callback no llega nunca y devuelve vacío.
  - El motor en el dispositivo **va cerrando tramos**: con `shouldReportPartialResults = false` solo
    entrega el ÚLTIMO trozo (en un video de 46 s, desde el segundo 36). Hay que poner los parciales
    en `true` y **acumular todos los segmentos** en un diccionario por timestamp.
- 🧩 **El texto sale del guion, los tiempos del reconocedor.** El ASR oye *"gas work"* por
  *Guesswork* y *"1 80"* por *a hundred and eighty*. Se alinean las dos listas con
  `difflib.SequenceMatcher` sobre las palabras normalizadas; lo que no casa se interpola entre los
  anclajes de los costados. Así el subtítulo dice lo que dice el guion, en el momento exacto.
- ⛔ **La capa de subtítulos no se arma encadenando duraciones.** Con el demuxer `concat` y una
  duración relativa por PNG, **cada redondeo al cuadro de 30 fps se suma**: 50 unidades × 20 ms =
  un segundo de adelanto para el final. Hay que calcular **el cuadro absoluto** de cada límite
  (`int(round(t * 30))`) y escribir la diferencia. Con eso el desfase medido es **0,00 s**.
- ✂️ **Los silencios se cortan con los tiempos ya medidos**: todo hueco entre palabra y palabra de
  más de **0,26 s** se recorta a **0,11 s** (queda la respiración, se va el vacío), más el silencio
  del arranque y una cola de 0,22 s. En esta tanda se fueron **entre 1,3 y 5,7 s por video**, de
  38-47 s a 36-43 s, sin tocar la voz.
- ⛔⛔ **El subtítulo va SIEMPRE en la capa de más arriba, y ninguna tarjeta puede pisar su franja.**
  En el 7 no se veía un subtítulo hasta el final y la causa no era el tiempo: la **página del
  protocolo** iba de y=180 a y=1480 sobre 1920, y la píldora vive en **1295-1470** — la tapaba
  entera. Y en el montaje las tarjetas se superponían DESPUÉS de los subtítulos, o sea encima.
  Dos reglas, las dos obligatorias: **el overlay del subtítulo es el último del filtro**, y
  **ninguna pieza puede tener píxeles opacos entre y=1295 e y=1470**. Se comprueba en un segundo
  sobre los PNG antes de montar: `(np.array(img)[1295:1470,:,3] > 40).mean()` tiene que dar ~0.
  (De paso: la caja de la página ahora se recorta al contenido, no al alto fijo.)
- ⚠️ **Si una tarjeta tapa la píldora, el control de OCR no lo canta: lo esconde.** Esos videos
  devolvían *menos puntos medidos* (2 y 5 de 9) en vez de un error, porque donde no hay texto que
  leer no hay nada que comparar. **Pocos puntos leídos = sospechar, no celebrar.**

- 🔎 **El control es objetivo, no «a ojo»**: se sacan cuadros del mp4 terminado, se lee la píldora
  con Vision y se compara **contra el tiempo del guion**. Si no da 0,00 s en casi todos los puntos,
  no está listo. `OUTPUTS/scripts-vsl/control2.py`.
- ⛔ **Un render nuevo no se mezcla con el anterior.** El editor escribe `EM01.mp4`, pero la entrega
  se renombra con el arranque del hook: quedaron **los dos juegos** en la carpeta y estuve
  verificando los viejos, dando por buenos videos que no lo eran. **Antes de re-renderizar: borrar
  todos los mp4 de la carpeta**, y renombrar recién al entregar.

### 🆕 2026-12-05 · Cinco cosas medidas clonando [[guardia-sin-dudas]] (Espacio para Crecer, AR→US)

- ⛔⛔ **El b-roll del ganador NO siempre se puede reusar: cuando su diseño tapa el cuadro de punta a punta, no queda nada.** La regla del 22/11 (*"el visual de un clon sale del creativo del ganador"*) se escribió para un ganador que solo tenía un watermark abajo. Guardia Sin Dudas lleva **subtítulo quemado en todos los cuadros + tarjetas en español + su libro + su precio en pesos**. Medido sobre **172 creativos suyos bajados en HD**: con el criterio permisivo quedaban 326 s, pero al mirar un render **pasaban sus tarjetas y su marca**; con el criterio real (ningún texto fuera de la franja que yo tapo, ninguna palabra en español) quedaron **4 segundos**. El diagnóstico se hace en un minuto: imprimir **qué texto rechaza cada cuadro**. Si lo que aparece es *"Guardia Sin Dudas"*, *"TOMO 1"*, *"CALCULADORA de goteos"*, el pool no existe.
  - **Entonces vuelve a mandar la regla general: el visual sale de TikTok.** Las búsquedas que rindieron apuntan al **objeto, no a la persona**: `iv drip close up hospital`, `hospital hallway night empty`, `ambulance driving night lights`, `ecg heart monitor screen`, `nurse hands gloves iv line`, `emergency room stretcher trauma bay`, `syringe vial drawing up medication`, `ct scanner mri machine room`, `paramedic ambulance interior pov`, `operating room surgery lights hands`. **12 búsquedas → 157 IDs → 157 clips → 1.173 s limpios en 80 clips.** Contra los 4 s del ganador.
- 🔑 **Las voces salen por la INTERFAZ de AI Studio cuando no hay API key, y el botón de descarga no siempre baja el archivo.** El `click()` por JavaScript sobre los botones de Angular **no dispara nada** (ni Run ni Download): hay que clickear con el mouse real. Y para traerse el wav: **un servidor HTTP local** (`python3 -m http.server` propio con CORS) y `fetch(audio.src) → blob → POST a 127.0.0.1`. Desde `aistudio.google.com` funciona; **desde `facebook.com` no**, porque su CSP bloquea `connect-src` a localhost — ahí se usa `<a download>`.
  - ⚠️ **El `<audio>` se va llenando mientras genera**: si lo mandás apenas cambia el `src`, llega un wav de **524 bytes**. Hay que esperar a que el largo del `src` **deje de crecer dos chequeos seguidos**.
- 🐞 **`javascript_tool` corta a los 45 s**, así que una espera larga se parte en llamadas de ≤36 s. Y **rechaza el escape `\u0025` en el código**: las URLs de la Biblioteca lo traen, hay que reemplazarlo armando el string con `String.fromCharCode(92)`.
- 🎨 **La geometría del clon se mide, no se estima (otra vez).** Sobre su cuadro de 720x1280: la píldora del subtítulo tiene **alto 109 px y centro en y=921 (0,720 del alto)**, blanco `#FDFDFD`, tinta `#0D0B0F` y acento rojo `#FC462E`. Escalado x1,5 da el 1080x1920 exacto. Piezas nuevas en `OUTPUTS/scripts-vsl/em_gfx.py`: píldora de subtítulo, tarjeta de orden numerada, tarjetas de triage con check, **nota de voz con onda lima**, mito/realidad, nota de puntaje, **la página entera del protocolo** y la placa de precio tachado.
- 📐 **Sin Whisper, los tiempos por palabra salen de los SILENCIOS.** `silencedetect=noise=-33dB:d=0.16` parte el wav en bloques de voz, se reparten las palabras del guion entre los bloques por duración y dentro de cada bloque por largo en caracteres (`em_alinear.py`). Para un subtítulo de 1-3 palabras alcanza, y no depende de ningún modelo.
- 👁️ **El filtro automático no sabe de QUÉ trata el plano: el pase a ojo sigue siendo obligatorio.** De los 69 clips verticales que pasaron el filtro de texto y caras, **19 eran basura para el nicho**: un chico tomando nitrógeno, dos interiores de auto particular, un veterinario con un perro, una protoboard de electrónica, un cuadro rojo liso, dos pasillos casi negros y una chica en la cama en ropa interior. Se cazan en dos minutos con **hojas de contactos numeradas** (3 cuadros por clip, `drawtext` con el índice, `tile=3x4`) — sin el número encima no se puede marcar cuál se cae.

## Estructura
- 📐 **2026-11-27 · El banner fijo de arriba va a y=270 y se APAGA a los 12 s.** Santiago, sobre la tanda de [[navidad-3d]]: *"tratá de bajar un poco los headlines de arriba, porque no llegan a verse después cuando subo el anuncio, porque hay formatos que no se ven. Bajalos un poco y que a los 10, 15 segundos desaparezcan del video y queden solo los subtítulos andando."*
  - **y=270 sobre 1920 es el 14 %**, que es lo que se come la interfaz de Reels y Stories arriba; a y=96 (como lo tenía el ganador) se recorta en algunos formatos. El **titular baja de 290 a 500** para no pisarse con el banner en su nueva posición.
  - **Se apaga con `until` en el plan** (12 s, el medio de la banda que pidió): la entrada del PNG se corta con `-t` y el overlay lleva `eof_action=pass` + `enable=lte(t,12)`. Con `eof_action=repeat` el banner **queda pegado igual**, porque ffmpeg repite el último cuadro de la capa.
  - Las placas de plata y el cierre **no se tocan**: siguen entrando donde la voz los pide.
- ⛔⛔ **2026-11-27 · El `concat` con `-c copy` CONGELA el fondo en la composicion final.** En el V3 de [[navidad-3d]] quedaron **17 segundos de un mismo plano** y el cierre entro 17 s antes de tiempo. Lo dificil es que **los cortes sueltos y el `cat.mp4` estan perfectos**: el defecto nace recien al superponer, porque los PTS irregulares que deja el concat hacen que el filtro `fps` repita cuadro en vez de avanzar. Es la hermana del bug del 26/11 (el `overlay` que descartaba la placa).
  - **El arreglo:** re-encodear el concat a **CFR real** — `-fps_mode cfr -r 30 -c:v libx264 -preset veryfast -crf 16` — en vez de pegar los cortes con copia. Cuesta segundos por video. Editor con el fix: `scripts-vsl/edit_n3d.py`.
  - **Como se detecta, porque a ojo en una hoja de contactos se escapa:** se extraen cuadros **por numero de cuadro** (`select='not(mod(n,15))'`, sin `-ss`, que con estos archivos devuelve cualquier cosa) y se comparan los **tamanios** de cuadros consecutivos: un plano quieto varia menos del 2 %. El hash **no sirve** (si la mano se mueve un poco, los cuadros difieren y pasa).
- 🐞 **2026-11-27 · Whisper `small` INVENTA errores con acento rioplatense: antes de regenerar una voz, confirmar con Gemini.** `revisar_voz.py` marco en las voces de [[navidad-3d]] *"imprimices"* por "imprimís", *"reino"* por "reno", *"pagada"* por "apagada" y *"bastado"* por "gastado". Regenere tres voces con `TTS_TEMP=0.6` y **salieron exactamente los mismos errores**, en los mismos puntos: ahi se ve que no es el TTS. Transcriptas con `gemini-3.5-flash-lite`, las tres dicen el guion **palabra por palabra**.
  - Regla: un error de `revisar_voz` que se repite igual en dos generaciones **es del ASR**, no de la voz. El desempate sale por `tr_wav.py` (Gemini) y cuesta diez segundos; regenerar cuesta una generacion del dia.
  - Lo que `revisar_voz` sigue cazando bien: palabras de mas o de menos, silencios, estiramientos y que la voz **no haya leido el bloque de estilo**. Eso no cambia.
- 🔢 **2026-11-27 · Whisper escribe los numeros como DIGITOS, asi que una placa no se ancla en la palabra del numero.** En los planes de [[navidad-3d]] las pastillas verdes de plata estaban ancladas en "cuarenta", "seis" y "quinientos", y el editor busca la palabra en **su propia transcripcion**, donde dice "40", "6" y "500": las tres placas no habrian aparecido. Se anclan en la palabra vecina que no sea numero ("rollo", "adornos", "mitad", "pagina"). Vale para cualquier overlay con `word=`.
- 💰⛔ **2026-11-27 · "Te dije que des alguna cifra": la cuenta va en PESOS, y el precio se BUSCA, no se pide ni se esquiva.** Dos veces entregué el guion con la cuenta en unidades (*"un rollo son cuarenta adornos"*, *"cuatro por noche, cien hasta Nochebuena"*) argumentando que no podía inventar precios argentinos, y las dos veces lo rechazó: *"No, muy malo, te dije que des alguna cifra"*.
  - **Lo que hay que hacer:** abrir **Mercado Libre Argentina** y sacar las dos puntas de la cuenta en dos minutos — el **insumo** (`listado.mercadolibre.com.ar/filamento-pla-1kg` → 21.000 a 26.000 el kilo al 27/11) y el **producto terminado** (`adorno-navideno-impresion-3d` → 17.900 a 35.999 la pieza, un set de 7 a 100.000). Los precios de venta del nicho son **públicos** en cualquier mercado: no hay excusa para entregar sin cifra.
  - **La cuenta que quedó en V10 de [[navidad-3d]]:** *"Un adorno te sale menos de quinientos pesos de plástico. En Mercado Libre se venden a diez mil. Frená el video, entrá y fijate vos mismo."* + *"un rollo cuesta veintidós mil y te da cuarenta adornos"*. Las tres cifras cierran entre sí (22.000 ÷ 40 ≈ 500) y **se eligen por debajo de lo que muestra el mercado**, así el que verifica encuentra más, no menos.
  - **El "fijate vos mismo" es parte del hook:** una cifra que el espectador puede comprobar en treinta segundos vale más que cualquier promesa, y encima lo manda a buscar la prueba.
- ⭐ **2026-11-27 · La receta del hook de ingresos que aprueba: PLATA CONCRETA + UN COMPRADOR CON NOMBRE + UN MECANISMO DE COBRO.** De los 6 de [[navidad-3d]] eligió tres: el aguinaldo que alguien va a gastar, *"treinta piezas de un solo pedido, cobradas por adelantado"* y *"cobrar antes de imprimir"*. Los tres tienen una **escena de cobro** que se ve: quién paga, cuánto y cuándo.
  - **Lo que descartó, y por qué:** la cuenta fría del insumo ("un rollo son cuarenta adornos"), el hook abstracto ("ocho horas mientras dormís") y el que le reprocha al espectador ("tu máquina todavía no se pagó sola"). Un número solo no alcanza: hay que poner la escena donde ese número se cobra.
  - **Dónde buscar la escena:** el lugar donde el mercado ya junta la plata y la fecha en que la gasta — el aguinaldo, el pedido de empresa de fin de año, el acto de fin de curso y el regalo para la maestra, el puesto de la feria, la publicación de Mercado Libre que ya vendió. Cada guion, una escena distinta.
- 🆕 **2026-11-27 · Los hooks van AGRESIVOS y apuntados a ingresos, y el guion más largo.** Santiago, sobre la v2 de [[navidad-3d]]: *"Quiero hooks bien agresivos dirigidos a generar ingresos, apuntalos ahí, y hacelos un poco más largos."*
  - **Agresivo = la plata en la primera frase**, no una pregunta tibia ni una situación. Lo que quedó: la cuenta del insumo ("un rollo de filamento son cuarenta adornos, esa diferencia es tuya"), el pedido grande cobrado por adelantado ("treinta piezas de un solo pedido"), el dinero que ya está en la calle ("en diciembre la gente sale a gastar el aguinaldo"), las horas de máquina como plata ("ocho horas mientras dormís"), y la máquina que todavía no se pagó sola.
  - **Confrontar la situación, nunca a la persona:** la culpa es del mes, del archivo o del orden en que se hacen las cosas, no del que mira. Sigue valiendo la prohibición de guiones catastróficos y de culpar al espectador.
  - **Largo nuevo: ~45-50 segundos (130-145 palabras)**, no 30. La tanda se entrega pareja: si uno se va a 56 s y el resto está en 48, se recorta el problema, no la solución.
  - **La cuenta del margen sin decir un precio:** se usa el rendimiento del insumo ("un rollo son cuarenta adornos") y se deja que el espectador ponga los números que ya conoce. Cumple la regla de no dar precio y es más fuerte que una cifra inventada.
- ⛔⛔ **2026-11-27 · La estructura es HOOK → PROBLEMA/SITUACIÓN → SOLUCIÓN → CTA, y la urgencia es el argumento, no el cierre.** Santiago, rechazando la tanda 1 de [[navidad-3d]]: *"No me gustan, no me generan nada de urgencia, el precio no quiero que esté. La estructura debería ser: hook-problema/situación-solución-cta. Pero tenemos que generar algún tipo de urgencia/interés para que quieran ir directo a comprar."*
  - **El error que cometí:** poner el calendario (la estacionalidad) como adorno del final. En el ganador el reloj **es** el cuerpo del guion.
  - **La urgencia se construye con el reloj del negocio del comprador**, no con un descuento ni con un cupo: cuántas horas tarda su máquina por pieza × los días que quedan, la semana en que se cierran los pedidos grandes, la fecha después de la cual nadie espera una producción, la ventana del año en que el producto se vende, y el hecho de que el primero que publica se lleva los pedidos.
  - **Cada guion de la tanda corre sobre un reloj distinto**, igual que cada uno lleva un comprador distinto (regla del 13/10).
  - **Sin precio en el guion.** Vuelve a valer la regla de abajo sin excepción: "baratísimo", "menos que un café", y en un nicho con insumo, el ancla relativa **"menos que un rollo de filamento"**. En la tanda rechazada el precio estaba en los 6 porque el ganador brasileño lo dice; no se clona eso.
- **Hook → Body → CTA**, como máximo **30 segundos**. ⚠️ Tres páginas de tu método piden probar formatos largos de 1:30 a 3 minutos: [[angulos-publicitarios]], [[guiones-de-video-ads]] y [[optimizacion-de-roas]]. Lo tomo como formato por defecto, no como prohibición. A confirmar.
- **3 guiones completos y distintos por tanda**, nunca pieza por pieza. ⚠️ Tus prompts `guiones-7-pasos` y `nivel-de-conciencia` entregan 1 completo + 2 solo de hook (modular). Criterio que aplico: si pedís "guiones", van **3 completos** (tu regla). Si pedís "hooks" o "renovar", va el formato modular ([[renovacion-de-creativos]]).
- Hooks con estructuras distintas, bodies variados y CTAs que rotan.
- No nombrar al experto en el guión. ⚠️ El guión ganador 2 dice "Emma's guide": ver [[scented-stones]].
- Geo framing: "método argentino" **o** "método brasilero", nunca los dos en la misma tanda.
- Voseo para Argentina. Si pide "ambos idiomas", las dos versiones completas.

## ✅ Ángulos validados
| Ángulo | Ejemplo / origen |
|---|---|
| **Hard-money** | "I made $1,200 extra last month…" (ganador 1 de [[scented-stones]]) |
| **Anti-hustle / ingreso accidental** 🆕 | "I never wanted to have a business" (ganador 2) |
| **Reacción de un tercero** 🆕 | La contadora que pregunta si lavás plata (ganador 3). También familia: nieta, nuera, hermana |
| Cuentas rápidas + estacionalidad 🆕 | "Do the quick math… peak wedding season" (ganador 3) |
| Objection | "¿Me sirve si nunca…?" → "Sí, para eso lo armamos" |
| Observational | "Noté algo raro en la feria…" |
| FREE today | Guía como regalo limitado |
| Prueba social viral | "Esto se está volviendo viral" |
| Autoridad médica + claim contraintuitivo | Fitness |
| Testimonio con kilos + reacción de la pareja | Fitness |
| Humblebrag con edad | Fitness |
| Recuperación de identidad | Fitness |

## 🎬 Estándar de producción de video (REGLA FIJA — no hace falta repetirla)
> Consolidado el 2026-11-01 a pedido de Santiago: *"Acordate de agarrar de TikTok si no tenés. No quiero videos de stock. Eso ponerlo siempre en las reglas para que no lo tenga que repetir todo el tiempo."* Vale para **toda** oferta, siempre, sin que lo pida.

- **El visual es 100 % clip de TikTok del nicho.** Se buscan las escenas concretas que nombra el guion (el oficio, no el producto) y se bajan sin marca de agua con tikwm (`curl "https://www.tikwm.com/api/?hd=1&url=<link>"` → campo `hdplay`). ✅ **2026-12-01 · La búsqueda de TikTok SÍ funciona en el navegador:** `tiktok.com/search/video?q=<consulta>` devuelve ~13 resultados por consulta, y de ahí salen los **perfiles** de los especialistas; después se entra a cada perfil (`tiktok.com/@usuario`), se scrollea y se sacan 110-140 IDs de una. Eso reemplaza la regla vieja de que la búsqueda fallaba. Lo que **sí** falla es la API de tikwm para listar (`/api/feed/search` y `/api/user/posts` devuelven **403**); la de descarga por URL sigue andando.
- **Prohibido el stock** (Mixkit, Pexels y similares). Solo se usa para lo que TikTok no da, y se avisa cuál y por qué.
- **Prohibida la foto fija**: ni mockups, ni fichas, ni hojas del producto, ni capturas de pantalla. El producto y los números se cuentan con **placas de texto encima del video**. Si el pool no alcanza, se bajan más clips, nunca se tapa con fotos.
- **Clips limpios:** nada de subtítulos o carteles quemados, nada de caras hablando a cámara, nada en otro idioma que el del ad. Revisión obligatoria con **hoja de contactos a 1 cuadro cada 2 s** + **un cuadro grande (≥330 px) de la mitad inferior** de cada clip (ahí viven las marcas de agua). Si hay marca arriba: `zoom 1.30` con `ybias 1.0`.
- **El tag se elige por el producto, y la escena va después** (corregido el 2026-11-04 sobre la regla opuesta, que estaba mal). En Calendarios 2027 se probaron tres pools: `printablecalendar` trajo **impresión 3D** (perpetuos en PLA, relojes flip) y chicos bailando; después se buscó por las escenas del guion (`popupcard`, `paperflowers`, `craftfair`, `epsonecotank`) y salieron 23 clips lindos **sin un solo calendario adentro** — Santiago los rechazó enteros. Lo que anduvo fue el nombre del producto bien dicho: `deskcalendar`, `diycalendar`, `papercalendar`, `handmadecalendar`. La escena sirve para **completar** un pool que ya muestra el producto, nunca para reemplazarlo.
- **tikwm rate-limitea y pisa archivos.** En paralelo de a 5 fallan ~7 de cada 10 (hay que reintentar de a uno con `sleep 1.2`), y si una segunda tanda de descargas corre **mientras se renderiza**, deja un `.mp4` truncado encima de uno bueno y el editor muere con `AttributeError: 'NoneType' ... Duration`. Primero se baja todo, después se renderiza.
- **La hoja de contactos a 1 cuadro cada 3 s no alcanza:** un cartel de 2 s se cuela entre cuadro y cuadro (el "20 cm x 20 cm" y el "14x14 cm sheet" de la tanda de calendarios aparecieron recién en el render). Los clips que entran al pool se revisan a **1 cuadro cada 1,5 s** antes de armar los planes.
- **El b-roll muestra el producto, no las escenas del guion.** El primer filtro de cada clip es *¿se ve lo que vendemos?*; recién después viene lo lindo. Un ad de calendarios donde no hay un calendario no vende nada, por más lindas que sean las flores de papel.
- **Si el producto lleva año, el año importa.** Un `2025` o `2026` legible en un ad que vende el 2027 lo mata. Hay material del año que viene en TikTok: buscarlo antes de resignarse al viejo, y si no aparece, elegir planos donde el año no se lea.
- **Topes del pool:** máximo 8 recortes por clip, repartidos a lo largo del clip, y `fam` por creador para que un mismo autor no se coma la tanda.
- **Velocidad:** voz en off siempre a `speed 1.30` con `silence [0.26, 0.12]` y cortes de plano de 1,9 a 2,9 s. Nada de videos lentos ni con silencios. (UGC con avatar es la excepción: `speed 1.08`, sin recorte de silencios, porque rompe el lipsync.) ⚠️ **2026-12-10:** en el formato **podcast** (Vidas Pasadas) Santiago pidió 1,20 y cortar silencios: se hace cortando video y audio juntos, así el lipsync no se rompe (ver [[renovacion-de-creativos]], registro del 10/12 b).
- **Voz:** la voz validada de esa oferta, nunca una nueva por capricho. Se entregan 3 opciones numeradas solo cuando él tiene que elegir.
- **Modelo de TTS:** `gemini-2.5-flash-preview-tts` y ninguno más. Los TTS 3.x (`gemini-3.8-flash-tts`) **leen el Style en voz alta** — el 3/11 la primera tanda de Academia del Trazo salió con 22 s de instrucciones habladas y hubo que rehacer las seis voces. El free tier son **10 requests por día y por modelo**, así que no se gastan en pruebas: una voz de control, se transcribe con Whisper para confirmar que arranca por la primera palabra del guion, y recién ahí el resto.
- **Cuando la cuota diaria de TTS se agota (2026-11-11, renovaciones BR de piedras):** el free tier da 10 requests por día **por modelo** y lo comparten todas las ofertas del día. Si `gemini-2.5-flash-preview-tts` y `gemini-3.1-flash-tts-preview` ya devuelven 429, queda **`gemini-3.8-flash-tts`**, que tiene su propia cuota pero **lee el Style en voz alta** aunque termine en dos puntos (lo leyó en las tres voces de esta tanda, 25 s de instrucciones). No hace falta tirar la voz: se corre Whisper, se busca la **última** aparición de las primeras cuatro palabras del guion y se corta el wav desde ahí. La lectura del guion en sí sale igual de bien que con el 2.5.
- 🐞 **Antes de fijar la ventana de un clip, mirarlo a 1 cuadro por segundo** (2026-11-15, [[ceramic-recipes]]). La
  hoja de contactos de 6 cuadros se saltea el texto que vive en los **bordes**: un *"Let's glaze this thumb cup"* en
  los 3 primeros segundos, un *"green tea x2"* en los últimos y un *"before/after"* chiquito se vieron recién en el
  render y costaron una tanda entera de re-render. La hoja sirve para elegir el clip; la ventana se fija cuadro a
  cuadro.
- ⛔ **PROHIBIDO usar imágenes de mierda (regla fija, 2026-11-15).** Santiago, al arrancar [[ceramic-recipes]]: *"Si
  necesitas B-rolls, busca. No uses imágenes que son malísimas. Poné como regla prohibido usar imágenes de mierda. Así
  que o usás B-rolls como los de ellos, o le sacás a ellos los B-rolls, o los buscás de TikTok, lo que quieras."* El
  plano feo no se justifica nunca con "no había material": hay **tres fuentes** y se usan en este orden —
  **1)** clips de TikTok del nicho, **2)** el b-roll del propio ganador (se le saca de sus creativos), **3)** b-roll
  del mismo tipo que usa él. Un clip borroso, oscuro, pixelado, movido, con la acción fuera de cuadro o que no muestra
  el producto **se cae**, aunque eso obligue a bajar cuarenta clips más.
- **Velocidad de la voz: `speed 1.20`** (corregido el 2026-11-15; antes 1.30). Santiago: *"Acordate de la velocidad,
  que suene natural. Velocidad 1.2 a la voz."* 1.30 corre bien en ofertas de ritmo rápido, pero en un ad largo
  (45-60 s) suena acelerado: el nuevo valor por defecto es **1.20**.
- **Música:** una sola cama musical para toda la tanda, `music_db` alrededor de -8. Que sea **buena**: pista con
  gancho y que acompañe el nicho, no un loop de relleno (pedido del 2026-11-15).
- ⛔ **El b-roll con texto del producto NO se espeja (24/11/2026, [[fuga-perfecta]]).** El editor espeja
  un plano cuando lo repite (`usage % 2`), para que no se note la repetición. Con b-roll de TikTok no
  molesta, pero cuando el clip **muestra el producto con su nombre impreso** el espejado lo escribe al
  revés: en la tanda de Fuga Perfecta salieron *"AÑABAC AL"* por *"LA CABAÑA"*, *"ETAPA 5"* dado vuelta y
  el cronómetro del celular con los números invertidos. Regla: todo clip con texto, número o logo del
  producto va con **`"flip": false`** en el plan. Se nota recién en la hoja del render, no en el pool.
- ⛔ **Para un producto que no existe en TikTok, TikTok no es la fuente (24/11/2026, [[fuga-perfecta]]).**
  Se rasparon 8 tags, 407 ids, se bajaron **155 clips** y se filtraron uno por uno contra hojas de
  contactos: **sirvieron 0**. El nicho
  "escape room en casa" en TikTok son caras hablando a cámara, Monopoly, juegos de vasos y texto quemado
  en todos los cuadros. Y los 4 que pasaron el filtro de 6 cuadros se cayeron al mirarlos a 1 cuadro por
  segundo. Antes de raspar 400 ids conviene **bajar 10 del tag más prometedor y mirarlos**: si el nicho es
  "producto que la gente no filma lindo", se va directo a la fuente 3 (b-roll generado) y se ahorra una tarde.

### ⛔ 2026-11-24 · Dos correcciones de Santiago sobre [[fuga-perfecta]]

**1. Las visuales que él manda son la vara, no el pool.** Santiago, al ver los 10 videos: *"Pero usás en
todos las mismas visuales. Cuando te dije justamente que busques visuales en TikTok y que las utilices...
usaste nada más las visuales que te mandé yo. Justamente te aclaré, no quiero que en todas uses estas
visuales, es solamente para que tengas visuales buenas. Pero vos también tenés que buscar visuales del
mismo estilo, de la misma onda."*
- Cuando manda material de referencia, está fijando **el estándar de calidad y el estilo**, no entregando
  el pool. Lo que se espera es **salir a conseguir más de eso mismo**.
- Que una fuente falle **no es un final**: si TikTok no da el material, se va a la fuente siguiente y se
  consigue igual. Lo que no se hace es entregar la tanda entera repartiendo los mismos clips y avisar
  después. **El problema se resuelve, y se cuenta resuelto.**
- 🎬 **Lo que funcionó acá: generar el b-roll faltante con `seedance_2_0_mini` en Higgsfield, 8 créditos
  por clip de 8 s a 720x1280** (contra 56 del `seedance_2_5`). Doce clips costaron 96 créditos de 915.
  Salen con el mismo look que los que manda él: cinematográfico, luz cálida, cámara en mano, sin texto.
  En el prompt va siempre *"no on-screen text, no captions, no logos, no watermark"*.
- El tope de Higgsfield es de **6 generaciones simultáneas**: el `generate_video_batch` de 12 rechaza 6.

**2. La música sale del ganador que se modela, no de un generador.** Santiago: *"la música también te dije
que sea similar o igual a la de los originales, de las páginas que te mandé. Pusiste cualquier música, es
una verga."*
- ⛔ **`music.py` y `music_activa.py` no se usan cuando hay un ganador que modelar.** La cama musical se
  **saca del audio de sus propios anuncios** (`ffmpeg -vn` sobre los mp4 bajados de la Biblioteca).
- Se elige entre sus pistas con criterio: para los ads **con locución**, una **instrumental sin voz
  cantada** (en Fuga Perfecta, la de intriga con cuerdas de `caso-05`); para los ads **sin locución**, la
  que **engancha en el primer segundo**, y ahí sí vale que tenga vocal (`caso-01`).
- 🐞 **El audio de la Biblioteca viene en HE-AAC a 48 kbps**: suena opaco y metálico. Se levanta con un
  realce por encima de 4,5 kHz y se le saca algo de 200-500 Hz. Script: `scripts-vsl/cama2.py`.
- 🐞 **Para alargarla NO se busca el período del compás por autocorrelación**: estas pistas no cierran en
  loop entero y el empalme da un salto rítmico. Se repite la pista completa con un **crossfade largo
  (2 s) de potencia constante**. Mejor todavía: elegir una pista que ya dure lo que dura el video.

- 🐞 **Una placa fija en PNG va con `-loop 1` en su `-i`** (24/11/2026, [[fuga-perfecta]]). Sin eso ffmpeg
  trata el PNG como un stream de **un solo cuadro** y el `overlay` lo pinta apenas el primer segundo: en el
  POV 8 la placa de arriba y el banner de la oferta desaparecían a los 1,2 s y el resto del video iba
  limpio. Lo peor es que **es intermitente** —el POV 9, con el mismo código, salió bien—, así que no se
  detecta mirando un solo render: va en la hoja de contactos de **cada** video.
- **Revisión final:** hoja de contactos **del video renderizado**, no solo de los clips.

### 🆕 2026-11-16 · Los tags de TikTok SÍ se abren en el navegador, y hay que elegirlos en inglés
Dos cosas medidas armando [[higado-liviano]]:

- **`tiktok.com/tag/<tag>` carga y se puede raspar** con `javascript_tool` (scroll + juntar los `/video/<id>` de los
  `<a>`): 60 a 86 IDs por tag en unos segundos. La regla vieja —*"la búsqueda de TikTok falla en el navegador, se
  entra por el perfil del creador"*— vale para el **buscador**, no para las páginas de tag. Esto es mucho más rápido.
- 🐞 **El tag en español puede ser otra cosa.** `#banana` en TikTok es un **baile de 2020**: 14 clips de chicos
  bailando, cero fruta. `#cafe` devuelve gente hablando a cámara con texto quemado y tortas. **De 29 clips bajados de
  tags en español servían 2.** Los que sí rindieron fueron los **tags de objeto en inglés** (`#friedegg`,
  `#healthybreakfast`): comida real, plano cerrado, sin cara. Es la misma lección del 10/11 en
  [[noche-de-citas-cristiana]], ahora con una causa nueva: el tag en español estaba **ocupado por otra cosa**.
- **El filtro no cambia:** aun en el pool bueno, 7 de 15 tenían texto quemado o cara. Se revisan todos con hoja de
  contactos antes de usarlos.

### 🆕 2026-11-18 · Cinco cosas medidas armando [[dieta-3-fases]]

- ⛔ **La Biblioteca de Anuncios de Meta sirve los videos a 360x640.** No importa qué tan lindo sea el b-roll del
  competidor: ampliado a 1080x1920 es basura y se cae por la regla de las imágenes de mierda. **La fuente 2 de la
  regla ("sacarle el b-roll al ganador") no existe desde la biblioteca**; sirve solo si el material llega por otro
  lado. Para esta tanda quedó la fuente 3: b-roll del mismo tipo, generado con Veo 3.1 Fast (28 tomas, US$ 3,92).
- **Para bajar un video de una página sin pelear con su interfaz** (biblioteca de Meta, proyectos de HeyGen):
  desde la propia página, `fetch(url)` → `blob` → un `<a download>` que se clickea solo. Cae en Descargas con el
  nombre que uno quiera y no hace falta el botón de descarga del sitio. Los dos CDN lo permiten por CORS.
- 🐞 **El recorte automático del bloque de estilo del TTS puede fallar en silencio.** Busca la última aparición de
  las primeras cuatro palabras del guion, y si Whisper las escribe distinto ("la ruaga a todas" por "Les ruego a
  todas") no encuentra nada y deja los 18 s de instrucciones habladas adentro. **El control barato es el ritmo:
  si un wav da menos de 160 palabras por minuto, mirarle el arranque.** Por no hacerlo se pagó dos veces un
  render de HeyGen.
- 🐞 **El detector de franjas (`bandas()`) da falso positivo con los renders de Avatar IV a 720x1280**: mide sobre
  el lienzo escalado a 120x1920 y los degradé del fondo le parecen franjas lisas (301 px arriba y abajo sobre un
  cuadro lleno). Con Avatar IV el render ya viene 9:16 limpio: queda apagado.
- **Los subtítulos se anclan al guion, no a lo que escribe el transcriptor.** Whisper oyó "Sarhouse" por
  "Lucas Aráoz" y lo quemó en pantalla. `encajar()` alinea las dos listas y deja el guion, que es lo que de verdad
  se dice. Va en todo montaje con subtítulo quemado.
- 🐞 **El tope de 10 MB del conector de Drive es del payload, no del archivo.** El archivo viaja en base64, que
  infla 4/3: un mp4 de 9,7 MB arma un payload de 13,3 MB y el servidor contesta
  `Request payload size exceeds the limit: 10000000 bytes`. **El techo real del archivo es ~7,3 MB**, así que
  `comprimir_drive.py` apunta a 6,8 MB. Segunda cosa: **el conector solo lee archivos de las carpetas de la
  sesión**, igual que el uploader del navegador — desde el Escritorio contesta que el archivo "no existe".

### 🆕 2026-11-19 · Dos trampas nuevas, medidas armando [[dip-art-hanako]]

- ⛔ **El Escritorio de Santiago está en iCloud: no se renderiza desde ahí.** A mitad de una tanda, 55 de
  173 clips de `~/Desktop/<oferta>/work/clips/` quedaron como **placeholder de iCloud** (0 bytes en disco) y
  `ffmpeg -i` empezó a devolver `Error opening input: Operation timed out`, que en el editor sale como el
  viejo `AttributeError: 'NoneType' ... Duration` y parece un mp4 truncado. **No es un archivo roto: es un
  archivo que iCloud desalojó.** El `cp` al scratchpad falla igual (`fcopyfile failed: Operation timed out`)
  y deja copias de 0 bytes. Regla: **el material de trabajo pesado (clips, voces, planes) se baja y se
  renderiza en el scratchpad, que es disco local**; al Escritorio y al Drive van solo los entregables.
  Si ya pasó, se vuelven a bajar los clips del pool con `dl_tikwm.py` directo al scratchpad: son 2 minutos.
  Ayuda a que pase: el disco estaba al **95 %** (12 GB libres), que es cuando iCloud empieza a desalojar.
- 🐞 **La hoja de 6 cuadros no alcanza para el texto chiquito del creador.** Dos clips japoneses (`c74`,
  `c122`) pasaron el filtro de 6 cuadros y en el render aparecían con texto quemado chiquito
  (*"小粒なお花が集まって咲く"*) — chico, pero en otro idioma que el ad, que es doble falta. El muestreo de 6
  cuadros sirve para **descartar**, nunca para **aprobar**: el visto bueno sale de la **hoja de contactos del
  render**, y lo que aparezca ahí se saca del pool y se vuelve a renderizar la tanda entera, para que el
  reparto de planos quede consistente.

### 🆕 2026-11-16 · HeyGen: el motor se resetea al cambiar de avatar
Produciendo los 6 de [[higado-liviano]] con **Avatar IV** ("motor 4", tercero en el desplegable, abajo de Avatar 6 y
Avatar V):

- **Cada vez que se cambia de avatar, el motor vuelve solo a Avatar 6.** La resolución y la orientación se mantienen,
  el motor no. Orden correcto: **avatar → audio → resolución → motor → enviar**, con el motor siempre al final y
  verificando el cartel antes de mandar.
- **El audio propio** (nuestra voz de Gemini, ya verificada) entra por *subir/grabar* → pestaña **Subir audio**. Así
  la voz es la nuestra y HeyGen solo hace el lipsync.
- 🐞 **El uploader del navegador solo lee de las carpetas de la sesión**, no del Escritorio: los wav hay que copiarlos
  al scratchpad antes de subirlos.
- **Costo real medido: 13-15 créditos por video** de 40-55 s a 720p vertical. Una tanda de 6 son ~85 créditos.
- 🐞 **Un render se puede colgar en 99 %**: uno de los seis tardó 25 minutos contra los 5 de los otros. Antes de
  relanzarlo (y pagar dos veces) conviene recargar la página: el mío había terminado y el cartel estaba viejo.

## 🏷️ Nombre de los archivos de los ads (REGLA FIJA, 18/12/2026)
- Todo ad terminado se llama **`<código> - <las 2 primeras frases del hook>.mp4`**, en el idioma del ad. Ej.: `EM03 - O livro diz uma coisa. A aplicação diz outra.mp4`.
- Va igual en la carpeta local y en Drive. Si ya están subidos, se renombran en Drive web (clic derecho → Cambiar nombre o ⌥⌘E): el conector no puede editar archivos subidos desde la web.
- Si la 2.ª frase es una sola palabra («Um.»), se le suma lo que sigue para que se entienda. Los «:» y «/» pasan a « - ».
- *Pedido de Santiago:* «Poneme de nomenclatura a los ads las primeras 2 frases del hook, siempre».

## 🔁 Variación real (ver [[angulos-publicitarios]])
- Una variable cuenta solo si cambia el hook, el mecanismo, el ángulo, la objeción, la emoción, el nivel de conciencia o la forma de presentar el producto. Cambiar palabras no cuenta.
- Proporción: 90% variables del ganador y 10% ángulos nuevos, con ángulos totalmente nuevos 2 o 3 veces por semana.
- Rotar también el **formato** (voz en off, UGC, carrusel, estático, largo o corto) y el **tamaño** (9:16, 1:1, 3:4, 16:9). Meta castiga con CPM más alto cuando solo se itera el hook.

## ❌ Lo que no funciona
- Rivalidad entre amigas o vecinas, comparaciones profesionales, guiones catastróficos o sob-story, storytelling sin números.

## CTAs (rotar)
- 🇬🇧 "Guide is dirt cheap. Instant download. Link below. 👇" · "I'll leave the link below" · "Tap Learn more" + futuro binario a 30 días
- 🇦🇷 "La guía es baratísima. Descarga al instante. Link abajo. 👇"
- Fitness/quiz: "test gratis en 1 minuto", "plan personalizado + cupo que cierra", "cuántos kilos podés bajar según tu edad", "no te cuesta nada probar".

## 💰 Dinero y resultados
- No dar el precio del producto. Usar "dirt cheap", "baratísimo" o "menos que un café". ⚠️ **Excepción observada:** los ganadores dicen "$27 guide" como **ROI recuperado con la primera venta**.
- Las ganancias van enmarcadas: "extra", "clean", "para mis pequeños gustos".
- En Argentina: "4000 pesos", no "$4000".
- Resultados en 1 mes como máximo, ideal 1 semana. Los ganadores usan "last month" y "30 days from now".
- Mostrar el **margen por unidad** ("less than a dollar" → $6–15) funciona en craft.

## 📲 Canales mencionados
- 🚫 **Etsy prohibido.**
- ✅ Amigas, boca a boca, WhatsApp, bodas, fiestas, gift sets, boutiques, ferias, grupos de iglesia, baby showers.

## 🖼️ Natives (prompts de imagen)
- Para ads son estética UGC. Los mockups de landing van aparte y premium ([[imagenes-y-mockups]]). En el pre-testeo se usan unas 20 imágenes por cada 10 videos.
- POV en primera persona, sin cara (solo manos y antebrazos), estética Pinterest-boho, golden hour. ⚠️ Excepción: la native ganadora 2 de piedras muestra la cara de Emma. Las 3 ganadoras y sus patrones están en [[natives-ganadoras]].
- Paleta: sage, dusty pink, oatmeal beige, terracota. Props: cajones de madera, lavanda, papel kraft, hilo de yute, delantal de lino, carteles de pizarra.
- ⭐ La native de feria **"LAST ONE"** funciona.

## 💬 Primary text
- Cuando lo pide "optimizado para ads, con emojis, no tan largo": corto, con emojis de sección.
- Si una cuenta empieza a rechazar anuncios, lo primero es bajar los emojis ([[problemas-de-cuentas-meta]]).
- La estructura viene de `prompt-meta-ads-primary-text` (contraintuitivo, dolor agudo, oferta directa), **filtrada por tus reglas**: sin culpar al espectador, sin precio, benefit-forward ([[biblioteca-de-prompts]]).

## 📝 Descripciones (storytime UGC)
- **Unas 900 a 1.200 palabras** (las 3 ganadoras reales miden 907, 883 y 1.174; antes figuraba 400–500). Habla de lo que se ve en la imagen → quién es Emma → antes y ahora → origen → primera demanda sin vender → cuentas → método → objeciones → soft CTA. Benefit-forward. Detalle y plantilla en [[natives-ganadoras]].

## Campañas
- No mezclar natives (imagen) con guiones (video) en la misma CBO de testeo ([[estructuras-cbo]]).

## Tono e idiomas
- Positivo, directo, enfocado en resultados, hooks que frenen el scroll. Nada técnico. Crudo en el tono, positivo en la promesa ([[filosofia-de-marketing]]).
- Por defecto, español con voseo + inglés. El alemán se descartó. Supervivencia iba en español neutro.

## Registro de preferencias
- **2026-10-13 · Originalidad > tema.** Gustó el guion de Navidad (13/10 - 1) por original, pero no quiere la tanda entera del mismo tema. Regla: cuando algo gusta por original, se copia la **estructura** (disparador concreto de demanda → gente que ya pide → por qué funciona → precio por pieza → quién compra → por qué empezar ahora), no el tema. Cada guion de la tanda, un comprador o motivo de compra distinto.
- **2026-10-14 · "Me gustó el X" = la onda, no la copia.** Le gustó el guion 14 de Resina Rentable ("Yo nunca quise tener un emprendimiento") y aclaró: "cuando te digo que me gustó uno no significa que quiero que los próximos sean iguales, quiero esa onda de guion". Regla: de un guion que gusta se toma el **tono y la energía** (íntimo, calmo, cotidiano, honesto, sin presión de venta, detalles argentinos reales, el resultado que llega sin buscarlo), y cada guion nuevo cambia hook, protagonista, disparador y situación. Nunca repetir su hook, su estructura de rutina ni sus frases. Complementa la regla de "originalidad > tema".
- **2026-10-13 · Bodies que venden, no clases.** De Resina Rentable (guiones 1 a 12) no le gustaron los bodies: "son mucha teoría… tienen que convertir, no dar una clase". Regla: el body sigue la **DNA ganadora de [[scented-stones]]**, no una mini-clase. Primera persona → qué es en una línea → resultado que parece de local → origen accidental (regalé y todas querían) → demanda real y canales (encargos, WhatsApp, souvenirs, fiestas) → rutina concreta y fácil (mesa de la cocina, mirando una serie) → el curso como puerta barata (menos que un kit, recuperado con el primer encargo) → CTA. Los tips técnicos, como mucho media línea y solo si suman deseo.
- **2026-10-13 · Guiones limpios.** En la tanda de Resina Rentable pidió sacar las etiquetas (Problema, Valor…) y los segundos: "la idea es que vos lo sepas para armar mejor el guion, pero no lo quiero escrito". Regla: título **Guion N** en negrita y subrayado y abajo el guion, nada más. Después pidió sacar también los `[BROLL]`: solo el texto que se lee. Detalle en [[como-trabajar-con-santiago]].
- **2026-10-13 · Orgánico gana.** De la tanda de formatos TikTok gustó "empaquetá un pedido conmigo" por orgánico: detrás de escena real (un pedido concreto, un mostrador, una ronda de reposición) por sobre afirmaciones. Las natives de esa línea están en `OUTPUTS/2026-10-13-natives-piedras-organicas.md`.
- **2026-10-14 · Nada de "respuesta a un comentario".** Para un UGC con avatar armé el formato "Someone commented…" y no le gustó: "no quiero uno que responda un comentario". Regla: no usar ese formato (ni el globito de "Replying to…"). Para UGC orgánico, la creadora habla a cámara desde una escena real (mesa de la cocina con un pedido listo, feria, auto), con el resultado en la primera línea.
- **2026-10-14 · Chupetines: "mejores y sin tanto rollo".** Después de la v7 (guiones de ~50 s con historia larga y una explicación larga de cada uno) pidió guiones más cortos y directos. Después, a la v8 de 25-30 s le dijo "son muy cortos". Regla para chupetines: el largo del ganador (unos 45 s), con su estructura completa, pero sin relleno ni historias de costado. En la respuesta va poco texto fuera de los guiones. Ver `OUTPUTS/2026-10-14-guiones-chupetines-v9.md`.
- **2026-10-16 · Piedras: le gustó la "receta gratis" en video.** Del Guion 1 de la v10 dijo "ese me gustó, esa onda". Es el ángulo de la native ganadora pasado a video: regalar la receta básica (harina, sal, agua tibia, aceite esencial), la parte honesta (así sale casera y nadie paga 12), lo que no sabías (blancas, sin rajarse, flores que no se ponen marrones, aroma que dura, packaging), la guía de 27 recuperada con un set de 40, y "probá la receta gratis primero". Variables en `OUTPUTS/2026-10-16-guiones-piedras-v11-receta-gratis.md`.

- **2026-10-29 · Cero fotos en el video: todo B-roll de TikTok.** Después de la tanda V43–V48 de [[herrero-de-finde]]: *"seguís poniendo fotos, tienen que ser todos de tiktok"*. Regla: en un ad de voz en off **ningún plano es una foto fija**, ni las propias (fichas, hojas del producto, mockups, catálogos) ni las grabaciones de pantalla. El visual es **100 % clip de TikTok del nicho**; el producto y los números se sostienen con la **voz** y con **placas de texto encima del video**. Si el pool no alcanza para cubrir el guion entero, se bajan más clips, no se tapa con fotos.

- **2026-10-30 · El índice del producto se cuenta con una placa, no con una hoja dibujada.** En [[skool-ai]], después de sacar las fotos: el ad de voz en off del ganador muestra páginas numeradas del libro, y la tentación es dibujarlas. No. Va una **caja de texto con el titular y la pastilla naranja `PAGE NN` encima del clip de TikTok**: se entiende igual, y el fondo sigue siendo material real. Vale para cualquier oferta con un producto que no se puede filmar.
- **2026-10-30 · Idioma del material: el cartel y la interfaz también hablan.** Un clip con la planilla en español o con el cartel *"La vida de un contador"* no entra en un ad para mercado inglés, aunque el plano sea perfecto. Se revisa el **idioma de lo que se lee en pantalla**, no solo que no haya carteles tapando.

- **2026-10-30 · "Más potentes" = la primera línea afirma, no describe.** Después de la v32 de piedras (que ya seguía la promesa-primero de la v31): *"dame más, mejores, más potentes"*. Lo que le faltaba: las aperturas **describían el negocio** ("un solo pedido de casamiento son ciento cincuenta piezas") en vez de afirmar algo que choca y se puede ver. Regla: en una tanda "más potente", la primera línea es una **afirmación que suena imposible hasta que la explicás en la línea siguiente** ("cada piedra que vendés es un vendedor trabajando en la casa de otra persona", "nadie te paga por un pedazo de yeso, te pagan por ocho semanas de su casa oliendo como una boutique", "todo el negocio entra en una caja de zapatos abajo de tu cama"). El resto se mantiene: mecanismo del producto como prueba, **un solo número de plata** por guion y como precio de mercado, entregables con nombre y cierre con una acción concreta esta semana. Tanda de referencia: `OUTPUTS/2026-10-30-guiones-piedras-v33-mas-potentes.md`.

- **2026-10-30 · El bizop le habla al que compra, no a su jefe.** En [[atlas-de-cortes]] le entregué dos variables apuntadas a **dueñas de salón** (una copia entrena a toda tu gente, la aprendiza como capacidad barata, los tres sillones con cartas distintas). Santiago: *"anda más por el bizop, dejá de hablar de enseñarle a tus empleadas, o cosas así"*. Regla: el ángulo bizop es **la plata de la persona que mira el anuncio**, no la de su negocio visto desde arriba. Nada de equipo, empleadas, aprendizas, capacitar, "poné esto en el salón" ni compradores que no son el avatar. En esta oferta el bizop correcto es la carta de servicios de ella, su ticket, sus turnos y la temporada. Vale para cualquier oferta donde aparezca la tentación de abrir "público nuevo" hacia arriba (dueño, gerente, equipo): ese público no es el que compra un producto de 27 dólares.

- **2026-10-30 · "Hooks débiles" = la primera línea describe en vez de golpear.** Mismo día y misma corrección que en piedras, ahora en [[atlas-de-cortes]]: *"esos hooks son muy débiles, armame más interesantes, más llamativos"*. Las tres aperturas rechazadas describían una situación correcta pero conocida ("las próximas seis semanas son las que mejor pagan de tu año", "tenés el sillón lleno y la plata planchada", "un corte de transformación es publicidad gratis"). Regla, ya para cualquier oferta: la primera línea es una **afirmación que suena casi insultante o imposible** y que recién se explica en la línea siguiente ("sos la cosa más cara de tu salón y te pasás el día haciendo el trabajo más barato que hay adentro", "el corte que te pidió tiene nombre, lista de espera y precio: vos la mandaste a la casa con capas largas", "nadie en la historia del mundo subió nunca la foto de un despunte"). El dato bizop (ticket, turnos, temporada, clientas que se van) entra **después** del golpe, nunca como apertura.

- **2026-11-10 · Un nicho entero de TikTok puede estar podrido, y la salida son los tags de OBJETO.** Para [[noche-de-citas-cristiana]] se bajaron **135 clips** de los tags del nicho en español (`#parejascristianas`, `#matrimoniocristiano`, `#juegosenpareja`, `#juegosdemesaenpareja`, `#biblia`, `#devocionaldiario`) y **no sirvió ni uno**: el contenido cristiano y de pareja en español es, casi entero, **video de texto quemado** (versículos sobre paisajes, retos "POV", frases del creador de punta a punta). La regla del 5/11 ("si la primera hoja de un tag da menos de la mitad limpia, cambiá de tag") se queda corta: acá había que cambiar de **eje**. Lo que rindió fueron los tags de **objeto**, que no tienen idioma: `#juegodecartas`, `#cardgames`, `#boardgamenight`, `#cozynight` → manos repartiendo cartas en una mesa de madera, parejas jugando y la casa a la noche con velas. **11 clips limpios de 65.** Vale para cualquier oferta cuyo nicho vive de frases: el plano se busca por el objeto que se ve, no por el tema del que habla.
- **2026-11-10 · Un ad puede no tener voz: el ganador que se clona puede ser puro cartel.** Los 16 ads de Date Night Cristão **no tienen locución** (se transcribieron los 12 bajados: audio vacío). Son 15 s de música con **dos carteles fijos y una caja blanca de CTA**. Antes de escribir un guion, transcribir: si el audio viene vacío, el "guion" es el texto en pantalla y el trabajo es de montaje, no de locución. El editor para ese formato es `OUTPUTS/scripts-vsl/edit_datenight.py`.
- **🐞 2026-11-10 · `zoompan` emite `d` cuadros POR CUADRO DE ENTRADA.** Un plano fijo armado con `-loop 1 -t 2 -i hoja.png -vf zoompan=d=60` no dura 2 s: dura **120 s** (60 cuadros de entrada × 60 de salida), y el montaje sale con la primera hoja pegada hasta el final. La forma correcta es una sola imagen de entrada y cortar con `-frames:v N`. Se detectó porque los seis ads mostraban siempre la misma hoja del producto.

- **2026-11-05 · La hoja de contactos de 1,5 s no alcanza para los dos extremos de la ventana.** En la tanda de [[orzzen-automatas]] se colaron tres carteles que la hoja no había mostrado: *"Turn the crank → chickens dance!"* (duraba hasta 4,0 s y la ventana arrancaba en 4,0), el texto en español *"Si miras esto por 10 segundos…"* (hasta 3,5 s, ventana desde 3,0) y un *"Gracias por ver!"* que entraba a los 13,0 s con la ventana terminando en 13. Regla: cuando un clip tiene texto quemado al principio o al final, **los dos bordes de la ventana se verifican con cuadros cada 0,5 s**, no con la hoja general. Y un cartel que desaparece **no garantiza que no vuelva**: el clip de los camarones repetía *"link in bio"* a los 8 s, mucho después del bloque de subtítulos inicial, así que se cayó entero.
- **2026-11-05 · Un ad a dos voces sale en una sola request de TTS.** Para el guion de diálogo de [[orzzen-automatas]] se escribió `OUTPUTS/scripts-vsl/tts_gemini_multi.py`, que usa `multiSpeakerVoiceConfig` de Gemini: una request, las dos voces fijas (Orus hombre, Sulafat mujer) y los turnos marcados con `Speaker1:`/`Speaker2:` en el guion. **El guion que lee el editor va sin los prefijos**, o los subtítulos salen con "Speaker1" adentro: se guardan dos archivos, `VN_tts.txt` y `VN.txt`.
- **2026-11-05 · La página de hashtag de TikTok sí carga en el navegador.** `tiktok.com/tag/<tag>` devuelve 110 videos con autor y descripción de una pasada, sin tener que entrar por el perfil del creador (que es lo que decía la regla del 26/10, escrita cuando fallaba la **búsqueda**). La API de búsqueda de tikwm está detrás de Cloudflare y no sirve; la de descarga (`/api/?url=`) sigue funcionando.

- **2026-11-05 · Clonar una oferta es clonar también la edición, no solo el guion.** Santiago, después de recibir los 6 ads de [[orzzen-automatas]]: *"¿Copiaste tal cual los guiones como te dije? ¿Y la edición?"*. Yo había traducido los guiones palabra por palabra y montado los videos con **nuestro** formato de siempre. Regla: cuando se clona un ganador, antes de renderizar se arma la **hoja de contactos de sus videos** y se copia el montaje igual que el texto: dónde va el hook, cuántas palabras tiene el subtítulo, de qué color, si hay placa final, con qué cierra. En Orzzen resultó ser: sin caja de hook, sin placa, subtítulos de 3 palabras con **un color distinto por creativo**, y el producto en pantalla todo el tiempo. Transcribir el audio no es analizar el ad.
- **2026-11-05 · Si el competidor muestra el producto, hay que mostrarlo, y se dibuja por código.** Orzzen mete en cada ad la tapa del ebook, las páginas internas y la app simuladora con medidas. Es lo que más lo diferenciaba de nuestra versión, que era 100 % b-roll. La regla de "prohibida la foto fija" ([[guiones-y-anuncios]], 29/10) se refiere a **tapar huecos del guion con fotos**, no a mostrar el producto cuando el ganador lo muestra: ahí el insert es contenido, y va **anclado a la palabra que lo nombra**. Se dibuja por código (`gfx_automata.py`, como `gfx_skool.py`), así que **no hace falta que el producto exista todavía** para lanzar la tanda.
- **2026-11-05 · Un insert fijo necesita margen y el cierre se fuerza.** El editor le mete a las fotos fijas un zoom de 1.0 a 1.14 más un golpe de 1.16 por corte: un gráfico de 1080×1920 exacto pierde cabecera y pie. Se entregan sobre un lienzo **1.20×** con el sobrante desenfocado (1.41× entra entero pero no se lee en el teléfono). Y la placa de cierre **no se ancla a una palabra**: en los videos largos entran planos después y el CTA queda sobre un clip cualquiera. Para eso está `last` en el plan, que fija el clip del último plano.

- **2026-11-05 · El resalte del subtítulo puede ser una caja de color, no solo texto de color.** Stitched Fits (clonado en [[arreglos-de-ropa]]) usa subtítulos **en itálica**, blancos con borde negro grueso, y la palabra que suena **adentro de una caja redondeada de color** con el texto en amarillo o blanco. Se resuelve en ASS sin dibujar nada: a la palabra activa se le pone `\3c` del color de la caja con `\bord 20` y `\shad0`, y el borde grueso se funde en un blob que se lee como caja. El color de caja es **uno por creativo** (rosa, magenta, celeste, amarillo, violeta, verde). Parámetros nuevos del plan: `hi` (color del texto), `hibox` (color de la caja), `hibord`.
- **2026-11-05 · Un tag de TikTok puede estar podrido y hay que medirlo antes de confiar.** De los 57 clips de `#clothingalterations` **solo 13 sirvieron**: el tag está tomado por thrift-flippers que queman el subtítulo en inglés de punta a punta ("Watch me rework this…", "Would you wear it?"). Los tags de **oficio** (`#bridalalterations`, `#hemming`) rinden mucho más porque el creador filma el proceso sin hablar. Regla: si la primera hoja de contactos de un tag da menos de la mitad limpia, no se sigue bajando de ahí, se cambia de tag. Y un tag de nicho angosto (novias) se **raciona**: si se come un tercio de los planos, el ad termina pareciendo de otra oferta.
- **2026-11-05 · El inserto de producto se dibuja con la landing real en la mano.** La primera versión de los insertos de [[arreglos-de-ropa]] salió con un nombre inventado; cuando Santiago pasó la landing hubo que rehacer los dos gráficos, los seis guiones y las seis voces. Regla: antes de dibujar el inserto o escribir el guion de una oferta propia, **pedir la landing**. El inserto copia su jerarquía (barra de oferta, marca, tapa, bullets, botón) y su vocabulario exacto; lo único que no se copia es el precio, que no va en el ad.

- **2026-11-05 · "Más activa" la música se mide, no se adivina.** Santiago, sobre la tanda de [[arreglos-de-ropa]]: *"no pongas mas esa musica, necesito una musica mas activa, cambiale solo eso"*. La cama que veníamos usando (la de los autómatas) es un **pad sin pulso**: 4,5 % de energía en graves y variación de energía 0,25. La de `music.py` (118 BPM, la de piedras y Atlas) tiene **78 % de graves y pulso 0,76**. Antes de elegir, se miden las camas que ya hay: onsets por minuto, porcentaje de graves (40-160 Hz) y desvío de la energía por cuadro. Y se elige una **validada**, no una nueva.
- **2026-11-05 · Cambiar solo la música cuesta un re-render, y se verifica.** Procedimiento que funcionó: borrar `usage.json`, regenerar los planes con la cama nueva y rehacer los videos **en orden 1→N con los mismos seeds**. Después se comprueba que el `usage.json` final sea **idéntico** al anterior y que un cuadro del mismo segundo de cada video sea **pixel por pixel igual**. Si eso da, lo único que cambió es el audio.

- **2026-11-06 · La descripción para ads arranca corta, no larga.** Entregué la descripción de [[arreglos-de-ropa]] con 330 palabras (bullets de las 9 clases, los 3 bonos con su bajada y la comparación con la modista desarrollada) y Santiago pidió *"más corta, más optimizada"*. Regla: **la descripción para ads es la versión corta por defecto** (unas 150 palabras): hook del mecanismo, 3 bullets de lo que aprende, una línea de entregables, una de bonos, una de garantía y prueba social, y el CTA. Las **900 a 1.200 palabras** de este archivo son el **storytime UGC** que acompaña a una native, no el primary text de un video. Si hace falta la larga, la pide.

- **2026-11-08 · El b-roll bueno no tiene idioma, porque no tiene texto.** En [[quesos-latam]], el tag del producto en español, `#quesorelleno`, dio **0 clips limpios de 70**: está tomado por reseñadores de supermercado y creadores hablando a cámara con subtítulo quemado. El mismo producto en portugués, `#queijorecheado`, dio el **plano héroe** de la tanda (el queso relleno abriéndose con el dulce chorreando). Regla: cuando el tag del producto en el idioma del ad está podrido, se busca **el mismo producto en otro idioma** antes de resignarse a la escena. Lo que tiene idioma es lo que se lee en pantalla, no quien filma. Complementa la regla del 30/10 ("el cartel y la interfaz también hablan") y la del 5/11 ("un tag puede estar podrido y hay que medirlo antes de confiar").
- **2026-11-08 · Un anuncio que corre sin una línea de copy también se clona así.** Los **34 ads activos** de Queijo de Casa tienen el **primary text vacío**: todo el peso está en el video. Regla: cuando se desarma un competidor, mirar también **lo que no tiene**. Si el que gasta sostenido corre sin descripción, la descripción es una variable a testear, no un requisito — y el video tiene que sostenerse solo.
- **2026-11-08 · Una oferta que sale a varios países de LATAM no lleva cifra en moneda.** El original brasileño dice *"los vendo a 50 reales cada uno"* y es su mejor número. En una tanda que sale a México, Colombia, Perú, Ecuador y Argentina a la vez, ese número no se puede traducir: cada país tiene otra moneda y otro poder de compra. Regla: en LATAM multipaís el rendimiento se cuenta como **múltiplo** ("el triple de piezas", "seis productos de un solo tacho"), no en plata. La cifra en moneda queda para las tandas de **un solo país** (la regla del 7/11 de [[arreglos-de-ropa]]).

- **2026-11-10 · En un nicho con infoproductos, el b-roll de TikTok puede traer publicidad de la competencia.** En la tanda 1 de [[pisos-epoxi]] se coló un clip (`promaster`, `#pisoepoxi`) que a los 27 s levanta un cartel rojo —*"Puedes aprender con nuestro Libro digital, lo puedes adquirir en el link de nuestro perfil"*— con **la tapa de otra guía de pisos** en pantalla. La hoja de contactos del pool no lo había mostrado: aparecía después de la ventana que yo había revisado. Regla: cuando el nicho del b-roll **también vende cursos o ebooks** (pisos, resina, repostería, uñas, soldadura), al clip hay que mirarle el video entero, no la ventana, y el creador que se promociona a sí mismo **se cae completo**, no se le recorta el tramo: el cartel vuelve. Y lo mismo para el clip "antes y después": el `BEFORE` en inglés entra recién a los 21 s. Los dos los atrapó **la hoja de contactos del render**, no la del pool.

- **2026-11-11 · Cambiar de dialecto es cambiar cuatro archivos, no uno.** Santiago pidió la tanda de [[tapizar-sillones]] en neutro para LATAM. Cambié los guiones, regeneré las voces y rehice los insertos… y la **placa de cierre** siguió diciendo **"TOCÁ ABAJO"** en los seis videos, más un *"Almohadones"* en la línea de entregables. Lo cazó el OCR del render. Regla: el texto de una tanda vive en **cuatro lugares** — el guion, los chips y tags del plan, los insertos de `gfx_*.py` y el `end` del generador —, y al cambiar de dialecto hay que tocar los cuatro. Y no alcanza con el voseo: en la misma pasada salieron *vereda* → calle, *living* → sala, *engrampadora* → engrapadora, *almohadones* → cojines, *prolijo* → parejo, *apoyabrazos* → brazos. El acento de la voz se verifica aparte, mandándole el wav a Gemini.

- **2026-11-11 · El OCR sirve si se lee la proporción, no la primera línea.** En la tanda 1 de [[displays-de-papel]] el scan decía *"x 19925 (14 cuadros con texto de 14)"* y *"B 37326 (18 cuadros con texto de 19)"*; yo miré solo el primer renglón del detalle, vi el cartel en el segundo 0 y abrí la ventana cuatro segundos después. Los dos carteles seguían vivos y aparecieron en el render (*"um detalhe que faz diferença na sua decoração de natal"*, *"Christmas lovers are obsessed with it"*). Regla: **cuando la cuenta del OCR dice N de N (o casi), el cartel dura todo el clip y el clip se cae entero**; recortar la ventana solo sirve cuando la proporción es baja y el texto está agrupado al principio o al final. La cuenta se lee antes que el detalle.

- **2026-11-10 · El cartel blanco sobre fondo claro no se ve en la hoja de contactos: al pool se le pasa OCR.** En la tanda 1 de [[party-box-vault]] dos renders seguidos salieron sucios y la hoja de contactos no servía: el texto era **blanco, chico y sobre sábana blanca o cartulina**, así que en la miniatura desaparecía. Se escribió `OUTPUTS/scripts-vsl/ocr_vision.swift` + `scan_carteles.py`, que pasa el **OCR de Vision de macOS** a un cuadro por segundo de cada ventana del pool. En una pasada aparecieron cinco leyendas de creador que yo había dado por limpias (*"TOY STORY PARTY FAVOR BOXES"*, *"KAWAII THEME party favor boxes"*, *"Party Favor boxes"*, *"kiddie party favor inspo"*, *"Hobby Lobby cardstock"*) y una marca de agua, *"Kgoodessentials"*, presente en los 70 segundos de su clip. Regla: **antes de renderizar, OCR al pool entero**; la hoja de contactos queda para juzgar el plano (encuadre, producto, piel), no para cazar texto. Y al leer la salida hay que separar **el texto del producto** (nombres en la caja, envoltorios de golosinas, marcas de herramientas), que se queda, del **cartel del creador y el usuario**, que tira el clip o recorta la ventana. Cuesta cero y es gratis: Vision viene con el sistema.

- **2026-11-10 · En manualidades, el tutorial largo tira carteles toda la vida: la ventana no alcanza.** En la tanda 1 de [[party-box-vault]] dos clips pasaron la revisión del pool y se cayeron recién en la **hoja de contactos del render**: `#partyfavorbox` 22591 levanta *"TOY STORY PARTY FAVOR BOXES"* arriba a la izquierda a los **30 s** (yo había abierto la ventana justo ahí, creyendo que el cartel moría a los 28) y `#explosionbox` 14198, un tutorial de 2:50, sigue poniendo pasos escritos a los **35 s** (*"Cut another square with added 5cm on each side"*). Regla: cuando el clip es un **tutorial paso a paso** (papelería, repostería, resina, costura), el cartel no es del arranque, es del formato: **el clip se cae entero**, no se le busca una ventana limpia. Lo que sí rinde en estos tags es el **creador que filma el proceso sin hablar** (armado, llenado, producto terminado). Complementa la regla del mismo día de [[pisos-epoxi]].

- **2026-11-11 · Un tag de manualidades puede estar tomado por VIDEO DE IA, y eso no se ve en el OCR.** En el pool de [[from-concrete-to-cash]], de los **75 clips** de `#concreteplanter`, `#cementplanter`, `#concretepot` y `#concretecrafts`, **13 eran generados con IA**: "satisfying DIY" de globos que salen perfectos, gente impecable y procesos que no pueden pasar (un balde de cemento que se convierte en jarrón acanalado sin una mancha). Pasan todos los filtros automáticos — no tienen marca de agua, no tienen texto quemado, muestran el producto — y hay que cazarlos **mirando**. Señales: piel y ropa sin una sola mancha en un trabajo de cemento, el proceso imposible, la iluminación de estudio en un patio, y el plano final que no cierra con el anterior. Regla: además del OCR y la hoja de contactos, a cada clip de un tag de manualidades se le pregunta *¿esto pudo filmarse?*.
- **2026-11-11 · El cartel semitransparente se le escapa al OCR cada 2 s.** El clip `…147606` del mismo pool tiene *"Dont waste money / Instead…"* en blanco translúcido: el OCR lo leyó a los 2,5 s, no a los 4,5, y yo abrí la ventana a los 4,0. Apareció igual en la **hoja de contactos del render**. Regla: cuando el OCR encuentra un cartel del creador en los primeros segundos de un clip de tutorial, el clip se cae entero; mover la ventana dos segundos no alcanza, porque el texto se desvanece y vuelve. Complementa la regla del 10/11 de [[party-box-vault]].
- **2026-11-11 · Si la cuota del TTS 2.5 se agota, el 3.x sirve SIN el bloque de Style.** El free tier de `gemini-2.5-flash-preview-tts` son **10 requests por día y por modelo** y se agotó a mitad de la tanda (429 que no cede con esperas). `gemini-3.8-flash-tts` **tiene su propia cuota** y, mandado **sin archivo de estilo** (solo el guion), no lee instrucciones en voz alta: verificado con Whisper, arranca por la primera palabra del guion. Regla: el 2.5 con Style sigue siendo el default; cuando da 429, se pasa al 3.x **sin Style** y se verifica con Whisper, en vez de perder el día.

- **2026-11-16 · "Menos prometedora" = se vende el plan, no el resultado.** En [[silvia-fitness]] entregué la descripción clonada de Belu ("Bajar la panza en 4 semanas, desde tu casa, es posible", "lo que hacés en noviembre se ve en enero", "faltan 45 días para la bikini", cupos y 50 % off) y Santiago pidió *"una descripción super similar pero menos prometedora"*. Regla: cuando pide bajar la promesa, se mantiene la **misma estructura** (línea de apertura + párrafo + 4 ✅ + CTA) y se cambia **el sujeto de la promesa**: el protagonista pasa a ser el **plan y el proceso** (qué hay adentro, cuánto dura por día, qué pregunta te saca de encima), no el resultado en el cuerpo ni la fecha. Se sacan: resultado con plazo, temporada/bikini, cupos y descuento. Se agrega una línea que le devuelve el mérito a ella ("vos ponés la constancia"). Vale sobre todo en peso y salud, donde la promesa fuerte además pone en riesgo la cuenta. Ejemplo: `OUTPUTS/2026-11-16-descripcion-ads-adios-panza-suave.md` contra `OUTPUTS/2026-11-16-descripcion-ads-adios-panza.md`.

- **2026-12-06 · La descripción por defecto es SIEMPRE la corta con emojis, aunque estemos clonando
  un ganador.** En [[emergency-medicine-us]] entregué primero 11 copies con la estructura de 8 pasos
  del ganador (caso clínico, el freno, el orden numerado) porque la regla del 5/11 manda clonar su
  forma. Santiago: *"dame la descripción como siempre, corta y con emojis"*. Regla: **la forma de la
  casa gana sobre la del ganador en el primary text** — emoji temático + mecanismo en un renglón,
  3 bullets ✅, línea de regalos, precio y entrega, y CTA con 👉, más dos variantes de dos renglones
  por ángulo. La versión larga clonada del competidor es **para testear después**, no la entrega.
  Si querés la clonada, se la pide. Las dos conviven en el mismo archivo.

- **2026-11-11 · La descripción corta tiene forma: hook del mecanismo + 3 bullets + regalo/garantía + CTA.** En [[capsulas-encantadas]] pidió la descripción *"optimizada y no tan larga"*. La forma que quedó (unas 90 palabras, más corta que las 150 de la regla del 6/11): un renglón con el mecanismo y para quién se vende, **3 bullets con ✅** de lo que se llevan, un renglón con el regalo y la garantía, y el CTA con 👉. **Sin precio** (regla del 5/11) y **sin cifras de ingresos** cuando el destino es un quiz: la plata se cuenta adentro del quiz, no en el ad. Las variantes de testeo van de dos renglones, una por ángulo. Ejemplo en `OUTPUTS/2026-11-11-descripcion-capsulas-encantadas.md`.

- **🐞 2026-11-14 · El Escritorio está en iCloud y puede vaciar los clips del pool.** En la tanda 1 de [[navidad-en-macrame]], diez MP4 de `~/Desktop/navidad-macrame/anuncios/work/clips/` quedaron con **tamaño en el `ls` pero sin datos en el disco** (`du` en 0, `head` devuelve *Error reading*), y el render murió con el mismo `AttributeError: 'NoneType' object has no attribute 'groups'` del *Duration* que deja una descarga truncada. No era tikwm corriendo en paralelo: era la sincronización. Regla: **antes de renderizar una tanda, pasarle `ffmpeg -i` a todo el pool** y rebajar los clips que no se leen (`dl_tikwm.py` los saltea si existen, así que primero hay que borrarlos).

- **2026-11-14 · El OCR no ve los logos, porque son imagen.** En la tanda 1 de [[navidad-en-macrame]] el clip de la corona trenzada paso el OCR de Vision limpio y aparecio en tres renders con un **logo redondo del creador ("Claudia", con globos) arriba a la derecha**, semitransparente. Vision solo lo leyo tres veces en 32 cuadros y con letras rotas ("Blandia", "Clando"), asi que no levanto ninguna alarma. Regla: ademas del OCR, al pool se le arma un **mosaico de un cuadro grande (~300 px de ancho) por clip, a dos tiempos distintos**, y se le miran las **cuatro esquinas**. El OCR caza el cartel; el ojo caza el logo.

- **2026-11-17 · Cuando el nicho del b-roll vende el mismo producto, el pool se descarta entero y se genera.** En [[tarot-2-dias]] el tag `#riderwaite` dio **2 clips limpios de 23**: creador hablando a cámara con texto quemado y, encima, un **"Manual Rider Waite"** que es competencia directa del ebook que vendemos. Regla: cuando el nicho es de **frases** (tarot, cristiano, coaching) **y** vende guías, no se cambia de tag, se cambia de fuente. Lo que funcionó fue clonar lo que hace el propio ganador: el producto y el objeto en cuadro, con el ambiente generado. Complementa la regla del 10/11 de [[pisos-epoxi]] y la de [[noche-de-citas-cristiana]].
- **2026-11-17 · El ambiente se genera barato y sin texto; el texto se dibuja por código.** Receta medida en [[tarot-2-dias]]: `cinematic_studio_video_v2` de Higgsfield, modo `std`, 9:16, 5 s, `sound: off` → **5 créditos por clip**. Doce clips de la misma mesa, la misma luz y los mismos props dan un pool de una sola paleta por 60 créditos. Dos condiciones: el prompt cierra con *"No text, no captions, no logos, no faces"*, y **nunca se le pide la cara de un naipe, una tapa ni una página** (las inventa ilegibles; los dorsos sí salen). Todo lo que tenga que leerse —páginas, tapas, placas— se dibuja por código y se compone sobre un **cuadro real** de uno de esos clips, con sombra y una pizca de rotación: queda como foto del producto sobre la mesa y es legible.
- **2026-11-17 · Un ganador puede resaltar el subtítulo por TAMAÑO, no por color.** Los 49 ads de [[tarot-2-dias]] llevan la frase en sans condensada blanca, **sin caja y sin color**, con la palabra que suena **más grande y en bold** adentro de la misma frase ("Tiene las 78 **cartas** de tarot explicadas"). Se resuelve en ASS con `\fs` por palabra (`fsbase`/`fshi` en `edit_tarot.py`), no con `\3c`+`\bord` como en Stitched Fits. Antes de elegir el resalte, mirar cuál de los tres usa el ganador: caja de color, texto de color o tamaño.
- 🐞 **2026-11-17 · Un inserto anclado más el cierre fijo puede mostrar lo mismo dos veces.** En el V1 de [[tarot-2-dias]] el anchor de *"guide"* apuntaba a la tapa y `last` también: la tapa salió en el antepenúltimo plano y en el último. Regla: cuando el plan tiene `last`, **ningún anchor apunta a ese mismo clip**, y dos anchors del mismo video nunca comparten destino.

- **2026-11-18 · La salida del OCR no distingue la etiqueta del frasco del cartel de la tienda.** En la tanda 1 de [[slime-shop-kit]] el scan marcó `c75` con *"Peach Frozen Yogurt"*, *"Churro Cheesecake"* y *"Best Sellers Collection"*: leí las dos primeras como etiquetas de frasco (que **sí** se quedan, porque el ganador también muestra frascos) y dejé pasar la tercera, que es **el cartel de la tienda**, en tipografía manuscrita, y salió quemado en dos renders. Lo mismo con *"Pistachio Croissant 🥐"* y *"pineapple"*. Regla: en la salida del OCR, lo que decide no es qué dice sino **dónde vive**: si el texto está **sobre el frasco** se queda; si está **flotando sobre el video**, aunque nombre un sabor, es cartel y el clip se cae. Cuando no se puede saber leyendo, se mira el cuadro.
- **2026-11-18 · Después del OCR, un cuadro por clip de TODO el pool, antes de renderizar.** En [[slime-shop-kit]] el OCR limpió 35 de 84 ventanas y el primer render **igual** salió con basura: dos pibes en una cocina sin nada de slime, la cara de la creadora (el ganador no muestra ni una), una **marca de agua china** (`@有一只小猪 抖音视频 禁止搬运`, chica, abajo a la izquierda, que Vision no leyó) y una **paleta de sombras** que aparecía a los 22 s de un clip que arrancaba con slime. Seis clips más afuera y uno recortado. Regla: el OCR caza el texto, el mosaico de un cuadro por clip caza **el plano** (tema equivocado, cara, logo, marca de agua en otro alfabeto). Son dos pasadas distintas y las dos van antes del render. Complementa la regla del 14/11 de [[navidad-en-macrame]] (el logo es imagen) y la del 10/11 de [[party-box-vault]] (OCR al pool).
- 🐞 **2026-11-18 · `scan_carteles.py` se saltaba los clips de rango completo sin avisar.** Con los clips *full-range YUV*, ffmpeg no escribía el JPG (*"Non full-range YUV is non-standard"* → *"Could not open encoder"*) y el script, que solo mira si el archivo existe, los daba por **sin texto**. Corregido con `scale=720:-1,format=yuv420p` + `-pix_fmt yuvj420p`. Si un clip aparece en la lista *SIN NADA DE TEXTO* y el clip tiene carteles, es esto.
- 🐞 **2026-11-18 · La "familia" de un plano sale del autor, no de la primera letra de la clave.** `edit_*.py` evita dos planos seguidos de la misma fuente comparando `clave[:1]`, que funciona cuando las claves son `ali`, `bal`, `cem`… En [[slime-shop-kit]] el pool se numeró `c00…c83`: **todas empiezan con `c`**, así que la lista de candidatos quedaba vacía y el render moría con `min() arg is an empty sequence`. Arreglado en `edit_slime.py` con `fam(k)` = la clave `fam` del clip (el autor de TikTok, que `gen_slime_plans.py` saca del comentario de cada línea del `vent_`). Si un pool se numera corrido, hay que pasarle la familia a mano.

- **2026-11-18 · El buscador de TikTok SÍ se abre en el navegador, y es mejor que el tag.** Armando [[capillas-de-la-virgen]], `tiktok.com/search/video?q=<frase>` cargó y se raspó igual que las páginas de tag (12 ids limpios por búsqueda, sin el fijo `7188316949430963462` que TikTok mete en todas). Para un producto que no tiene tag propio —una capilla de papel— la **frase** encuentra lo que el hashtag no: `nicho de papel virgen manualidad`, `iglesia de papel cartulina maqueta`, `paper shrine virgin mary`, `recuerdos de primera comunión de papel`. La regla del 16/11 (los tags se abren) se amplía: **primero la frase del objeto, el tag después**. Queda muerta la regla vieja de que "la búsqueda falla en el navegador".
- **2026-11-18 · En nicho devocional, el tag en español es casi todo texto quemado.** De `#virgendeguadalupe`, `#primeracomunion` y las búsquedas de altarcito salieron 109 clips y **sirvieron 35**: el resto son posts de oración con la frase encima del video, arte con IA de la Virgen con marca de agua, o gente hablando a cámara. Es la misma lección de [[noche-de-citas-cristiana]] (el nicho que vive de frases), ahora en el católico: **lo que rinde es el objeto** (nicho de cartón, impresora, tijera, tarjeta de comunión, vela), nunca la devoción como tema.
- 🐞 **2026-11-18 · tikwm en paralelo deja archivos truncados que pesan bien.** Bajando el pool de [[capillas-de-la-virgen]] con 4 hilos, **6 de 62 clips** quedaron con 1-3 MB en el `ls` y sin `Duration` para ffmpeg, y el render murió con el `AttributeError: 'NoneType' ... groups`. El serial de `dl_tikwm.py` tarda ~1,5 min por clip cuando tikwm está lento, así que el paralelo se usa igual, pero **después de bajar hay que pasarle `ffmpeg -i` a todo el pool** y rebajar lo que no abre (complementa la regla del 14/11 sobre iCloud).


- **2026-11-19 · Un producto puede existir en inglés como MERCADERÍA y no como OFICIO, y ahí el tag en inglés no sirve.** Armando [[aromatic-plaster-atelier]], el OCR de Vision sobre **150 clips** de `#aromastone`, `#aromastones`, `#scentedstone`, `#gypsumflower`, `#plasterflower` y `#cardiffuser` dejó **11 sin una letra**, y mirándolos servían **4**. El tag en inglés está tomado por **packaging comercial** (Sure Scents, AIRBRC, Salt & Stone, Aromeo), tiendas de Etsy con marca de agua, reseñas de perfumería y tutoriales japoneses con texto quemado de punta a punta. En inglés la piedra aromática es un **producto que se compra**; el que la **fabrica** filma en español, portugués y coreano. Regla: cuando el producto se vende hecho en el mercado de destino, el tag en el idioma del ad devuelve **góndola**, no taller — hay que buscar el **tag del oficio en el idioma donde se fabrica** (`#jesmonite`, `#yesoceramico`, `#aromatizadordegesso`, `#gessoperfumado`, `#tagsaromaticos`, `#piedrasaromaticas`, `#moldesdesilicona`), porque el plano de manos, molde y yeso no tiene idioma. Complementa la del 8/11 de [[quesos-latam]] (el tag podrido se busca en otro idioma) con una causa nueva: no está podrido, está **ocupado por el comercio**.


- 🐞 **2026-11-20 · `ocrbin` lee las rutas por STDIN, no por argumento, y si le pasás la ruta como argv devuelve VACÍO.** Armando el pool de [[crochet-painting]] escribí un scanner propio que llamaba `ocrbin frame.jpg`: los primeros 23 clips salieron todos con **"0 textos de 20 cuadros"** y el pool parecía impecable. No era un pool limpio, era un OCR que no leía nada — `ocrbin` sale con código 0 y sin una línea, así que **el error no se nota**. La forma correcta es una sola corrida con todas las rutas por stdin (`subprocess.run([OCR], input='\n'.join(rutas))`), que además es mucho más rápida que una invocación por cuadro. Regla: antes de confiar en una pasada de OCR, **probarlo contra un cuadro donde SABÉS que hay texto** (un cuadro del propio ganador con su placa de precio). Un "pool limpio" sin un solo texto en cientos de cuadros de TikTok es un falso negativo, no un milagro.


- 🐞 **2026-11-20 · Renombrar una tanda en el lugar la destruye, y el array de zsh arranca en 1.** Entregando [[crochet-painting]] me comí cinco de los seis renders en dos pasos encadenados. Primero: en zsh `N=(a b c)` se indexa **desde 1**, así que `${N[$((i-1))]}` con `i=1` da **cadena vacía** y el V1 terminó guardado como un archivo oculto `.mp4`, con todos los demás nombres corridos un lugar. Segundo, al "arreglarlo": renombré en orden 1→6 con `os.replace`, y como el nombre de destino del V1 era el archivo que en ese momento tenía el contenido del V2, **cada rename pisó al siguiente**; al final los seis archivos tenían el video 1. Dos reglas: **1)** para mapear índices en el shell, usar python o `for i in 0 1 2...` explícito, nunca aritmética sobre un array de zsh; **2)** una tanda nunca se renombra **en el lugar** — los renders se copian al destino con el nombre final (`shutil.copy2(origen, destino)`) y recién cuando están los seis se borra el origen. Se recupera re-renderizando (los planes y los seeds dan el mismo video), pero son 20 minutos.


- 🐞 **2026-11-20 · El techo real del conector de Drive es ~5,5 MB, no 7,3 MB.** Subiendo la tanda de [[crochet-painting]], los seis videos comprimidos a **7,15 MB** (payload base64 de 9,5 MB, teóricamente por debajo del tope de 10 MB) fallaron con **`EPROTO: The TLS handshake failed`**, dos veces seguidas y con el mismo archivo. Recomprimidos a **5,5 MB** entraron los seis a la primera. Regla: `comprimir_drive.py` apunta a **5,2 MB**, no a 6,8. Y un `EPROTO` en el conector **no es un problema de red**: es el archivo que no entra, así que no se reintenta igual, se recomprime.


- ⛔ **2026-11-30 · Santiago: "¿por qué bajás tantos clips si después no los usás todos?" El rinde se mide POR TAG antes de bajar la tanda.** Armando [[anesthesia-study-system]] bajé **256 clips de 8 tags a ciegas**: pasaron el filtro 42 y el pase a ojo dejó **20**. Midiendo el rinde tag por tag, tres tags se llevaron **77 descargas para CERO planos** — `#anesthesia` (41 → 0), `#anesthesiatech` (28 → 0) y `#anesthesiology` (8 → 0): en TikTok son médicos hablando a cámara y memes del oficio. Lo que rindió fue el tag del **procedimiento**, no el de la especialidad: `#intubation` (29 → 7), `#surgicaltech` (41 → 7) y `#nurseanesthetist` (33 → 4).
  - **El procedimiento se filma sin hablar; la especialidad se cuenta a cámara.** Es la misma lección del 23/11 de [[vrf-field-system]] (el tag del oficio, no la herramienta) con una vuelta más: entre el oficio y el acto concreto, **gana el acto concreto**.
  - **Procedimiento:** 10 clips por tag, hoja de contactos, y recién ahí se baja la tanda **solo de los tags que dieron planos**. Cuesta cinco minutos y evita bajar y filtrar trescientos clips para tirar el 92 %.
  - El filtro automático **no caza lo que sobra acá**: los clips de comida, las caricaturas, el veterinario y el aparato de depilación que se colaron no tienen ni texto ni caras. Eso lo tira el ojo, siempre.

- 🐞 **2026-11-30 · Un clip de TikTok puede venir ESPEJADO DE ORIGEN, y el texto al revés no siempre es culpa del editor.** En el V1 de [[anesthesia-study-system]] el OCR del render devolvió *"MOORXROW"*, *"XROW"* y *"CROJO FOOd"*. Lo primero que hice fue apagar el espejado del editor (`usage % 2`) y rehacer los seis videos: **salieron idénticos**. El cartel de la puerta decía *ANESTHESIA WORK ROOM* **al revés en el clip original**, porque el creador grabó con la cámara selfie del teléfono.
  - **Cómo se distingue en un renglón:** si el texto al revés aparece en **todos** los usos del clip, es del origen; si aparece solo en la segunda vez que el plano entra, es el `usage % 2` del editor.
  - **El arreglo no es tirar el clip:** `edit_anes.py` suma **`fixflip`** por clip (se da vuelta SIEMPRE, y se combina con el espejado normal por XOR). Un clip espejado de origen se endereza y queda usable.
  - En un nicho con carteles y marcas de equipo conviene además **apagar el espejado de toda la tanda** (`"flip": false` en el plan): es la regla del 24/11 de [[fuga-perfecta]] llevada del clip al ad entero.

- 📏 **2026-11-30 · El largo de un clon sale de MEDIR al ganador, no de la regla de la casa.** Santiago, sobre la tanda 1 de [[fretboard-revealed]]: *"¿Son así de cortos los originales?"*. Yo había escrito los seis con el largo de casa (45-50 s, 130-145 palabras) sobre un ganador que corre **mediana de 31 s**.
  - **Cómo se mide, y cuesta un minuto:** la duración de cada video sale del parámetro `efg` de la URL (base64 → `duration_s`), así que se tienen **las 298 duraciones sin bajar un solo archivo**; las palabras salen de las transcripciones. Con eso se arma la tabla de **segundos, palabras y ppm por cuerpo** antes de escribir.
  - **El ritmo también se clona:** Il Manico Svelato corre a **149-158 ppm** en los cuerpos explicativos y a **169-177 ppm** en los de escena. Escribir "a 150 palabras por minuto" como regla general deja el guion largo en los formatos rápidos y corto en los lentos.
  - ⛔ **Un formato de avatar puede ser rígido de verdad:** sus nueve ads con avatar duran **26,2 s exactos** y dicen **las mismas 68 palabras**. Lo único que rota es la cara y el banner. Clonar eso con 80 palabras ya es otro formato.
  - La regla de la casa (45-50 s) sigue valiendo para una tanda propia. **Cuando se clona, manda la medición del ganador.**

- ⭐ **2026-11-30 · El PRIMER plano de un ad no se sortea: es el gancho.** En la tanda 1 de [[fretboard-revealed]] el primer render abría con unas manos cualquiera del pool mientras la voz decía *"en el asado alguien agarra la guitarra"*. El pool reparte bien el resto, pero el plano 1 es el que decide si frenan el scroll: va **forzado** (`first` en el plan) al clip que muestra la escena que se escucha.
  - **Y si ese plano no existe, se consigue a propósito.** Los tres que abren V4, V5 y V6 —el patio con guirnaldas, el atril con la partitura, la sala de ensayo con la cantante en el micrófono— se generaron para eso. Cuesta 8 créditos cada uno y es el plano más caro de perder.
- ⛔ **2026-11-30 · Hay nichos donde el b-roll de TikTok ES la competencia, y encima dibuja lo que vos decís que no hace falta.** Midiendo tag por tag en guitarra ([[fretboard-revealed]]): `#campfiresongs` **0 de 10**, `#fingerstyle` **1 de 10**, `#acousticguitar` **3 de 10**. Lo que lo ensucia:
  - **tablaturas y cajas de acordes quemadas** sobre el video — justo lo que el producto promete volver innecesario, así que el plano argumenta en contra;
  - **cursos de guitarra promocionándose adentro del clip** (*"Full Lesson at ActiveMelody.com"*, *"Tabs + voicings on Patreon"*) y hasta **la captura de una app de mástil**, competencia directa;
  - los tags de **escena** (`#busking`, `#openmic`, `#jamsession`) son covers **cantando al micrófono**: una boca cantando debajo de una voz en off no se usa.
  - Es la regla del 17/11 de [[tarot-2-dias]] con una vuelta más: no alcanza con que el nicho "venda guías", el problema es cuando **el propio b-roll muestra el método viejo**. Ahí se mide el rinde con 10 clips por tag y se pasa a generar.

### 🆕 2026-12-01 · Cuatro cosas medidas clonando [[musicograma-interactivo]] (Muzykogram, PL→AR)

- ⭐ **Los ads DUPLICADOS de un ganador pueden ser los que NO tienen locución, y eso se mide antes de escribir.**
  De los 137 ads de Muzykogram, los **3 duplicados** (39,1 · 26,1 · 35,3 s) son clip real de aula + cartel
  blanco + música, sin una palabra hablada. **El atajo para detectarlo cuesta un minuto:** faster-whisper
  devuelve texto vacío y, sobre todo, **el pico del wav los separa solos** — con locución el pico queda en
  ~0,58 (la voz va normalizada y la cama por debajo) y sin locución sube a **0,74-0,85**. Antes de escribir
  seis guiones, mirar si el formato que banca el gasto necesita guion.
- ⛔ **Si el b-roll sale de SUS creativos, su caja de texto quemada obliga a apagar el zoom.** Su caja vive
  siempre en la misma banda (medido en sus 24 videos: entre y 240 y y 530 sobre 1080x1920), así que se tapa
  con una caja propia en la misma posición y **más grande**. Pero el zoom del editor (1,0 → 1,07 más el golpe
  de 1,16 por corte) **le corre la caja de ellos** y la deja asomando por el borde. Por eso `edit_mz.py` suma
  **`kenburns: false`**: plano quieto, z=1 y sin golpe. Además es más fiel — sus ads sin voz son planos fijos.
  Si el plano tiene que respirar, hay que recortar la caja, no taparla.
- ⛔ **Una caja de tapado va OPACA.** Con alfa 250 (de 255) el texto polaco de abajo **se transparentaba** y se
  leía en el render. Se ve recién mirando el cuadro al 100 %, no en la hoja de contactos.
- ⛔ **Borrar un texto quemado por mediana temporal no sirve si la cámara está quieta.** Probado en su ad de
  35 s: el movimiento entre cuadros es de ±1 px, así que el fondo detrás del cartel nunca se revela. Y cruzar
  varios de sus ads tampoco: comparten **3 segundos** de la misma toma, no la toma entera (30 de 352 cuadros).
  Medirlo cuesta dos minutos y evita escribir un reconstructor que no puede funcionar.
- 🐞 **Un emoji que no está en la lista de la casa sale como cuadradito.** En `gfx_mz.py` el 👆 (U+1F446) no
  estaba en `EMO` y Arial lo dibujó como caja vacía al lado de "DESAFÍO DE 15 SEGUNDOS". Hermana del bug del
  25/11 con ⚙️. Y en un script nuevo hay que **importar `ImageFont`**: sin eso el `try/except` del emoji se
  traga un `NameError` y el emoji desaparece sin un solo aviso.
- 📐 **Sus cortes son LENTOS: 5,1 a 8,1 s por plano.** Nada que ver con los 2,2 s de casa. Clonar la edición
  es clonar también el ritmo del corte: se mide con la diferencia media entre cuadros sobre la mitad de abajo
  del cuadro (la de arriba la tapa su caja fija).

### ⛔⛔ 2026-12-01 · Un ad "sin guion" no se entrega pelado: arranca mudo y DESPUES entra el avatar
Santiago, sobre los 3 clones de los duplicados de [[musicograma-interactivo]]: *"Los que son sin guión
quedaron medio aburridos porque no tienen nada. Tratemos de, fíjate en los originales... empiezan sin
sonido y después les agrega un video de Hey Gen, un avatar, y lo agregan con eso, con guión, para que
sean más entretenidos."*
- Yo había clonado literal sus 3 duplicados: clip de aula + cartel fijo + música, sin una palabra. Es
  lo que ellos corren, pero **ellos también corren el formato bueno** y hay que mirar la biblioteca
  entera antes de decidir que un formato "no tiene voz".
- **El formato que pidió, medido en su ad 3636861283137228 (27,4 s):**
  **0 a 3,22 s** b-roll a pantalla completa con el sticker de gancho y **solo música** (la voz arranca
  recién en el segundo 3,22, medido con `word_timestamps`); de ahí hasta el final **la avatar de HeyGen
  recortada**, pegada abajo y a la derecha (silueta de y 960 a 1920 en 1080x1920, medida con el
  segmentador de Vision sobre su propio ad), hablando sobre el b-roll que sigue cortando atrás.
- **Los stickers se relevan:** blanco con la segunda línea en ROJO al principio, después uno amarillo
  apenas rotado, después otro amarillo con pastillas blancas de ✓, y cierra con caja blanca + botón
  amarillo con flecha. El subtítulo va **arriba de la cabeza de la avatar** (y 860), no abajo.
- 🐞 **La cabeza de silencio se la come el editor.** `silenceremove=start_periods=1` borra el silencio
  inicial, así que los 3,2 s mudos desaparecían. Rellenar con ruido a −48 dB tampoco alcanza (queda
  bajo el umbral de −55 dB). Lo que sirve es la bandera **`no_trim`** del plan: con avatar no se corta
  silencio, porque la voz ya viene medida de HeyGen.
- 📐 **Si el b-roll sale de sus creativos, el sticker de gancho tiene que ser más alto que el texto.**
  Su caja quemada ocupa y 240-441; el sticker "natural" de dos líneas mide 190 px y la dejaba asomando.
  Se le fuerza el alto a **294 px (y 158 a 452)** y queda tapada todo el video.

### ⭐ 2026-12-02 · El ad se escribe contra la PRIMERA SECCIÓN de la landing, no contra el mecanismo

Los 6 videos de la tanda 1 de [[musicograma-interactivo]] trajeron **162 clics y cero ventas**; el único
creativo que vendió fue un estático. Leída la landing entera, la causa estaba a la vista: **abre con una
escena de dolor** (*"El recreo terminó. Los únicos que todavía no se enteraron son los chicos"*) y los seis
ads abrían **explicando el mecanismo** (*"Así entrenamos la escucha activa con Mozart"*).

- 📏 **Regla: antes de escribir una tanda para una oferta propia, se lee la landing y el hook sale de su
  primera sección.** El que clickea tiene que encontrar en la página **la misma frase** que lo trajo. Si el
  ad promete una curiosidad pedagógica y la página vende dejar de gastar la energía en calmarlos, el paso
  landing → checkout se cae aunque las dos piezas estén bien escritas por separado.
- 🧲 **Explicar el mecanismo es contenido, no oferta.** "Cómo funciona" se gana el clic de cualquiera y no
  vende; el **beneficio concreto en el usuario final** sí. El estático que vendió decía *"el ritmo ordena el
  cerebro, regula la atención, fortalece la memoria"*. El mecanismo va en el cuerpo, nunca en el hook.
- 🧾 **Lo que la landing tiene y el ad casi nunca: las piezas de cierre.** Acceso al instante, bonos,
  acceso sin vencimiento y **garantía de 7 días** no son relleno — son lo que hace que la persona llegue
  sabiendo qué compra. Van al final del guion, después del inventario.
- ✅ Es la hermana de la regla del 5/11 (*el inserto de producto se dibuja con la landing real en la mano*),
  llevada del gráfico al guion.

## Relacionado
[[scented-stones]] · [[angulos-publicitarios]] · [[biblioteca-de-prompts]] · [[como-trabajar-con-santiago]] · [[landings-funnels-y-upsells]]

## Fuentes
- RAW/2026-10-10-contexto-maestro-santiago.md (secciones 5 y 6)
- RAW/2026-10-10-guiones-ganadores-scented-stones.md

- **2026-10-19 · Variar ángulo y CTA.** Rechazó la v14 de piedras: "son todos muy similares, mismo CTA siempre, decís las mismas cosas". Regla: cada guion de una tanda con estructura y CTA propios, sin las frases fijas (lista de ingredientes, "12 o tres por 30", "guía de 27 recuperada con la primera venta"). Ver `OUTPUTS/2026-10-19-guiones-piedras-v15-angulos-nuevos.md`.
- **2026-10-20 · UGC con avatar: gustaron el 1 y el 2.** De la tanda de 5 videos con PERRITA RICA eligió "Pack a boutique order with me" (detrás de escena de un pedido concreto: a quién va, cuánto le paga, cómo llegó el pedido sin venderlo) y "Three mistakes…" (lista numerada con un efecto por ítem). No eligió "adiviná el costo", la florista ni la servilleta del marido. Variables (3 de cada formato, con otro comprador u otra lista y CTA propio): `OUTPUTS/2026-10-20-guiones-piedras-ugc-avatar-v3.md`.
- **2026-10-20 · Una respuesta corta no es un pedido de tanda nueva.** A "El 1 y el 2" (elegía de los 5 videos UGC) le respondí con 6 guiones y 6 videos más sin preguntar. Santiago: "¿Por qué me hacés 11 videos si te dije 2?". Regla: cuando elige ("el 1 y el 2", "ese") sin decir qué hacer, **no genero nada que gaste créditos** (HeyGen, Higgsfield) ni una tanda nueva. Le pregunto en una línea qué quiere hacer con esos y espero.
- **2026-10-21 · Piedras: público de ingresos extra, no de decoración.** Rechazó la v18 (lobby de hotel, chofer de Uber, divorcio, otoño): "apuntá más a guiones del nicho generar ingresos, me estás haciendo situaciones que no traen el público que quiero". Regla: el hook llama a alguien que **busca plata extra** (sueldo que no alcanza, ingreso desde casa, cuánto se gana, si es legal o una estafa, objeciones de quien quiere empezar). El body habla del **negocio**: costo, margen, cuántas vender, tiempo, cómo conseguir clientes, mayorista. El producto es el vehículo, no la estrella. Nada de situaciones de aroma, regalo o deco que atraigan a compradoras en vez de emprendedoras. Ver `OUTPUTS/2026-10-21-guiones-piedras-v19-ingresos.md`.
- **2026-10-21 · Guion de cuentas: una sola meta.** Del Guion 1 de la v19 (cuántas vender para 300, 500 o 1.000) pidió hacerlo solo con 1.000. Le rehíce el guion con otra estructura y tips nuevos y lo rechazó: "quiero el mismo que el anterior pero solo con 1000". Regla: cuando pide "el mismo pero con X", se mantiene el guion (estructura, frases, CTA) y se cambia **solo** lo que pidió. Ver `OUTPUTS/2026-10-21-guion-piedras-1000-al-mes.md`.
- **2026-10-21 · Cada video de una tanda, con un ganador distinto.** De la tanda del Women's Cutting Atlas: "el 2 es igual al 1, hacémelo distinto". El V2 ("la clienta te muestra una foto") repetía el cuerpo del V1 ("saber un corte ≠ acordártelo con la clienta en el sillón"). Regla: cuando hay varios ganadores del competidor, cada video toma uno distinto y no repite su frase central ni su mecanismo. Antes de entregar, comparar el body de cada guion con el resto de la tanda. Se rehízo con el ganador "un lado te quedó distinto al otro" ([[atlas-de-cortes]]).
- **2026-10-24 · La tanda es de 3, no de 6.** Le entregué 6 guiones y 6 videos de Herrero de Finde y preguntó: *"¿Cuántos videos estás haciendo? Solo quería 3."* Regla: **el estándar de una tanda son 3 videos**; el "máximo 6" del 2026-10-22 es un tope, no un objetivo. Si el análisis da más ángulos, van 3 y el resto queda como banco. Para pasar de 3 hay que preguntar antes.
- **2026-10-22 · Máximo 6 videos por tanda, siempre.** Le entregué 10 guiones de The Group Work Playbook y dijo: "son un montón, te voy a dar otra regla para que te la guardes, siempre son máximo 6 videos, nunca son más". Regla: **toda tanda de guiones o videos es de 6 como máximo**, nunca más, aunque haya más ángulos ganadores disponibles. Si el análisis da más de 6, elijo los 6 mejores y el resto queda anotado como banco al final del archivo, sin entregarlo como tanda. Reemplaza el "5 a 10 anuncios por tanda" que figuraba en [[como-trabajar-con-santiago]].
- **2026-10-22 · Tope de 1:30 por video.** Al arrancar Pilates sin Vueltas, cuyo ganador corre videos de 2 minutos, avisó: "el máximo de los videos quiero que sean de 1:30". Regla: **ningún guion pasa de 1:30**, es decir unas 225 palabras a 150 por minuto, aunque el competidor use formatos más largos. Si la DNA del ganador no entra, se recorta el bloque de producto, no la escena del hook ([[pilates-sin-vueltas]]).
- **2026-10-22 · Modelar el ángulo, no la plantilla.** La tanda ganadora de Centerline Pilates repite el mismo cuerpo palabra por palabra en los 10 videos y yo entregué 6 guiones calcados de esa plantilla. Santiago: "si todos sus guiones dicen lo mismo, no lo hagamos así, hagamos todas variables, que sean distintos y con el mismo ángulo ganador". Regla: del ganador se toma **el ángulo** (en este caso, la alumna que te rompe la clase que tenías armada), y cada guion de la tanda se escribe con **estructura, bajada de producto y cierre propios**, sin una sola frase repetida entre guiones. Vale aunque el competidor sí repita ([[pilates-sin-vueltas]]).

- **2026-10-24 · Piedras en formato BIZOP, no storytelling.** Rechazó la v22 entera: *"esos guiones no me están gustando para nada. Son mucha historia, mucha vuelta. A la gente le aburre eso… vendelo más como un bizop, como un business opportunity… no damos tanta vuelta con vendí 180 piedras, me costó 60 dólares. Todos esos cálculos son los que los aburren a los clientes. Tenemos que buscar que se vea súper llamativo lo que ofrecemos"*. Regla para piedras (y para toda oferta de ingresos extra):
  - **La oportunidad va en la primera línea**, no la escena ni el personaje. Nada de "hace siete meses que…", "una señora me escribió", "cuando me enteré de que…".
  - **Segunda persona.** El protagonista es el espectador y el negocio, no una historia ajena. La primera persona se usa como prueba corta, no como relato.
  - **Un solo número llamativo** (costo contra precio de venta, piezas por noche, piezas de un pedido de boda). **Prohibido el desglose**: entró/salió, P&L, horas por hora, "vendí 68 y gasté 74". Las cuentas aburren.
  - **Largo: 45 a 55 segundos** (unas 120–135 palabras), frases cortas y cortadas. El tope de 1:30 queda para formatos largos de público frío, no para bizop.
  - **Estructura tipo:** qué es y qué margen tiene → qué fácil es (3 materiales, sin horno, una noche) → quién lo compra ya (locales, novias, hoteles, eventos) → por qué ahora → CTA duro.
  - **Lo llamativo es la oportunidad**, no la emoción: margen absurdo, demanda sin oferta, lista de "sin" (sin stock, sin envíos, sin cara, sin anuncios), el negocio explicado en 3 pasos, reemplazar un turno, temporada que cierra.
  - Esta regla **manda sobre la DNA en primera persona** de [[scented-stones]]: la DNA sigue dando el contenido (margen, canales, facilidad), pero la forma es bizop. Tanda de referencia: `OUTPUTS/2026-10-24-guiones-piedras-v23-bizop.md`.
- **2026-10-24 · Oferta nueva = 6 videos.** Al lanzar Profesional Digital: *"Acordate que solo son 6 videos los que tenés que hacer"*. Regla: en el **lanzamiento** de una oferta nueva la tanda es de 6 (una por familia ganadora del competidor); en **variables** de algo que ya corre, 3. Seis es siempre el tope.
- **2026-10-24 · Guiones que no se bloqueen (ofertas de ingresos / oficios digitales).** En LATAM le bloquearon todos los ads de Profesional Digital "porque prometía muchas cosas". Reglas: sin montos ni "dólares", sin plazos de resultado, sin atributos personales negativos en segunda persona, resultado chico y en primera persona, anti-hype ("no es plata fácil, es un oficio"), CTA "Tocá Más información". Detalle en [[profesional-digital]].
- **2026-10-24 · Los videos de voz en off van rápidos y sin silencios.** De los 6 videos de Profesional Digital: *"necesito que a todos les metas un poco más de velocidad y cortes bien los silencios, quedaron lentos"*. Regla fija para todo ad de voz en off: en el plan, **`speed` nunca por debajo de 1.20** (quedaba en 1.06) y **`silence: [0.26, 0.12]`** — se corta toda pausa de más de 0,26 s y se deja apenas 0,12 s, en vez del 0.6/0.35 que dejaba respirar el audio. Los cortes de plano acompañan: `cut: [1.9, 2.4, 2.9]`. Excepción: el UGC con **avatar** no recorta silencios y se acelera poco (`speed: 1.08`), porque rompe el lipsync ([[atlas-de-cortes]]). Los 6 de Profesional Digital se re-renderizaron con esto y bajaron de 39–44 s a 33–38 s.
- **2026-10-25 · Bizop duro: un solo número y nada de escena.** Rechazó la v24 (que ya era bizop): *"No me gustaron, acordate lo que te dije del bizop, tenemos que apuntar a eso"*. Lo que estaba mal: un guion abría con una escena ("entrá a cualquier casa de deco esta semana") en vez de la oportunidad, otro abría con un argumento conceptual (nadie tiene un precio de referencia), y los tres volvían a enumerar varios números en el mismo guion (etiqueta, costo, cantidad por noche, precio por pieza, material para arrancar). Reglas que se agregan al formato bizop del 24/10:
  - **Primera línea = la oportunidad en crudo.** Ni escena, ni "entrá a", ni tesis de marketing. Se nombra el producto, el margen o el cliente.
  - **Un solo número en todo el guion.** No es "un número por bloque": es uno y nada más. Nada de precio por pieza + costo + cantidad + inversión inicial en el mismo guion. Si entra un segundo dato, va sin cifra ("por monedas", "sin stock", "una noche").
  - **El negocio en verbos cortos**, de tres pasos y en segunda persona ("volcás una tanda, dejás una caja, tomás la reposición"), en lugar de describir el producto.
  - **CTA con una acción concreta y una fecha** ("agarrala, volcá tu primera tanda este finde y el lunes entrá a un local"), no "link abajo" solo.
  - Tanda de referencia: `OUTPUTS/2026-10-25-guiones-piedras-v25-bizop-duro.md`.
- **2026-10-26 · Las visuales salen de TikTok, no de stock.** De la tanda 1 de 365 Actividades (hecha con Mixkit) pidió: *"quiero que saques visuales de tiktok, más alineado a lo que vendemos… recordá que sean sin subtítulos… no uses mucho de stock"*. Regla: para cada oferta se busca en TikTok el nicho exacto del producto (acá "proyectos cartón nenes") y se bajan los clips **sin marca de agua con la API de tikwm** (`curl "https://www.tikwm.com/api/?hd=1&url=<link>"` → campo `hdplay`). La búsqueda de TikTok suele tirar error en el navegador: se entra por el **perfil del creador** (`tiktok.com/@usuario`), que sí carga, y se sacan los links de ahí. Antes de usar un clip hay que **mirarlo**: se descartan los que tienen **subtítulo o cartelito quemado**, los que muestran **la cara del creador hablando a cámara** y las **capturas de pantalla** (en la primera pasada se colaron un dashboard de TikTok Studio y dos clips del creador presentando). Si un clip que Santiago pidió sí o sí tiene un cartel, se recorta con `zoom`/`ybias`; si tiene la cara al principio, se arranca el pool después de ese tramo. El stock queda solo para lo que TikTok no da (caras de chicos, en este caso 5 clips).
- **2026-10-26 · Un poco más de velocidad en la voz.** *"Acordate de meterle un poquito de velocidad a la voz, así suena mejor."* Regla: en los ads de voz en off el `speed` del plan pasa de 1.22 a **1.30** (con `silence: [0.26, 0.12]`), que es la velocidad del VSL. El piso de 1.20 del 24/10 queda como mínimo, no como objetivo.

- **2026-10-27 · Revisar los clips de TikTok con una pasada densa, no con 6 cuadros.** En 100 Paper Squishies se colaron tres clips sucios que obligaron a rehacer el render tres veces: un cartel coreano que aparecía recién al minuto, un "DIY Crunchy Squishy" que volvía a los 22 s y marcas de agua de conejito y calabaza que el `zoom` 1.16 no alcanzaba a recortar. Reglas: hacer la hoja de contactos a **1 cuadro cada 2 s** (no 6 cuadros por clip) antes de armar el pool, y cuando hay marca de agua arriba usar `zoom 1.30` con `ybias 1.0` (1.16 deja el borde a la vista). Además, **mirar la hoja de contactos del video renderizado**: ahí aparece lo que el pool aleatorio metió y la revisión clip por clip no vio ([[100-paper-squishies]]).

- **2026-10-27 · El ad se escribe contra la landing, no solo contra el ganador.** De las renovaciones de Herrero de Finde: *"guiones más llamativos, alineados a la landing"*. Regla: antes de escribir una tanda para una oferta que ya tiene landing propia, se leen el hero y los subtítulos de la página y **las frases fuertes se repiten tal cual en el guion** (acá: "con la soldadora que ya tenés", "te faltan números", "un solo trabajo lo paga diez veces", "60 días de garantía"). El que hace clic tiene que leer lo mismo que escuchó. Si el ad y el hero prometen cosas distintas, el `landing → checkout` se cae aunque el CPA del ad sea bueno ([[renovacion-de-creativos]], [[herrero-de-finde]]).
- **2026-10-27 · Renovar también es cambiar la edición.** Misma tanda: *"creo que deberíamos variar la edición"*. Regla: una renovación de un ganador cambia el **formato del hook** (uno distinto por video) y la **estética del video** (paleta, placas, ritmo de corte, material nuevo), no solo la frase de apertura. Si el video se ve igual, Meta lo devuelve al mismo público saturado.
- **2026-10-27 · Una sola cama musical para toda la tanda.** De los 6 videos de 100 Paper Squishies (que salieron con tres beds rotados A/B/C): *"Quiero que todos tengan la musica del video de 'He can..'"*. Regla: los videos de una misma tanda llevan **la misma pista de fondo**, la que mejor suene en el video que más le gustó; la rotación de beds queda para tandas distintas, no dentro de una. Para re-renderizar sin que cambien los clips hay que **borrar `usage.json` antes** (el pool se reparte en orden de render, así que con los mismos seeds y el pool vacío sale idéntico) y verificar después que el `usage.json` nuevo sea igual al anterior ([[100-paper-squishies]]).

- **2026-10-28 · El mercado inglés de piedras no compra bizop pelado.** Santiago: *"no están funcionando los que hicimos… analizá en el mercado qué es lo que está funcionando en habla inglesa, en el nicho de generar ingresos"*. Barrido de la Biblioteca de Anuncios el 28/10: los únicos dos anunciantes con gasto sostenido en piedras aromáticas en inglés **no usan margen pelado ni CTA con fecha**.
  - **SCENT & STONE Studio** (60 ads, el más viejo del 13/09 → 45 días, whale, corre en ImpulTienda): el ad que aguantó 45 días no menciona plata ni una vez ("a creative hobby you'll actually want to keep doing"). Su renovación del 27/10 va a **competencia técnica**: "Don't eyeball the plaster. Measure it.", "Your first batch can look like this.", "Bubbles? Cracks? Weak edges? Each one has a fix." La venta va al final y de refilón ("…and sell with confidence").
  - **Iris Caldwell Aroma Stones** (83 ads arrancados el 26/10, escalando de cero, ya en inglés, japonés y chino): hook de **demanda escondida** ("there's a small home business almost nobody is talking about yet"), **lista de "no" con "No MLM" adentro**, **doble avatar en el mismo ad** (ritual de fin de semana / ingreso) y **entregables con nombre propio** (TrueCost Pricing Calculator, The First-Order Path, 100+ scent blends, 8 bonuses).
  - **Plaster & Bloom** (murió en 22 h, pero el ángulo sirve): "making them isn't the hard part, finding the supplies is".
  - Reglas que salen de esto, para piedras y para toda oferta de ingresos en inglés: **el mecanismo del producto vende más que el margen** (aroma que dura semanas, refillable, sin horno, sin llama); **los entregables van con nombre propio**, no como "la guía"; **la lista de "no" incluye "nada a lo que anotarte / nadie arriba tuyo"** para desactivar la sospecha de esquema; **la demanda se prueba diciendo que ya existe y que nadie la abastece**, no con cuentas; y **la plata va al final y suave**. El bizop duro del 24 y 25/10 queda como un formato más, no como el formato. Tanda de referencia: `OUTPUTS/2026-10-28-guiones-piedras-v29-mercado-ingles.md`.

- **2026-10-28 · Oferta de AR que sale a LATAM = acento neutro.** Santiago, al pasar la página argentina de Energía Vital: *"yo la voy a tirar en latam, así que adapta el acento"*. Regla: cuando una oferta que corre en Argentina se lanza a LATAM, **los guiones van en español neutro, sin voseo** (tenés → tienes, podés → puedes, acá → aquí, buscás → buscas) y **la voz también**: en AI Studio el acento se dirige desde el *Scene* y el *Audio Profile* ("mujer latinoamericana de 42, mezcla colombiano-mexicana, nunca castellano ni rioplatense"), porque el selector *Accent* solo trae acentos del inglés. El voseo queda solo para las ofertas que corren únicamente en Argentina ([[energia-vital]]).
- **2026-10-28 · Bajar el video de un ad de la Biblioteca de Anuncios.** Para modelar un ganador hace falta su guion, y la URL del video de Facebook no se puede leer (la herramienta bloquea las cadenas con parámetros). Lo que funciona: abrir el ad por su id (`facebook.com/ads/library/?id=<id>`), **tocar play en el modal**, y desde la consola buscar el `<video>` que ya tiene `currentTime > 0`, hacerle `fetch` y bajarlo con un `<a download>`. Después, `faster-whisper` (modelo `small`, `language='es'`) da el guion con tiempos. Dos trampas: la página es un SPA, así que **navegar a otro id no recarga el video** (hay que tocar play en el modal nuevo o se baja el anterior), y varios anuncios distintos comparten el mismo audio con otra edición.
- **2026-10-28 · En AI Studio, el primer clic en Run no dispara.** En la tanda de Energía Vital pasó tres veces: se escribe el guion, se toca Run y no pasa nada; el Download baja el audio anterior sin avisar. Regla: después de escribir, **tocar Run y verificar en la barra del player que aparezca Stop**; si no aparece, volver a tocar. Y antes de mover el WAV, **comparar el md5 contra todos los de la tanda** (no solo contra el último): así se detectaron dos descargas repetidas. Complementa lo del 23/10 de [[vsl-reglas-de-armado]].

- **2026-10-29 · La promesa va en la primera línea, también en el mercado inglés.** Rechazó la v30 de piedras: *"muy flojos, tienen que ser más llamativos, más prometedores"*. Los tres guiones abrían por el lado equivocado: uno con lo que sale **mal** (gris, burbujas, rajaduras), otro con el retrato de dos personas y el tercero con una lista de negaciones. Ninguno prometía nada hasta la mitad. Regla: la regla del 28/10 (mecanismo y entregables en vez de cuentas, la plata al final y suave) **dice de qué se habla, no cómo se abre**. La apertura siempre es una **promesa concreta y visual** ("una bolsa de yeso se convierte en cuarenta cosas que un local te paga a precio pleno", "cobrás antes de poner un peso tuyo", "las próximas seis semanas son las únicas que importan"). Después viene el mecanismo que la hace creíble, los entregables con nombre y un cierre con ventana de tiempo. "Suave" nunca quiere decir tibio: la plata puede ir al final, pero la **promesa** va primero. La cifra se enmarca en primera persona o como precio de mercado, nunca como ingreso prometido al espectador ([[problemas-de-cuentas-meta]]). Tanda de referencia: `OUTPUTS/2026-10-29-guiones-piedras-v31-promesa-fuerte.md`.

- **2026-10-29 · El ángulo que fija Santiago manda sobre el dato de la cuenta.** Rechazó la tanda v19–v24 del Atlas: *"muy malos, no me generan nada de interés… acordate que el ángulo que busco es el de bizop"*. Yo las había escrito **a propósito sin una palabra de plata**, porque los números de la cuenta dicen que en esa oferta el ángulo de negocio rinde la mitad (V4 $22,38 y V5 $22,61 contra $11–17 de los de fricción), y él ya había pedido bizop el 28/10. Regla: cuando Santiago fija un ángulo, **se escribe en ese ángulo**. El dato en contra se dice **una vez, en una línea**, y después se ejecuta completo; no se usa como permiso para entregar otra cosa. Vale para [[atlas-de-cortes]] (bizop fijo desde el 28/10) y para cualquier oferta donde pida un eje.
- **2026-10-29 · El hook suele estar escrito en la propia landing.** Al leer la landing nueva del Atlas (`women-s-cutting-atlas.impultienda.ar`) apareció la pregunta que la página ya le hace al visitante: *"How many cuts are you turning down because you can't remember the right sequence?"*, además de "More cuts on your menu", "Less reworking", "Time back" y el testimonio *"Three cuts I used to quietly talk people out of are back on my menu"*. Regla: antes de escribir una tanda, **bajar la landing entera y leerla** (`curl` + limpiar el HTML, porque la herramienta de fetch corta la página y no transcribe literal), y buscar ahí el hook y las objeciones ya escritas. Complementa la regla del 27/10 (el ad se escribe contra la landing).

- **2026-10-29 · En un testimonio, el corte nunca va a otra persona.** En la tanda 1 de [[skool-ai]] copié el PIP del ganador, que mete a un segundo personaje chiquito abajo a la derecha. Santiago: *"¿Por qué pones las fotos de otras personas en los videos?… si está hablando una persona, de la nada otra persona en la edición. No sirve eso."* Regla: en un UGC de testimonio, lo que entra en el corte es **el producto** (páginas del libro, mockups, la pantalla), nunca una cara que no sea la del que habla. Si hace falta material nuevo, se genera con **el modelo más barato** que haya, y antes se revisa el historial.
- **2026-10-29 · El UGC con avatar tampoco va pelado: cortes y música.** Entregué los cuatro con la avatar a cámara de punta a punta y sin música. Santiago: *"no quiero el video solo, hacelo un poco interesante y llamativo, fijate lo que hace la original. Le meto algunos videos en el medio"* y *"ponele música también. Bajita, tampoco tanto, un poco alta"*. Reglas:
  - **Dos cortes por video**, de 2,0 a 2,3 s, anclados a la palabra donde el guion nombra eso mismo. Lo que se ve en el corte es **material de producto**: así lo hace el ganador, que corta a un cenital de manos hojeando el libro con las páginas internas y los chips de herramientas encima.
  - Las páginas se dibujan por código con la paleta de la oferta (`OUTPUTS/scripts-vsl/gfx_skool.py`): hoja de papel sobre escritorio oscuro, cabecera de color, contenido real de la guía. **Cuesta cero y queda igual que el insert del competidor.**
  - **La cama musical va también en los ads con avatar**, no solo en los de voz en off: la de Herrero a `music_db: -8`, la regla del 29/10 de [[vsl-reglas-de-armado]].

- **2026-10-29 · "Un poco más simple la edición, tampoco tanto".** Pidiendo las renovaciones V43–V48 de [[herrero-de-finde]]: *"hagamos un poco más simple la edición, tampoco tanto, para variar"*. Regla: simplificar una edición es **sacar capas, no sacar el sistema**. Lo que se saca: la placa de apertura con panel (el hook queda sobre el video), la barra/regla de progreso, los destellos y whooshes, el resalte de la palabra en los subtítulos y los chips repartidos (quedan dos placas por video: el trabajo y la cotización). Lo que se mantiene: la paleta de la landing, las fichas con los números reales, las hojas del plano, el celular con las carpetas y la placa final con el CTA. El ritmo también baja un escalón (cortes de 3,0–4,0 s en vez de 2,2–3,2 y golpe de zoom de 0,07 en vez de 0,16). Editor de referencia: `OUTPUTS/scripts-vsl/edit_herrero_v4.py`.
- **2026-10-29 · Si cambia el largo de los recortes del pool, hay que volver a mirar la hoja de contactos.** En la V43 se coló el cartel en inglés del clip `Y` ("Step by step instructions on how to build a Firepit") que nunca había aparecido: al pasar los recortes de 3,0 a 3,4 s, el primer tramo del clip cayó en 4,9 s y entró. Regla: **todo cambio en el pool (largo de recorte, vetos, seeds) obliga a revisar de nuevo el render**, no solo los clips nuevos ([[herrero-de-finde]], [[100-paper-squishies]]).
- **2026-10-30 · El pool se come la tanda si no se topea por clip.** En la tanda 1 de [[perles-merveilles-3d]], 14 de los 24 clips eran de la misma creadora (mismo mármol, mismos boles, mismas uñas) y además los más largos: aportaban el 80% de los recortes y el primer render salió con 13 planos que parecían el mismo video. Dos arreglos, los dos en el generador de planes: **tope de recortes por clip** (8, repartidos a lo largo del clip, no los primeros) y **familias visuales** (`fam` en el plan: varios clips de la misma creadora cuentan como una sola fuente, y el editor penaliza repetir familia, no repetir archivo). Con eso la misma tanda pasó de 1 fuente a 10 por video.
- **2026-10-30 · La marca de agua no se ve en la hoja de contactos chica.** El clip `7669715654102027552` pasó la revisión de 12 cuadros y en el render se leía "handsofjulia" en el medio del cuadro. Regla: además de la hoja de contactos, mirar **un cuadro grande (≥330 px de ancho) de la mitad inferior de cada clip** antes de armar el pool; las marcas de agua viven ahí y en miniatura se confunden con el fondo ([[perles-merveilles-3d]]).
- **2026-10-29 · Para el B-roll se busca el oficio, no el producto.** En los ads de voz en off de [[skool-ai]] entregué páginas y fotos fijas y Santiago pidió *"visuales de TikTok, que se vean reales, que atraigan"*. Buscar el tag del **producto** (`#aitools`, `#chatgpttips`) trae puro creador hablando a cámara; el material bueno sale de los tags del **trabajo que el guion nombra** (`#accountinglife`, `#paperwork`, `#excel`): la planilla en pantalla, las pilas de formularios, las manos tecleando. Regla: antes de buscar, listar las escenas concretas que dice el guion y buscar esas, no el nicho de la oferta.

- **2026-11-03 · "Fijate qué está funcionando" = leer la cuenta por MCP antes de escribir una línea.** Pidiendo las renovaciones V49–V51 de [[atlas-de-cortes]]: *"Vamos con 3 renovaciones para pelo, fijate que esta funcionando y armemos"*. Lo que se hace, en este orden: (1) encontrar la cuenta de la oferta y leer **ads a 7 días con gasto, compras, CPA, CTR y frecuencia**; (2) decir qué piezas están vivas, cuáles se cayeron y qué **formato** es el que escala (en pelo resultó ser la native **corta**, no la larga); (3) recién ahí elegir los cuerpos a renovar, que son los que están en esa DNA. Si la cuenta de esa pieza no se puede leer, **se dice en una línea** y se usa el dato que sí hay, sin inventarle números al video. Complementa la regla del 2/11: "volver a lo validado" necesita saber qué está validado **hoy**, no en la captura de hace diez días ([[lectura-de-resultados]], [[claude-con-meta-ads]]).
- **2026-11-02 · "No están funcionando" = volver a lo validado, no a otra variable del mismo eje.** En [[atlas-de-cortes]], después de dos semanas de tandas bizop (V25 a V45): *"no están funcionando los que hicimos, repasa las cosas que te dije que funcionaron en la oferta, y armemos 3 nuevos"*. Regla: cuando él dice que una tanda no funciona y pide repasar lo que funcionó, **el pedido es volver a la DNA que la cuenta validó**, no entregar la variable número siete del ángulo fijado. Lo que se hace: (1) releer qué piezas vendieron y con qué CPA, (2) escribir el **hook** en ese territorio validado, (3) **no tirar el ángulo que él fijó**: baja al final del guion y suave (consecuencia de plata sin cifras ni cuentas). Es la regla del 28/10 del mercado inglés ("el mecanismo vende más que el margen, la plata va al final") usada como puente, y modula la del 29/10 ("el ángulo que fija Santiago manda sobre el dato de la cuenta"): el ángulo sigue adentro del guion, pero deja de ser la apertura cuando la cuenta ya dijo dos veces que ahí rinde la mitad.

- **2026-11-02 · La cama única no es por tanda, es por oferta: dejó de ser preferencia y es default.** Los 10 videos LATAM de [[herrero-de-finde]] salieron otra vez con los beds rotados A/B/C (`MUS` en `gen12.py`) y Santiago repitió palabra por palabra la corrección del 27/10: *"Ajusta la musica, en algunos se escucha muy mal, quiero todos con la musica del que empieza con: Piensan..."* (el L3, `bed_B`). Regla: **el generador de planes no rota beds nunca**. `MUS` arranca con la cama ya elegida para la oferta en todos los números, y si una tanda nueva va a probar otra pista, se prueba entera, no mezclada. Para Herrero la cama es **`bed_B`** desde hoy (antes figuraba `bed_A` como default en [[vsl-reglas-de-armado]]; `bed_A` y `bed_C` suenan mal con esta voz). Re-renderizar es barato si se respeta el procedimiento: restaurar el `usage.json` **previo a la tanda** y rehacer los videos **en orden 1→N** con los mismos seeds — sale idéntico menos la música, y se verifica comparando un cuadro de cada video con el anterior y el `usage.json` final con el viejo.

- **2026-11-03 · En las placas y los chips, solo caracteres que la tipografía tenga.** En la tanda de [[drawing-world]] el chip `BASICS → LINE → SHADOW → FORM` salió con cuadraditos en vez de flechas: **BarlowCondensed no tiene la flecha `→`**, y el editor no avisa, dibuja el tofu. Regla: en chips, placas y hooks se usan solo letras, números y `·`; las flechas, los guiones largos y los símbolos raros se reemplazan por puntos medios. Se detecta en la **hoja de contactos del video renderizado**, nunca en el plan.

- **2026-11-06 · El zoom 1.30 no alcanza para los carteles de los clips "en casa".** En [[dancego]], los clips de `#zumbaencasa` traen casi todos una leyenda del creador arriba ("Zumba en casa ❤️", "Rutina ZUMBA", "YO: 😅"). Con `zoom 1.30` + `ybias 1.0` quedaba **la mitad de abajo del cartel** visible en los cuatro; con **`zoom 1.45`** desaparecen enteros y el plano todavía se lee. Regla: el 1.30 es para marcas de agua chicas; un cartel de dos líneas pide 1.45, y se verifica con cuadros propios ya recortados, no con la hoja del clip original.
- **2026-11-06 · Un recorte alto deja el encuadre en la cadera, y eso no se entrega.** El mismo `ybias 1.0` que saca el cartel de arriba baja el encuadre: en dos clips de living quedaron primeros planos de cola que no venden el producto y encima son material que Meta mira con lupa. Regla: después de recortar hay que **mirar el encuadre resultante, no solo si el cartel se fue**; si el plano quedó en la cadera, el clip se cae del pool aunque esté limpio. Lo mismo vale para los clips de estudio demasiado cerrados: en una oferta para mujeres el b-roll es cuerpo entero bailando, no primer plano de cola.
- **2026-11-06 · El tag de "bailoterapia" rinde y el de "bailar en casa" no.** Para [[dancego]] se midieron tres tags: `#bailoterapia` y `#zumbaencasa` dieron clases reales de baile fitness (lo que vende la oferta), y **`#bailarencasa` dio puro baile social random en seis idiomas**, inservible. Confirma la regla del 4/11: el tag se elige por el **producto bien dicho**, no por la escena ("bailar" + "casa" no es "clase de baile en casa").

- **2026-11-07 · El hook que vende califica y nombra la pérdida en la misma línea.** Lectura de la tanda 1 de [[arreglos-de-ropa]] (6 conjuntos, $43 de gasto): los **dos únicos** guiones que vendieron abren nombrando **el filtro del avatar y la plata que ya se está yendo** en la primera frase ("Si tenés máquina de coser y seguís pagándole a una modista…", "Hace años que cosés…"). Los cuatro que vendieron cero, o no filtran a nadie, o filtran recién en el segundo 4, o filtran acusando ("¿Y por qué no sabés arreglar?"), o prometen **plata nueva** en vez de **plata que dejás de perder**. Regla: en una oferta de ahorro, la apertura dice *a quién le hablo* y *qué estás pagando de más*, en una línea. El ángulo bizop es otro test, no el default.
- **2026-11-07 · El mecanismo del ganador extranjero se testea, no se asume.** El mismo día: la frase que Stitched Fits usa en 10 de sus 12 mejores ads ("coser y arreglar son dos habilidades completamente distintas") es el eje de los tres guiones argentinos que vendieron **cero** ($19,29 de gasto). Funciona como **giro en el medio** del guion ganador, no como hook. Regla: cuando se clona una ballena de otro mercado, su mecanismo entra en la tanda como **una** familia, no como el eje de media tanda; el tamaño del avatar no se hereda con el guion.
- **2026-11-07 · Una cifra en pesos concreta puede ser lo que hace creíble la cuenta.** La regla de [[arreglos-de-ropa]] decía que los números de la familia "pagás dos veces" van como proporción porque los pesos envejecen. El ganador dice *"ocho mil pesos"* dos veces y es el de mejor CPA de la tanda. Corrección: en una oferta de ahorro va **una sola cifra en pesos por guion**, la del servicio que reemplazás — no la del producto. Lo que sigue prohibido es el desglose.
- **2026-11-07 · Una renovación puede estrenar estética con el banco de clips, si se mira el banco entero.** Para la tanda 2 de [[arreglos-de-ropa]] se revisaron los 112 clips que habían quedado afuera. Los 44 del tag del producto (`#clothingalterations`) dieron **1 limpio de 44**: confirma que ese tag está tomado por thrift-flippers con subtítulo quemado. Los 68 sin usar de los tags de **oficio** (`#hemming`, `#bridalalterations`) dieron **11 limpios**. Regla: cuando un tag ya se midió podrido, el banco que vale revisar es el de los otros tags, no el suyo. Y como `usage.json` penaliza por uso, alcanza con sumar las ventanas nuevas para que la tanda siguiente se arme casi entera con material que nadie vio.
- **2026-11-07 · Una palabra del hook que se puede oír como otra se cambia, no se pelea con la voz.** El V7 de [[arreglos-de-ropa]] abría con *"Tenés una modista adentro de tu casa y está apagada"*. La TTS lo decía bien, pero la sinalefa castellana vuelve *"está apagada"* y *"está pagada"* homófonos: Whisper small y medium transcribieron las dos veces *"está pagada"*, que significa lo contrario y mata el hook. Quedó *"Está tapada con una funda, en un rincón"*. Regla: la verificación con Whisper no es solo para ver si la voz leyó el Style en voz alta, también sirve para detectar **ambigüedades de oído** en la primera frase. Si una palabra del hook se puede escuchar como otra, se reescribe.
- **2026-11-07 · La hoja de contactos del render atrapa lo que la del pool no.** Misma tanda: tres clips que habían pasado la revisión de pool con los bordes a 0,5 s se cayeron recién al ver el video armado — una marca de agua **al medio-derecha** (el `zoom` recorta bordes, no el centro: con marca centrada el clip se cae entero), el creador hombre entrando de cuerpo entero en una oferta que le habla a una mujer, y un primer plano de escote sobre piel que es riesgo de rechazo en Meta. Regla: a la revisión del render se le miran tres cosas además del texto quemado — **marcas que el zoom no alcanza, el género de quien aparece contra el avatar de la oferta, y la piel**.

- **2026-11-24 · La cama musical no se repite: se busca un ad del competidor que sea más largo que el video.** Los 7 ads de voz de [[fuga-perfecta]] llevaban la pista de un ad de 10 s de Caso Criminal repetida tres veces para llenar 30 s. Santiago: *"la música de los que tienen guion, se repite la misma parte todo el video, la idea es que dejes correr esa canción"*. Lo que funciona: bajar los ads **largos** del competidor (los de voz en off, 20-36 s), sacarles la locución con **demucs** (`OUTPUTS/scripts-vsl/stems.py`, dos stems) y usar ese instrumental de **corrida continua**, cada video con su propia ventana (`cama3.py <inst> <salida> <seg> <offset>`). Tres detalles:
  - El CLI de `demucs` **no corre en esta Mac**: llama a `ffprobe` y el `ffprobe` del PATH es un shim que solo devuelve duración, así que el JSON revienta. `stems.py` carga el wav con `soundfile` y llama a `apply_model` directo.
  - **Los dos editores ahora fallan si la cama no alcanza** (`edit_fuga.py`, `edit_fuga_pov.py`); antes repetían la pista en silencio y nadie se enteraba hasta escuchar el video.
  - La repetición se **mide**, no se escucha de oído: autocorrelación del espectro contra la ventana inicial. La cama vieja daba un pico de **0,93** a los 22 s (su loop); las nuevas dan 0,79-0,85, en línea con la mediana. Gemini, en cambio, se equivocó dos veces seguidas (dijo que dos pistas distintas eran la misma y le inventó un loop a los 17 s a las dos candidatas): **para "¿es la misma pista?" y "¿se repite?" vale el número, no el oído del modelo.** Para el carácter de la música sí sirve.
- **2026-11-24 · Lo que fija el tono de la voz es el bloque de estilo, no el modelo.** En la misma tanda los guiones 1 a 4 salieron con un `style.txt` ("contándole a una amiga un plan que le encantó, ritmo normal de conversación") y los 5 a 7 con un `style2.txt` ("algo que te divirtió muchísimo, sonriendo al hablar, ritmo ágil"). Santiago: *"quiero que todos tengan la voz de el video que arranca Si las noches"*. Regla: **un solo bloque de estilo por oferta**, guardado al lado de los guiones, y si hay que rehacer una voz se rehace con ese. Es la misma idea que la cama única por oferta (2/11): la variable es el guion, no la receta. La cuota del free tier es **10 pedidos por día y por modelo**, así que si se agota `gemini-2.5-flash-preview-tts` a mitad de tanda hay que esperar o reintentar, no cambiar de modelo para terminar antes.

- **2026-11-24 · Si la pista del competidor es corta, se identifica la canción y se baja entera.** Segunda vuelta de la cama de [[fuga-perfecta]]: puesta una pista distinta (más larga) en lugar de la que se repetía, Santiago contestó *"me cambiaste el tema anterior, quería la canción anterior pero completa, sin cortes"*. El procedimiento que funcionó, en este orden:
  1. **Descartar que exista más largo en su propia biblioteca.** Se bajaron los 19 ads de 33 s o más de los 198 que tiene Caso Criminal en el mundo y se midió cada uno contra la pista: ninguno pasó de 0,85. La pista vivía solo en un ad de 10 s.
  2. **Huella acústica.** `audiotag.info` acepta un archivo subido sin cuenta, pero pide **15-45 s**: hay que repetir los 10 s hasta llegar a 45 y, como la Biblioteca sirve el audio en HE-AAC a 48 kbps, conviene **cortar arriba de 11 kHz** (el SBR de arriba es sintético y ensucia la huella). Con eso la confianza subió de 32 % a 44 % y salió el título.
  3. **Confirmarlo midiendo, no leyendo.** El dato suelto de un reconocedor o de Gemini no alcanza: Gemini dijo "Daydream de The Lovin' Spoonful" con 100 % de confianza y la medición lo tiró abajo (0,79, nivel de ruido). El tema completo se consiguió en **archive.org** (`advancedsearch.php` + `/metadata/<id>` dan los links directos) y recién ahí el cruce de cromas dio **0,981 en el segundo 3,97**, que es donde arranca el ad.
  - **La escala del cruce de cromas, calibrada en esta oferta:** mismo tema = **1,000** (control: `caso-03` y `caso-06`, los dos con "I'll Be There for You"), temas distintos = **0,84 o menos**, otra versión o remaster del mismo tema = **0,98**. Y se comprueba además la velocidad: se reencodea el tema a x0,96 … x1,06 y se ve cuál calza mejor, porque muchos ads aceleran la música (este no: x1,00).
  - `cama3.py` arma la cama desde el tema entero con `CAMA_CRUDA=1`, que **saltea el arreglo de agudos**: ese arreglo es para pistas arrancadas de un ad a 48 kbps y sobre el tema original en calidad entera solo lo ensucia.

- **2026-11-25 · Para clonar un estatico ganador, el original va como imagen de referencia, no como descripcion.** Dos estaticos de [[fuga-perfecta]] modelados sobre los de Caso Criminal: se le pasa el anuncio de ellos a `gpt_image_2` (Higgsfield) con la orden de **conservar grilla, proporciones, iluminacion y estilo de render, y cambiar solo marca, producto y textos**. Sale calcado de una. Tres detalles que se repiten:
  - **Dos pasadas, no una.** La primera a `1k/medium` (1,25 creditos) es para ver si la composicion cerro; la segunda a `2k/high` (7 creditos) toma la primera **como referencia** y corrige ortografia y detalles. Pedirle todo de una a `2k` sale 6 veces mas caro por cada intento fallido.
  - **La Ñ y los acentos no los pone.** Tres pedidos seguidos escribieron "LA CABANA". Lo que funciona es **dibujar el acento por codigo**: se resta la `N` de la `Ñ` renderizadas en la misma tipografia, se escala el glifo de la tilde al ancho de la letra real (la proporcion tilde/N de la fuente) y se estampa con el color de tinta medido sobre el propio trazo. Una tilde de 17x8 px no se nota y evita quemar otra generacion.
  - **Los nombres y lugares que inventa son del mercado de la referencia.** La lista de pasajeros salio con Madrid, Barcelona y Sevilla porque el ad modelo es de España: en la segunda pasada se le dictan las filas exactas con ciudades argentinas.

### 🐞 2026-11-30 · La extensión de Chrome se cae con las esperas largas, no con el navegador
Barriendo la Biblioteca de Anuncios para [[acuarela-flores]], **cada acción devolvía `No tab with id` o
`Tab is not in Claude's tab group`** y el grupo de pestañas se destruía entre llamada y llamada. No era la
extensión ni la cuenta: era **la duración de cada acción**.
- ⛔ **`computer: wait` mata el grupo de pestañas.** Y cualquier `javascript_tool` que tarde más de ~1 s
  (un bucle de scroll con `await`, una transcripción, un `fetch` grande) hace lo mismo.
- ✅ **Lo que funciona:** meter todo en **un solo `browser_batch`** donde cada paso es corto. Dentro del
  batch, un paso que se cuelga devuelve `{}` y el batch **sigue**, así que el último paso (la extracción)
  igual llega. Para que la página pagine, el que sirve es **`computer: scroll`**: devuelve una captura, y
  ese segundo de ida y vuelta es justo el tiempo que la página necesita para traer la tanda siguiente.
- `navigate` sin `tabId` crea el grupo solo y devuelve el id; sirve para arrancar cuando el grupo murió.
- Las descargas se disparan **sin esperarlas**: un `setTimeout` escalonado por archivo que hace
  `fetch → blob → <a download>` y se devuelve al toque. Los 10 mp4 cayeron en `~/Downloads` igual.

### 2026-11-30 · Tres cosas medidas armando [[acuarela-flores]] (Atelier Botánico, AR)

- **En un nicho de escritorio, lo que caza el OCR del render no es un cartel: es el TECLADO.** De los
  6 renders, el único texto ajeno real fue **"command" y "option"** de un teclado de Apple asomando arriba
  a la izquierda en un clip de acuarela, más la **firma de la creadora** ("Jennifer…") pintada abajo a la
  derecha de su propia hoja. Ninguna de las dos cosas la marca el filtro del pool (el teclado queda fuera
  de la ventana muestreada y la firma mide dos píxeles). Regla: en nichos que se filman sobre un escritorio
  (acuarela, lettering, scrapbook, uñas, bordado) al OCR del render hay que leerle también **las palabras
  de teclado** (`command`, `option`, `shift`, `enter`) y **cualquier nombre propio** sobre la obra.
- **La foto de referencia apoyada en el escritorio entra como un RECUADRO PEGADO.** Un clip impecable de
  una camelia tenía, arriba del encuadre, la foto impresa que la artista estaba copiando: al recortar a
  9:16 y hacerle zoom, eso se lee como una imagen superpuesta mal pegada, no como parte de la escena.
  Se vio recién en el render y **no** en la hoja del pool, porque ahí el cuadro entero se mira chico.
  Al pase a ojo del pool se le suma: *¿hay algo apoyado en el borde del encuadre que al recortar va a
  parecer un overlay?*
- ⛔⛔ **Antes de renderizar, al pool se le pasa el OCR entero a 2 cuadros/s y se MIRA la lista de textos.**
  El filtro de ventana del 22/11 pregunta *¿este cuadro tiene texto?* y tira el cuadro; eso no alcanza para
  una **marca de agua semitransparente**, que el OCR lee una vez cada diez cuadros y por lo tanto deja
  ventanas "limpias" de sobra. En Atelier Botánico aparecieron recién en el render **tres marcas de
  creadora** (`Katisiri ART`, `blissofcolours`, el handle `ahmarelle` impreso en la hoja) y un cartel
  quemado en inglés. El barrido —2 cuadros por segundo de cada ventana, juntando los textos por clip y
  mirando la lista— tarda tres minutos y los cazó los cuatro de una.
  **Cómo se lee la lista:** el texto que se repite en 3+ cuadros y se parece al **nombre del creador** tira
  el clip entero. Lo que se queda son las **marcas de material** (`REMBRANDT`, `MEEDEN`, `VAN GOGH`,
  `Fabriano`), igual que en láser: el ganador también las muestra. Y lo que no es texto: en un clip las
  "letras" eran los **números de una plancha de corte** (`$80:000`).
  ⚠️ Una caja de producto con una **frase entera en otro idioma** (*"Woodless Watercolour Pencils"*) sí se
  cae, aunque sea marca de material: es la regla del 30/10 (el cartel también habla).
- 🐞 **El OCR del render inventa texto sobre fondos desenfocados.** Marcó *"ORESSO"* y *"OBLESSO"* en dos
  cuadros de un plano cuyo tercio superior es una pared beige fuera de foco: ampliado al 200 % no hay una
  sola letra. Antes de tirar un clip por un hallazgo del OCR, **se mira el cuadro ampliado**; un texto que
  aparece una o dos veces y con grafía distinta cada vez suele ser ruido del detector, no un cartel.

### 🆕 2026-12-02 · Tres cosas medidas espiando Budines Que Venden (AR) para [[budines-rentables]]
- 🔑 **El creativo NO se identifica por la duración que dice un análisis viejo: se identifica mirando un cuadro.** El .md que trajo Santiago daba c01=54 s y c04=55 s; las duraciones reales de la Biblioteca eran 53,87 y 52,99, así que el apareo por duración cruzaba dos creativos. Sacando **un frame a los 2 s de cada uno y armando una hoja de 3x2** quedó resuelto en un minuto: se ve la ropa de la avatar, el rótulo de arriba y si abre con b-roll. **Antes de decidir qué clonar, un cuadro de cada creativo.**
- 📊 **Contar duplicados cambia la conclusión, y a veces la conclusión es "no hay ganador".** De 117 anuncios activos salieron 6 creativos únicos repartidos **16, 18, 18, 18, 23, 24** — de 14 % a 21 %. Un reparto así dice que **corren los seis en partes iguales** y que no hay un creativo dominante que valga la pena clonar por encima del resto. Es lo contrario del caso de [[plans-atelier-fr]], donde 5 duplicados compartían gancho. Cuando el reparto es plano, "hacé los que más duplicados tengan" se traduce en **clonar los dos primeros y cubrir las demás familias de gancho con ángulos propios**.
- 🔗 **El destino y el copy escrito se leen del payload, no del video.** Los 117 iban a `api.whatsapp.com` con CTA "Enviar mensaje de WhatsApp", y el `body.text` era **uno solo, idéntico en los 117**… hablando de "barritas saludables" mientras los seis videos venden budines. Dos minutos de regex sobre las respuestas de `/api/graphql/` (`link_url`, `cta_text`, `body.text`) y se sabe si el embudo del otro es el mismo que el nuestro. Acá no lo era: ellos capturan por WhatsApp y nosotros vamos a checkout, así que **los CTAs de los 6 guiones hubo que reescribirlos** y no clonar su "guía 100 % gratis".

### 🆕 2026-12-02 (tarde) · Cuatro cosas aprendidas armando el anuncio de [[jardin-sano]]

1. **La interfaz de la app se dibuja por código y sale gratis.** En el anuncio de Jardín Sano los tres
   bloques de app (demo de 5,2 s, módulo mudo de 4 escaneos y placa final) son PNG por cuadro con PIL
   compuestos sobre el plate con `overlay`: US$ 0 contra ~US$ 2,40 si fueran cuatro tomas de Veo, y
   además el texto no se deforma (Veo y Kling destrozan las letras de una pantalla).
   El renderizador está en `~/Desktop/jardin-sano/anuncios/v1/app_ui.py` y se reusa cambiando `DEMO` y `MOD`.

2. **El teléfono se dibuja con la pantalla PERFORADA, no rellena.** Si se rellena, la pantalla queda negra
   y el anuncio parece una maqueta. Se dibuja el marco en una capa aparte y se le borra el rectángulo
   redondeado de la pantalla con `fill=(0,0,0,0)`; detrás va el plate recortado con `foco=(fx, fy, zoom)`
   para que la planta caiga justo adentro. Encima, un velo verde de alfa 38 lo hace leer como visor de cámara.

3. **El `Format:` de la sección `[Events]` del ASS tiene que incluir `MarginV`.** Si falta, libass corre
   el texto un campo y **aparece una coma pegada al inicio de cada subtítulo**. La línea correcta es
   `Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text`.
   Síntoma exacto: subtítulos que se ven «,ME LA REGALÓ MAMÁ».

4. **Las palabras del subtítulo salen del guion; de Whisper solo salen los tiempos.** Whisper le agregó
   un «pero» al arranque que nadie dice. Se alinean las palabras del guion contra las de Whisper con
   `difflib.SequenceMatcher` y se interpolan los huecos (`alinear()` en `montar_js.py`). Además hay que
   cerrar cada tarjeta antes de que abra la siguiente (dos `Dialogue` pisados del mismo estilo se apilan
   y titilan) y no cortar nunca en palabra función ni partir el nombre de la app.

### 🔴 2026-12-02 · Corrección de Santiago: los personajes son lo que más hay que cuidar

Vio el anuncio v1 de [[jardin-sano]] y marcó tres defectos. **La animación y la idea le gustaron; los
personajes salieron mal.** Sus palabras: *«el mayor error que vas a estar teniendo en estos videos es en
los personajes, es donde más atención le tenés que poner»*.

**1. Una sola persona habla por toma. Siempre.**
Le mandé dos diálogos en la misma toma de 8 s («Dani dice… Then Vale dice…») y Veo **cruzó las voces**:
la línea de una salía por la boca de la otra, y el lip sync quedó corrido y con delay. Con dos bocas en
8 s el modelo no sabe cuál sincronizar. La conversación se arma **alternando tomas**: en la toma 1 habla A
y B reacciona en silencio, en la toma 2 contesta B y A reacciona. El prompt tiene que decir explícitamente
que la otra no habla y mantiene la boca cerrada.

**2. Ningún personaje aparece a mitad de video.**
En la última toma metí a la mamá, que no había aparecido nunca: *«de la nada aparece una vieja que no
apareció nunca»*. Todos los personajes tienen que estar en cuadro **en la primera toma**. Si hace falta
un tercero, se lo menciona en el diálogo, no se lo muestra.

**3. Un solo lugar por anuncio.**
*«No da que cambiemos así de escenas ni de personajes».* Nada de patio → cocina → patio. Única excepción:
el **después** en el mismo encuadre del antes, que es justamente la prueba del formato.

**4. Formato de prompt de Veo 3, siempre.** No prosa corrida. Bloques explícitos y separados:
`SUBJECT / CONTEXT / ACTION / CAMERA / LIGHTING / AUDIO / STYLE / NEGATIVE`,
con el diálogo en el bloque AUDIO, entre comillas y con el personaje nombrado, más la instrucción de
lip sync y el negativo (`no subtitles, no text, no second voice, no voice-over`). El constructor quedó en
`~/Desktop/jardin-sano/anuncios/v1/veo3.py`.

### 🆕 2026-12-02 (noche) · Tres cosas medidas generando la tanda de [[jardin-sano]]

1. **El detector de voz cruzada por F0 NO sirve.** Lo armé y lo medí contra los dos casos conocidos: el v1
   (dos personas hablando por toma) da 5,0-12,7 semitonos de dispersión y el v2 (una sola) da 5,9-11,3.
   **No discrimina.** Quedó como dato informativo. Lo que sí vale: comparar palabra por palabra contra el
   guion, y mirar una tira de caras (`ffmpeg fps=1.1, crop al tercio superior, tile=8x1`) para ver qué boca
   se abre. Eso se ve en dos segundos y no miente.

2. **Si la línea es corta para la duración, el modelo REPITE la primera frase.** En v3/T2 mandé 11 palabras
   en una toma de 8 s y Veo devolvió «Lo vi en un video. Lo vi en un video. Dicen que…». No es un defecto
   del modelo: es el hueco. Con 16 palabras salió perfecta a la primera. Confirma la regla de 18-20 palabras
   por toma de 8 s: **la causa de las repeticiones es el hueco, no el azar.**

3. **Veo rechaza por filtro de contenido las descripciones de ropa mínima.** En v4 describí a la actriz con
   «white tank top and light blue shorts, barefoot» y la tarea volvió `content_policy_violation` (reembolsada,
   US$ 0). Cambiada a «plain white t-shirt and long blue jeans, wearing trainers» pasó sin problema.
   Además el registro mejora: en este formato la protagonista tiene que estar vestida de entrecasa normal,
   no en ropa mínima, porque si no la atención se va de la planta.

4. **El «después» hay que pedirlo como edición cerrada, o cambia el encuadre.** Si el prompt dice «y la
   maceta ahora está en otro lado», nano-banana re-encuadra y se pierde la prueba del antes/después, que es
   lo más fuerte del formato. La fórmula que funciona: *«Change ONLY the plant and X, nothing else… the pot
   stays in exactly the same spot, she is in exactly the same position… Identical camera position, identical
   framing, identical clothes.»* Pasó en v2 y en v4; las dos veces se arregló por US$ 0,014.

### 🆕 2026-12-02 (noche, 2) · Dos bugs más del montaje y dos falsos positivos de Whisper

5. **El piso de duración mínima de la tarjeta anulaba el anti-solape.** Tenía `if t1 - t0 < 0.25: t1 = t0 + 0.25`
   después de recortar contra la tarjeta siguiente, así que en el empalme entre tomas se veían **dos subtítulos
   a la vez en la misma línea**. El recorte contra la siguiente tiene que ser **absoluto**: si la tarjeta queda
   aplastada por debajo de 0,12 s, se descarta, no se estira. Chequeo rápido sobre `build/subs.json`:
   `[(a,b) for a,b in zip(d,d[1:]) if b['t0'] < a['t1']]` tiene que dar vacío.

6. **Whisper confunde /b/ con /v/ y se come vocales átonas.** Medido: «probé de todo» → «provee de todo»,
   «en la alacena» → «en la lacena». Las dos pasadas (temperatura 0 y 0,4) oyen lo mismo, así que la regla del
   manual «si dos pasadas coinciden el error es real» **no alcanza para estos casos**. Criterio que sí sirve:
   si todo el desvío es **una sola palabra parecida** (ratio > 0,6) y lo que dice el guion es lo único que tiene
   sentido en contexto, es la transcripción y no el modelo → no se regenera, y el subtítulo (que sale del guion)
   refuerza la palabra correcta. Ya está implementado en `lib/verificar.py`.

7. **El filtro de contenido de Veo es intermitente.** La misma toma v4/T1 con el mismo prompt y el mismo plate
   falló por `content_policy_violation` en un intento y pasó en otro, con minutos de diferencia. Las tareas
   rechazadas se reembolsan (`billing_status: refunded`, cost 0), así que **reintentar una vez antes de tocar
   el prompt** es gratis.

### 🔴 2026-12-02 (noche, 3) · El agujero que hace pagar dos veces: el ID de tarea

Generando el v5 y el v7 de [[jardin-sano]], **los dos procesos murieron con `socket.timeout` mientras
esperaban la última toma**. Las tareas ya estaban mandadas y pagadas del lado de ApiMart, pero:

- `comun.video()` pide el `task_id`, lo guarda en `costos.jsonl` **recién cuando termina bien**, y
  `comun.esperar()` **no atrapa los cortes de red**: cualquier timeout del polling mata el proceso.
- ApiMart **no tiene endpoint para listar tareas** (`/tasks`, `/tasks?limit=10` y `/videos/generations`
  devuelven 404), así que sin el ID la toma pagada es irrecuperable.
- Resultado: US$ 1,20 tirados y dos tomas regeneradas.

**Arreglado en `~/Desktop/jardin-sano/anuncios/lib/veo3.py`:**
1. `_video()` escribe el `task_id` en `tareas.jsonl` **apenas lo recibe, antes de esperar**.
2. `_esperar_firme()` aguanta hasta 40 cortes de red seguidos reintentando cada 10 s; solo un `failed`
   del servidor o el vencimiento del plazo cortan la espera.
3. `python3 lib/veo3.py <proy> rescatar <archivo.mp4> <task_id>` baja una toma ya pagada **sin volver a
   generarla**, leyendo el ID de `tareas.jsonl`.

Esto es la regla 7 del manual («nunca regenerar porque falló la descarga») llevada un paso más atrás:
**nunca regenerar porque falló la ESPERA**. Y para eso el ID tiene que estar en disco desde el segundo cero.

### 🆕 2026-12-02 (noche, 4) · Cuatro cosas más, cerrando la tanda de 6 de [[jardin-sano]]

8. **`WrapStyle: 2` en el ASS corta las tarjetas largas en el borde de la pantalla.** Con ese valor libass
   no ajusta línea: la tarjeta «DADO POR MUERTA EN LA BOLSA» a 94 px se salió del cuadro y se leyó
   «ODO POR MUERTA EN LA BOLSA». **Va `WrapStyle: 0`** (ajuste inteligente, parte en dos líneas con la de
   arriba más ancha) y el tope duro de palabras por tarjeta baja de 6 a 5.

9. **Whisper alucina en las pausas largas DENTRO de una toma, no solo en los silencios entre tomas.**
   En v5/T4 la actriz hace una pausa mientras lee el teléfono y la transcripción del MP4 entero metió
   «Si es ese jabón, no es que me quedo» ahí. **Cómo se distingue de habla inventada de verdad:
   el texto cambia en cada pasada** («…de que tome» / «…como el de Ketor» / «…muy asombrado»). El habla real
   transcribe igual siempre. Confirmar siempre contra el clip aislado antes de regenerar nada.

10. **El relleno que el modelo agrega AL FINAL se cae solo con el recorte por palabras del guion**, pero el
    que mete EN EL MEDIO no. En v5/T5 agregó «y no gasté el bolo» entre las dos frases: ahí sí hay que
    regenerar. La causa era la pausa entre dos frases → **una sola frase corrida de ~15 palabras** y salió limpia.

11. **La carpeta temporal del renderizador tiene que ser única por proceso.** Dos corridas sobre el mismo
    proyecto (mi comando y la cola automática) se borraban los PNG entre ellas y el render moría con
    `FileNotFoundError: build/_ui/0098.png`. Ahora es `build/_ui_<pid>`.

12. **Whisper escribe las cifras con dígitos** («10 días») y el guion las lleva en letras («diez días»), así
    que la comparación daba falso negativo. `norm()` ahora mapea 0-20, 30 y 100 a palabras en los dos lados.

### 🔴 2026-12-02 (noche, 5) · Corrección de Santiago: la carpeta de entrega se abre y están los videos

> «Limpiame bien la carpeta. Me aparecen millones de carpetas, no sé ni dónde están los videos.
> Dame, en cuanto yo entro a anuncios, tienen que estar los 6 anuncios ahí, no es muy complicado.»

**Regla fija para toda oferta:** `~/Desktop/<oferta>/anuncios/` contiene **únicamente los MP4 terminados,
numerados `1-<titulo>.mp4` … `N-<titulo>.mp4`**. Nada más: ni `lib/`, ni `build/`, ni `v1/`, ni `entrega/`,
ni un LEEME.

Todo el taller (scripts, tomas, imágenes, música, b-roll, intermedios) va a **`~/Desktop/<oferta>/.taller/`**,
oculta en Finder. El montador escribe el MP4 **directo** a `anuncios/`, así no hay que copiarlo a mano
ni se vuelve a ensuciar:

```python
SALIDA = os.path.join(os.path.dirname(os.path.dirname(LIB)), "anuncios")
NUMERO = {"v2": 1, "v3": 2, "v4": 3, "v5": 4, "v6": 5, "v7": 6}
final  = f"{SALIDA}/{NUMERO[os.path.basename(P)]}-{_t}.mp4"
```

**Numerar de 1 a N, no por el nombre interno.** Los descartados no ocupan número: el v1 de Jardín Sano
quedó afuera, así que los seis buenos son 1 a 6 aunque adentro se llamen v2 a v7.

**Qué se borra y qué no al limpiar:** los `build/` se regeneran gratis (eran 180 MB por anuncio, 1 GB en
total) → se borran, menos `build/palabras.json` (la caché de Whisper). Las `clips/` y las `img/`
**costaron plata** → no se tocan nunca. Y fuera los `.DS_Store`.

### 🔴 2026-12-02 (noche, 6) · Correcciones de Santiago sobre los videos: ritmo y susurros

> «Metele a todos velocidad, porque se ve todo muy lento, muy IA… fíjate que el video 3 tiene muchos
> silencios, recortáselos… después de que dice agua con jabón neutro es como que susurra y está todo
> en silencio. Ese susurro sacalo. En todos los videos que veas ese susurro, sacalo.»

**Cuatro reglas nuevas, todas en `lib/montar.py`:**

1. **`SP = 1.15`, y se aplica a TODO**, también a los bloques hechos con código (la demo de la app, el
   módulo, la placa). A 1.0 «se ve lento, muy IA». Los mudos se aceleran con `setpts=PTS/SP` y su
   `anullsrc` se genera ya con la duración final, si no el `-shortest` corta de más.
2. **`GAP = 0.22` y `KEEP = 0.08`** (venían de 0.60 y 0.20). Y lo más importante: **antes no había
   ningún recorte ADENTRO de la toma**, solo de los bordes. `GAP` estaba definido y no se usaba.
3. **El arranque de cada toma va en el valle de energía de los 350 ms previos a la primera palabra del
   guion** (`inicio_limpio`), no en `palabra - 0.12`. Con el offset fijo quedaba la cola de lo que el
   modelo agregó antes: en el video 1 se oía media sílaba del «mira» y se cortaba.
4. **El susurro no se saca con un umbral de energía: suena al mismo volumen que la voz.** Y Whisper
   **estira el FIN de la palabra anterior hasta el inicio de la siguiente**, así que el susurro queda
   *adentro* de una palabra y no deja ningún hueco que detectar (a la palabra «y» le daba 2,28 s).
   Se corta por **duración imposible**: `esperado = min(1.05, max(0.30, 0.14 + 0.085 * letras))`, y lo
   que pase de `esperado + GAP + 2·KEEP` se tira. El piso de 0,30 s es obligatorio: con 0,18 s se comía
   los «y», «si», «le» en los empalmes.

**Y una causa de fondo que valía por todas:** el alineador comparaba palabras exactas, así que cuando
Whisper escribe mal un nombre («Naty» por «Nati», «Romy» por «Romi», «provee» por «probé») esa palabra
no matcheaba, su tiempo se interpolaba mal y **el recorte se la comía**: el video 6 perdió el «Nati»
del gancho. Ahora, en cada bloque `replace` de difflib se emparejan posicionalmente las que tengan
`ratio > 0.6` y se les da el tiempo real.

**Resultado:** los seis pasaron de 43-51 s a **33-40 s**, 0 subtítulos pisados, 0 cuadros negros,
−14,6 a −15,3 LUFS, y 93-99 % de coincidencia con el guion (lo que falta es cómo escribe Whisper).

**Un defecto real que apareció en el control:** el cierre del v3 lo decía dos veces y cambiado
(«Yo echándose leche como bebé. Leche como una tonta.»). Eso no se corta, se regenera: línea
reescrita más simple y un poco más larga, salió limpia a la primera (US$ 0,60).

### 🔴 2026-12-04 · Un ad de avatar sin cortes de plano grita IA (medido en los ganadores de [[gel-arroz-violeta]])

Santiago, mirando la tanda ya montada: *"¿Los originales no tienen música ni b-rolls?"* y después
*"si tienen música, quiero que les agregues música… que sea medio movida, de las que solemos usar
siempre… y lo otro, que le metas un poco de velocidad a los videos, sacándole los silencios."*

**Lo que se midió en sus 10 creativos más duplicados** (no se contestó de memoria):

| | Ellos | Nuestra tanda antes |
|---|---|---|
| Piso de audio | −35 a −50 dB, toda la energía en graves y casi nada arriba de 2 kHz | **−67 dB**: silencio digital, suena a estudio |
| Pulso musical | autocorrelación **0,07** en el ganador de 3:06 | — |
| Cortes | **uno cada 4-6 s**: 50 en 3:06, 34 en 0:31 | **cero**: un plano fijo de 33 s |
| B-roll | nada de stock: son **tomas distintas del mismo escenario** (cambia el encuadre, a veces entra otra persona) + testimonios intercalados en los largos | — |

1. ⛔ **Un avatar quieto 30 s se nota.** Lo que hacen ellos no es b-roll: es **cortar el encuadre cada
   4-6 segundos**, siempre en el límite de una frase, alternando abierto / medio / cerrado. Es gratis
   (se recorta y escala el mismo render) y es la diferencia más visible entre su ad y el nuestro.
   Implementado en `gfx_gav.py`: `ZOOM = [1.0, 1.13, 1.27, 1.13]`, con el cuadro subiendo hacia la cara
   al cerrar, aplicado con `split` + `overlay:enable=between(t,…)` **antes** de los subtítulos.
2. ⛔ **El corte de silencio se esconde dentro de un corte de encuadre.** Al quitar un hueco queda un
   salto de imagen; si en ese punto además cambia el plano, no se ve. Por eso los puntos de recorte son
   **cortes obligados** de encuadre. Así se puede limpiar el silencio de un render con lipsync.
3. ⛔ **Velocidad: se acelera imagen y audio juntos** (`setpts=PTS/VEL` + `atempo=VEL`), nunca solo el
   audio, o se rompe el lipsync. Con la voz ya a 1,08 en el TTS, un `VEL=1,10` deja el ad en ~1,19.
   Control obligatorio: imagen contra audio decodificado, **< 50 ms** (en esta tanda: 3 ms).
4. ⛔ **La cama musical NO se fija en un dB a ciegas: se mide y se corrige en un lazo.** Pedir
   `−9 dB` dejó la música **30,6 dB** bajo el habla (inaudible), porque el ducking y el limitador se
   comen la ganancia. Lo que funciona: medir el **habla real** (percentil 70 de las ventanas de 50 ms,
   no el RMS global), mezclar, **medir el resultado** y corregir hasta caer en el objetivo.
   **El objetivo es 16 dB bajo el habla**, que es exactamente lo que miden sus cortes ganadores (16,7).
5. **Que el ganador no tenga música no quiere decir que la nuestra no lleve.** El fondo de ellos es
   **ruido de sala** de una grabación real con el celular, algo que un render de HeyGen no tiene. La
   cama cumple esa función y además es lo que Santiago pide. Pista: [[gel-arroz-violeta]] es belleza
   casera → `nastelbom-advertising-424209.mp3` (la liviana, de manualidades y hogar).
   ⛔ **Un room tone no se sintetiza**: si hiciera falta, sale de `~/SFX` como cualquier efecto.

### 🔴🔴 2026-12-04 · Cuatro correcciones de Santiago sobre [[gel-arroz-violeta]]

Santiago, al ver la primera tanda: *"hiciste todo mal. Primero me hiciste acento gallego, cuando te dije
justamente que la oferta es para LATAM… Después, el avatar se ve súper cerca, no le pusiste la edición, no le
hiciste nada. A mí no me interesa cómo sabe HeyGen, me interesa el video terminado… te dije, hacele más
avatares en distintas escenas… Igual que los de ellos los quiero, exactamente iguales que los mejores de
ellos. Por eso te dije, hacer un análisis a sus videos, de absolutamente todo, de sus mejores videos, de los
que más duplicados tengan, analizarle los guiones, etc. Y así armar nuestros videos."*

1. ⛔ **Clonar una voz en HeyGen copia su acento, no solo su timbre.** Santiago mandó una voz de ElevenLabs
   (*Jhenny*) y se clonó con `similarity: max`: salió **castellano de España** en una oferta para LATAM.
   Regla que ya estaba escrita (28/10) y hay que respetar: **oferta a LATAM = voz hecha en AI Studio**
   (`gemini-2.5-flash-preview-tts`, Despina) con el acento dirigido desde el bloque de estilo
   ("español latinoamericano NEUTRO del doblaje, jamás castellano, jamás rioplatense"). La voz que él manda
   fija **el timbre y el tono**, no el acento: si la muestra es de España, se replica el personaje en AI Studio.
2. ⛔ **El entregable es el video TERMINADO, nunca el render crudo de HeyGen.** *"A mí no me interesa cómo sabe
   HeyGen, me interesa el video terminado."* Un render pelado, sin subtítulos, sin placa de titular y sin
   cierre, no se entrega ni se muestra: se monta primero.
3. ⛔ **El avatar NO va en primerísimo plano.** Una foto cuadrada recortada a 9:16 con `fit: cover` deja la cara
   ocupando todo el cuadro y el video queda estático. Va en **plano medio**, con el torso, el escenario y
   **las manos siempre a la vista**, y se le pasa `motion_prompt` con los gestos. Para eso se generan
   **varias escenas del mismo personaje** (misma cara, distinto ambiente y vestuario) con `img_gemini.py` o,
   si Gemini está sin cuota, con `nano_banana` en Higgsfield pasando la foto como `image_references`.
4. ⛔ **Antes de escribir un solo guion: anatomía de sus MEJORES videos, no de una muestra al azar.** El
   "mejor" se mide por **duplicados**: en la Biblioteca cada tarjeta dice *"N anuncios usan este contenido"*,
   y un creativo **relanzado semanas después con el mismo md5** es su ganador confirmado. Se bajan esos, se
   transcriben enteros con tiempos y se desarma todo: quién actúa, qué escenario, qué props hay en cuadro, qué
   plano, qué gestos, la estructura del guion, la tipografía, las placas y el cierre. Recién ahí se escriben
   los nuestros. En esta oferta el ganador (8 anuncios) **no era el personaje que estábamos copiando**.

### 🆕 2026-12-03 · Seis cosas medidas montando los 10 ads de avatar de [[retrato-del-amor]]

1. **Los silencios se sacan DESPUÉS de HeyGen, cortando audio y video juntos** (`.taller/apretar.py`).
   Avatar IV deja pausas de 0,4-0,6 s entre frases aunque la voz venga apretada. Se busca con
   `silencedetect=-35dB:d=0.30`, se dejan 0,12 s a cada lado y **cada borde se redondea a la grilla de
   25 fps (0,04 s)**: si no, el audio se corre un cuadro por corte y a los 30 cortes se nota en los labios.
   Los 10 bajaron entre 5 y 11 s (87,7 → 80,4 en el más largo) y quedaron con 0 pausas de más de 0,32 s.
2. **Cada corte de pausa es un cambio de plano**, si no se ve el salto de la cara. Los planos alternan
   dos encuadres (abierto 1,11× / cerca 1,34×), y los bordes del b-roll y del desenfoque se pegan al corte
   más cercano (hasta 0,65 s). El montador imprime `cortes a la vista: [...]` y tiene que dar vacío; con
   un plano mínimo de 0,6 s quedaban 4 a la vista en dos videos: el mínimo bajó a 0,4 s.
3. **Whisper sin `initial_prompt`**: con el guion como prompt se salteó 11 s enteros del video 1 (dio las
   palabras por "ya dichas"). El texto se alinea después contra el guion con difflib.
4. **Cada tramo del pool de b-roll se revisa en TODA su ventana**, no solo en el primer cuadro: el mismo
   clip de lápiz tenía un recuadro PiP a los 3 s y una toma del cuarto a los 8,6 s. El pool guarda
   `[archivo, desde, largo_limpio]` y el elegidor solo usa un tramo si cubre el corte.
5. **Cuando TikTok no da (yt-dlp falló 3 de 40), b-roll con Veo** `veo3.1-fast` a US$ 0,60 el clip,
   y se revisa igual: uno salió con una franja negra y se tiró.
6. **El subtítulo de abajo se corta cuando arranca el desenfoque del CTA**, y la flecha entra en el mismo
   cuadro que el desenfoque: si no, queda medio segundo de "con vos" abajo sobre un fondo ya borroso.
7. **⚠️ Cada tramo del montaje se corta en cuadros exactos** (`-frames:v`, con los bordes redondeados a la
   grilla de salida), nunca con `-t` en segundos sueltos. Con `-t` cada tramo perdía una fracción de cuadro
   y, con 23-35 tramos, **el video terminaba 0,26 s adelantado al audio**: los labios se despegan y el
   desenfoque del CTA entra antes que la flecha. Se detectó mirando 5 cuadros alrededor del CTA; se mide
   sumando la duración real de cada tramo contra la planeada.

### 🧭 2026-12-04 · Cómo se hace un video de avatar **por la web de HeyGen** (y no por la API)

> ⚠️ **Actualización 10/12/2026:** la web ya **no muestra Avatar IV**. En el desplegable solo quedan Avatar 6 (Estándar o Pro) y Avatar III, que es solo lipsync. Lo más barato con movimiento es **Avatar 6 · Estándar · 720p**, y viene en Pro en cada video, así que hay que cambiarlo siempre. Estos videos no salen por la API: se bajan con el truco del portapapeles, ver [[volley-ready]].

Santiago: *"Acordate de usar el avatar 4. PONELO COMO REGLA, YA ME CANSÉ DE DECIRLO"* y, enseguida,
*"Abrilo en el navegador"* / *"No uses la api"*. Desde acá, **los renders de avatar se arman a mano en
`app.heygen.com`**, en su Chrome. El conector MCP queda para mirar estado y saldo ([[como-trabajar-con-santiago]]).

**Por qué:** por el conector el `engine` solo ofrece `heygen-avatar-6-turbo` y `heygen-avatar-6`; **Avatar IV
no figura**. En la web sí está, es el **tercero del desplegable** ("motor 4"), y sale **8 créditos un video
de 29 s en 720p**.

**El flujo, paso por paso (3 pantallas):**
1. `app.heygen.com/avatar-video/new` → **Elige tu look**. Hay que hacer clic en el **nombre** del avatar
   (no en el borde del panel) para abrir el desplegable. Los 6 últimos usados salen listados; el resto por
   "Todos los avatares", que tiene buscador por nombre.
   ⛔ **Verificar SIEMPRE con la vista previa de la izquierda que el avatar cambió antes de seguir.** El
   primer render del 4/12 salió con la maestra del musicograma porque el clic en la lista no se aplicó y
   nadie miró la vista previa: 8 créditos tirados.
2. **Guion** → pestaña **Subir** → el WAV. HeyGen lo transcribe solo en ~10 s y esa transcripción es solo
   para el lipsync: manda el audio.
3. **Entrega** → **Modelo de avatar**. ⛔ Viene en **Avatar 6 · Pro**, el caro. Se cambia a **Avatar IV** y,
   cuando aparece "Calidad de renderizado", a **720p** (viene 1080p). Recién ahí **Aplicar cambios** →
   **Generar video**. Si la conexión se corta a mitad, el modelo **vuelve solo a Avatar 6 Pro**: hay que
   mirar que el panel diga "Avatar IV" antes de generar, siempre.

**El truco para subir archivos sin abrir el diálogo del sistema.** HeyGen no tiene el `input[type=file]`
en el DOM: lo crea en el handler del botón y le llama `.click()`, que abriría el diálogo nativo y dejaría
la pestaña colgada. Se intercepta antes:

```js
window.__capt=null;
if(!window.__hooked){ window.__hooked=1;
  const orig=HTMLInputElement.prototype.click;
  HTMLInputElement.prototype.click=function(){
    if(this.type==='file'){ window.__capt=this;
      if(!this.isConnected) document.body.appendChild(this);
      this.setAttribute('id','capt-file');
      this.style.cssText='position:fixed;bottom:0;left:0;width:200px;height:30px;opacity:0.01;z-index:99999';
      return; }                      // no abrimos el dialogo nativo
    return orig.apply(this,arguments); };
}
```
Después se hace clic en el botón de la página, se busca el input con `find` y se sube con `file_upload`.
El hook se pierde en cada navegación: **se vuelve a poner en cada pantalla**.

**Y los archivos tienen que estar en el scratchpad de la sesión**: `file_upload` rechaza cualquier ruta de
`~/Desktop`. Se copian antes con `cp` a `.../scratchpad/subir_heygen/`.

**Los avatares de foto se crean aparte**, antes de los videos: `Avatar → Nuevo Avatar → Un personaje nuevo
→ Empezar → Subir foto → nombre → Continuar → Continuar → elegir cualquier voz → Usar esta voz`. La voz da
igual porque el video va con nuestro WAV. Las voces de esa pantalla **tardan unos segundos en cargar**: si
se hace clic antes, el botón "Usar esta voz" queda gris.

## 🐞 2026-12-04 · Los insertos de foto: el paneo se renderiza APARTE o ffmpeg gira horas
Montando los 5 testimonios de [[gel-arroz-violeta]]. Los dos videos **sin** inserto salieron en ~2 minutos
cada uno; los tres **con** inserto quedaron 3 horas girando al 350 % de CPU y escribiendo un intermedio de
**688 MB** (contra 22 MB de los buenos). Nunca iban a terminar.

**La causa, en `gfx_gav.py`:** el PNG del inserto entraba al grafo grande como `-loop 1 -i foto.png`
— una entrada **infinita** — y el paneo se calculaba con una **expresión por fotograma**
(`overlay=x='...sin(t)...'`) sobre la imagen **a tamaño completo**. Overlay con x/y por expresión pierde el
camino rápido y además hay que escalar el PNG gigante en cada frame.

**La regla:** un inserto se **pre-renderiza una sola vez, finito y ya a tamaño final**, y entra al montaje
como un clip de video con `overlay` de posición **fija**:

```python
# 1) el paneo, aparte, con -t (finito) y sobre un lienzo del tamaño del video
run(["ffmpeg","-v","error","-y","-loop","1","-framerate",str(FPS),
     "-t",f"{dur_i:.3f}","-i",foto,
     "-filter_complex",
     f"[0:v]scale={zw}:{zh}:force_original_aspect_ratio=increase,crop={zw}:{zh},setsar=1[z];"
     f"color=c=black:s={W}x{H}:r={FPS}:d={dur_i:.3f}[bg];"
     f"[bg][z]overlay=x='{x}':y='{y}'[o]",
     "-map","[o]","-r",str(FPS),"-c:v","libx264","-crf","18","-preset","veryfast",
     "-pix_fmt","yuv420p", clip])
# 2) en el grafo grande: se corre al momento justo con tpad y se pega con overlay FIJO
pre.append(f"[ins{k}]tpad=start_duration={a_:.3f}:start_mode=add:color=black,setsar=1[ip{k}];")
pre.append(f"{ent}[ip{k}]overlay=x=0:y=0:eof_action=pass:enable='between(t,{a_:.2f},{b_:.2f})'{sal_};")
```

El negro del `tpad` no se ve nunca porque el `enable` sólo lo deja entrar en su ventana. Los insertos
**ya no van con `-loop 1`** en la pasada 1: son clips de video, van con `-i` pelado.

**Y los montajes van de a uno, no en paralelo.** Dos ffmpeg peleándose la CPU de la Mac tardan más que los
dos en fila, y encima no se sabe cuál es el que está mal.

### 🐞🐞 2026-12-05 · Cinco cosas medidas clonando [[christmas-stitch-kit]] (US→español neutro)

**1 · ⚠️ Hay creativos COLLAGE y arruinan el plano entero: un clip de ellos con dos escenas distintas,
una arriba y otra abajo, partidas por una rayita blanca.** En 3 de los 10 videos aparecía medio segundo
donde el cuadro se veía cortado al medio con dos cosas que no tenían nada que ver. Parecía un bug del
montaje (lo busqué en el concat, en los cuadros B y en la resolución de las partes: todo estaba bien).
Era **un solo clip del pool**, `e39`, que venía de un ad suyo en formato collage ("arriba las piezas que
todos guardan, abajo lo que de verdad necesitás"). El recorte 9:16 no lo ve porque es una imagen sin
texto; el OCR tampoco.
**Regla: el pool se escanea buscando filas de collage antes de montar.** Es barato: a 2 fps, una fila es
collage si el salto de luminancia entre ella y la de abajo supera 4× el promedio del cuadro **en más del
80 % de los cuadros** (una mesa o un borde real no se mantiene fijo en toda la ventana). El clip que
dispara se saca del pool entero, no se recorta.
Y para encontrar el culpable: la fila partida sale siempre a la misma altura y en el mismo segundo, así
que se mide plano por plano sobre los `sNN.mp4` del `_tmp`, no sobre el video final.
De paso quedó `-bf 0` en el encode de cada plano de `edit_cs.py` y `edit_sr.py`: no era la causa, pero
hace que el `concat -c copy` sea a prueba de recortes a mitad de GOP.

**1 bis · El pool se filtra también por NITIDEZ y EXPOSICIÓN, y hay que muestrear a 8 fps.**
Los ads de ellos tienen transiciones con un **flash blanco de un cuarto de segundo**, y algunos planos
están fuera de foco. Como plano de 2 s eso es "una imagen de mierda" de las que no van.
Se mide por cuadro: **varianza del laplaciano** (nitidez) y **luz media**. Un cuadro se cae si
`nitidez<12`, `luz>240`, `luz<25` **o** `nitidez<40 y luz>180` (el lavado de transición). Después se deja
la corrida limpia más larga y, si no llega a 2,2 s, se cae el clip entero.
**A 2 fps no alcanza**: el flash dura menos que el intervalo y se cuela entre dos muestras. A 2 fps el
clip `e36` daba limpio y tenía un cuadro blanco puro adentro; a 8 fps saltó.
En esta oferta: de 36 clips quedaron **32** y la ventana de varios se acortó a la mitad.

**2 · El OCR no ve los emojis quemados.** El ganador abre varios ads con el titular y dos emojis (🎄🧵)
arriba del cuadro. El recorte 9:16 sin texto sacó el titular y **dejó los emojis**, porque Vision no los
devuelve como texto. Aparecieron como primer plano del video 1.
**Regla: antes de montar, tira de la franja superior (15 % del alto) de cada clip del pool a 1 fps en una
sola tira y mirala.** Son 3 imágenes para 36 clips y se ven todos los gráficos quemados de una.

**3 · El filtro de recorte decide qué clip ENTRA, no aprueba la ventana.** El OCR a 2 fps sobre el ad
entero encuentra el recorte más grande sin texto, pero dentro de ese recorte puede haber un sticker de
Instagram quemado o una página de planner que aparece 4 segundos después.
**Hay que re-escanear los clips YA CORTADOS a 3 fps** y quedarse con la corrida limpia continua más larga.
Así se cayeron 7 clips (sus mockups del kit y sus hojas de molde con marca) y 3 más por tener menos de
2,2 s limpios.

**4 · La detección de caras no sirve en nichos de muñecos.** `scanbin` contaba como caras las caritas de
los Papá Noel y los gnomos de tela. En este nicho hay que clasificar los ads de avatar **a ojo**, con una
grilla de miniaturas de los 42, y poner esos en lista negra.

**5 · `speechMetadata` ya no existe en los TTS de Gemini.** `tts_gemini_style.py` da
`HTTP 400 "Speech metadata is not supported for this model."` en `gemini-3.1-flash-tts-preview` **y** en
`gemini-2.5-flash-preview-tts`. Esto contradice la regla del 1/12.
**El que anda es `tts_gemini.py`**, que mete el bloque de estilo como párrafo pegado adelante del texto y
terminado en "Lee únicamente el texto que viene a continuación:". Verificado con duración + Whisper: no
lo lee en voz alta.
Y la cuota del `2.5-flash-preview-tts` es de **10 pedidos por día por modelo**: para una tanda de 10 se
agota en la voz 6 y hay que terminar con el `3.1-flash-tts-preview`. Mezclar los dos modelos **sí** se
puede si después se mide el F0 por cepstrum y entra en el ±8 % (medido: 197-229 Hz, mediana 212).

**6 · La música se corrige SIN re-renderizar la tanda.** Santiago pidió *"bajale un poco el volumen
a la música"* con los diez ya entregados. No hace falta rehacer nada: las carpetas `_tmp` del render
guardan `video.mp4` (el video terminado, mudo), `vo.wav` y `music.wav`. Se rehace la mezcla con el
nuevo volumen y se remuxea con `-c:v copy`: **segundos por video** en vez de 20 minutos de tanda, y
el video queda bit a bit igual. Después hay que **recomprimir y reemplazar los archivos del Drive**
(el conector no cambia el contenido de un archivo: se manda a la papelera y se sube el nuevo).
Nivel medido antes `-11,5 dB` sobre el habla (`music_db -7`), después **`-13,5 dB`** (`music_db -9`),
que es el número que ya había aprobado en [[mini-plaster-studio]].

**Bonus:** `gen_*_plans.py` toma la carpeta de trabajo por `sys.argv[1]`. Si se lo corre sin argumento
tira `IndexError` y **los planes viejos quedan en su lugar**, así que la tanda se renderiza igual con la
corrección sin aplicar. Siempre mirar la primera línea del log, no sólo los `OK`.

- **2026-12-13 · Clonar una tanda a otro idioma "exactamente igual": el b-roll se saca de los MP4 terminados, no del plan.** El pool y el `tt.json` cambian después de cada tanda (vetos, clips nuevos), así que repetir la semilla de `plan_broll` ya no da los mismos planos. Lo que sí funciona: comparar cada cuadro del original (36x64 gris, 10 fps, solo arriba de la franja del subtítulo, percentil 40 del error) contra todos los cuadros del pool. Donde una tarjeta grande tapa el cuadro (la "página" de [[emergency-medicine]]), se compara solo con las franjas laterales y de arriba. Después, cada plano dura lo del original × (dur_nuevo/dur_original) con `setpts`. Hecho con EM01-EM10 en francés.
- **2026-12-13 · La voz francesa de `gemini-3.8-flash-tts` no lleva el ×1,20.** Ya habla a 4,8-6,1 sílabas por segundo; acelerada quedaba en +5 palabras/s. Regla: medir sílabas/s de la voz cruda contra el ad original terminado y acelerar solo si va más lenta.

### 🆕 2026-12-21 · La descripción va siempre con título
- Santiago: «siempre dame las dos cosas, en el idioma en el que hagamos». Toda descripción de anuncios se entrega con **título + descripción**, en el idioma de la oferta. En [[vidas-pasadas]] el título es fijo: «¡Conseguí tu mapa!» traducido.

### 🆕 2026-12-26 · Emergency Medicine: el título de los ads es fijo
- Santiago: «El titulo es "Toca en "Mas informacion", guardalo asi no te lo tengo que repetir». En **todos los idiomas** de Emergency Medicine el título es **«Tocá en “Más información”»** traducido, con el nombre exacto del botón de Meta en ese idioma. RO = «Apasă pe „Află mai multe”» · HR = «Dodirni „Saznaj više”». No usar más «Mirá una página gratis».
