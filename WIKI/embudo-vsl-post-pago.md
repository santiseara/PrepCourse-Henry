# Embudo VSL post-pago
> ⭐ **12/12/2026 — Corrección de Santiago:** los upsells ahora van como **TSL** (texto, sin VSL, precio sólo abajo de todo). Estructura en [[tsl-pospago]].

> El backend más potente: OTOs con VSL de avatar, un downsell con ruleta por cada uno, escalera de precios por mercado y el guión de OTO en 8 puntos. (fuente: RAW/2026-10-10-wiki-previa/embudo-vsl-post-pago.md)

La versión más elaborada del backend: en vez de una imagen y un botón, **cada OTO es un video de venta con avatar**. Ver [[aumento-de-aov]] para la mecánica básica de upsells.

## La estructura de precios

Cuatro OTOs, **cada uno con su downsell al 50%**:

| | Habla inglesa (front 27 USD) | Habla hispana (front 19 USD) |
|---|---|---|
| OTO 1 | 37 USD | 29 USD |
| OTO 2 | **97 USD** — soporte 1-a-1 (GPT personalizado) | 19 USD |
| OTO 3 | 27 USD | 10 USD |
| OTO 4 | 20 USD | — |

El OTO de 97 USD es un **GPT personalizado como soporte 1-a-1**. Coste marginal cero, valor percibido alto — hay lección dedicada a crearlo. Es el mismo razonamiento que los bonus de [[seleccion-y-modelado-de-oferta]].

## El flujo completo, con los downsells

```
CHECKOUT (compra aprobada)
      │
      ▼
   OTO 1 ──acepta────────────────► OTO 2 ──acepta──► OTO 3 ──► THANK YOU
      │                              ▲                 ▲       (descargas)
   rechaza                           │                 │
      ▼                              │                 │
  DOWNSELL 1 ──acepte o rechace──────┘                 │
                                                       │
                     OTO 2 ──rechaza──► DOWNSELL 2 ─────┘
```

Reglas:

- **Cada OTO tiene su downsell**, que aparece solo al rechazar
- Del downsell **se sale siempre al OTO siguiente**, se acepte o se rechace
- Santiago monta **3 o 4 OTOs**
- **Todos los caminos terminan en la thank you page** con los links de descarga

## Un caso sin order bumps

Dato que aísla el efecto del post-pago: un embudo suyo con **ticket promedio de 43 USD** montado **sin order bumps ni upsells previos** — solo con OTOs post-pago en Impultienda.

Es la mejor evidencia de que el post-pago es la palanca de AOV más fuerte ([[aumento-de-aov]]).

## El principio de venta

Lo más transferible de la lección, y lo que decide si el post-pago funciona:

> **Tu objetivo es crearle nuevos problemas en el VSL post-pago y presentarle las soluciones ahí mismo.**

Concretamente: identificar los **problemas adicionales que la persona va a tener al implementar** el producto que acaba de comprar.

### La otra estrategia: el mismo problema, mejor resuelto

Alternativa —y probablemente la más fácil de acertar— al principio de «crear nuevos problemas»:

> **Resolver exactamente el mismo problema del producto principal, pero de forma más efectiva, más fácil y más rápida.**

Ejemplo concreto: vendiste un **recetario en PDF** → el OTO 1 es un **curso de cómo cocinar esas recetas**. Mismo problema, mejor solución.

Funciona porque el cliente **ya demostró** que ese problema le importa lo suficiente como para pagar. No hay que convencerlo de nada nuevo.

Las dos estrategias conviven: resolver mejor lo mismo (OTO 1) y abrir problemas siguientes (OTO 2 y 3).

Y el corolario sobre selección de nicho:

> El nicho más fácil para upsellear post-pago es el de **ingreso extra**: le vendiste la solución a «generar ingresos», pero ahora tiene el dolor de vender poco, y marketing, y ventas… siempre hay un problema siguiente.

## El proceso de producción

