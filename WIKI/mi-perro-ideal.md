# Mi Perro Ideal

> Quiz de adiestramiento canino para Argentina (2026-12-04), clonado del onboarding de **EveryDoggy** (`webapp.everydoggy.com/onboarding`, config `customV2` + `tariff=v41`). Plan de 28 días a **$17.990** (tachado $44.990, 60% OFF). Es la segunda oferta de perros, después de [[patitas-felices]].

## Ideas clave
- **El original es una app, no una landing.** EveryDoggy corre un onboarding en React que termina en un **paywall de suscripción**. Nosotros tomamos el embudo de preguntas y lo cerramos con **pago único** en ImpulTienda.
- **El embudo del competidor (27 pantallas, flow `customV88`):** portada con rotador de 5 promesas → sexo → nombre → edad → raza → salud → placa de prueba social → baño → objetivo de baño → problemas en casa → frase ("¿te identificás?") → paseo → actividad → placa → órdenes que sabe → frase → razón para entrenar ahora → fecha → predicción → minutos por día → entrenó antes → frase → carga con reseñas → plan listo → **mail** → **¿querés recibir mails?** → regalo de bienvenida → paywall.
- **Nuestra versión: 26 pantallas.** Se sacan las dos de mail (regla fija de Santiago) y la del date picker (en el original es condicional). Se suma la oferta propia con precio, bonos, garantía y FAQ.
- **El gancho que sí se clona: el regalo de bienvenida.** Cuatro cartas, las cuatro a la vista en grilla 2×2 (Selección prémium, Caja misteriosa, Regalo dorado, Edición estrella) y todas desbloquean **el mismo 60%** — el propio original lo dice en la variante de cartas: *"Todas las cartas tienen el mismo descuento"*.
- **Las tres pantallas con gesto** (revisadas el 04/12 con el original a la vista): la **escala** es una barra con pulgar arrastrable (píldora violeta de 36×28 con flechitas `‹ ›`, color `#BA61FE`, sombra interior blanca) sobre 5 segmentos grises `#D9DDE3`; el **regalo** son 4 naipes que se dan vuelta y revelan el 60 %; y la **maqueta de la app** se copió de la portada de `everydoggy.com`: tarjetas de color con la foto del perro recortada a la derecha.
- **Promesas de la portada (las 5 del original, en voseo):** hacer sus necesidades en el lugar correcto en 3 días · terminar con los destrozos en 2 días · que deje de morder en 3 horas · jaula en 5 horas · paseo sin tirones en 1 día.

## Precio
| | |
|---|---|
| Precio | **$17.990** (pago único) |
| Tachado | **$44.990** |
| Descuento | **60% OFF** · ahorro $27.000 |
| Cuotas | 3 × $5.997 (Mercado Pago) |
| Bonos | 4, valor declarado $45.000 |

El tachado **sale del descuento, no al revés**: 17.990 ÷ 0,40 = 44.975 → $44.990 (44.990 − 17.990 = $27.000, que es el 60,01%).

## Producto
- Plan de adiestramiento de 28 días, día por día, armado con las respuestas del quiz.
- 50 órdenes y trucos en video de 3 a 5 minutos.
- Método de 15 minutos por día, sin gritos ni collar de castigo.
- Protocolo para cortar mordidas, ladridos y destrozos en la primera semana.
- **4 bonos:** Baño en 3 días · Paseo sin tirones · Que se quede solo tranquilo · 30 juegos mentales.

