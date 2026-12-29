# Vidas Pasadas (quiz)

> Clon argentino del quiz de vida pasada de Astranumerica (`quiz.astranumerica.com/vidas-passadas`, Brasil, 1.541 anuncios activos). Mismo embudo de 9 pasos, copy propio en voseo, precio AR$ 16.999, cierre con VSL.

## Ideas clave
- **El embudo es cortísimo y eso es el producto.** 9 pantallas, "menos de 2 minutos": género → mes → día → década → año → estado civil → área trabada → el patrón → nombre → carga → resultado. No hay placas intermedias y no hay que agregarlas: el gancho es la velocidad.
- **La mecánica que vende es el tercer número.** De la fecha salen dos números a la vista (camino de vida y número del día) y un tercero con candado y blur ("tu número kármico"). Se calcula igual que los otros, pero solo se revela pagando. Es el mismo truco de los candados con blur de [[circulo-astral]], aplicado a un dato numérico en vez de a un párrafo.
- **La fecha se pide en cuatro pantallas, no en una.** Mes → día → década → año. Cuatro clics en vez de un selector: cuadruplica el compromiso y no cuesta nada.
- **Ellos cierran con VSL de VTurb y el precio aparece recién en el checkout.** Eso contradice la regla del 5/12 (ver más abajo). El nuestro cierra con VSL igual, pero la oferta con precio se destapa debajo del video.

## Detalles / notas
- **Paleta medida del original:** fondo `linear-gradient(#1A0A2E, #2D1B4E)`, tarjetas `#06060D`, violeta `#8B5CF6`, texto mutado `#9A93A8`, tipografía Poppins. En el nuestro la base es la misma pero con **Fraunces + Inter** (regla de la casa) y dorado `#E9C476` como acento, que ellos no usan.
- **Dónde se les ve mal** (Santiago: *"el de ellos algunas partes se ven medio mal"*), y qué se hizo en el nuestro:
  1. Las 12 píldoras **blancas** del mes sobre fondo oscuro: chillan. → tarjetas oscuras con borde violeta, **agrupadas por estación** con etiqueta.
  2. La grilla de días son tiles grises con la última fila huérfana. → grilla de 7 prolija, mismo tamaño de celda, y subtítulo con el mes elegido.
  3. El emoji va **pegado** al texto en las listas (`💰Dinero`). → chip de 40 px + gap de 13 px + marca circular a la derecha.
  4. Media pantalla vacía debajo de las opciones. → "Paso N de 8" y pie compacto.
  5. Aro de carga pelado al 65 %. → anillo con degradé, porcentaje real y lista de 4 ítems que se van tildando.
- **El pie legal de ellos no se clona:** la página lleva aviso de copyright propio de "Vidana Astranumerica" (INPI/Biblioteca Nacional) y datos de otra empresa real. El nuestro lleva marca propia y el descargo de entretenimiento.
- **Aritmética del precio:** ~~tachado $49.990 (66 % OFF)~~ → desde el 2026-12-07 el tachado es el **stack del VSL, $374.700** (270.000 + 29.900 + 44.900 + 29.900). Ahorro $357.701 = **95 % OFF**. Cuotas: 3 × $5.666.
- **El retrato de vida pasada es regalo visual**, borroneado y con candado, "normalmente $33.998 · hoy GRATIS" (precio × 2, regla del 5/12). Las dos fotos salieron del banco de [[circulo-astral]]: cero créditos.
- **Peso: 105 KB** con las 3 imágenes embebidas. Muy por debajo del tope de 800 KB de ImpulTienda.
- Verificado: 11 pantallas, 0 desbordes a 390 px, 0 imágenes rotas, 0 errores de consola, los dos géneros, y los CTAs resueltos a `/checkout`.

## Producto y tienda (2026-12-07)
Santiago: *"Creá vos la tienda en ImpulTienda y hacé todo, meté el quiz, creá los ebooks"*.
- **Quiz**: embed de Panda (`5a00be80-…`) pegado en `<template id="vsl-template">` **sólo el iframe** (el marco ya tiene
  `aspect-ratio:9/16`). Se agregó el listener de `panda_timeupdate`: la oferta sale con el tiempo REAL del video
  (`SEGUNDOS_OFERTA = 572`) y el reloj queda de respaldo. Probado por `postMessage`: oculta a 100 s, visible a 600 s.
  Entregable: `~/Desktop/Vidas Pasadas/landing/PEGAR-EN-IMPULTIENDA.txt` (110 KB).
