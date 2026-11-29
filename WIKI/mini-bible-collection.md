# Mini Bible Collection (mercado inglés)

> Clon de la oferta de **Hannah Brooks** (`mini-bible-collection.clickystore.org`): 80 plantillas para imprimir, cortar y armar mini Biblias con versículos King James, más 12 bonos, a **US$28** en pago único. Nosotros salimos en el **mismo mercado (inglés)** a **US$21.99**. Pedido de Santiago del 29/11/2026: 6 ads de testeo con su comunicación, sus estructuras y sus ángulos, bien dirigidos a **generar ingresos**.

## Ideas clave
- **141 ads activos, 41 videos distintos**, todos desde el 16/11 (es una oferta de dos semanas que escaló rápido). Una sola página (Hannah Brooks), un solo link, CTA "Más información", titular casi único `⭐️⭐️⭐️⭐️⭐️ 4.9/5` (133 de 141).
- **17 textos principales.** El que más corre (52 ads): *"A little keepsake that touches the heart and carries the word of God"* + 4 checks + *"All for just $28, one-time payment"*. Los otros abren con escena: el brunch del ministerio de mujeres, *"Only 4 Sundays left before Christmas"*, el bazar de la iglesia, *"Where did you buy that mini Bible??"*, *"Stop giving the women in your group candles"*.
- **El visual es 100 % IA:** fotos generadas animadas (manos con la mini Biblia en una puerta, en un auto, en un bolso, en una mesa de casamiento), páginas del producto y una avatar mujer a cámara ("Hannah"). Nada de TikTok.
- **Dicen el precio en el video** ($336 tachado → $28) y lo muestran en una caja amarilla.

## Radiografía de sus guiones (28 videos transcriptos)
| Cuerpo | Largo | Estilo visual | Ganchos que le ponen |
|---|---|---|---|
| **A · Pila de bonos** (el de más impresiones) | 93-106 s | etiquetas rosas `#E2197D` en el centro + caja negra abajo | *"Want to make beautiful mini Bibles for your church or your craft business…"*, *"You don't need any design software"*, **"A mini Bible keychain like this sells online for around $15. I make mine at home"**, *"I printed it at home on two sheets"*, *"I'm 68, I don't own a fancy computer…"* |
| **B · Empezá a vender** | 52-57 s | avatar + páginas, letra blanca con palabra amarilla | *"Mini Bibles are one of those things almost nobody has seen yet"*, **"Only four Sundays left before Christmas and the orders already started"**. Cierra con *"start turning your faith into extra income today"* |
| **C · POV en la cocina** | 46-50 s | manos en la cocina de noche, letra blanca con amarilla | *"The women's ministry Christmas brunch is Sunday, so tonight I'm making 40 mini Bibles"* (y variantes: Bible study del jueves, "nobody at our church expected this") |
| **D · Objeción** | 49-76 s | letra blanca con palabra verde / etiquetas violetas | *"What paper should I use? How do I cut and assemble this?"*, *"Still wondering if you can assemble it even if you've never done crafts?"* |
| Sueltos | 30-32 s | — | **bazar de la iglesia "selling them for $5 each"**, *"When she opened it, she cried"*, *"Stop giving candles they'll toss in a drawer"* |

- Estructura común: **gancho de escena o de plata → "son un éxito en iglesias, bautismos, regalos" → problema (medidas, papel y tinta desperdiciados) → "imprimí, cortá, armá" → pila de bonos o pasos → garantía de 7 días → precio → CTA.**
- Ángulos de ingreso que ya usan: el llavero de $15, el bazar a $5, "almost nobody has seen yet, everyone stops to look", "start with 2 samples / print only what you sell", el kit listo para vender con licencia comercial y "extra income".

## Su landing
80 plantillas + 12 bonos (80+ tarjetas, 20+ plantillas para hombres, 2.500+ páginas interiores, 60+ clásicas y premium, guía ilustrada de armado, machete de impresión y materiales, **Sell-Ready Kit + licencia comercial**, mini Biblias personalizadas, cajitas de promesas, libritos de oración, fechas especiales, pack de papelería con planner 2027). Valor declarado $336 → **$28**, garantía 7 días, "Approved by 12,000+ church sisters", 4.8/5 de 350 reseñas. La landing está detrás de Cloudflare: con `curl` da 403, se lee con Chrome sin ventana (`--dump-dom`).