**1. Detectar los OTOs.**
Subir el **PDF de la página de ventas a Claude** y hablarle por micrófono explicando la estructura de precios que quieres. Claude propone los productos. Santiago alterna entre hacerlo con prompt y hacerlo a mano, según cuán claro tenga los problemas adicionales del nicho.

**2. Generar los entregables.** Se le piden a Claude en el mismo chat.

**3. Guion del VSL.**
Con `prompt-vsl-oto-post-purchase` ([[biblioteca-de-prompts]]), pidiendo **texto listo para pegar en ElevenLabs**. Sale un guion de ~8 minutos que después se acelera a **5–6 minutos**.

**4. Audio en ElevenLabs.**

**5. Avatar en HeyGen.**
- Prompt para crear el avatar, adaptado a la landing del front
- ChatGPT genera la imagen
- HeyGen: subir foto → crear avatar → **escena tras escena**, cargando los audios de ElevenLabs

**6. Edición en CapCut.**
Deliberadamente mínima. **Sin B-rolls.** «Lo más simple posible, no me enrosco con eso.»

**7. Alojar el video.**
**Bunny Stream** o **Panda Video**. Funcionan igual.

**8. Montar el embudo.**
Se crean los productos con nombre y precio, y se marca la casilla **post-compra**.

La plataforma es **Impultienda** (confirmado en `mentoria-2026-06-07`, donde aparece varias veces con transcripción limpia; en la transcripción de esta lección salía distorsionada). Se usa como **checkout**, a menudo combinada con Shopify e InLead. Ver [[tracking-y-atribucion]] para su configuración de pixel y UTMs.


## Detalles de producción que ya se probaron

- **La VSL va en 9:16**, vertical. Las fotos del avatar se generan en 9:16, con la cara en el tercio de arriba y espacio libre abajo. El proyecto de HeyGen se configura en vertical **antes** de generar.
- **Movimiento del avatar: estable.** En vertical la cara ocupa más pantalla y el movimiento delata que es IA.
- **Subtítulos a la altura de las manos** (62–68% de la altura del cuadro). Tapan el movimiento que más delata al avatar.
- En CapCut: cortar silencios, acelerar a **1,2–1,4×**, confeti al inicio y un B-roll cada 3–5 segundos.
- El guion se le pide a Claude **"listo para pegar en ElevenLabs"**.
- **Tiempos en la página del OTO:** el botón y el texto aparecen a los **150 segundos** (cuando la VSL presenta la oferta). A los **600 segundos** se ocultan elementos. Temporizador rojo de **10 minutos**.
- Hosting: Panda Video o VTurb, con barra de progreso ficticia y "retomar reproducción".
- **Downsells:** van con ruleta, no con video (ver «Downsells con ruleta»).

- **Impul, funnel "Disparar siempre" (visto 7/12/2026 en Retrato del Amor):** el funnel autogenerado les pone **15 / 20 / 25 % de descuento a los UPs** y 40-50 % a los DS. Siempre: UPs en 0 y DS con **"$ Off" fijo** (precio UP − precio DS), en el widget Descuento de cada oferta. Los DS quedan sin salida: conectarlos a mano. Para reemplazar un PDF de upsell: input oculto `accept=application/pdf` de la tarjeta, archivo desde el scratchpad (no desde el Escritorio). (fuente: sesión 7/12/2026)

- **Corrección de Santiago (7/12/2026, Retrato del Amor): el botón de compra aparece AL MINUTO (60 s) en todos los upsells**, no en el segundo del precio. Si el VSL dura menos de un minuto, el botón sale al terminar el video (evento `ended` de Panda). Aplicarlo por defecto en los próximos embudos. (fuente: chat 7/12/2026)

## Downsells con ruleta

**Cada downsell es una página con una ruleta de descuento.** La persona gira, la ruleta frena en su descuento y recién ahí aparece el botón de pago. La ruleta reemplaza al delay del video.