- **Ebooks** (`~/Desktop/Vidas Pasadas/producto/`, fuente en `.taller/producto/build.py` + `contenido_mapa.py`), A5, estética del quiz:
  - *Mapa de las Vidas Pasadas* (26 págs.): enseña a calcular el número kármico **con la misma fórmula del quiz**
    (`red(camino + día + letras del nombre)`) y trae **9 registros** con lo que el VSL promete (quién fuiste, nombre que
    llevaste, la cuenta abierta, cuántas vidas te cobran, dónde te cobran hoy, quién caminó con vos, tu señal), el
    "qué esperar a las 24 h / 7 / 30 / 90 días", diario de señales y garantía de 30 días.
  - *Regalo 2 · El Mapa de los Vínculos Kármicos* (10 págs.): tabla 9×9 con 5 tipos de vínculo y un gesto para cada uno.
  - *Regalo 3 · El Calendario de tus Días de Mayor Fuerza 2027* (12 págs.): días calculados de verdad (número del día = tu número)
    y días de cierre (número anterior al tuyo).
- **Regalo 1 · El Alivio de la Primera Noche (audio)** — TERMINADO (2026-12-07): `producto/Regalo 1 - El Alivio de la Primera Noche.mp3`,
  **9:01**, voz Orus con `gemini-2.5-flash-preview-tts`. El cierre que faltaba: `b4b.wav` (el intento colgado) traía la voz bien
  hasta "sólo estaba tapado" (se cortó en 34 s) y las últimas 4 frases (`b4c`) salieron de **AI Studio web**, que tiene cuota
  aparte de la API (la del 2.5 flash y la del 2.5 pro estaban en 429). Pausas recortadas a 1,2 s: 10:36 → 9:01.
  También hay `Regalo 1 - El Alivio de la Primera Noche.mp4` (tapa fija + audio, 7,5 MB) y `Regalo 1 - tapa.jpg`.
- **Tienda — CREADA (2026-12-07)**: **`tu-vida-pasada.impultienda.ar`** (`vidas-pasadas` estaba tomado), es-AR, pesos,
  mail de soporte **losebooksvirtuales@gmail.com** (lo eligió Santiago).
  - Quiz pegado en *Contenido → HTML propio* (108.927 caracteres) y verificado en vivo; `/checkout` da 200 ("Checkout - Vidas Pasadas").
  - Principal: *Ritual de Saldo Kármico + Mapa de las Vidas Pasadas*, **$16.999** tachado **$374.700**, PDF y tapa subidos → "Listo".
  - Bonos con su valor: Regalo 1 ($29.900), Regalo 2 ($44.900, PDF + tapa), Regalo 3 ($29.900, PDF + tapa). Tapas = 1ª página del PDF (`sips`).
  - ⚠️ **Regalo 1 sin archivo**: el bono no acepta audio y Recursos no acepta MP3. El MP4 en Recursos dio *Failed to fetch* y la
    extensión de Chrome se cortó 3 veces con `file_upload` de 5–7 MB. Falta arrastrar a mano `producto/Regalo 1 - El Alivio de la Primera Noche.mp4`
    a *Diseño → Recursos* y pegar su URL en el *Link de descarga externa* del Regalo 1 (o un link de Drive público).
  - **Pagos y pixel: SIN configurar a propósito** (Santiago: *"No, eso dejalo sin"*). El diagnóstico marca esos dos en rojo.

## Preguntas abiertas
- El **VSL está terminado** ([[vidas-pasadas-vsl]]) y la oferta del quiz ya está alineada a él (2026-12-07: Ritual de Saldo Kármico, stack $374.700 → $16.999, garantía de 30 días, `SEGUNDOS_OFERTA = 572` con el VSL de 10:58). Falta subirlo a Panda/VTurb y pegar el `<iframe>` en el `<template id="vsl-template">`.
- Tienda creada: `tu-vida-pasada.impultienda.ar`. Faltan el archivo del Regalo 1, los pagos y el pixel (estos dos, cuando Santiago diga).
- Falta el **backend**: los 4 OTOs se clonan del molde de Scented Stones.