## Tanda 1 (29/11/2026): 6 videos, un gancho distinto cada uno
| # | Clon de | Gancho (todos llevados a la plata) | Dur. |
|---|---|---|---|
| 1 | cuerpo A con el gancho del llavero (r08) | *A mini Bible keychain like this one sells for around fifteen dollars online* | ~78 s |
| 2 | cuerpo B (r20) | *Only a few Sundays left before Christmas, and the orders already started* | ~57 s |
| 3 | el bazar (r09) | *Tiny mini Bibles to sell at the church bazaar* (vendo a $5-10, me salen $1) | ~42 s |
| 4 | cuerpo A con el gancho de 68 (r27) | *I'm 68… and last week I sold forty of these at my church* | ~60 s |
| 5 | POV cocina (r04) | *A lady from our women's ministry ordered forty mini Bibles… at five dollars each* (= $200, $40 de materiales) | ~50 s |
| 6 | objeción (r17) | *What paper should I use? … And who's going to buy them?* | ~55 s |

- Guiones EN + ES: `OUTPUTS/2026-11-29-guiones-mini-bible-EN.md`. Videos en `~/Desktop/mini-bible/anuncios/` y en el Drive.
- **Voz:** Sulafat (nicho de mujeres de iglesia), `gemini-3.1-flash-tts-preview`, estilo de mamá del Medio Oeste grabándose en la cocina. Juez: americana nativa, 9/10, volumen normal. Tempo a ~182 ppm.
- **Música:** la cama de Santiago para manualidades y hogar (`nastelbom`, ya balanceada).
- **Motor nuevo `OUTPUTS/scripts-vsl/render_mb.py`:** arma cada video con **su** b-roll según una lista de planos anclados a frases del guion (la fuente se estira entre 0,65x y 1,6x), sin un solo plano de la avatar. Tapa sus etiquetas rosas con las nuestras (tamaño ≥ la suya), borra sus subtítulos de letra en la banda medida de cada fuente, borra sus cajas negras y amarillas y pone las nuestras ($21.99, licencia comercial, garantía, CTA).
- **Raspador nuevo `OUTPUTS/scripts-vsl/biblioteca_cdp.py`:** baja TODOS los ads de una búsqueda de la Biblioteca con Chrome sin ventana + DevTools (interceptor de GraphQL instalado antes de cargar + rueda real), sin necesitar Claude in Chrome. 141 de 141 en 12 vueltas.

### 🐞 Cinco cosas medidas armando la tanda (29/11)
- **La cara entra ANTES del corte que detecta el script.** Con ventanas que terminaban justo en el corte detectado, la avatar se coló en 3 de 6 videos (la transición es un fundido de ~0,3 s). Regla: las ventanas se fijan con **detección de caras a 10 cuadros/s** sobre la fuente (`scanbin`), no con el corte, y el editor **no puede pasarse del final de la ventana** (si falta tiempo, frena hasta 0,5x o congela el último cuadro).
- **El control final es automático:** caras a 4 cuadros/s + OCR del render buscando `$28`, `learn more`, `mini bible collection`. Los 6 terminaron en 0 caras.
- **Sus cajas negras de abajo se encuentran por la LETRA, no por la caja:** blanca o amarilla pegada a negro (umbral < 48, porque la del `$28` es gris translúcida). Por componente negro no se separan cuando se pegan a un fondo oscuro (tablero del auto, canasta). Se borran siempre y se dibuja la nuestra encima.
- **Su precio es letra amarilla sobre caja negra**, no caja amarilla: se clonó igual con `$21.99`.
- 🐞 **`pgrep -f "<patrón>"` dentro de un loop de espera se encuentra a sí mismo** (el patrón está en la línea de comando del propio loop) y la espera nunca termina sola. Se espera por PID (`ps -p <pid>`).
- ⚠️ Lo que queda: en los planos de la cocina, el título dorado de la tapa ("Born to Save Us") cae en la banda de sus subtítulos y sale desenfocado, y en 2-3 fundidos se ve 0,2 s de su palabra a medio borrar.

## Preguntas abiertas
- **Nombre y landing nuestra:** los guiones dicen "this collection / this mini Bible collection" (genérico) para no atarse a un nombre. Falta la landing a US$21.99 con los mismos 12 bonos, la garantía de 7 días y la licencia comercial, porque los ads los prometen.
- Texto principal (primary text) en inglés: falta.
- ¿Se prueba el cuerpo A entero (93 s, el ganador) además de los recortes a ≤ 80 s?

## Relacionado
[[caza-de-ofertas]] · [[guiones-y-anuncios]] · [[internacionalizacion]] · [[studio-solaire-fr]] · [[noche-de-citas-cristiana]]

## Fuentes
- Biblioteca de anuncios, búsqueda `mini-bible-collection.clickystore.org`, 29/11/2026 (141 ads).
- 28 videos HD transcriptos con faster-whisper; landing leída con Chrome sin ventana.
- `OUTPUTS/2026-11-29-caza-ingles-cinco-ofertas.md` (de donde salió la oferta).