- ~~Un descuento distinto en cada downsell (50 · 53 · 47 · 45 %)~~ **Corregido por Santiago (12/12/2026): el downsell es SIEMPRE 50 %, en todos. «Nada más, no le pongas más».** Lo que cambia entre pantallas es la rueda (otros valores alrededor), no el premio: `GANA = 50` y descuento `% Off` 50 en Impul. Ver [[tsl-pospago]].
- **Cada pantalla tiene su propia rueda.** Solo en el primer downsell el premio es el máximo de la rueda. En los demás hay valores más altos que no le tocan.
- **Nunca resaltes el número ganador** con tamaño o color: lo delata antes de girar.
- Los precios se redondean **hacia abajo** a dólar entero, así el descuento real siempre es igual o mayor al que se anuncia (37 → 18 USD es 51,4%, y se anuncia 50%).
- **Colores:** la ruleta usa la paleta de la marca, con buen contraste entre el texto y cada porción. Si la paleta es pastel, poné los números en un color oscuro en vez de blanco.
- Claude la arma en HTML a partir de la landing de la oferta, así hereda los colores y la tipografía.

## KPI

Take rate del post-pago **por encima del 15%** ([[aumento-de-aov]]).

## Requisito técnico

El upsell post-pago exige **checkout en dólares** — Shopify Payments, Stripe o PayPal, y eliminar Shopify Markets. En pesos argentinos no funciona. Ver [[shopify-y-checkout]].

## Complementos prácticos

- **La regla de orden: el ticket más alto va segundo, no primero.** Por ejemplo 37 → **97** → 27 → 18.
- Variante de precios en inglés: front 27 → OTO1 37 → OTO2 97 → **OTO3 al mismo precio del front** → **OTO4 ~10 USD menos que el front** (~17).
- **El post-pago vende más que el mismo producto ofrecido como order bump antes del pago.**
- **La VSL va en todos los OTO**, no solo en el primero. Los downsells, en cambio, van con **ruleta** (ver abajo).
- **Take rate de referencia para el OTO1: 20–35%**, algo menos en Argentina. El KPI de >15% es el piso.

### Reglas de Santiago para los VSL de OTO (2026-10-15, Mounjaro Humilde)
- **Felicitar solo en el primer OTO.** Si se felicita en todos, "no tiene sentido". Del OTO 2 en adelante se arranca directo, continuando la conversación anterior.
- **Los VSL tienen que estar encadenados entre sí** (correlación: cada uno retoma al anterior) y **no repetir fórmulas ni frases**, para que no suene a IA.
- **Duración:** el OTO 1 dura 4–5 min (quedó en 4:15 y "quedó bien"). **Cada OTO siguiente, un poco más corto** (2026-10-15): OTO 2 ~3:45 (~750 palabras), OTO 3 ~3:15 (~650), OTO 4 ~2:45 (~550).
- **Velocidad: exportar a 1.2–1.3x** (2026-10-15: "acordate de ponerle 1.2 o 1.3 a la velocidad del video, así se ve mejor"). Se hace con `SPEED=1.2` en `edit_vsl_quiz.py`. El guion tiene que ser más largo para compensar (~1.000 palabras para 4 min a 1.2x).
- **Cuánto texto es un OTO de 3 a 5 minutos** (medido el 2026-10-28 contra las voces ya rendidas de Herrero: 167 palabras = 48 s a 1,3x). La cuenta que sirve es **0,28 s por palabra a 1,3x** y **0,31 a 1,2x**, con los silencios ya recortados. O sea: **1.000 palabras ≈ 4:45 a 1,3x**. Santiago (2026-10-28): *"quiero videos de entre 3 y 5 minutos"*, así que la tanda sale en **1.030 / 960 / 800 palabras**.
- **Entregables: solo 2 por OTO** (2026-10-15: "poné solo 2 cosas como entregable"). Sin listas largas ni regalo sorpresa.
- Avatar: la misma experta del front (Nutri Mounjaro). Los B-rolls se pueden repetir, se crean nuevos si hace falta, y la edición va con formatos variados (split, full, green screen, pip).
- Escalera de Mounjaro Humilde: Anti-Antojos $14.990 → Nutri Luana 24 h (GPT) $29.990 → Rostro Desinflamado $9.990 → Reafirmante Casero $6.990.