## 🔁 Renovaciones del "3 - Todos nacemos" (10/12/2026, skill renovacion-creativos)
- **Números (captura del 10/12):** el AD03 *Todos nacemos* (formato **podcast**: señora de pelo blanco + entrevistador, b-roll de animales; ángulo **animal de poder**, hecho por Damián) mete **las 19 compras** de la tanda: CPA US$4,39, US$83,47 de gasto, ROAS ~2,38, **frecuencia 1,16**. Los otros 9 no llegaron a US$1. Por la regla del 26/11 no está saturado: le falta presupuesto.
- **AD11-15, solo cambia el hook verbal** (cuerpo y CTA textuales desde 8,3 s): 11 pregunta (*¿Vos sabés cuál es tu animal de poder?*), 12 corrección (*No es mala suerte*), 13 storytime (*Yo tenía 62 años…*), 14 dato escondido (*Tu fecha de nacimiento esconde…*), 15 hook delante del hook (*Si este video te apareció hoy, no es casualidad*).
- **Cómo se hicieron:** la misma señora con `wan2.7-r2v` (ApiMart) desde un cuadro limpio del ganador y una muestra de su voz. Montaje con ffmpeg y subtítulos al estilo del ganador. Costo: US$3,26. En `~/Desktop/Vidas Pasadas/anuncios/` y en el Drive, carpeta *Test de vida pasada*.
- **Corrección de Santiago (10/12):** *"aumentale la velocidad y cortá silencios"* → los 5 a 1,20 y sin pausas (37-42 s). Se reemplazaron en el Drive. Las versiones sin apretar quedan en el taller, en `dia-1/sin-apretar/`.
- Guiones: `OUTPUTS/2026-12-10-renovaciones-vidas-pasadas.md`. Taller: `~/Desktop/Vidas Pasadas/renovaciones/semana-2026-12-10/`.

## 🌎 Versión LATAM en español neutro (2026-12-11)
Santiago: *"Necesito que me hagas el quiz de vidas pasadas en español neutro, exactamente con todo igual, el vsl queda el mismo, por más que esté en acento argentino, lo único que quiero en acento neutro es el quiz, y el precio es de 14,90 usd"*.
- **Archivo:** `~/Desktop/Vidas Pasadas/neutro/landing/quiz-vidas-pasadas-neutro.html` + `PEGAR-EN-IMPULTIENDA.txt` (106 KB). Copia en `OUTPUTS/2026-12-11-quiz-vidas-pasadas-neutro.html`.
- **Igual que el AR:** las mismas pantallas, imágenes, motor, el **mismo embed de Panda** (VSL argentino) y `SEGUNDOS_OFERTA = 450`. Checkout relativo `/checkout`.
- **Lo que cambió:** tuteo (Descubre, Responde, Eres, Escribe, TOCA, arrastras, contigo, sientes/escríbenos), VARÓN → HOMBRE, *trabarse* → *estancarse*, *me trabo* → *me freno*, *mail* → *correo*, *cada peso* → *cada centavo*, *Adentro* → *Dentro*.
- **Las estaciones se sacaron del paso del mes:** "Verano · Diciembre – Febrero" es del hemisferio sur; para México y Colombia queda mal. Ahora se agrupa por trimestre (Enero – Marzo…).
- **Precio en USD:** US$ 14,90, stack **US$ 288** (Ritual 197 + Regalo 1 27 + Regalo 2 37 + Regalo 3 27), ahorro US$ 273,10 = **95 % OFF** (el mismo % que el AR). Se fueron las cuotas de Mercado Pago; en su lugar: *"Precio en dólares (USD) · pagas en tu moneda local"*.
- Verificado: 0 formas de voseo (contadas), 10 pantallas a 390 px sin desbordes y sin imágenes rotas, precios renderizados correctos.
- **Tienda: «Vidas Pasadas LATAM», `tu-vida-pasada-latam.impultienda.ar` (2026-12-11), COPIA de la argentina.**
  - Primero la armé a mano y quedó **sin pospagos**. Santiago: *"Clonaste la tienda? Así ya tenía todos los pospagos"* → la borré (en Impul "Eliminar tienda" la archiva y libera el lugar y el subdominio) y la copié.
  - Cómo: *Crear nueva tienda → "Copiar una tienda que ya tengo"* (arriba a la derecha del asistente), origen *Vidas Pasadas · ARS*, moneda **USD**, nombre distinto. **No** es el "Clonar tienda" del menú, que es Markets y pide tokens (había 0). La copia trae la landing, el principal, 3 bonos, **4 upsells**, el post-compra y el diseño del checkout. Cobros, dominio, pixel y mails no se copian.
  - Después de copiar: quiz neutro pegado encima del argentino (era la misma versión: embed `a828a5b2`, 450 s, 812 líneas), principal **14,90 tachado 288**, bonos 27/37/27, y el botón del checkout de «RECIBÍ TU MAPA» a «RECIBE TU MAPA».
  - Verificado en vivo: VSL, `PRECIO 14.9`, 0 imágenes rotas, checkout en **US$ 14.90**, funnel post-compra **ACTIVO**.
  - Upsells con el precio convertido automáticamente: Cuaderno de Don Salim US$ 14,74 · La Cuenta de los Tuyos US$ 20 · El Corte de Linaje US$ 10,44 · Elías, Todos los Días US$ 8,59. Sus páginas siguen en voseo y el panel avisa que hay que revisar si tienen montos escritos a mano.