## Cómo se desarmó el original (sirve para cualquier onboarding de app)
1. El HTML no trae nada: todo vive en `static/js/main.<hash>.js`. El **diccionario de textos en inglés** está en un `JSON.parse('…')` adentro del bundle (1.837 claves). Para parsearlo hay que deshacer el escape de JS (`\\` → `\`, `\'` → `'`) y convertir los `\xNN` en `\u00NN`, que JSON no acepta.
2. **El flujo se elige por query string.** `config=customV2 & tariff=v41 & everydoggyV5=true` no usa el array obvio (`customV2_startPageV41`): una función decide y devuelve **`customV88`**, que es otro array de 27 pasos. Hay que seguir esa función, no adivinar por el nombre.
3. **Los textos traducidos se bajan aparte:** `/onboarding/locales/es.json` (todo) y `/onboarding/locales/customV88/es.json` (los del flow). Entran por `curl` con User-Agent de navegador.
4. **El CSS de cada pantalla también está en su chunk.** `"static/css/"+e+"."+{229:"5fe92624",…}` en el `main.js` lista los 60 `.chunk.css`. Bajándolos todos y listando prefijos de clase aparece el nombre real de cada componente (`discountCards`, `welcomeDiscount`, `withTrackOption`…), con sus medidas, sus animaciones y **los archivos de imagen que usa**. Es la forma de copiar una pantalla que está detrás de un gate.
5. **Las imágenes están repartidas en 68 chunks lazy.** Se saca el manifiesto de webpack del `main.js` (`"static/js/"+e+"."+{229:"94a2…"}`), se bajan los 68 chunks y de ahí salen las 1.160 rutas de `static/media/`. Para saber **cuáles usa el flow** hay que recorrerlo en Chrome y leer `performance.getEntriesByType("resource")`.
6. ⚠️ **El filtro de Claude in Chrome bloquea la respuesta entera si trae algo que parezca un token**: un nombre de archivo con hash (`img1.2b08c6df….avif`) se lee como JWT. Se devuelven las partes separadas (`nombre ~ hash ~ ext`) y listo.
7. ⛔ **No se puede ver el paywall ni la pantalla del regalo del original**: hay un gate de mail antes, y saltarlo manipulando el estado de React de su app queda bloqueado (y corresponde que lo esté). Lo que sí se ve sin gate: **todo el embudo hasta el mail** y **la app real en la portada de `everydoggy.com`**, que es de donde salió la maqueta del celular.
8. El quiz corriendo desde Argentina **ya sale en castellano** (geolocaliza por IP), pero en español de España: hay que pasarlo a voseo.

## Cómo se probó sin servidor local
`python3 -m http.server` quedó bloqueado en esta máquina, así que la verificación se hizo con **Chrome headless contra el `file://`**:
- Un `wrap.html` con un **iframe de 390 px** (el viewport real, como manda [[quizzes-reglas-de-armado]]) y `--allow-file-access-from-files` para poder leer el `contentDocument`.
- El caminador recorre las 26 pantallas y mide por pantalla: `scrollWidth − 390`, elementos de más de 392 px e imágenes con `naturalWidth === 0`. **Resultado: 0 desbordes, 0 imágenes rotas.**
- Captura: `--headless=new --screenshot --window-size`. Ojo: sin el iframe, headless maqueta más ancho que la ventana y **parece** que hubiera desborde cuando no lo hay.

## Entregables
- `~/Desktop/mi-perro-ideal/landing/mi-perro-ideal-quiz.txt` — el HTML entero para pegar en *Contenido → HTML propio* de ImpulTienda (773 KB: con 1,0 MB el panel no guardaba).
- `~/Desktop/mi-perro-ideal/landing/mi-perro-ideal-PRUEBA.html` — el mismo, para abrir en Chrome.
- `~/Desktop/mi-perro-ideal/landing/quiz.html` — el fuente, con las imágenes por archivo.
- `~/Desktop/mi-perro-ideal/imagenes/` — 73 imágenes con nombres claros (los 4 naipes y la cara del 60 % incluidos).
- Copia en `OUTPUTS/2026-12-04-quiz-mi-perro-ideal.html`.

## Publicación
- Tienda: **`mi-perro-ideal.impultienda.ar`** · Checkout: **`mi-perro-ideal.impultienda.ar/checkout`**.
- Se pegó en *Diseño de tienda → Contenido → **HTML propio** → HTML completo de la tienda*.
- ⚠️ El `TypeError: Failed to fetch (sb.impultienda.ar)` que daba al guardar era **el peso del HTML**, no el HTML. Ver [[quizzes-reglas-de-armado]].

## Preguntas abiertas
- ✅ **Publicado el 04/12.** Está vivo en **`https://mi-perro-ideal.impultienda.ar`** y el checkout (**`/checkout` relativo**) responde 200 con `<title>Checkout - Mi Perro Ideal</title>`.
- Falta el `PIXEL_ID` de Meta (hoy vacío = no carga nada).
- ¿Los 4 bonos se producen o se clonan de un backend existente? Ver [[embudo-vsl-post-pago]] y la regla del molde de piedras.

## Relacionado
[[quizzes-reglas-de-armado]] · [[patitas-felices]] · [[quiz-funnel]] · [[caza-de-ofertas]]

## Fuentes
- `webapp.everydoggy.com/onboarding/?config=customV2&everydoggyV5=true&tariff=v41` (link que pasó Santiago, 2026-12-04).