### Estructura de 8 puntos del guion del OTO
1. Felicitar y tranquilizar sobre la compra que ya hizo
2. Validar el producto principal e introducir un **«pero»**: un caso concreto donde no alcanza
3. Presentar la nueva solución **con nombre propio** y una explicación que le dé credibilidad
4. Gatillo de escasez o exclusividad (era solo para alumnos, se libera únicamente por esta compra)
5. Entregables + bonos, con **un bono «secreto»** que solo se revela dentro del área de miembros
6. Anclaje de precio: precio normal vs. precio de cliente actual, pago único
7. **Garantía extendida (30+ días)**
8. CTA reforzando que la oferta es de una sola vez

### Configuración de cada pantalla de oferta (Impultienda)
- Ocultar header y footer del pedido: con un **timer a 600 s** no aparecen.
- Insertar el video con un bloque de código embed.
- **Un timer rojo que aparece recién en el segundo exacto en que el VSL presenta la oferta.** Hay que mirar el video y anotar ese segundo. El botón y el precio aparecen con el mismo delay.
- Cascada: OTO1 aceptado → OTO2; OTO1 rechazado → Downsell1 → OTO2; y así sucesivamente.

### Entrega vs. VSL
- **La entrega instantánea compite con el VSL post-pago.** Conviene un pequeño delay en el mail de entrega para no sacar al cliente de la pantalla del OTO.

### GPT personalizado como OTO de soporte 1-a-1
- ChatGPT Plus → Explorar → Mis GPTs → Crear. Para las instrucciones, Claude adapta un prompt-plantilla largo al producto pegándole el copy de la landing. El GPT puede **buscar en internet además de usar los PDFs**.
- Configuración: nombre y persona de experto, descripción corta, instrucciones, mensaje de ejemplo, **PDFs del producto como «Conocimiento»**, **generación de imágenes desactivada** e imagen de perfil hecha con IA.
- Entrega: el link va como **botón «Soporte 1 a 1» dentro del PDF**. Funciona aunque el comprador use ChatGPT gratis.

Relacionado: [[aumento-de-aov]] · [[guiones-de-video-ads]] · [[ugc-y-video-generativo]] · [[biblioteca-de-prompts]]

## Conexiones con tu operación actual
- **[[scented-stones]] está en el nicho más fácil para upsellear:** el ingreso extra. Le vendiste "hacé plata con piedras"; los problemas siguientes son vender más, conseguir pedidos de boda, packaging y precios.
- **Borrador de escalera para Scented Stones** (inglés, front $27), sin validar:
  | | Precio | Idea | Estrategia |
  |---|---|---|---|
  | OTO 1 | $37 | ~~Video-curso~~ **"Pro Finish Bible" en PDF**: técnicas avanzadas, secado rápido, aromas que duran. Corregido: tu `prompt-crear-upsells` prohíbe videocursos ([[biblioteca-de-prompts]]) | Mismo problema, mejor resuelto |
  | OTO 2 | **$97** | GPT "Emma 1-on-1 Support" | Soporte (costo cero) |
  | OTO 3 | $27 | "Wedding & Boutique Sales Kit": guiones para vender, precios, cómo entrar a boutiques | Problema siguiente: vender |
  | OTO 4 | ~$17 | Etiquetas, tarjetas y packaging imprimibles | Problema siguiente: presentación |
- **Tu escalera en ARS** ([[landings-funnels-y-upsells]]: 9.990 → 19.990 → downsell 7.990 → **29.990**) pone el ticket más alto al final. La regla de acá es que **el más alto va segundo**. Vale la pena testearlo.
- El post-pago **vende más que el mismo producto como order bump**. Varias ideas de bumps de [[aumento-de-aov]] rinden más como OTO.
- El stack ya lo tenés: HeyGen para el avatar, ElevenLabs y Claude para el guión.