- **Ojo:** el VSL dice los precios en pesos. Santiago lo aceptó así. La tienda para esta versión tiene que ir en **USD (Multidivisa + Impul Pay)**, ver la regla del 6/12 en [[quizzes-reglas-de-armado]].

## 🇫🇷 Cruce de ads AR ↔ FR (14/12/2026)
- Drive *Test de vida pasada*: los 20 ads de **ADS ARG** (16 videos y 4 fotos) ya tienen versión en **ADS FRANCES**. No queda nada argentino por traducir: las próximas renovaciones FR tienen que ser nuevas.
- Equivalencias: v1-v6 = v1-v6 · 11-15 = B1-B5 · de Damián: *si hace* = A1, *Si hay algo* = A2, *si hay alhgo* = A3, *Todos nacemos* = A4, *vos sabes* = A5.
- En ADS ARG quedó metido un video francés (`VP-FR2-A5-Quest-Probleme-Parce.mp4`).

## 🇭🇺 Cruce de ads AR ↔ HU y tanda HU-11 a HU-20 (14/12/2026)
- ADS HUNGRIA tenía v1-v6 + Foto 1-4: faltaban **16 videos** argentinos. Se hicieron 10 y se subieron: **VP-HU-11 a VP-HU-20** (guiones HU + ES en `OUTPUTS/2026-12-14-ads-vidas-pasadas-HU-10.md`, montador `OUTPUTS/scripts-quiz/vidas-pasadas/ads-hu-1214/montar_hu.py`).
- Equivalencias: 11-15 = HU-11 a 15 · *si hace* = HU-16 · *si hay alhgo* = HU-17 · VP-AR-02 = HU-18 · VP-AR-05 = HU-19 · VP-AR-08 = HU-20.
- **Quedan sin hacer en HU** (descartados por repetir gancho dentro de la tanda; sirven para otra): *vos sabes* (= 11), VP-AR-01 (= *si hay alhgo*), VP-AR-03 (= *si hace*), VP-AR-04 (= 13), *Todos nacemos* y *Si hay algo* (mismo guion que el ganador con otro montaje).
- Formato: HU-11 a 16 = hook de HeyGen con la señora del podcast + el ganador HU *mindannyian-egy* (desde «Egy barátnő», 8,05 s, o entero en el 15). HU-17 = presentadora de noticiero + ganador entero. HU-18 a 20 = señora a cámara (~12-15 s) + b-roll de TikTok con voz Leda (AI Studio, ×1,2, pausas cortadas).

### Registro de la tanda (14/12)
- **Voz de los hooks: clon de HeyGen de la señora húngara del ganador** («VP HU Senora podcast»). Excepción aprobada por Santiago para que hook y cuerpo suenen a la misma persona; el resto de las voces sigue saliendo de AI Studio web.
- ApiMart quedó sin saldo (US$ 0,04) y Grok sin créditos hasta el 19/12: los clips salieron de HeyGen (Avatar 6 Estándar 720p).
- Borrar subtítulos quemados del b-roll argentino con inpaint deja manchas: descartado, se usa b-roll nuevo de TikTok.
- **B-roll de TikTok:** la búsqueda de tikwm está bloqueada por Cloudflare; los ids se sacan de las páginas `tiktok.com/tag/<tag>` en su Chrome (muteadas). Tags que sirvieron: `wolfaesthetic`, `owlaesthetic`, `sandtimer`, `foggyforest`, `rainywindow`, `candlesaesthetic`. **No sirven:** `hourglass` (fitness), `vintagephotos` y `journalingaesthetic` (tutoriales con texto), `starrynight` (perfumes), `eagles` (fútbol americano). Descartar planos con luma media < 38 (velas casi negras).
- HeyGen agrega 0,80 s de aire al principio del audio subido (medido por correlación en los 3).

## 🇩🇰🇮🇹🇷🇴 Tanda FR2 en danés, italiano y rumano (29/12/2026)
- **Pedido:** los 10 videos franceses del 13/12 (VP-FR2-A1…A5 y B1…B5) **exactamente iguales**, para testear otros países. Sólo cambia el idioma. Palabra clave: **FR2 DA IT RO**.
- **Avatares:** los tres personajes del original argentino (señora del podcast, entrevistador y noticiera) recreados con un cuadro limpio del video, en la cuenta de HeyGen de Damián: «VIDAS Senora podcast», «VIDAS Entrevistador podcast», «VIDAS Noticiera». ⛔ Regla de Santiago: nunca avatares nuevos ni distintos.
- **Costo:** 134 créditos los 30 videos (Avatar 6 Estándar 720p). El truco: **un solo render por personaje e idioma** con todos los ganchos y el cuerpo separados por 0,7 s, y después se corta. Entrevistador y noticiera van con los tres idiomas en un mismo audio.
- ⛔ **Regla de Santiago (29/12): si varios videos sólo cambian el gancho, el cuerpo se hace UNA vez** (en HeyGen y también en el armado) y se le pega a cada gancho: `rapido.py`. 6 videos en ~1 min contra ~30 s cada uno.
- **Estructura:** A1, A3, A5 y B1–B5 = 8 ganchos + un mismo cuerpo; A2 y A4 = voz en off con guion propio. Nombres: DA 08–17, RO 08–17, IT 01–10.
- **HeyGen agrega 0,8 s fijos adelante** (medido igual al principio y al final en los 5 renders).
- **Voces** (AI Studio web, 3.8 Flash TTS): señora Vindemiatrix, entrevistador Orus, noticiera Leda. El audio completo queda en `<audio src="data:…">` recién cuando termina de sonar.
- **B-roll:** el de los videos franceses, con el subtítulo viejo borrado (`limpiar.py`). Subtítulo original = **Arial Black**, amarillo la palabra que suena, 60 % de la altura.
- **Whisper:** no pasarle el guion como `initial_prompt` al alinear: en frases que se repiten bajó la cobertura a 14 %.
- Expertos en la descripción: DA Elias Varming, IT Elia Varelli, RO Ilie Vărzaru. Guiones: `OUTPUTS/2026-12-29-guiones-vidas-pasadas-FR2-DA-IT-RO.md`; descripción: `OUTPUTS/2026-12-29-descripcion-ads-vidas-pasadas-DA-IT-RO.md`.
- Taller: `~/Desktop/Vidas Pasadas/renovaciones/fr2-da-it-ro/.taller/` (scripts copiados en `OUTPUTS/scripts-quiz/vidas-pasadas/ads-fr2-da-it-ro-1229/`).