## Registro de correcciones
| Fecha | Oferta | Corrección | Regla |
|---|---|---|---|
| 2026-12-10 | Espalda Libre | Rebotó el OTO "Fiestas y Vacaciones sin Dolor": "no sirve de nada, si el producto principal ya resuelve ese dolor" | Un OTO nunca es el mismo dolor del front en otro escenario (viaje, fiestas, trabajo). Tiene que ser un dolor distinto que el front no toca: otra parte del cuerpo, la comida, el estrés, el sueño. En ofertas de salud, el slot "de temporada" del molde de piedras no se traduce como fecha: se reemplaza por un dolor nuevo |
| 2026-10-15 | Mounjaro Humilde | "Ponele 1.2 o 1.3 a la velocidad del video, así se ve mejor" | Exportar los OTO a 1.2–1.3x |
| 2026-10-15 | Mounjaro Humilde | "Que vayan siendo un poco más cortos" y "poné solo 2 cosas como entregable" | Duración decreciente; 2 entregables |
| 2026-10-15 | Mounjaro Humilde | "No tenemos que felicitar siempre; que tengan correlación entre sí y no repitan cosas como si fuera una IA"; 4–5 min | Reglas de Santiago para los VSL de OTO |

## La skill `embudo-post-compra` (3/11/2026)

Desde el 3/11 está instalado el Manual del Embudo Post-Compra de Launch Expert como skill **`embudo-post-compra`** ([[skills-launch-expert]]). Confirma la escalera y el delay del botón que ya estaban acá, y agrega:

- **Antes de diseñar, espiar el backend del competidor.** Comprar su front (mail aparte y tarjeta virtual), recorrer el post-compra **rechazando cada OTO** para ver también los downsells, grabar la pantalla y anotar en una tabla: nombre, precio, promesa en una línea, largo de la VSL, segundo del botón, tipo de downsell y %, y qué entrega. Lo que se repite en todos los competidores es lo validado; lo que nadie ofrece es la oportunidad. Recién si ninguno tiene backend se diseña desde cero.
- **Regla de oro del recorrido:** cada DS salta al OTO siguiente **en las dos ramas** (acepte o rechace). Si no, quien rechaza el OTO1 nunca ve el 2, el 3 ni el 4. En Impultienda esto se hace **a mano** en la pestaña de upsells ("Conectar a una existente"), el conector por chat deja los DS sin salida.
- **Las ruletas llevan descuentos distintos: 50 / 53 / 47 / 55 %.** Cuatro pantallas al 50 % delatan que está arreglado. En la DS1 el premio es el valor más alto de su rueda; en las DS2-4 la rueda tiene valores más altos (65, 70, 75) que nunca tocan y la porción ganadora cambia de lugar. **Nunca resaltar el número ganador.** Precio del DS redondeado hacia abajo.
- **Las 8 páginas se generan desde una tabla única** (`config.py` con nombre, precio, delay, id del video y textos + un `build.py` que escribe `OTO1..4.txt` y `DS1..4.txt`). Así el tachado del downsell nunca se desincroniza del precio del OTO.
- **El script del botón, con el detalle que importa:** la plataforma re-pinta el HTML después de cargar, así que no se guardan referencias a elementos (se buscan en cada tick) y el estado vive en `window`; se lee `currentTime` cada 500 ms con respaldo por reloj solo si el video nunca arrancó; `localStorage` para no hacer esperar en la recarga; **probar siempre en incógnito**.
- **Mapeo de ejes:** los order bumps son el mapa y los OTOs el vehículo. Si el bump es "más diseños", ningún OTO puede ser "más diseños". El hueco más grande que la VSL del front abre y no cierra va de **OTO1, al precio más alto**.
- **Tasas de toma realistas antes de prometerse un número:** 10-15 % en OTO1 y OTO2, downsell ~50 %.
- **Entregables:** PDFs con Chrome headless dejando fluir el contenido con `@page` (nada de divs de alto fijo), un dataset que alimenta varios productos, el asistente IA como Gem compartido (link verificado en incógnito, sin material de otros OTOs en la base) y planillas entregadas con link `/copy`.
- **Antes de cerrar:** comparar cada promesa de cada VSL contra el entregable. Si dice "300 mockups" y hay 21, se cambia el guion o se completa el producto.

## Montaje en Impultienda: lo aprendido con Emergency Medicine (7/12/2026)

Primer árbol armado de punta a punta sin intervención (fuente: [registro](../OUTPUTS/2026-12-05-registro-emergency-medicine.md)):

- **"Disparar siempre" arma solo UP1→UP2→UP3, cada uno con su DS** (el mismo producto con descuento). Trae descuentos de fábrica (UP2 20 %, UP3 25 %, DS 40/45/50 %) y timer de 10 min: **hay que pisarlos**. Los UP van en 0 y los DS en **"$ Off" fijo contra "Precio de tienda"**, así el precio de la ruleta coincide exacto.
- **Modo "HTML propio"** = un `<textarea>` común: se pega con portapapeles (`pbcopy` + cmd+A / cmd+V) y "Guardar". Variables `{price}`, `{compare}`, `{product-image}`, `{product-title}`; botones con `data-pp-accept` / `data-pp-decline`.
- **Conectar ramas:** en la pestaña Upsells cada rama abierta tiene un `<select>` "Conectar a una existente…". DS1 (las dos ramas) → UpSell 2, DS2 → UpSell 3. Se guarda solo: se confirma recargando (quedan abiertas solo UP3-aceptado y DS3).
- **"Compartir demo"** da un link `…/post-purchase/demo?t=…` que recorre el embudo real **sin cobrar**: ahí se prueba todo el árbol rechazando cada oferta y girando las ruletas.
- **Recursos (videos):** el servidor de subida corta archivos grandes con "Failed to fetch (sb.impultienda.ar)" aunque el tope diga 100 MB. Un día entró uno de 18 MB y al siguiente fallaron hasta 9,5 MB; **4 MB entran siempre**. Solución robusta: **partir el VSL en tramos de ~1 min** (`-force_key_frames` cada 56 s + `-f segment -c copy`) y reproducirlos como **playlist** en la página: en `ended` se cambia el `src` al siguiente tramo y el delay del botón se mide como `offset del tramo + currentTime`. Probado en el demo: pasa de tramo solo y el botón sale en el segundo exacto.
- **Videos en Panda (lo mejor):** Santiago sube los VSL a Panda y pasa el embed. El iframe de Panda **manda `postMessage` con `{message:'panda_timeupdate', currentTime}`** (también `panda_allData`, `panda_progress`): la página escucha `message` de un origen `pandavideo` y muestra el botón cuando `currentTime >= delay`. Probado en el demo de Emergency Medicine: el botón del VSL3 salió en el segundo 32 exacto. Respaldo si no llegan eventos: reloj desde que la persona toca el iframe (`blur` + `document.activeElement`). Ojo: Panda arranca en autoplay muteado con un cartel en el idioma de la cuenta ("Pulse aquí para activar el sonido"); en ofertas en inglés hay que cambiar el idioma del player en Panda.
- **Asistente IA sin Gem:** los Gems de Gemini ahora son "Habilidades" sin link para compartir y la creación de GPTs figura "no disponible". El asistente se entrega como **texto de activación** que la persona pega una vez en ChatGPT o Gemini gratis (dentro del PDF del OTO). El guion del VSL se ajustó a ese modelo.
- **Contenido IA de los ebooks:** el generador de Impultienda arma PDFs largos pero genéricos (en pediatría puso "midpoint order" sin un solo número). **Todo producto con dosis se rehace con dosis calculadas** (tabla por peso generada por script: dosis/kg × peso, tope máximo y ml según concentración) y se carga con "Reemplazar PDF".