## 🇫🇷 Renovaciones FR3 (29/12/2026) — los 10 producidos y subidos
- **Números FR del 13 al 29/12 (312 compras, ROAS 1,76):** V3 podcast 156 compras a 2,03 · Foto 3 «Qui étais-tu» 46 a 2,33 · V1 Élias 11 a 2,16 · ANNEE en off 16 a 1,87. Los ganchos nuevos sobre el mismo cuerpo rindieron menos: QUEST 1,20, PLUPART 1,18, DATE 1,12.
- **Conclusión:** en francés, el próximo paso es formato nuevo, no más ganchos sobre el podcast.
- **Competidores directos:** Hint / Selene Arden (`hint.app/past-life`), Lazo del Alma (`ochtendlicht.com`, y en francés `lelekkoteleke.com`), Alma Antigua, Astranumerica (`animal-do-poder`).
- **Los 5:** calculadora · Élias para escépticos · el familiar con el que chocás · elegí un animal · 2027 año de la Cabra. Guiones: `OUTPUTS/2026-12-29-renovaciones-vidas-pasadas-FR3.md`. Taller: `~/Desktop/Vidas Pasadas/renovaciones/fr3-1229/`.
- **Estado:** VP-FR3-01 a 10 en Drive ADS FRANCES y en la carpeta local `anuncios/`. Tanda completa. De los primeros 5 Santiago dijo «quedaron muy bien»: este estilo queda como referencia.
- **Los otros 5:** déjà-vu · Élias con tres señales · tu día de nacimiento (sumar las cifras) · imagen doble (rostro grande o mujer del pañuelo) · carta de 200 años escrita a mano. Voces Despina (06, 10), Orus (07) y Leda (08, 09); Élias costó 9 créditos más de HeyGen.
- **Producción:** voces Orus y Despina (Gemini 3.8 Flash TTS); Élias en HeyGen, cuenta de Damián («VIDAS Elias Varela», misma foto de siempre), 10 créditos en Avatar 6 Estándar 720p. Ilustraciones propias del VSL con movimiento de profundidad (`par.py`), clips de TikTok y gráficas propias sobre el pergamino de la Foto 3. Scripts: `OUTPUTS/scripts-quiz/vidas-pasadas/ads-fr3-1229/`. Descripción: `OUTPUTS/2026-12-29-descripcion-ads-vidas-pasadas-FR.md`.
- **Aprendido:** clips con marca de agua del autor se descartan y se elige otro; en un fuego superpuesto el borde se difumina con máscara; un efecto de sonido nunca pisa la primera palabra del gancho; los números y carteles superpuestos nunca tapan caras (van a la esquina o debajo del subtítulo).
- Ya hay otra tanda FR activa en Meta (QUELQUU, DATE NAISSAN, MOITIE, INFORMAT, EAU, JE CROYAIS, VIEILLE, QUI TU): no se pudieron leer sus guiones.

## Relacionado
[[circulo-astral]] · [[quizzes-reglas-de-armado]] · [[caza-de-ofertas]] · [[quiz-funnel]]

## Fuentes
- `quiz.astranumerica.com/vidas-passadas` recorrido entero el 06/12/2026
- OUTPUTS/2026-12-06-quiz-vidas-pasadas-ar.html

> **12/12/2026 — Pospagos pasados a TSL** (sin VSL, mismos productos) y downsells fijos en 50 %. Detalle en [[tsl-pospago]]. Tiendas: tu-vida-pasada (AR) y tu-vida-pasada-latam (tachado corregido a US$).

## 🛒 Checkout — igual al argentino en todos los idiomas (21/12/2026)
Regla y receta completa en [[quizzes-reglas-de-armado]]. Banners en `OUTPUTS/scripts-quiz/checkout-banners/`.

## 📝 Descripción de los anuncios — molde fijo para todos los idiomas (18/12/2026)
- **Regla de Santiago (18/12):** cuando pida «la descripción de los anuncios» de Vidas Pasadas en un idioma, se entrega **siempre este mismo texto** traducido fiel, sin reescribirlo. El experto va con el nombre local del país (HU = **Varga Gábor**, UA = **Ілля Варченко**, …). El botón se nombra como lo muestra Meta en ese idioma («További információ», «Детальніше», «Más información»).
- **Molde (húngaro, tal como lo pasó él):**

```
🔮 A születési dátumod 3 számot rejt. Kettő első pillantásra is látható. A harmadik, a karmikus számod, felfedi, ki voltál egy előző életedben, és milyen elvarratlan ügyet hoztál magaddal.

Varga Gábor numerológus egy kevesebb mint 2 perc alatt elvégezhető tesztet készített, amely a születési dátumod és a neved alapján kiszámítja ezt:

✅ Ki voltál, és milyen nevet viseltél
✅ A lezáratlan adósság, amely ma is újra és újra megjelenik a pénzügyeidben vagy a szerelmi életedben
✅ A karmikus számod, és hogyan rendezheted ezt az adósságot

🎁 Tartalmazza az Előző Életeid Térképét + 3 ajándékot, 30 napos garanciával.

👉 Töltsd ki ingyen a tesztet a „További információ” gombra kattintva.
```
- **Título fijo (Santiago, 21/12/2026):** «Szerezd meg a térképedet!» (¡Conseguí tu mapa!), traducido al idioma de la oferta. «Siempre dame las dos cosas»: título **y** descripción, en el idioma que se esté haciendo. NO = «Få kartet ditt!».
- Traducciones hechas: UA → `OUTPUTS/2026-12-18-descripcion-ads-vidas-pasadas-UA.md`.