- **Meter un OTO nuevo en el medio de un árbol que ya está vendiendo (10/12/2026, Emergency Medicine):** no se borra ni se mueve ningún nodo. Se agrega uno al final (**"Copiar de una oferta existente…"** en la rama abierta copia la oferta entera: HTML, producto, descuento, timer) y después se corre el contenido hacia abajo: cada nodo tiene un desplegable **Producto** en "Editar oferta", así que se le cambia el producto, el "$ Off" y se pega el HTML del que estaba arriba. Antes de pisar un nodo, guardar su HTML en vivo (`localStorage` del panel) para pegarlo en el de abajo. Pausar mientras tanto, recorrer el demo por las dos ramas y recién ahí activar.
- **Impul nuevo (12/12/2026, Retrato EN/HU):** "Disparar siempre" ya arma **UP1→UP2→UP3→UP4 + DS1-4** (cada DS en la rama de rechazo) y el funnel **nace Activo** con 15/20/25/30 % en los UP y 40-55 % en los DS: pisarlos enseguida. Descuento en "Editar oferta" → modo HTML propio → fila "Descuento". Los IDs de las ofertas salen de los `<option value>` de los `<select>` "Conectar a una existente…" y se abren directo en `/offer/<id>`.
- **No usar el portapapeles para pegar HTML cuando Santiago está trabajando** (12/12: copió embeds de Panda y se pegó su embed en vez de la página). Cargar el textarea con el setter nativo (`Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set` + evento `input`); para no transcribir 8 páginas, guardar UP1/DS1 en `localStorage` del panel y armar las demás cambiando líneas. "Compartir demo" puede copiar al portapapeles: anular `navigator.clipboard.writeText` antes y leer el link del `<input>` del diálogo.
- **Cargar las 8 páginas sin portapapeles ni transcribirlas (18/12/2026, Vidas Pasadas UA):** `fetch` a un servidor local (127.0.0.1) desde el panel **congela la pestaña** (Chrome frena el acceso a la red local). Lo que anda: crear con JS un `<input type=file multiple>` en el panel, subirle los 8 HTML con `file_upload` (copiados dentro del proyecto, p. ej. `.subida/<tanda>/paginas/`) y en `onchange` guardarlos en `localStorage` (`f.text()`). Después cada `/offer/<id>` se llena con el setter nativo y «Guardar». Verificación: abrir cada oferta en un iframe oculto y comparar el `textarea` con lo guardado.
- **Página de gracias de una tienda copiada:** queda en el idioma de la tienda original (pestaña «Página de Agradecimiento» del funnel): título, mensaje con `{email}` y botón se traducen a mano. El aviso «Revisá tu bandeja de entrada» es texto fijo en castellano: en tiendas de otro idioma se destilda y el aviso va dentro del mensaje.
- **PDF y tapa de cada tarjeta de ebook:** «Ver más opciones → Reemplazar PDF» pide confirmar y recién ahí dispara el input oculto (el 2.º de la tarjeta). La tapa sube directo al 1.er input de la tarjeta, sin menú; subirla desde el modal «Editar ebook» a veces da «Failed to fetch».
- **"Conectar a una existente…" no ofrece los ancestros de esa rama** (ni la oferta propia). Ojo al leer los `<select>`: los de un nodo recién creado aparecen antes que los del nodo hermano, y es fácil confundir las ramas.
- **Producto de upsell nuevo:** Diseño de ebooks → "Agregar upsell (n/4)" con precio, precio original y "solo post-compra"; los dos inputs ocultos de la tarjeta son portada (`image/*`) y PDF (`application/pdf`). Portada rápida y con el mismo estilo: el mockup de otro upsell de la tienda con el título tapado (relleno fila por fila con el degradé de la tapa) y reescrito.

## Correcciones de Santiago
- **12/12/2026 — Botón e info a los 30 s de llegar al pospago.** Pedido: *"Quiero que los botones de cta y toda la info aparezca a los 30 segundos de que llegan al pospago"*.
  - Regla: el bloque CTA (tapa, título, precio y botones) aparece a los 30 s **desde que la página carga**, sin importar el video. Se acabó el delay por segundo del VSL.
  - Script: `tick(){ if (Date.now() - S.t0 >= 30000) show(); }`.
- **12/12/2026 — Precio chiquito abajo de todo, botón de compra grande.** Pedido: *"Quiero probar de esconder un poco el precio… bien chiquito abajo de todo y que el botón de CTA… aparezca bien grande"*.
  - Regla: en UP y DS el bloque de precio (tachado + `{price}`) va **último**, debajo del "Se cobra en la misma tarjeta", a ~11 px y en gris. El botón de aceptar va a 22 px, más alto y con un pulso suave, y **sin el precio en el texto** («Sí, quiero el cuaderno», no «… por {price}»).
  - Aplicado en vivo el 12/12 a las 36 páginas de Vidas Pasadas AR y LATAM, Vies Antérieures, Retrato del Amor AR y FR. Transformación reutilizable: `OUTPUTS/scripts-vsl/pp_precio_chico.js` (idempotente, marca `/*precio-chico*/`). El HTML anterior de cada página quedó en `localStorage` del panel (`bk_precio_<offer-id>`).
  - En los próximos embudos, armar las páginas ya con este formato.
- **12/12/2026 — Tienda en US$ con oferta en €:** con descuento 0, `{compare}` sale vacío, así que el tachado se escribe fijo con el mismo formato que `{price}` («US$ 45,06»).

## Fuentes
- RAW/2026-10-10-wiki-previa/embudo-vsl-post-pago.md (página de la wiki previa, actualizada el 2026-08-10)
- Fuentes originales citadas (todavía no están en este cerebro): RAW/formacion/lecciones/creando-embudo-vsl-post-pago-criminal.md, RAW/formacion/lecciones/vsl-con-heygen.md, RAW/prompts/prompt-vsl-oto-post-purchase.md, RAW/formacion/lecciones/crea-un-gpt-personalizado-para-sumar-a-tu-oferta.md

### 🆕 2026-12-18 · Tienda copiada a otro idioma: ebooks con la IA de Impul y DS al 50 % (Emergency PT)
- **Regenerar un ebook en otro idioma:** primero se pasa título, descripción y el contexto de la IA (Configuración → General) al idioma nuevo; después *Ver más opciones → Remover PDF*. Recién con la tarjeta en *Sin contenido* aparece **Generar con IA** / **Generar todos** (elegir el mismo estilo que el original, p. ej. *Editorial*). La descripción del upsell es el prompt: va traducida entera.
- **Bajar los PDFs para controlarlos:** interceptar `HTMLAnchorElement.prototype.click` en la grilla de ebooks para juntar los links firmados, pasarlos por `window.name` a la tienda pública y bajar **un solo** Blob con los 8 (Chrome bloquea la segunda descarga por página).
- ⚠️ **Después de copiar una tienda, mirar el descuento de cada DS:** la copia trae lo que tenía el original ($ Off fijo) y la ruleta del HTML con su propio `GANA`. Regla: **50 % Off** en Impul y `GANA = 50` + etiqueta del gajo ganador en 50 %.

### 🆕 2026-12-18 · «Copiar una tienda» rompe los precios con decimales (Emergency PL)
- Al copiar la tienda PT, los upsells pasaron de 59,90/39,90/20,90/59,90 a **60/40/21/60** y el «valor percibido» de los bonos de 14,90/9,90/7,90 a **1500/990/790**. Después de toda copia: abrir «Precio, título y más» de los 8 y corregir. El valor percibido de los bonos se tipea (el setter de JS no lo guarda).
- En la landing de Emergency hay 4 imágenes «full» (`data-full`, visor al tocar una página de muestra, archivos 19-22): también hay que localizarlas, no solo las 15 visibles.

### 🆕 2026-12-26 · Al sacar un PDF, Impul también borra la tapa (Pilates con María)
- *Remover PDF* deja la tarjeta sin imagen y *Generar con IA* le pone una tapa propia. Después de generar hay que volver a subir las tapas (input de imagen de cada tarjeta); si no, se rompen también las del checkout y los pospagos, que usan esa misma dirección.
- El **Contexto para la IA** (Configuración → General) tiene su propio botón *Guardar contexto*; en una tienda copiada sigue con la oferta vieja.
