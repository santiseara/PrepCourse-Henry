# Retrato del Amor (quiz con tarotista que dibuja la cara)

> Clon para **Argentina** del quiz brasileño `retrato-amor.vercel.app` ("Retrato do Amor", taróloga **Edna Soares**): la tarotista "dibuja la cara del hombre de tu vida" con tus respuestas y vende el retrato sin borrones. En el clon la tarotista es **Marta Ríos**, el avatar de Santiago, y el retrato sale **AR$ 16.990**. Clonado el 2026-12-03. (fuente: su HTML y sus assets, bajados el 2026-12-03)

## Ficha del original
| Campo | Valor |
|---|---|
| Mercado | 🇧🇷 Brasil |
| Precio | R$ 37 · salida R$ 24,90 (en el código, un R$ 14,90 apagado el 28/10) |
| Persona | **Edna Soares**, "taróloga há 24 anos · vista na TV" (señora negra con turbante) |
| Motor | un solo `index.html` vanilla de 168 KB, sin framework, en Vercel, con `/api/site-quiz` propio |
| Checkout | **adentro del quiz**: nombre + CPF + Pix con QR, generado por su servidor; entrega por un "aplicativo da Edna" con upsells |
| A/B | `/api/site-quiz/config` → `cartas_pct: 50`: mitad arranca por un abanico de 10 cartas, mitad por "¿Cómo está tu corazón?" |

## 🧠 Cómo está hecho
- **17 pantallas:** (abanico de 10 cartas) → portada con la primera pregunta (3 opciones) → eco + presentación ("el dibujante de la policía") → cómo buscás el amor (3, el título cambia según la 1ª) → fecha de nacimiento → **mapa astral animado en canvas** → "¿le acerté?" → qué querés (3) → a qué no renunciás (3) → cómo te lastimás (3) → **3 cartas sobre la mesa** → la carta del Ojo → testimonio según la respuesta anterior → "subí el volumen" → **video del dibujo** → retrato borroso + 3 cartas de la Fecha → la hoja anotada → **recado (mini VSL)** → precio + "Acepto, universo".
- **Cada respuesta "le da un pedazo de la cara"** (la sonrisa, el pelo y la frente, la expresión): la personalización es el mecanismo.
- **Los dos mini VSL son solo manos** sobre una mesa de terciopelo rojo, con una notebook al fondo. En la pantalla de la notebook **el quiz proyecta su propio canvas del mapa astral con una homografía** (`TELA=[[234,142],[733,141],[727,443],[240,444]]` sobre un cuadro de 941×1672). Los videos son clips de Veo de 8 s que empalman: `desenho_ini` → `desenho_loop` (en bucle mientras habla) → `desenho_volta`, y `fala_a/b/c` en rueda para el recado.
- **Subtítulos palabra por palabra** (5 por vez, la activa en dorado), con la tabla de tiempos escrita en el JS. El precio **aparece cuando la voz lo dice** (`PRECO_T`), con el video todavía andando.
- **Oferta de salida:** si vuelve atrás desde el checkout, *"Esperá, mi amor"* con el precio bajado y *"el resto lo pongo yo de mi bolsillo"*; si lo rechaza, *"Queda guardado"*.
- **Retoma:** el original guarda cada pantalla en `localStorage` 7 días. **En el clon se sacó (3/12, pedido de Santiago):** al recargar arranca de cero, salvo que vuelva del checkout en menos de 30 min, que ve la oferta de salida.

## 🇧🇷→🇦🇷 Lo que cambió en el clon (2026-12-03)
- **Su HTML, su CSS y su motor sin tocar** (regla del 14/11): mismas animaciones, colores, abanico, mapa, cartas y el mismo A/B 50/50, ahora por `CONFIG.CARTAS_PCT` en lugar de su servidor.
- **Marta Ríos** en la cabecera, la portada, los testimonios y las voces. **Sin "vista en la TV" y sin la foto con Silvio Santos**: el original muestra a Edna abrazada al conductor en su programa. Es un aval falso de una persona real y no se clona (misma regla que la captura falsa del G1, 18/11). En su lugar va una foto de Marta en su cuarto con las cartas.
- **Las manos se rehicieron con las de Marta** (piel clara, uñas bordó, anillo de piedra granate, brazalete dorado, mangas violetas con guarda dorada). Se editaron los **3 cuadros clave** del original con `gemini-nano-banana-2.1-ext` y se generaron los **6 clips con `veo3.1-fast` en modo primer y último cuadro** (`generation_type:"frame"`, dos `image_urls`). Así la mesa y la notebook quedan en el mismo lugar: las esquinas de la pantalla medidas en los clips nuevos quedaron a 1-2 px de las del original, y **`TELA` no se tocó**. Costo total: **US$ 3,66** (6 × 0,60 + 5 imágenes × 0,014).
- **Voz: Leda** (Google AI, `gemini-3.1-flash-tts-preview`), elegida entre Gacrux, Despina, Leda y Vindemiatrix. Gemini la escuchó como una señora de 55-60 años rioplatense, 9/10 de natural. A 1.30 y con las pausas recortadas: dibujo 56 s, recado 94 s. Los tiempos por palabra salen de faster-whisper alineado contra el guion (3 y 9 tramos distintos), y **"dieciséis mil novecientos noventa" se muestra como `$16.990`**.
- **La hoja anotada** se rehízo en castellano con la misma letra (*iniciales / signo: Virgo / altura: 1,78 m / encuentro: día 27, mes que viene*). Las cartas, el retrato borroso y la foto de la pareja no tienen texto: se reusan.
- **Checkout:** se borró el Pix con CPF y la entrega por app. El botón sale a `CONFIG.CHECKOUT` (ImpulTienda) con los UTMs, `fbclid`, `ttclid` y `gclid`, y la oferta de salida aparece cuando vuelve del checkout (`pageshow` desde la caché, o `retoma()` con la pantalla `checkout` guardada).
- **Precios:** `CONFIG.PRECIO = 16990` y `CONFIG.PRECIO_SALIDA = 11490`. El de salida es el mismo 67 % del original (24,90 / 37), porque Santiago no lo pasó.
- Sin utmify ni sus píxeles; pixel de Meta opcional por `CONFIG.PIXEL_ID` (`AddToCart` cuando sale el precio, `InitiateCheckout` en el botón).

## Verificado (2026-12-03)
- Recorrido con clicks reales en Chrome headless a 390 px, **por las dos portadas y las 3 ramas de cada pregunta**: 0 errores de consola, 0 desbordes y 0 imágenes rotas. Las tres llegan a `/checkout?utm_source=…&fbclid=…`.
- Oferta de salida: $16.990 tachado → **$11.490**, y a la segunda vuelta *"Queda guardado"*.

## Dónde está
- Sitio: `~/Desktop/retrato-del-amor/quiz/` (index.html + `i/`, `v/`, `a/`, `f/`; 5,1 MB).
- Fuentes: `OUTPUTS/scripts-quiz/retrato-amor/`, con `build_retrato.py` (cerca de 100 pares con `assert` sobre su HTML), los clips, los cuadros clave, las voces y el caminador.

## Alemán — *Das Porträt der Liebe* (12/12/2026)
- **Tienda:** `das-portrat-der-liebe.impultienda.ar` · nombre **Das Porträt der Liebe (Retrato del Amor)** · checkout «Das Porträt der Liebe» · idioma Deutsch. Creada a mano (Omitir → HTML propio). Pedido de Santiago: *solo quiz, tienda y ebooks* (sin pospagos por ahora).
- **Oferta:** 17,90 € (salida 11,90 €), tarotista **Martha Richter**, tuteo cálido con «meine Liebe». Euros con `de-DE` (`17,90 €`).
- **Quiz:** `OUTPUTS/scripts-quiz/retrato-amor/de/trad_de.py` (108 pares) → `build_gen.py de`. Recorrido headless sin errores hasta el checkout. Paquete: `~/Desktop/retrato-del-amor/aleman/`.
- **Voces:** AI Studio web, 3.1 Flash TTS, Leda, estilo en alemán (`de/voz/estilo.txt`). El mensaje (recado) salió cortado a los 82 s: se generó la segunda mitad aparte y se empalmó después de «als du denkst.» (tono 205/195 Hz). Apretadas a ×1,22.
- **Hoja anotada:** `de/papel/lineas.json` con `TAM=78` (con el tamaño por defecto «Sternzeichen: Jungfrau» chocaba con el círculo de las iniciales).
- **Pegar sin portapapeles:** el HTML de 1,4 MB se cargó con un `<input type=file>` oculto que inyecta el panel + `file_upload`, y el setter nativo del textarea. El archivo tiene que estar dentro del proyecto (el Escritorio lo rechaza).
- **Ebooks** (IA de Impul, Editorial): principal 17,90 (tachado 89,50) + bonos *Briefe, um zu dir selbst zurückzufinden* 15,90 · *Die Checkliste der wahren Verbindung* 10,90 · *Rituale für den emotionalen Abschluss* 8,90.
- **Pendiente de Santiago:** moneda EUR, pagos y pixel.

## 🇮🇹 Italiano — *Il Ritratto dell’Amore* (13/12/2026) · palabra clave **RITRATTO**
- **Pedido:** *"la tienda de retrato, el quiz con los videos… sin los anuncios, solamente el embudo… en italiano… los ebooks y así"*. Mismo alcance que el alemán: quiz + tienda + ebooks (sin pospagos).
- **Oferta:** tarotista **Marta Ricci**, «tesoro mio», del *tu*. **17,90 € en el quiz** (salida 11,90 €), formato `it-IT`. ⭐ **Regla de Santiago (13/12):** *"en el quiz aparece en euros, en Impul ponés la conversión en USD"* → ver [[precios-en-dolares-multidivisa]].
- **Quiz:** `OUTPUTS/scripts-quiz/retrato-amor/it/trad_it.py` (108 pares) → `build_gen.py it`. Hoja anotada con Coming Soon a 84 (*iniziali / segno: Vergine / altezza: 1,78 m / incontro: il 27 / del mese prossimo*), embebida en el paquete. Resto de imágenes y videos: los links de Recursos de la tienda ESP (`it/recursos_it.json`).
- **Voces (AI Studio web, Leda):** el 3.1 cortaba el *stream* a los 11-32 s y después tiró «Quota limit» → **dibujo en 3.8 Flash TTS** (estilo en el desplegable *Style* del bloque, no en el texto; juez 10/10 nativo) y, cuando el 3.8 se cortó en el último tramo, **mensaje entero rehecho en 2.5 Flash TTS** (modo *Text*, estilo como párrafo). Una voz por video. Tramos de ≤85 palabras, empalmados con 0,5 s y apretados ×1,22: dibujo 53,8 s, mensaje 100,2 s. Anclas `VOZ_PRONTO 6,7 · LAPIS_INI 8,5 · LAPIS_FIM 47,1 · VOLTA 47,4 · PRECO_T 77,6`.
  - 🐞 **3.8 sin modo Text:** el *Composer* no muestra `<audio>`; se baja con el botón *Download* del reproductor (va a Descargas como «Generated Audio …wav»).
  - 🐞 **Empalmar en zsh:** `"[$i:a]"` se lee como modificador `:a` y repite el primer tramo. Usar Python o `${i}`.
  - 🐞 **Whisper en bucle** (repite el primer tramo y la alineación sale basura): `palabras_gen.py` ahora transcribe con `condition_on_previous_text=False`.
- **Verificado:** 3 recorridos headless (las dos portadas, todas las ramas): 0 errores, 0 desbordes, todos a `/checkout?utm…`.
- **Tienda:** `il-ritratto-dell-amore.impultienda.ar` (idioma Italiano, creada a mano: Omitir → HTML propio, quiz pegado 1,35 M caracteres). **Ebooks** (IA de Impul, Editorial), en **US$ a 1,0796 US$/€ (open.er-api, 13/12)**: principal *Il Ritratto dell’Amore* **18,90** (tachado 96,90) + bonos *Lettere per ritrovare te stessa* 16,90 · *La checklist della vera connessione* 11,90 · *Rituali di chiusura emotiva* 9,90.
- **Nombre:** «🇮🇹 Il Ritratto dell'Amore (Retrato del Amor)»; checkout y pestaña «Il Ritratto dell'Amore». Los 4 ebooks en «Listo». **Verificado en vivo** desde Chrome (curl lo frena Cloudflare): italiano, 17,90 €, `/checkout`, 0 imágenes rotas.
- **Dónde:** `~/Desktop/retrato-del-amor/italiano/` (`.txt` de 1,29 MB, `PRUEBA.html`, voces y la hoja).
- **Pendiente de Santiago:** pagos (multidivisa US$), pixel y dominio.
- ✅ **Pospagos IT — palabra clave POSPAGOS RITRATTO (13/12/2026, hechos y ACTIVOS).** Pedido: *"como hicimos con todas las de esa oferta, los mismos precios pero en euros, como la de francia"*. Clon de los 3 TSL de FR con Marta Ricci: UP1 *Il Rituale di Capodanno per l’Amore* US$ 30,90 (tachado 75,90) · UP2 *L’Assistente Personale di Marta* 22,90 (56,90) · UP3 *I 7 Segnali della tua Fiamma Gemella* 14,90 (37,90) = 28,90 / 20,90 / 13,90 € a 1,0796. DS con ruleta al 50 % exacto (`% Off` 50) y precio chico abajo.
  - Páginas: `OUTPUTS/scripts-vsl/tsl_textos.py` (`RA_IT`, lang `it` en `tsl_pospagos_todas.py`) → UP; `pp_ra_paginas_it.py` → DS; en `tsl_todas/il-ritratto-dell-amore/` y `~/Desktop/retrato-del-amor/italiano/pospagos/`. Tachado fijo en US$ (con descuento 0 `{compare}` sale vacío).
  - PDFs nuestros (`pp_ra_pdfs_it.py`, 9/7/7 págs., teléfonos 1522 y Telefono Amico) reemplazaron los de la IA en los 3 upsells; verificado bajándolos (mismos bytes). Tapas de la IA de Impul, Editorial.
  - Funnel «Disparar siempre» `1c788db2…`: UPs en 0 %, DS1→UP2 y DS2→UP3 en las dos ramas. **Probado con «Compartir demo»:** UP1 no → DS1 50 % sí → UP2 no → DS2 50 % → UP3 no → DS3 50 % → gracias. Queda **Activo**.
  - ⚠️ Mientras la tienda siga en pesos, `{price}` redondea («$ 31» en vez de US$ 30,90). Se arregla cuando Santiago ponga US$ en Pagos. La página de gracias de Impul sale en castellano.

## Preguntas abiertas
- **Checkout (3/12):** `https://retrato-del-amor.impultienda.ar/checkout`, en `CONFIG.CHECKOUT`. La salida usa el mismo link hasta que haya uno propio a $11.490.
- **Empaquetado (3/12):** `empaquetar_retrato.py` arma un solo archivo de **1,22 MB**, con las fuentes y el audio embebidos (a 40 kbps mono). Las 16 imágenes y los 6 videos van por URL de *Recursos*, porque con las imágenes adentro pesaba 1,87 MB. Se probó con URLs locales y con un recorrido entero: 0 errores, y el destino es el checkout real con UTMs. **Subidas a Recursos (3/12)** por Santiago, tienda `828ca677-…`: los links están en `recursos.json`, y el .txt final (1,23 MB) se probó con esos links reales en un recorrido entero: fotos, videos y checkout andan.
- **El producto:** el original entrega el retrato en una app propia. ¿Qué recibe la clienta acá (PDF con el retrato nítido, el lugar y el nombre)?

## 🎬 Anuncios (tanda de 10, 2026-12-03)
- **Pedido:** 10 ads con el avatar de Marta clonando los guiones del competidor (*"sus mismos anuncios… pero distintos. No inventemos la rueda"*). Son 10 porque Santiago lo pidió: el tope normal es 6 por tanda.
- **Guiones:** `OUTPUTS/2026-12-03-guiones-retrato-del-amor.md`. Hooks distintos: llama gemela "ya se cruzó", señal antes de Navidad, "si yo me muriera mañana", la escéptica, "un hombre llorando con tu foto", el del buen día, "las cartas me mostraron por qué se mantiene lejos", "si te quedaste sola", "guardá esto para vos" y "pará todo".
- **Pipeline:** voz Leda (Google AI) a 1.20 → HeyGen Avatar IV 720p, un look de Marta por video → `apretar.py` (pausas) → `montar.py N` (planos alternados, b-roll anclado a palabras, desenfoque + flecha en cada "Tocá", subtítulos de 2-3 palabras, música con ducking, −14 LUFS) → `verificar.py` (negro, pausas, LUFS, orden de palabras, hoja de contacto).
- **Costo:** HeyGen ≈ 85 créditos; ApiMart ≈ US$ 5,53 (looks ≈ 0,13 + 9 clips de Veo para b-roll 5,40).
- **Dónde:** `~/Desktop/retrato-del-amor/anuncios/` (los 10 MP4 finales) y el taller en `~/Desktop/retrato-del-amor/.taller/`. Copia comprimida en Drive → *Ebook Retrato del Amor (AR) / Videos terminados*.

## 📊 Resultado de la tanda 1 (lectura del 2026-12-05, 2 días de pauta)
| Ad | Hook | Compras | CPA | Gasto | Alcance |
|---|---|---|---|---|---|
| **AD01** | *Hay un hombre que ya se cruzó* | **26** | **$3,11** | $80,78 | 3.615 |
| AD07 | *Las cartas me acaban de mostrar* | 2 | $1,95 | $3,90 | 227 |
| AD08 | *Si te quedaste sola* | 2 | $2,26 | $4,52 | 357 |
| AD05 | *Un hombre llorando con tu foto* | 1 | $2,18 | $2,18 | 169 |
| AD09 | *Guardá esto para vos* | 1 | $4,15 | $4,15 | 288 |
| AD02 · AD03 · AD04 · AD06 · AD10 | — | 0 | — | $22,86 | 1.357 |
| **Total** | | **32** | **$3,70** | **$118,39** | 4.629 · frec. 1,67 |

- **El AD01 se lleva el 81 % de las ventas con el 68 % del gasto.** Es el creativo validado de la oferta.
- **Todavía no está saturado:** frecuencia 1,32 y $80 de gasto. Por la regla del 26/11 de [[renovacion-de-creativos]], con esos números lo que falta es presupuesto, no estética. Las renovaciones salen igual porque Santiago las pidió, y van como **forma n.º 1** (hook nuevo, cuerpo intacto).
- **El AD10 es el que más quemó sin vender** ($13,16 y 773 de alcance, 0 compras): candidato a apagar.

## 🔁 Renovaciones del AD01 (tanda de 5, 2026-12-05)
- **Pedido de Santiago:** *"3 renovaciones variando únicamente el hook, que apunte al mismo ángulo… el cuerpo y el call to action exactamente el mismo"* + *"2 renovaciones nuevas agarrando todo lo ganador de los que vendieron"*.
- **AD11-AD13 · hook nuevo, cuerpo y CTA textuales del AD01.** Tres aperturas de estructura distinta que dicen lo mismo: *"A ese hombre ya lo viste"* (declaración sobre el pasado), *"El que va a llegar no es un desconocido"* (corrección), *"¿Nunca te pasó de cruzarte con alguien…?"* (pregunta).
- **AD14-AD15 · nuevos, armados con lo que vendió.** El 14 cruza el *"cuando menos lo esperes / yo te digo el día"* del AD08 con el diagnóstico del AD07 (*no es que no le importes: tiene miedo de mostrarse frágil*) y el bloque de llama gemela del AD01. El 15 cruza la foto guardada del AD05 con la paciencia del AD09 y el mismo cierre validado.
- **La estética cambia sin tocar la edición:** look de Marta distinto en cada uno (L4 verde, L7 living, L8 bordo, L5 rosa, L6 azul — ninguno es el L1 mesa del AD01) y `uso.json` compartido, que penaliza el b-roll ya usado, así ningún plano se repite del ad que el segmento ya vio.
- **Guiones:** `OUTPUTS/2026-12-05-guiones-retrato-del-amor-renovaciones.md`.

## 💸 Pospagos (7/12/2026) · palabra clave **POSPAGOS RETRATO**
- **Elegidos por Santiago (Opción 1, con el orden cambiado por él):** UP1 **El Ritual de Año Nuevo para el Amor 🥂🌙** $32.990 (tachado 79.990) · UP2 **El Asistente Personal de Marta 🔮✨** $23.990 (tachado 59.990) · UP3 **Las 7 Señales de tu Llama Gemela 💞🔥** $15.990 (tachado 39.990). Downsells con ruleta: $15.990 / $10.990 / $7.990.
- **Precios:** *"las mismas diferencias de precio que el primero (Emergency 37/27/18), pero que el más caro sea de 32.990"* → misma proporción.
- **Los dos upsells viejos** (*Vínculos con calma* y *El lenguaje del amor*) **se sacaron** (pedido de Santiago; el segundo borrado recién tomó al reintentar).
- **Los VSL van con Marta en HeyGen (Avatar IV 720p) y b-roll en VIDEO** (pedido explícito). VSL1 L3 navidad, VSL2 L8 bordo, VSL3 L6 azul. Voz Leda (3.1 flash tts) a 1.20; el cupo gratis de la API es de 10 por día, los 2 tramos que faltaron salieron de AI Studio por navegador con el mismo modelo.
- **HeyGen:** el look L3 navidad no tenía voz asignada y HeyGen no deja usarlo ("Selected avatar has no available voice"): se le asignó una voz pública cualquiera (Annie), porque el audio igual es el nuestro. Subida de audio: parchear `HTMLInputElement.prototype.click` para que el input que crea el botón reciba el archivo (el drop sobre la caja ya no anda).
- Guiones: `OUTPUTS/2026-12-07-vsl-pospagos-retrato-del-amor.md`. Taller: `~/Desktop/retrato-del-amor/.pospagos-trabajo/`.
- **Estado (7/12, tarde):**
  - **Impul:** 3 upsells "solo post-compra" con portada de la IA de Impul (estilo Editorial) y **nuestros PDFs** reemplazando los de la IA (verificado bajando el de Llama Gemela: 7 páginas, el nuestro). Funnel **Disparar siempre** `925facea…` creado: UP1→UP2→UP3, cada DS en la rama de rechazo, **DS1→UP2 y DS2→UP3 en las dos ramas** (verificado recargando). Descuentos: UPs en 0 (Impul les pone 15/20/25 % por defecto: **hay que sacarlos siempre**), DS con **$ Off fijo**: 17.000 / 13.000 / 8.000 → $15.990 / $10.990 / $7.990. HTML de los 3 DS pegado (ruleta 50/53/47). Queda **pausado**.
  - **VSL:** `apretar.py` (pausas >0,30 s a 0,24) + `montar_vsl.py` (clon de `.taller/montar.py`: Marta con saltos de encuadre, b-roll de TikTok anclado a palabras, relleno cada ≤7,5 s, subtítulos, flecha y desenfoque en "Tocá", música con ducking, −14 LUFS). Pool `broll/pool.json`: 67 clips pasaron el filtro de texto/caras, 20 descartados a ojo (oscuros, franjas negras, collages, caras, animados) + P/N/T del pool de los anuncios. Rotación por clip (no por tramo: si no, el mismo clip sale 3 veces seguidas). Finales en `~/Desktop/retrato-del-amor/pospagos/`.
  - **Botón al minuto en los 3 upsells** (pedido de Santiago, 7/12): `delay: 60` en `urls.json`; el UP3 dura 48 s y el botón sale con el `ended`.
  - **Panda:** VSL1 `cc438c44…`, VSL2 `aed65f4d…`, VSL3 `a774b541…`. UP1-3 pegados con el iframe.
  - **Probado con "Compartir demo" (7/12):** UP1 (botón al minuto, $32.990) → DS1 ruleta 50 % $15.990 → UP2 (oculto a los 45 s, visible a los 70 s, $23.990) → DS2 53 % $10.990 → UP3 (botón al terminar, 48 s, $15.990) → DS3 47 % $7.990 → gracias. Todo bien.
  - **El funnel se activó solo al completarse** ("Activo"): lo pausé hasta que Santiago diga. Panda arranca en autoplay muteado con "Pulse aquí para activar el sonido".

- ⭐ **12/12/2026 — Pasaron a TSL** (pedido de Santiago, estructura en [[tsl-pospago]]): los 3 upsells ya **no tienen VSL**; son texto con carga, relato, tarjeta borrosa, 2 botones «Sí» sin precio y el precio sólo en la línea legal de abajo (`{price}`, con el valor normal al lado). Los 3 downsells siguen con la ruleta. Generador `OUTPUTS/scripts-vsl/tsl_retrato_ar.py`, páginas en `OUTPUTS/scripts-vsl/tsl_retrato_ar/` y `~/Desktop/retrato-del-amor/pospagos-tsl/`. El HTML con VSL quedó en el `localStorage` del panel (`ra_ar_upN_previo_vsl`). Probado en demo: UP1 → DS1 → UP2 → DS2 → UP3 → gracias, precios $32.990 / $23.990 / $15.990.

## 🇫🇷 Versión Francia: Le Portrait de l’Amour (8/12/2026)
- **Pedido:** *"es exactamente el mismo quiz pero en francés… los 2 videos que tiene dentro del quiz, en francés… quiero las mismas visuales. IMPORTANTE, NO CAMBIES NADA"*.
- **Lo que cambió (lo demás quedó intacto: motor, pantallas, A/B, manos, notebook, cartas y fotos):**
  - Tarotista **Martine Rivière** (la eligió Santiago), con el tuteo de una tarotista parisina («ma chérie»). El «mapa» pasa a ser **thème astral**, los signos y planetas van en francés y la puntuación usa el espacio fino antes de « : ? ».
  - **Precio 14,90 €, salida 9,90 €** (Santiago: «salida igual»). El formato es `fr-FR` (`14,90 €`), y el pixel manda `EUR`. Checkout relativo `/checkout`, porque el quiz va a vivir en la tienda nueva.
  - **Voces: ElevenLabs, «Loulou - Social Media Narrator», Multilingual v2**, con velocidad 1,12, estabilidad 0,44, similitud 0,43 y estilo 0,30 (voz fija desde el 8/12: «usala siempre»). Dibujo de 52,7 s y mensaje de 99,1 s, sin pausas que recortar. Se igualaron al volumen de las argentinas (−20,6 y −18,4 LUFS).
  - **Los tiempos que enganchan las manos con la voz se rehicieron con Whisper:** `VOZ_PRONTO 5,3 · LAPIS_INI 8,8 · LAPIS_FIM 45,4 · VOLTA 46,0` y `PRECO_T 77,3`, que es cuando dice «quatorze euros quatre-vingt-dix». En el subtítulo el precio se ve como `14,90 €`.
  - **La hoja anotada** se repintó con *inpaint* de OpenCV y se reescribió con **Coming Soon**, la letra de Google Fonts más parecida a la original, a 7,6° y con la tinta de birome. Sin créditos de IA. El círculo «L.F.» y la raya son los originales.
- **Verificado:** recorrido con clicks reales en Chrome headless por las dos portadas y tres ramas de respuestas, más el paquete final con los links reales de Recursos. Dio 0 errores, 0 desbordes, 0 imágenes rotas, y todos terminan en `/checkout`.
- **Dónde:** `~/Desktop/retrato-del-amor/frances/` (`.txt` para pegar, de 1,28 MB, como el argentino; también `PRUEBA.html`, las voces y la hoja). Las fuentes están en `OUTPUTS/scripts-quiz/retrato-amor/fr/` (`build_fr.py`, con unos 100 pares y `assert`; `palabras_fr.py`; `papel/hoja_fr.py`).
- 🏪 **Tienda FR (8/12): `le-portrait-de-l-amour.impultienda.ar`**, creada **a mano** en francés con la opción «Omitir: voy a pegar mi propio HTML». Santiago pidió *"No clones nada, creala a mano… solo crees los books y metas el quiz con las imagenes/videos"*. Recursos: las 22 subidas a la carpeta `a0a166db…` (`fr/recursos_fr.json`). El quiz está pegado y verificado en vivo: 0 errores y termina en `/checkout`. Los 7 ebooks están cargados en francés con precio en € (principal 14,90 tachado 74,50; bonos 12,90 / 8,90 / 6,90; UPs solo post-compra 28,90/69,90 · 20,90/52,90 · 13,90/34,90, que es la proporción de AR). **El contenido de los ebooks no está generado todavía**, y **la moneda (EUR) se elige en Configuración → Pagos**, que hace Santiago. El mail de soporte es su cuenta.
- 🐞 **ElevenLabs:** si los deslizadores se mueven con el teclado, la pantalla muestra el valor pero **no se guarda** (salió `se47` en vez de `se30`). Hay que **arrastrarlos con el mouse** y controlar el nombre del archivo bajado (`sp112_s44_sb43_se30`). Además, al cambiar de pestaña los deslizadores vuelven a los valores por defecto.
- ⚠️ La cuenta de ElevenLabs del Chrome de Santiago está en el **plan Free**, y las voces del plan Free no tienen licencia comercial. Para pautar hace falta un plan pago (Starter o superior).

## 🌎 Versión español neutro: tienda «ESP Retrato del Amor» (8/12/2026)
- **Pedido:** *"exactamente el mismo quiz… en español neutro, los videos dejalos igual, los de argentina… El precio es de $12,90 usd"*. Va en la tienda `esp-retrato-del-amor.impultienda.ar`.
- **Qué cambió (nada más):** los textos del quiz pasaron del voseo a **«tú»** (*Elige, Toca, Respóndeme, ¿Acerté contigo?, Acabo de terminar, aquí, dinero…*). El precio es **US$ 12,90** y la salida **US$ 8,90**, el mismo ~67 % del original. Se muestra como `$12,90 USD`, el pixel manda `USD` y el checkout es relativo (`/checkout`). Marta Ríos, las manos, las cartas, la hoja en castellano y el A/B 50/50 quedaron iguales.
- **Las voces son las argentinas (Leda), sin tocar,** con una sola excepción: del recado se **cortó «dieciséis mil novecientos noventa pesos»** (de 71,30 a 74,08 s), porque contradecía el precio en dólares. Ahora dice *«…y es chiquita. No es por el papel»*, y el precio aparece en pantalla en ese momento (`PRECO_T 71,1`). Los subtítulos se corrieron 2,78 s y Whisper confirmó el empalme limpio.
- **SEO de la tienda:** «Conocé/Descargá» → «Conoce/Descárgala».
- **Recursos:** la tienda ya venía con las 16 imágenes y los 6 videos (`ae1518ae-…`), más la `mesa-papel-fr`, que no se usa. Se usa la `mesa-papel` en castellano. Los links están en `esp/recursos_esp.json` y los 22 dan 200.
- **Verificado:** 5 recorridos locales (las dos portadas y todas las ramas), el paquete con los links reales y **uno en vivo en la tienda**. Dio 0 errores, 0 desbordes y 0 imágenes rotas, y todos terminan en `/checkout`.
- **Dónde:** `~/Desktop/retrato-del-amor/espanol-neutro/` (el `.txt` de 1,27 MB y `PRUEBA.html`). Las fuentes están en `OUTPUTS/scripts-quiz/retrato-amor/esp/build_esp.py`.
- **No se cargaron ebooks** (no se pidieron): falta el producto principal a US$ 12,90 en esta tienda.

## 🔁 Renovaciones del 9/12/2026 (tanda de 5, skill renovacion-creativos)
- **Métricas (capturas del 9/12):** la tanda 1 lleva $469, 114 compras, CPA $4,11 y ROAS 2,77, así que la regla es **70/30**. **AD01 = C01**: 83 compras, CPA $3,93, ROAS 3,00, $326, frecuencia ~1,34, sin saturar. **AD08 = C02**: 12 compras a $5,09, ROAS 2,05; es el segundo cuerpo y nunca se había renovado. **AD07 = C03**: 5 a $2,52, ROAS 4,15. **AD03** (*Si yo me muriera* delante del hook del AD01): 4 a $1,80, ROAS 5,81, lo que **valida el "hook delante del hook" sobre el C01**. El AD09 se apagó (ROAS 0,46).
- **Tanda 2** (AD11-15 + 5 edits de Damián en Drive: *hay-un-hombre, esta-navidad-puede, tu-verdadero-hombre, ya-te-cruzaste, un-hombre-te*): solo $19 de gasto, sin entrega, no se juzga. Los hooks con *"cruzaste"* metieron 3 de esas 4 ventas: es una señal, todavía no una prueba.
- **Los 5 de esta tanda:** 16 C01 con un hook delante del hook (*"Antes de pasar al siguiente video…"*), 17 C01 con un hook de Navidad (*"vas a brindar pensando en… el que vuelve"*), 18 C02 con un hook de identidad (*"la mujer que, a nuestra edad, ya dejó de esperar"*), 19 C03 con una situación concreta (*"te mira, te habla, y nunca da el paso"*) y 20 nuevo, con el ángulo de **la inicial de su nombre**.
- **Producidos el 9/12:** voces Leda (`gemini-3.1-flash-tts-preview`, estilo `ren/estilo.txt`) a 1.20; Marta en HeyGen por la web, **cuenta "Ebooks"**, la única abierta en su Chrome, que solo ofrece Avatar 6 y **III** (se usó III); y `apretar.py` + `montar.py 16-20`, con el mismo montaje que el AD01. Looks: 16 L8 bordo, 17 L3 navidad, 18 L6 azul, 19 L8 bordo, 20 L6 azul. Duran 80 / 70 / 48 / 52 / 58 s, y `verificar.py` dio 0 negros, 0 pausas largas y −14 LUFS. HeyGen cobró **46 créditos**. Están en `~/Desktop/retrato-del-amor/anuncios/16-20` y en Drive, en *Videos terminados* (copia de 5,5 MB).
- 🐞 **HeyGen, "Moderation review triggered":** el primer render quedó en revisión y la pantalla de edición dijo "No pudimos crear tu video". **No hay que reenviarlo:** a los 5 minutos pasó solo y salió terminado. Se cobra al mandarlo.
- Guiones: `OUTPUTS/2026-12-09-renovaciones-retrato-del-amor.md`. Plan: `~/Desktop/retrato-del-amor/renovaciones/semana-2026-12-09/plan.md`.

## 🔎 Research de competencia + renovaciones 21-30 (10/12/2026)
- **Pedido:** *"renovaciones para la oferta de retratos… pegá un buen análisis a todos los competidores y hagamos sus mejores anuncios, alineados a nuestra oferta"*. Es el paso 4 de la skill, que había quedado pendiente el 9/12.
- **108 ads de 20 anunciantes en 4 idiomas + 11 TikToks**, bajados y transcriptos en `~/Desktop/retrato-del-amor/renovaciones/research/2026-12-10/` (`research.md` tiene el mapa completo).
- **El directo (Maria de Lourdes / Edna Soares → retrato-amor.vercel.app) renueva todo cada semana:** sus 36 ads son del 1 al 7/12. **El de más impresiones es una mini novela de 5 min** (la madrina en el casamiento de la hermana), después un testimonio en 3D estilo Pixar, Edna "dibujando en los próximos 32 s" sobre **nuestro mismo cuerpo C01** y 13 estáticos de "¿Ya te cruzaste con esta cara?".
- **Ballenas:** Celesse (~350 ads, UGC llorando + split foto|dibujo, one-liners de 15-25 s), Hint/Selene Arden (~1.200, vivos desde el 4/10: frase + vela + desenfoque + botón, 10-15 s), Bençãos de fé + Luna García (ES, desde el 13/10: *"¿Sabés cuánto cuesta…? Primero hago el dibujo y después decidís"*), Entre Almas (ES: tarotista en vivo en un escenario, 1 cuerpo × 7 hooks).
- **Lo validado afuera que nunca probamos:** los ángulos *"ya lo conocés"* (verdulería / compañero / vecino del 3.° B) y *"la clienta que quiso que le devolviera la plata"* (5 anunciantes), y **cualquier formato que no sea Marta a cámara** (AD01-AD20 son todos iguales de formato).
- **Tanda 21-30:** 21 = C01 textual con el hook del directo (*"Esta es la cara de tu marido"*); 22-26 = cuerpos nuevos con Marta (reembolso, ver antes de pagar, primera cita, el del pasado, "demasiado para él"); 27 = one-liner de 12 s; 28 = en vivo en escenario; 29 = Pixar; 30 = UGC llanto + split. Guiones: `OUTPUTS/2026-12-10-renovaciones-retrato-del-amor.md`.
- **Lo que no se clona:** las cifras inventadas (3.400 mujeres, 89 %), el "no pagás nada" (acá se cobra antes; se reescribió como *"lo ves aparecer antes de decidir"*, que es lo que hace el quiz) y el ad de violencia doméstica (catastrófico).
- **Truco de la Biblioteca:** ordenada por `sort_data[mode]=total_impressions`, el primero de la lista es el que más se mostró. Sirve más que la fecha cuando el anunciante renueva todo cada semana.

### Producción de la tanda (10/12/2026, noche) · palabra clave **RETRATO 21**
- Se producen 5 de los 10 guiones (21, 22, 23, 27 y 30). Los otros 5 quedan como banco.
- ✅ **27** (una frase, L8 bordo, 9,5 s), hecho con `.taller/montar27.py`: está en el Drive.
- ✅ **30** (voz en off, split MI EX / MI DIBUJO, 23 s), hecho con `.taller/montar30.py`. Pesa 16 MB, así que lo sube Santiago a mano.
- ✅ **21, 22 y 23**: la cuenta del conector de HeyGen se quedó sin créditos, así que se renderizaron en la **cuenta de ebooks** desde la web.
  - Ahí están los looks de Marta como "RETRATO FR Martine" (L3 navidad, L6 azul y L8 bordo).
  - Modelo Avatar 6 Estándar 720p: costó 64 créditos en total (28 + 21 + 15).
  - Los videos pesan 35-60 MB, así que los sube Santiago.
- 🐞 **Bug de zsh al unir tramos de voz:** `"[$i:a]"` dentro de comillas aplica el modificador `:a` de zsh, y el resultado fue que se repitió el primer tramo.
  - Se detectó porque la transcripción de HeyGen mostraba el texto repetido. No era una alucinación de Whisper.
  - Las voces de varios tramos se unen con Python (`subprocess`), nunca con un bucle de zsh.
  - Antes de renderizar, siempre se transcribe un pedazo del medio y el final.
- **Lecciones de AI Studio (voz Leda, por la web):**
  - Un texto de más de ~100 palabras corta el stream ("audio stream could not be completed"). Hay que generar en tramos de ≤ 90 palabras, cortando por párrafo, y unirlos con 0,35 s de aire antes del atempo.
  - "enero" salió una vez como "en hilo": se volvió a generar y quedó bien.

## 📊 Lectura de la tanda 21-30 + 5 renovaciones "una frase" (11/12/2026)
- **Captura de Santiago (11/12, $29,92 entre 10 ads, 7 compras, CPA $4,27, ROAS 2,44):** el **27 «Una frase antes»** es el mejor: 2 compras a **$1,81**, ROAS 5,75. Le siguen «Esta esperando» (1 a $1,72), «No me pidas» (22: 1 a $2,35) y «Esta es la» (21: 2 a $4,18). «Cuánto te cobro» (23), «Mi ex y» (30) y otros tres no vendieron todavía con $0,26-3,14 de gasto.
- **Pedido:** *"5 renovaciones que sean las 5 de ese mismo estilo, que digan cosas distintas… fue el único distinto que hiciste, así que apuntemos a eso"* (el de "una frase antes", ~10 s).
- **31-35, una estructura de apertura distinta cada uno:** 31 declaración (*"Este hombre ya te vio, y nunca se animó a hablarte"*), 32 condicional (*"Si este video te apareció hoy, es porque él está pensando en vos"*), 33 Marta en primera persona (*"Anoche dibujé su cara, y ya sé el día en que lo conocés"*), 34 pregunta (*"¿Y si el hombre de tu vida es alguien que ya saludaste?"*), 35 orden (*"No le escribas más a tu ex. El que viene es otro"*). Todos cierran con *"Tocá para ver su cara"*.
- **Producción:** voces Leda en **AI Studio web** (3.1 Flash TTS Preview, modo Text, perfil de Marta en *Audio Profile*), porque la clave de la API no está en el entorno del shell. Se recortó el aire y se aceleró a 1.20 (4,5-5,4 s). HeyGen por el **conector** con Avatar III 720p y el audio subido como asset: **5 créditos los 5** (quedan 3). Looks: 31 y 35 L8 bordo (el del 27), 32 L7 living, 33 L6 azul, 34 L5 rosa.
- **Montaje:** `.taller/montar_frase.py N`, que es `montar27.py` con el texto, los cortes y la salida como parámetro (más una letra que se achica si la línea no entra). Duran 9,0-9,9 s, a −16,9 LUFS como el 27. Están en `~/Desktop/retrato-del-amor/anuncios/31-35` y en Drive, en *Videos terminados* (4-5 MB, sin recomprimir).
- Para hacer más: sumar una entrada a `FRASES` en `montar_frase.py` (texto, índice de palabra donde arranca cada tramo, las 2 líneas de cada tramo y el nombre) y correrlo. Guiones: `OUTPUTS/2026-12-11-renovaciones-una-frase-retrato-del-amor.md`.

## 🇺🇸🇭🇺 Versiones inglés y húngaro (12/12/2026)
- **Pedido:** *"la oferta de retratos del amor para el idioma húngaro y para el idioma de inglés… todo traducido a la perfección. El quiz y el VSL"*. El "VSL" son **los 2 videos de adentro del quiz** (dibujo y mensaje), como en Francia: van embebidos, sin Panda (lo eligió Santiago).
- **Decisiones de Santiago:** inglés **US$ 17,90** (salida 11,90) con **Martha Rivers**, *Portrait of Love*; húngaro **5.990 Ft** (salida 3.990) con **Rácz Márta** (apellido adelante, como se usa allá), *A Szerelem Portréja*. Voz: Google AI, *"que suene bien y nativo, nada de que suene raro"*.
- **Cómo se armó:** `build_gen.py en|hu` toma los **mismos 108 pares** de `fr/build_fr.py` (`pares_fr.json`: el texto argentino que se busca) y los reemplaza por `en/trad_en.py` / `hu/trad_hu.py`. Motor, A/B, manos, cartas y fotos intactos. En los strings JS las comillas van tipográficas (’ „”). En húngaro, tegeződés, «drágám», signos y planetas en húngaro, fecha `szeptember 14.` y los sufijos pegados al precio (`3990 Ft-ért`, `-ot`). Los números de 4 cifras van **sin separador** en húngaro (`5990`, como lo formatea `hu-HU`).
- **Voces:** Leda (`gemini-3.1-flash-tts-preview`) con estilo escrito en el idioma de destino (`<lg>/voz/estilo.txt`). **Control de nativo:** `juez.py` le pasa el wav a `gemini-3.7/3.8-flash` y pide nota de acento, acentuación y giros. Corrigió 4 giros húngaros (*zárjam le* → *fejezzem be*, *végigfutott a hátamon a hideg*, *nyugtalanítót*, *Ezt nem a papír miatt kérem*) y 3 ingleses (*strongest envies*, *receive this face*, *do you accept receiving*); al final, **10/10 en las cuatro**. `apretar_voz.py` (pausas >0,45 s → 0,36, atempo 1,22, mismo LUFS que AR): dibujo 52,5 / 60,8 s, mensaje 96,4 / 101,2 s. `palabras_gen.py` saca subtítulos y las anclas de las manos con Whisper.
- **Hoja anotada:** `fr/papel/hoja_gen.py` (genérico de `hoja_fr.py`). Inglés con Coming Soon (*height: 5'10"*); **Coming Soon no tiene ő/ű**, así que la húngara va con **Patrick Hand** a 102 (*monogram / csillagjegy: Szűz / magasság: 178 cm / találkozás: jövő hónap 27-én*). Va **embebida** en el paquete (data URI); el resto usa los links de Recursos de la tienda ESP.
- **Verificado:** 6 recorridos locales (dos portadas y las tres ramas en cada idioma) + el paquete final con los links reales: 0 errores, 0 desbordes, 0 imágenes rotas, todos terminan en `/checkout` con UTMs.
- **Dónde:** `~/Desktop/retrato-del-amor/ingles/` y `.../hungaro/` (`.txt` para pegar de 1,26 y 1,34 MB, `PRUEBA.html`, voces e imagen de la hoja). Guiones de voz: `OUTPUTS/2026-12-12-voces-retrato-del-amor-en-hu.md`.
- ~~Falta:~~ (hecho abajo) las tiendas (no se pidieron): crear a mano, pegar el `.txt` y cargar los ebooks; moneda USD/HUF en Configuración → Pagos la elige Santiago.

### Tiendas y pospagos EN/HU (12/12/2026) · palabra clave **RETRATO EN HU**
- **Tiendas creadas a mano** (Omitir → HTML propio), quiz pegado y **verificado en vivo**:
  - `portrait-of-love.impultienda.ar` · nombre **Portrait of Love (Retrato del Amor)** · idioma English.
  - `a-szerelem-portreja.impultienda.ar` · nombre **A Szerelem Portréja (Retrato del Amor)** · idioma Magyar.
  - El paréntesis con la oferta va **sólo en el Nombre de la tienda** (regla de Santiago, 12/12); el de checkout quedó sin paréntesis.
- **Ebooks (IA de Impul, estilo Editorial, todos «Listo»):** principal 17,90 (tachado 89,50) / 5990 Ft (tachado 29 950) + 3 bonos gratis: *Letters to Come Back to Yourself* 15,90 · *The True Connection Checklist* 10,90 · *Emotional Closure Rituals* 8,90 / *Levelek, hogy visszatalálj önmagadhoz* 5490 · *Az igazi kapcsolat ellenőrzőlistája* 3790 · *Érzelmi lezáró rituálék* 2890.
- **Pospagos nuevos, molde Vidas Pasadas** (pedido: *"más parecidos a los de vidas pasadas, ya que esos están funcionando más"*; AR y FR no se tocan). 4 upsells «solo post-compra», contenido generándose con la IA de Impul:
  | | EN | HU | vale (tachado) |
  |---|---|---|---|
  | UP1 cuaderno de Marta (21 rituales de cocina hasta el 27) | *Martha's Kitchen Notebook* 24,90 | *Márta konyhai füzete* 8490 | doble |
  | UP2 retrato de alguien que quieras | *The Portrait of Someone You Love* 34,90 | *Annak a portréja, akit szeretsz* 11 990 | doble |
  | UP3 corte de linaje | *The Lineage Cut* 17,90 | *A családi minta elvágása* 5990 | doble |
  | UP4 Marta a mano 90 días | *Martha, Close at Hand: 90 Days* 14,90 | *Márta kéznél: 90 nap* 4990 | doble |
  Downsells: la mitad de cada uno, con ruleta.
- **VSL (~60 s, Marta a cámara):** guiones en `OUTPUTS/2026-12-12-vsl-pospagos-retrato-en-hu.md` y `OUTPUTS/scripts-quiz/retrato-amor/pp/<lg>/upN.txt`. Voz Leda 3.1 con el `estilo.txt` del quiz de cada idioma.
  - ⛔ **Corrección de Santiago (12/12):** las voces van **siempre por AI Studio web en su Chrome**, nunca por API (las 3 que salieron por API quedaron en `pp/<lg>/voz_api/`, sin usar). Se hicieron las 8 en AI Studio: 3.1 Flash TTS Preview, modo *Text*, voz Leda, el estilo como párrafo arriba del guion; control con Whisper de que arranque y termine con el guion.
  - 🐞 **AI Studio corta las generaciones largas a veces** (HU up3 salió 3 veces cortado en 52-66 s): se generó la segunda mitad aparte y se empalmó en la pausa después de «megy tovább.» (tono 172/160 Hz, dentro de lo que varía una misma toma).
  - 🐞 **Mutear AI Studio:** el reproductor suena por WebAudio, no por `<audio>`. Lo que sirve es enganchar `AudioNode.prototype.connect` para que todo lo que va a `destination` pase por una ganancia 0. **No** suspender el `AudioContext` ni anular `play()`: frena la reproducción y el audio sale cortado.
  - Voces a 1.20 con pausas apretadas (`apretar_voz.py`): EN 69/54/56/56 s, HU 68/64/65/65 s → `pp/heygen_audio/`.
  - **HeyGen (cuenta de ebooks, Avatar 6 Estándar 720p, ~22-23 créditos c/u, ~180 los 8):** UP1 y UP3 con «RETRATO FR Martine L8 bordo», UP2 y UP4 con «L6 azul». Subida de audio: parche de `HTMLInputElement.prototype.click` + `file_upload`. Bajada: `/avatar-video/<id>/magic-edit` → «Original» → Descargar. HeyGen agrega 0,8 s al principio (se mide por correlación).
  - **Montaje:** `.pospagos-trabajo/montar_enhu.py en|hu upN` (clon de `montar_vsl.py`): Marta con saltos de encuadre, b-roll de TikTok anclado a palabras, subtítulos, desenfoque + flecha en «Tap/Koppints», **placas de precio** (tachado blanco con raya roja al decir «worth/értéke», amarillo al decir «half/feléért»), sin b-roll en el tramo del precio, música con ducking, −14 LUFS, salida 720x1280. Finales en `~/Desktop/retrato-del-amor/ingles|hungaro/pospagos/`.
  - 🐞 **La mitad del pool de b-roll (90 de 178) está sólo en iCloud** y `brctl download` no los baja: el montaje filtra los clips locales (34). No hay clips locales de «celular de noche» (N): esos cortes van con luna (L).
  - **Páginas:** `OUTPUTS/scripts-vsl/pp_retrato_paginas_enhu.py en|hu [panda.json]` → 8 páginas por idioma en `.../pospagos/paginas/` (molde VP, botón a los 30 s, precio chico abajo, tachado fijo US$ 49,80/69,80/35,80/29,80 y 16 980/23 980/11 980/9980 Ft; ajustarlo al formato del `{price}` cuando Santiago ponga la moneda).
- ✅ **Embudos armados y ACTIVOS (12/12):** EN `98d7900c…` (portrait-of-love), HU `506699d0…` (a-szerelem-portreja). Disparar siempre → UP1-4 en cadena + DS1-4; DS1→UP2, DS2→UP3, DS3→UP4 en las dos ramas; UPs sin descuento, DS 50 % (las 4 ruletas cantan 50). Las 16 páginas cargadas con los videos de Panda y probadas en el demo rechazando todo (UP1→DS1 ruleta→UP2→…→DS4→gracias).
- ⚠️ **13/12/2026 · Corrección de Santiago: «¿Por qué estás poniendo que cobro $5.990? Tenés que hacer la conversión de 5.990 FT a dólares».** La tienda HU está en **multidivisa con base US$** (`currency: USD`) y el checkout cobraba **US$ 5,990** (bonos US$ 5,490 / 3,790 / 2,890; «total» US$ 42,120). Es el mismo error que ya se había arreglado en Vidas Pasadas HU. Precios convertidos a **340,77 Ft/US$** (open.er-api, 13/12), al ,90 más cercano. En el campo de Impul van **con coma** (17,90; con punto queda 1790):
  | Producto | Ft | **US$** | tachado US$ |
  |---|---|---|---|
  | Principal *A Szerelem Portréja* | 5990 | **17,90** | 87,90 |
  | Bono 1 *Levelek…* | 5490 | **15,90** | — |
  | Bono 2 *Az igazi kapcsolat…* | 3790 | **10,90** | — |
  | Bono 3 *Érzelmi lezáró rituálék* | 2890 | **8,90** | — |
  | UP1 *Márta konyhai füzete* | 8490 | **24,90** | 49,80 |
  | UP2 *Annak a portréja, akit szeretsz* | 11 990 | **34,90** | 69,80 |
  | UP3 *A családi minta elvágása* | 5990 | **17,90** | 35,80 |
  | UP4 *Márta kéznél: 90 nap* | 4990 | **14,90** | 29,80 |
  Los downsells siguen al 50 % (salen solos). El tachado escrito a mano en las 4 páginas UP pasa de «16 980 / 23 980 / 11 980 / 9980 Ft» a «US$ 49,80 / 69,80 / 35,80 / 29,80», con coma como sale `{price}`. **Estado:** ✅ upsells cargados el 15/12/2026 (pedido de Santiago, a 342,49 Ft/US$ dan los mismos números): precio y tachado de los 4 en Diseño de ebooks, y tachado en US$ en las 4 páginas UP del funnel, verificado tras recargar. El principal (US$ 17,70, tachado 59) y los bonos (GRATIS, tachados 34/29/19) ya estaban corregidos en el panel y no se tocaron. ⚠️ Las páginas UP en vivo (TSL, ~11.500 caracteres) **no** son las de `hungaro/pospagos/paginas/` (~7.000, versión con video): editar siempre sobre lo que está en el panel, no pegar la copia local.
- ⚠️ **Pendiente de Santiago:** moneda e idioma del checkout. Hoy `{price}` sale en **ARS** («$ 25» en vez de US$ 24,90; «$ 8.490» en HU) y la página de gracias en castellano. El tachado de los UP está escrito fijo (US$ 49,80 / 16 980 Ft): revisarlo cuando cambie la moneda.

## 🔁 10 renovaciones «una frase» largas, 20-40 s (13/12/2026) · palabra clave **RETRATO 36**
- **Pedido:** *"10 renovaciones de la oferta de retrato, para argentina, sigamos por el mismo ángulo que estábamos, pero quiero videos de entre 20 y 40 segundos"*. El ángulo es el del AD27 «Una frase antes» y los 31-35: Marta a cámara con la luz baja, lo que dice escrito en pantalla y el cierre con el retrato borroso y VER SU CARA.
- **36-45, una estructura de apertura distinta cada uno:** 36 escena (*ya pasó al lado tuyo y estabas mirando el celular*), 37 analogía (*el dibujante de la policía*), 38 rasgos (*una marquita cerca de la ceja*), 39 pregunta (*¿sentiste que ya lo conocías?*), 40 escéptica (*no creés en el tarot*), 41 orden (*guardá este video*), 42 verdad incómoda (*no es que no aparezca nadie*), 43 fecha (*hay una fecha en tu mapa*), 44 pasos (*tres cosas*) y 45 confidencia (*él también te está buscando*). Todos cierran con *"Tocá para ver su cara"*. Guiones: `OUTPUTS/2026-12-13-renovaciones-una-frase-largas-retrato-del-amor.md`.
- **Voces:** Leda en AI Studio web. Las de 36-41 salieron con 3.1 Flash TTS, con el perfil de Marta en *Audio Profile*. Ahí se cortó la cuota y, por la regla del 13/12, las de 42-45 salieron con **3.8 Flash TTS**, que no tiene *Audio Profile*: el estilo va en el menú **Style** del bloque. El tono quedó en el mismo rango (F0 176-205 Hz contra 186-219 Hz). El modelo 2.5 ya no aparece en el buscador de AI Studio.
- **Velocidad:** con las pausas de más de 0,30 s recortadas a 0,24 s, las voces ya dan **3,0-3,8 palabras por segundo**, igual o más rápido que los 31-35 (2,9). Por eso **no se aceleraron ×1,20**: con eso varias quedaban por debajo de los 20 s pedidos.
- **HeyGen:** cuenta de ebooks, **Avatar 6 Estándar 720p** (lo eligió Santiago en esta tanda). Costó **68 créditos los 10**, de 6 a 8 cada uno. Ahí están los 5 looks de Marta: L1 rosa, L3 navidad, L5 verde, L6 azul y L8 bordo. El audio se sube parcheando `HTMLInputElement.prototype.click`: el input queda en el DOM y le cae `file_upload`. El archivo tiene que estar **dentro del proyecto** (`OUTPUTS/scripts-quiz/retrato-amor/ren-1213/`), porque desde el Escritorio `file_upload` lo rechaza. **Ojo:** si la transcripción tarda, el menú de modelo sigue en **Pro 1080p**. Hay que mirar que diga «Avatar 6 · Estándar» antes de tocar Generar.
- **Descarga:** en la página de cada video, `fetch(video.currentSrc)` → blob → `<a download>`, en la misma pestaña. Sale en 720x1280.
- **Montaje:** `.taller/montar_largo.py N`. Es `montar_frase.py` con salto de encuadre (1,08 ↔ 1,30) en cada fin de frase, el texto por tramos de hasta 5 palabras cortados en la puntuación (en dorado el tramo que dice «cara» y el «Tocá»), el retrato y el botón al final, y la salida en 720x1280. Recorta el aire que HeyGen agrega adelante usando la primera palabra de Whisper.
- ✅ **Terminados (13/12):** duran entre 20,8 y 26,1 s, sin cuadros negros, entre −14,8 y −15,9 LUFS y con el 100 % de las palabras alineadas. Están en `~/Desktop/retrato-del-amor/anuncios/36-45` y en Drive, en *Videos terminados*, como `13-12 - NN … (una frase larga).mp4`, en **calidad completa** (6-8,4 MB, sin recomprimir).
- **Subida por Drive web** (el conector no acepta más de ~7 MB): `Nuevo → Subir archivo`, un `input[type=file]` nuevo por archivo (Drive lo descarta después de cada subida) y **un `file_upload` por llamada**, porque el tope de 10,4 MB cuenta por llamada, también dentro de un `browser_batch`. Una de cada 4 o 5 llamadas pierde la conexión: hay que mirar la lista antes de repetir.

## Relacionado
[[quizzes-reglas-de-armado]] · [[circulo-astral]] · [[apimart]] · [[quiz-funnel]]

## Fuentes
- https://retrato-amor.vercel.app/ (HTML, `precos.js` y assets, 2026-12-03)
- Avatar de Marta: foto que pasó Santiago por WhatsApp, 2026-12-03

## Pospagos Francia (8/12/2026) — palabra clave POSPAGOS FRANCIA
- Los 3 VSL en francés están hechos, en `~/Desktop/retrato-del-amor/frances/pospagos/`: VSL1 dura 3:40, VSL2 1:30 y VSL3 0:38. Son un clon fiel de los argentinos. La voz es Leda en AI Studio, con estilo parisino y a 1.20. Martine sale en HeyGen, en la cuenta nueva "Ebooks" (losebooksvirtuales). Esa cuenta solo ofrece Avatar 6 y III: se usó **III** y costó 48 créditos los tres.
- Al bajar de HeyGen, la pantalla de "edición mágica" a veces deja marcada una plantilla con subtítulos. Hay que elegir **Conservar el original** antes de tocar Descargar.
- El taller está en `~/Desktop/retrato-del-amor/.pospagos-fr/` y usa `montar_vsl.py` y `pool_fr.json`. El pool excluye 24 clips que quedaron trabados en iCloud.
- Los PDFs de los entregables los arma `OUTPUTS/scripts-vsl/pp_ra_pdfs_fr.py`. Las lunas nuevas están en hora de París. Los teléfonos de ayuda son de Francia: 3919 y 3114.
- Las páginas las arma `OUTPUTS/scripts-vsl/pp_ra_paginas_fr.py`, con montos en céntimos.
  - UP: 28,90 / 20,90 / 13,90 €.
  - DS: 13,90 / 9,90 / 6,90 €.
  - La rueda del DS2 canta 52 % (no 53) para que el descuento real (52,6 %) nunca sea menor que el cantado.
- **Árbol hecho y ACTIVO (8/12).** Es el funnel «Disparar siempre» `ab5da688…` de la tienda FR.
  - Panda: VSL1 `872211a2…`, VSL2 `6433825a…` y VSL3 `12d64b36…`, con el botón al minuto.
  - Upsells sin descuento. Downsells con descuento fijo en $ Off de 15 / 11 / 7, que da 13,90 / 9,90 / 6,90.
  - DS1→UP2 y DS2→UP3 conectados en las dos ramas.
  - Los 3 PDFs nuestros reemplazaron a los de la IA en los ebooks, verificado abriéndolos.
  - **Probado entero con «Compartir demo»**: UP1, botón al minuto → DS1 50 % → UP2 → DS2 52 % → UP3, botón al terminar el video → DS3 47 % → gracias.
- ⚠️ **La tienda todavía cobra en USD**: `{price}` muestra «US$ 28,90» al lado del tachado «69,90 €», que está escrito en el HTML. Se arregla cuando Santiago ponga EUR en Configuración → Pagos.
- ⚠️ El aviso de Panda «Pulse aquí para activar el sonido» sale en castellano. Es la configuración del player en Panda.
- 📌 **Regla (Santiago, 8/12):** *"Cuando termines el flujo activalo, no lo dejes desactivado"*. Los embudos post-compra quedan **activos** al terminarlos y probarlos, y ya no pausados como en AR.

> **12/12/2026 — Pospagos pasados a TSL** (sin VSL, mismos productos) y downsells fijos en 50 %. Detalle en [[tsl-pospago]]. Tiendas: EN, HU y FR (FR: downsells pasados de $ Off a 50 %). DE sigue sin funnel.

## Ads FR clonados de la tanda 10/12 (13/12/2026) — palabra clave RETRATO FR 21
- Pedido: *"todos los anuncios que hayamos subido el 10 de diciembre en español… los vas a hacer en francés… exactamente igual"*. **Son 10**: 01-05 (de Damián), 21, 22, 23, 27 y 30.
- ⚠️ **13/12/2026 · Corrección de Santiago: «Te dije que eran 10. Hacé el resto».** Yo había contado 4 porque filtré `createdTime` de Drive en UTC. Los 01-05 y el 30 se subieron el 10/12 a la noche en hora argentina (00:30-01:16 UTC del 11). **Regla: al filtrar Drive por día, convertir a hora argentina (UTC−3)** y contar todos los dueños (Damián también sube).
- 01-05 de Damián (voz en off + b-roll IA, subtítulos y carteles quemados, sin crudos en Drive) → `dam_ocr.py` (OCR Vision de cada cuadro) + `dam_fr.py`. Este último borra el texto español con inpainting, re-temporiza el metraje a la voz FR con anclas frase a frase, pone subtítulos (Montserrat ExtraBold 67, 3 palabras, la que suena en amarillo) y carteles (Impact 85 / Arial 45 en caja negra) en el mismo lugar, y usa la música del original separada con demucs (`separar.py`). El 30 sale de `montar30_fr.py`.
- ⚠️ **13/12/2026 · Corrección de Santiago: «siempre que te tire límite, cambiá de modelo… seguilo con otro modelo».** Se cortó la cuota del 3.1 Flash TTS en AI Studio y paré a esperar el día siguiente: mal. **Regla: si se corta la cuota, paso a otro modelo (3.8 Flash TTS) en el momento y sigo.** El video que quedó a medias se rehace entero con el modelo nuevo, para que cada video tenga una sola voz. El 3.8 no tiene campo de perfil y lee el estilo en voz alta: va solo el texto, con Leda.
- Control antes de entregar: **nunca dos subtítulos a la vez**. Whisper a veces desordena los tiempos de las palabras; `dam_fr.py` y `montar_fr.py` fuerzan que cada subtítulo arranque cuando termina el anterior.
- ✅ 13/12: los 10 FR terminados en `frances/anuncios/`.
- Voz Leda en AI Studio web (3.1 Flash TTS, persona parisina), ×1.20. HeyGen en la cuenta de ebooks, Avatar 6 Estándar 720p, con los mismos looks (L6 azul, L3 navidad, L8 bordo).
- "Exactamente igual": `montar_fr.py` **reusa los segmentos de b-roll ya renderizados del ES** (`.taller/build/aNN/sXX.mp4`), con el mismo orden y duración, anclados a la palabra francesa equivalente. Los subtítulos, desenfoques y música no cambian.
- Salida: `~/Desktop/retrato-del-amor/frances/anuncios/FR-21/22/23/27-*.mp4`. «Videos FRANCIA» es de Damián y el conector no puede escribir ahí; además pesan >10 MB, así que **los arrastra Santiago**.
- Lecciones: la CSP de HeyGen bloquea POST a localhost, así que el video se baja con blob + `<a download>`. Chrome frena desde la 2.ª descarga automática hasta que Santiago habilita «descargas múltiples» para app.heygen.com (ya quedó habilitado).

## Ads FR-36 a FR-45 «una frase» largas (14/12/2026) — palabra clave RETRATO FR 36
- **Pedido:** *"haceme 10 videos que no se hayan hecho en francés"*. Cruce previo del Drive: Argentina tenía 55 videos y «Videos FRANCIA» 20. Se eligieron los 36-45 (formato del AD27, el mejor de su tanda).
- ✅ **Terminados y subidos** a Drive → *Ebook Retrato del Amor (AR) / Videos FRANCIA*, en calidad completa (6-8 MB). Copia en `~/Desktop/retrato-del-amor/frances/anuncios/`. Duran 22-27 s, 720x1280, entre −14,7 y −15,6 LUFS.
- **Guiones FR + ES:** `OUTPUTS/2026-12-14-renovaciones-una-frase-largas-retrato-FR.md`. «Tu mapa» = *ton thème*; «Tocá para ver su cara» = *Clique pour voir son visage*.
- **Voz:** Leda, 3.1 Flash TTS en AI Studio web, con el perfil de Martine en *Audio Profile*. Las 10 salieron en una sola carga de página, sin corte de cuota.
- **HeyGen:** Avatar 6 Estándar 720p, confirmado por Santiago en esta tanda; 7-8 créditos por video. Looks: L8, L6, L1, L5 y L3, en el mismo orden que los argentinos.
- **Montaje:** `.taller-fr/montar_largo_fr.py N` (copia en `OUTPUTS/scripts-quiz/retrato-amor/ren-fr-1214/`).
- **Lecciones del montaje:**
  - Whisper marca la primera palabra en el segundo 0: el arranque se toma del silencio real (`silencedetect`), no de Whisper.
  - En francés hay que alinear partiendo en apóstrofes y guiones: la cobertura pasó de 89 % a 98-100 %.
  - El corte automático cada 5 palabras deja frases rotas (*"dès que tu vas le / voir"*). Los tramos se cortan **a mano**, por unidad de sentido.
- **Todavía sin versión francesa (25):** 11-15, 16-20, 31-35, los 5 de Damián del 5/12 (*hay-un-hombre, esta-navidad-puede, tu-verdadero-hombre, ya-te-cruzaste, un-hombre-te*) y los 5 del 9/12 (*queres-saber, de-cada, si-el, al-hombre, cuantas-veces*).

## Ads RETRATO-HU-36 a 45 «una frase» largas (14/12/2026) — palabra clave RETRATO HU 36
- **Pedido:** *"haceme 10 videos que no se hayan hecho de retrato para Hungría"*. En Drive, *ADS HUNGARO* tenía los HU-01 a HU-10 de Damián (12/12). Los argentinos 36-45 son del 13/12, así que ninguno existía en húngaro, y además tienen el formato del ganador (AD27).
- ✅ **Terminados y subidos** a *Ebook Retrato del Amor (AR) / ADS HUNGARO* con el nombre `RETRATO-HU-NN-…`, en calidad completa (6,8-9,2 MB). Copia en `~/Desktop/retrato-del-amor/hungaro/anuncios/`. Duran 26-33 s, 720x1280, entre −14,5 y −15,6 LUFS; la voz quedó sincronizada con el video.
- **Guiones HU + ES:** `OUTPUTS/2026-12-14-renovaciones-una-frase-largas-retrato-HU.md`. Se escribieron en húngaro con tuteo y «horoszkóp» y los revisó un juez nativo (Gemini 3.8, sólo texto): «fantomkép-rajzoló», «Mentsd el ezt a videót», «összeszűkül a szeme». El cierre es *Koppints, és nézd meg az arcát*; en el remate, *AZ ARCA OTT VAN A HOROSZKÓPODBAN* con el botón *NÉZD MEG AZ ARCÁT*, y el aviso *MI által generált képek*.
- **Voz:** Leda, 3.1 Flash TTS, en AI Studio web, con el perfil húngaro de Rácz Márta en *Audio Profile*. El juez de acento dio 7,5-8/10: nativa, sin acento extranjero, pero se nota que es IA. ⚠️ Pronunciaba «tarot» con la t final (en húngaro se dice «taró»), así que el 40 dice «Nem hiszel a kártyákban?». Whisper `small` flojea en húngaro (0,79-0,96); con `medium` dio 0,98-1,0. El montaje usa `medium`.
- **HeyGen:** Avatar 6 Estándar 720p, los mismos looks «RETRATO FR Martine» (la cara es la misma que la de Márta). ⚠️ **El 44 salió con el avatar de un hombre**: otra sesión estaba generando en la misma cuenta y se pisó la selección. Se rehízo, con unos 9 créditos de más. **Regla:** antes de Generar, volver al paso Look y comprobar que diga «Martine Lx»; después de bajar, mirar una imagen de cada render.
- **Montaje:** `.taller-hu/montar_largo_hu.py N` (copia en `OUTPUTS/scripts-quiz/retrato-amor/ren-hu-1214/`), con los cortes de subtítulos a mano en `cortes_hu.json`.
- **Todavía sin versión húngara:** 1-35 y los de Damián (algunos de 1-10 pueden coincidir en contenido con HU-01 a HU-10 de Damián; no se verificó uno por uno).

## 🇵🇱 Versión Polonia: Portret Miłości (15/12/2026) — palabra clave **RETRATO PL**
- **Pedido:** los 10 primeros anuncios de *Videos FRANCIA* (FR-01 a FR-10 de la noche del 8/12 = tanda 1 argentina, guiones 1-10) en polaco, y después el quiz con sus 2 videos en polaco.
- **Decisiones:** tarotista **Marta Rybicka**. Santiago preguntó si cobrar en euros: se le recomendó **złoty** (Polonia no usa euro y los 3 competidores cobran en zł) → **59,99 zł**, salida 39,99 zł. En Impul va convertido a US$.
- **Polaco natural (revisor nativo):** nada de «otworzę kosmogram» (zajrzę / przygotuję), «dostaniesz jego twarz» (jego portret), «narysowana twarz» (twarz na rysunku), «czytanie» (wróżba), «w najmniej oczekiwany sposób» (w zupełnie nieoczekiwany sposób).
- **AI Studio (Composer, 3.1 Flash TTS, Leda):** el `<audio>` recién trae el wav completo **cuando termina de reproducirse**; antes mide 0 s. Chrome deja bajar sólo la primera descarga automática: juntar los `src` en memoria y bajarlos en un solo archivo.
- **Dónde:** `~/Desktop/retrato-del-amor/polaco/`, taller `.taller-pl/` (`unir_voz.py` → HeyGen → `apretar.py N` → `montar_pl.py N`), quiz en `OUTPUTS/scripts-quiz/retrato-amor/pl/`. Guiones: `OUTPUTS/2026-12-15-guiones-retrato-del-amor-PL.md`.
- ✅ **Terminado (15/12):** los 10 anuncios en `~/Desktop/retrato-del-amor/polaco/anuncios/` y en Drive → *ADS POLACO* (`1rYdRZ2icULT_J2m62MtYFTHm0fFk962A`, copia de ~9,4 MB). 55-95 s, 720x1280, −14 LUFS; audio 0 ms e imagen ≤1 cuadro de corrimiento contra el avatar (`.taller-pl/sinc.py`). Voces Leda: 1-4 en 3.1 Flash TTS, 5-10 y quiz en 3.8; acento 10/10 nativo en el 1 y el 9 (juez Gemini 3.5 Flash). HeyGen: 249 créditos.
- **Moderación de HeyGen:** 2, 3, 5, 7 y 10 dieron «Moderation review triggered» y **se aprobaron solos en 10-60 min**, sin tocar el texto. Regla de Santiago: si alguno se rechaza de verdad, cambiar un poco el texto y reenviar hasta que pase.
- **Precio confirmado por Santiago (15/12): 59,99 zł** (salida 39,99 zł).
- **Tienda:** `portret-milosci.impultienda.ar` · «🇵🇱 Portret Miłości (Retrato del Amor)», checkout y pestaña «Portret Miłości», idioma Polski, creada a mano. Quiz pegado (1,39 M caracteres) y **verificado en vivo**: 59,99 zł, `/checkout`, 0 imágenes rotas.
- ✅ **Pospagos PL (15/12, TSL, embudo Activo):** 3 UP + 3 DS como AR/FR/IT, en US$ (tachado): *Noworoczny Rytuał Miłości* 31,27 (76,77) · *Osobista Asystentka Marty* 22,60 (56,55) · *7 Znaków Twojego Bliźniaczego Płomienia* 15,14 (37,77). DS con ruleta al 50 %. Tapas de la IA de Impul, PDFs nuestros (verificados por bytes). Demo recorrida por los dos caminos. Páginas y PDFs en `~/Desktop/retrato-del-amor/polaco/pospagos/`.
- **Ebooks** (IA de Impul, Editorial, los 4 en «Listo»), en **US$ a 4,1541 zł/US$ (open.er-api, 15/12)**: principal *Portret Miłości* **14,44** (= 59,99 zł exactos; tachado 73,90) + bonos *Listy, dzięki którym wrócisz do siebie* 12,90 · *Lista znaków prawdziwej więzi* 8,90 · *Rytuały emocjonalnego domknięcia* 7,90.
- ⚠️ **Pendiente de Santiago:** Pagos (multidivisa con base US$), pixel y dominio. Hasta entonces el checkout muestra «AR$ 14» en castellano y no tiene medio de pago. Sin pospagos (no se pidieron).
- 🐞 **Impul:** el primer clic en el idioma eligió serbio en vez de polaco, y **no se puede cambiar después de crear la tienda**: mirar el selector antes de Continuar. «Failed to fetch» al guardar un ebook = no se guardó; recargar y repetir.
- **Atajo AI Studio:** después de generar, clic al final de la barra de reproducción y el `<audio>` trae el wav completo en el acto (25 s por tramo).
- **Tipografía:** la fuente base del quiz no trae ę ł ś ż; `pl/fuentes_pl.css` las agrega y `build_gen.py` la toma sola si existe `<lg>/fuentes_<lg>.css`.

## 🇵🇹 Versión Portugal: O Retrato do Amor (17/12/2026) — palabra clave **RETRATO PT**
- **Pedido:** todo el embudo en portugués (quiz + sus 2 videos) y los 10 primeros de *Videos FRANCIA* (FR-01 a FR-10, igual que PL). Precio **17 US$ → 15,90 €** (open.er-api, 0,9353 €/US$, 17/12), salida 10,90 €. **La tienda no se crea hasta que Santiago lo pida.**
- **Decisiones:** portugués de **Portugal** (PT-PT, «tu», euros), tarotista **Marta Rios**, «minha querida». Correcciones del juez nativo: *perguntas* (no perguntinhas), *seguir em frente*, *alguma coisa o faz recuar* (no «o trava»), *sem pagares nada* (no «de graça»), *demasiado fácil*, y el precio hablado *quinze euros e noventa cêntimos*.
- **Quiz:** `OUTPUTS/scripts-quiz/retrato-amor/pt/` (`trad_pt.py`, hoja «iniciais / signo: Virgem / altura: 1,78 m / encontro: dia 27»). Archivo para pegar: `~/Desktop/retrato-del-amor/portugues/quiz-retrato-do-amor.txt` (1,15 MB) con imágenes y videos por los links de Recursos de la tienda AR (`recursos.json`). Probado entero en Chrome headless por las dos portadas (cartas y controle): 0 errores, 0 desbordes, 15,90 € y destino `/checkout`.
- **Voces (Leda, AI Studio web):** se agotó la cuota de un modelo tras otro: 3.1 Flash (~28 tramos) → 3.8 Flash (nada) → 3.8 Flash Lite (2) → 2.5 Flash (~14) → 2.5 Pro (el resto). Quedaron: 4, 5, 7, 8 y 9 en 3.1; 1, 2, 3 y 6 en 2.5 Flash; el 10 y el quiz en 2.5 Pro (una sola voz por video). Juez de acento: 10/10 PT-PT nativo en 3.1 y en 2.5 Flash. ⚠️ 3.1 a veces entrega el `<audio>` de relleno de 0,04 s: exigir `src` de más de 50 000 caracteres. La pestaña de AI Studio tiene que estar adelante (en segundo plano se frena).
- **HeyGen (cuenta de ebooks, Avatar 6 Estándar 720p, ~20 créditos c/u):** looks 1 rosa, 2 azul, 3 bordó, 4 verde, 5 azul, 6 rosa, 7 bordó, 8 verde, 9 azul, 10 rosa. El 1 y el 3 pasaron por «Moderation review» y se aprobaron solos en ~30 min. ⚠️ **Sin créditos, el video queda en «Borrador» sin ningún aviso** (sólo en Entrega aparece «Te quedan N»): el 8 y el 9 no salieron porque quedaban 8 créditos. Santiago: seguir en **su** cuenta de HeyGen. Fotos de los looks para recrear a Martine: `OUTPUTS/scripts-quiz/retrato-amor/ads-pt-1217/looks/` (ojo: el «L1 rosa» de HeyGen es `L5_rosa.jpg` de `.taller/looks` y el «L5 verde» es `L4_verde.jpg`).
- **Bajada de HeyGen:** en `/avatar-video/<id>`, esperar el `<video>`, `fetch(currentSrc)` → blob → `<a download>` (la CSP de HeyGen no deja hacer POST a localhost); se mueven de ~/Downloads a `.taller-pt/heygen/aNN.mp4`.
- **Dónde:** taller `~/Desktop/retrato-del-amor/.taller-pt/` (`unir_voz.py` → HeyGen → `apretar.py N` → `montar_pt.py N` → `sinc.py [N…]` → `subir_pt.sh`), anuncios en `~/Desktop/retrato-del-amor/portugues/anuncios/`, Drive → *ADS PORTUGUES* (`11ONmYep7V_CaKI2fWrZIOQil478cOO97`). Guiones PT + ES: `OUTPUTS/2026-12-17-guiones-retrato-del-amor-PT.md`.
- ✅ **Terminado (17/12):** los 10 anuncios montados (51-83 s, 720x1280, sincronía audio 0 ms / imagen ≤1 cuadro) y en Drive → *ADS PORTUGUES*, en copias de ~6,8 MB subidas por el conector (ese día el grupo de pestañas se cerraba). El 8 y el 9 salieron de la **cuenta de Santiago (S)**, que ya tiene **«RETRATO Marta L1-L8»** (8 = L4 verde, 9 = L6 azul, 20 créditos c/u).
- ⚠️ **Chrome:** había 2 navegadores conectados y la sesión saltó al «Browser 2»; las pestañas que abría se cerraban solas. El de Santiago es el **Browser 1** (`list_connected_browsers` → `select_browser`).
- ✅ **Tienda (17/12):** `o-retrato-do-amor.impultienda.ar` · «🇵🇹 O Retrato do Amor (Retrato del Amor)», checkout y pestaña «O Retrato do Amor», idioma **Português (Portugal)** (el selector lo tiene además del de Brasil), creada a mano (Tienda → Omitir: HTML propio). Recursos: las 22 subidas a `6647a6fd…` (`pt/recursos_pt.json`, ahora en `cdn.impultienda.ar`), con la **hoja en portugués**. Quiz pegado (1,21 M caracteres) y **verificado en vivo**: `lang=pt`, 0 imágenes rotas, 15,90 €, `/checkout` 200.
  - 🐞 El primer paquete usaba los Recursos de la tienda AR y la `mesa-papel` salía **en castellano**: cada idioma tiene que llevar su hoja (subida a su tienda o embebida).
  - **Ebooks (IA de Impul, Editorial, los 4 en «Listo»):** principal *O Retrato do Amor* **US$ 17** (tachado 84,90) + bonos (ahora salen GRATIS con «valor percibido») *Cartas para te reencontrares contigo mesma* 16,90 · *A checklist da verdadeira ligação* 11,90 · *Rituais de encerramento emocional* 9,90.
  - Mail de soporte losebooksvirtuales. ⚠️ **Pendiente de Santiago:** Pagos (multidivisa US$), pixel y dominio.
  - ⛔ **Corrección de Santiago (17/12/2026):** *"Si obvio, SIEMPRE van los pospagos en ofertas validadas"*. Toda tienda nueva de una oferta validada sale **con** pospagos, sin preguntar (los «sin pospagos» de DE/IT/PL eran pedidos puntuales, no la regla).
  - ✅ **Pospagos PT (17/12, TSL, embudo «Disparar siempre» `2b7ff385…` ACTIVO):** 4 UP «solo post-compra» con tapa de la IA de Impul (Editorial), tabla internacional en US$: *O Ritual de Ano Novo para o Amor* 59,90 (119,80) · *A Assistente Pessoal da Marta* 39,90 (79,80) · *Os 7 Sinais da Tua Chama Gémea* 20,90 (41,80) · *O Corte de Linhagem* 59,90 (119,80). UPs con descuento 0; DS con `$ Off` 24/16/6/30 → 35,90 / 23,90 / 14,90 / 29,90 y ruletas que cantan 40/40/28/50 % (gajo ganador = el más alto). DS1→UP2, DS2→UP3, DS3→UP4 en las dos ramas (6 saltos). Página de gracias en portugués (el aviso «Revisá tu bandeja» lo pone Impul en castellano).
    - Textos: `OUTPUTS/scripts-vsl/tsl_textos_ra_pt.py` + `tsl_ra_pt.py` (UP con `armar`, DS desde los italianos, DS4 desde el DS3). En Portugal las uvas de fin de año son **12 passas**. Páginas en `~/Desktop/retrato-del-amor/portugues/pospagos/paginas/`.
    - PDFs nuestros en UP1-3 (`pp_ra_pdfs_pt.py`, 9/7/7 págs., lunas en hora de Lisboa, SOS Voz Amiga 213 544 545 / SNS 24 / 112), verificados bajándolos de Impul (mismos bytes). UP4 lo escribió la IA de Impul.
    - Demo recorrida rechazando todo (UP1→DS1→…→DS4→gracias, precios y ruletas bien) y aceptando UP1 (→ UP2).

## 🇨🇿 Versión checa — *Portrét lásky* (17/12/2026) · palabra clave **RETRATO CZ**
- **Pedido de Santiago (17/12):** *"el mismo trabajo que hicimos recién para retrato en portugués, pero en checo… La moneda en el quiz en coronas checas, pero en Impul 17,90 USD"*. Cambio open.er-api 17/12: **1 US$ = 22,94 CZK** → quiz a **409 Kč** (salida 279 Kč), formato `cs-CZ`. Impul: **US$ 17,90**.
- **Oferta:** tarotista **Marta Novotná**, marca **Portrét lásky**, tuteo («ty»). Quiz: `OUTPUTS/scripts-quiz/retrato-amor/cs/trad_cs.py` → `build_gen.py cs`. Cormorant/Inter no traen ř ě ů: van subsets embebidos de Google Fonts (`cs/fuentes_cs.css`). La hoja va en PatrickHand, porque ComingSoon tampoco trae los caracteres checos. Textos revisados con el juez nativo de Gemini (`.taller-cs/juez_texto.py`).
- **Voces (Leda, AI Studio web):** en la cuenta de Santiago se acabó la cuota → *"Ahí inicié sesión con otro mail, el de Juan Piñeiro"*. Ads 1-8 en **3.1 Flash TTS**, ads 9-10 y quiz en **3.8 Flash Lite**, todos con acento nativo controlado por Whisper medium. Quiz: `desenho_f` 55,2 s, `recado_f` 94,4 s (×1,22, −20,4 LUFS).
- **Tienda `portret-lasky.impultienda.ar`** («🇨🇿 Portrét lásky (Retrato del Amor)», checkout/pestaña «Portrét lásky», idioma Čeština), creada a mano. Recursos: las 22 en `36edba18…` (`cs/recursos_cs.json`) con la hoja en checo. Quiz pegado (1,31 M caracteres) y probado en vivo: 0 errores, 409 Kč, `/checkout`.
  - **Ebooks** (IA de Impul, Editorial, los 8 en «Listo»): principal *Portrét lásky* US$ 17,90 (89,90). Bonos: *Dopisy, díky kterým se vrátíš sama k sobě* 16,90 · *Kontrolní seznam skutečného spojení* 11,90 · *Rituály citového uzavření* 9,90.
  - **Pospagos TSL, embudo «Disparar siempre» `c69e2749…` ACTIVO.** UPs: *Novoroční rituál lásky* 59,90 · *Osobní asistentka Marty* 39,90 · *7 znamení tvého dvojplamene* 20,90 · *Přetnutí rodové linie* 59,90 (tachados ×2). UPs en 0, DS con `$ Off` 24/16/6/30 → 35,90/23,90/14,90/29,90 y ruletas 40/40/28/50 %. DS1→UP2, DS2→UP3, DS3→UP4 en las dos ramas. Página de gracias en checo («Nákup dokončen!»). Textos en `OUTPUTS/scripts-vsl/tsl_textos_ra_cs.py` + `tsl_ra_cs.py`, PDFs propios en UP1-3 (`pp_ra_pdfs_cs.py`, 9/7/7 págs., lunas en hora de Praga, 116 123 / 112).
  - Demo recorrida: UP1 no → DS1 no → UP2 sí → UP3 no → DS3 no → UP4 no → DS4 no → gracias.
  - ⚠️ Mientras la tienda siga en pesos, `{price}` redondea («$ 40» al lado de «US$ 79,80»). Pendiente de Santiago: Pagos (multidivisa US$), pixel y dominio.
- **Ads:** 10 clones de PT/FR-01..10 con **Avatar 6 Estándar 720p** (Marta). Taller `~/Desktop/retrato-del-amor/.taller-cs/` (`apretar.py N` → `montar_cs.py N` → `sinc.py` → `subir_cs.sh`). Salida `~/Desktop/retrato-del-amor/checo/anuncios/RETRATO-CS-NN-*.mp4` en 720x1280, aviso «Obrázky vytvořené umělou inteligencí», CTA «klikni». Guiones CS + ES: `OUTPUTS/2026-12-17-guiones-retrato-del-amor-CS.md`.
- ✅ **Terminado (17/12):** los 10 ads montados (57-87 s, 720x1280, sincronía audio 0 ms / imagen ≤1 cuadro, hojas de contacto revisadas) y en Drive → *ADS CHECO* (`18yXoSjh6YvdKSAY8Oexax7d1GqVY60bU`, dentro de *Ebook Retrato del Amor (AR)*), copias de ~9,4 MB subidas por Drive web.

## 🇺🇦 Versión ucraniana — *Портрет кохання* (18/12/2026) · palabra clave **RETRATO UA**
- **Pedido de Santiago (18/12):** *"el mismo laburo que hicimos ayer para las ofertas de los otros idiomas, pero para ucraniano… Empezá por hacer retrato en ucraniano. Haceme quiz, los mismos videos"*. Cambio open.er-api 18/12: **1 US$ = 45,30 ₴** → quiz a **799 грн** (salida 549 грн), formato `uk-UA`. Impul: **US$ 17,90**.
- **Experta:** **Марта Потоцька**: por la regla nueva del 18/12, es Marta Ríos con el apellido local («потік» = arroyo); ver [[quizzes-reglas-de-armado]]. Marca **Портрет кохання**, «ти», «серденько».
- **Quiz:** `OUTPUTS/scripts-quiz/retrato-amor/uk/trad_uk.py` (108 pares verificados contra el HTML). ⚠️ El apóstrofo ucraniano va **siempre como ʼ (U+02BC)**: los strings JS van entre comillas simples. Cormorant/Inter no traen cirílico: subsets embebidos en `uk/fuentes_uk.css` (145 KB). La hoja va en **Caveat** (Patrick Hand, ComingSoon y Pangolin no sirven o se ven de imprenta): `uk/papel/` (*ініціали / знак: Діва / зріст: 1,78 м / зустріч: 27-го наступного місяця*). `palabras_gen.py uk` ya alinea cirílico (el `norm` viejo pasaba a ASCII y borraba todo).
- **Textos revisados** por el juez nativo de Kiev (`.taller-uk/juez_texto.py`): *близнюкове полумʼя* (llama gemela), *суджений* (no «справжній чоловік»), *Якби завтра мене не стало*, *Річ не в тому* (no «Справа»), *Нехай це залишиться між нами*, *Що сьогодні в тебе на серці?*, *на роду написано*.
- **Guiones UA + ES:** `OUTPUTS/2026-12-18-guiones-retrato-del-amor-UA.md`. Taller `~/Desktop/retrato-del-amor/.taller-uk/` (tramos en `voz/tramos.json`, 29 tramos de ≤100 palabras).
- **HeyGen:** desde el 18/12, **Avatar IV 720p en la cuenta searasantiago58** (pedido de Santiago).
- ✅ (resuelto) El «Browser 1» no era su Mac: las voces se hicieron en el Chrome de **su Mac** (f9468a9c), AI Studio web, Leda, con perfil fonético «Lviv» en inglés y `recv.py` (127.0.0.1:8770) guardando en `.taller-uk/voz/web/`.
- **Voces:** g01, g02, g04, g05, g06, g08, g10 en **3.1 Flash TTS**; g03, g07, g09 enteros en **3.8 Flash TTS** (cuota de 3.1 agotada en las dos cuentas; juez comparativo 9,2 vs 9,0, aceptado). Un solo modelo por video. Textos largos se cortan solos: desenho_0, recado_1 y g08_0 se generaron en dos mitades y se unieron (`unir_partes.py`, 0,45 s). 🐞 `voz/tramos_min.json` había quedado viejo (otro corte de g02/03/07/09) y producía audio cruzado y CTA faltante: se regenera siempre desde `tramos.json`. Quiz: `desenho_f` 63,1 s, `recado_f` 110,9 s.
- **Quiz empaquetado:** `uk/quiz-portret-kokhannia.txt` = **1,40 M caracteres** (el cirílico pesa el doble en bytes): audio a **32 kbps** (`ABR=32k`, `empaquetar_retrato.py` ahora acepta `ABR` y `TOPE`) y la hoja ucraniana embebida (data URI en `uk/recursos_uk.json`); las otras 21 imágenes/videos usan los Recursos de la tienda checa `36edba18…`.
- **HeyGen (18/12):** los 10 en **Avatar IV 720p** (≈17-26 créditos c/u, cuenta searasantiago58, 359 créditos al empezar). El panel «Modelo de avatar» arranca en **Avatar 6 · Pro 1080p** en cada video: hay que elegir Avatar IV + 720p **cada vez** y verificar el costo antes de «Generar». Los renders se bajan por el **conector de HeyGen** (`get_video` → `curl` al `video_url`), sin pasar por el navegador. IDs en `.taller-uk/heygen/ids.txt`.
- ✅ **Tienda `portret-kokhannia.impultienda.ar`** («🇺🇦 (RA) Портрет кохання», checkout/pestaña «Портрет кохання», idioma Українська), **copiada de la checa** con «Copiar una tienda que ya tengo» (USD). Después de copiar: quiz UA pegado (input de archivo + setter nativo), 8 productos renombrados con descripción UA y precios exactos (la copia redondea: 60/40/21/60 y bonos ×100 → corregidos a 59,90/39,90/20,90/59,90 tachados ×2, bonos 16,90/11,90/9,90), PDFs checos removidos y principal + 3 bonos + UP4 regenerados por la IA de Impul (Editorial), UP1-3 con los PDFs UA (`uk/pospagos_pdf/`) y tapas nuevas con título en ucraniano. Embudo `6f918e15…` **ACTIVO**: las 8 páginas UA (`uk/pospagos_html/`), DS con $ Off 24/16/6/30 verificados, gracias «Покупку завершено!». Verificado en vivo: `lang=uk`, 0 imágenes rotas, `/checkout` a US$ 17.90 con los bonos en ucraniano. Falta (de Santiago): cobro multidivisa, pixel y dominio.
- ✅ **10 ads UA** (`~/Desktop/retrato-del-amor/ucraniano/anuncios/RETRATO-UA-01..10`, 59-95 s): sincronía 0 ms de audio y ≤1 cuadro; copias de ~9,3 MB en Drive **ADS UCRANIANO**. El conector de Drive rechaza ~9 MB (HTTP 413): se suben por Drive web, **un `<input>` nuevo por archivo** (Nuevo → Subir archivo cada vez; reusar el input no dispara la carga). Los 8 ebooks quedaron «Listo» con tapas UA (en la grilla las tapas pueden verse en blanco hasta recargar).


## 🇧🇬 Versión búlgara — *Портретът на любовта* (19/12/2026) · palabra clave **RETRATO BG**
- Experta **Марта Изворова** (Ríos → río/manantial), «ти», «мила моя», «пламък близнак». Bulgaria usa **euro** desde el 1/1/2026. Precios de siempre: quiz 16,90 €, Impul US$ 17,90, bonos 16,90/11,90/9,90, UP 59,90/39,90/20,90/59,90, DS 35,90/23,90/14,90/29,90.
- ✅ **Tienda `portretat-na-lyubovta.impultienda.ar`** («🇧🇬 (RET) Портретът на любовта»), copiada de la ucraniana: quiz con los 2 videos, 8 productos, tapas nuevas, principal + 3 bonos + UP4 por la IA (Editorial), UP1-3 con PDF propios, embudo `b49c0c5c…` **activo** con las 8 TSL y gracias en búlgaro. Verificado en vivo: `lang=bg`, checkout US$ 17.90 con los bonos en búlgaro.
- ⛔ **Regla (19/12): Gemini 3.1 Flash TTS corta finales de toma sin avisar** (faltaban frases en `desenho_1`, `recado_1` y `recado_2`, con duración «razonable»). Antes de usar una voz: transcribirla con Whisper (`vad_filter=False`) y comprobar la **última frase**. HeyGen también transcribe el audio subido: leerlo antes de Generar.
- En una tienda copiada, los PDF heredados del idioma viejo se sacan siempre, sin preguntar (Santiago, 19/12).
- ⛔ **Decisión de Santiago (19/12): la oferta de salida rebajada del quiz se deja igual en todos los idiomas** (BG: 11,50 €) y el checkout cobra siempre el precio normal (US$ 17,90). No crear checkout aparte ni sacarla. Se le avisó que se promete un precio que después no se cobra.
- ✅ **10 ads terminados (19/12)**, 57-88 s, 720x1280, −14 LUFS, audio 0 ms / imagen ≤1 cuadro: `~/Desktop/retrato-del-amor/bulgaro/anuncios/RETRATO-BG-01..10` y Drive → *ADS BULGARO* (`1rnbIC4FUCIIcIET8FsSxf8nYFMYO6E0B`, copias de ~9,4 MB). Taller `.taller-bg/`: `recoger.py N` (toma la descarga de HeyGen comprobando el audio), `cola.sh` (monta en orden) y `subir_bg.sh`.
- ⚠️ HeyGen: si el audio tarda en procesar, el recorrido automático deja **Avatar 6 Pro (47 créditos)**. Antes de Generar, comprobar por código que diga «Avatar IV» y cueste ≤26; esperar 30 s tras subir el audio.
- Falta (de Santiago): cobro, pixel y dominio.

## 🇳🇴 Versión noruega — *Kjærlighetens portrett* (21/12/2026) · palabra clave **RETRATO NO**
- Elegido por la competencia (`OUTPUTS/2026-12-21-competencia-idiomas-nuevos-retrato-vidas-pasadas.md`) y porque Dinamarca arrancó muy bien. Experta **Marta Elvestad** (Ríos → *elv* = río), bokmål con «du», «vennen min», «tvillingflamme». Cambio 21/12: 1 US$ = 9,99 NOK → quiz **179 kr** (salida 119 kr), Impul US$ 17,90; bonos, UP y DS de siempre.
- ✅ **Tienda `kjaerlighetens-portrett.impultienda.ar`** («🇳🇴 (RET) Kjærlighetens portrett»), copiada de la checa: quiz con los 2 videos verificado en vivo (22/22 recursos, 0 restos de checo) y recorrido entero por las dos portadas hasta `/checkout` sin errores. Embudo `95e7fe65…` **activo**: 8 TSL en noruego, UP1-3 con PDF y tapa propios, DS 24/16/6/30, gracias en noruego. Demo recorrida rechazando todo.
- Generados por la IA de Impul (Editorial): principal, 3 bonos y UP4 con sus tapas. ✅ Listos el 21/12 y controlados por muestra: principal 54 pág., bonos 26, 28 y 28, UP4 52, en noruego (quedan en inglés los rotulitos «KEY TAKEAWAY» y «TIP» de la plantilla de Impul). Checkout: US$ 17,90 con los 3 bonos; desde Argentina se ve en castellano, igual que el de la checa.
- **Voces (Leda, AI Studio web):** quiz y 1-3 en 3.8 Flash TTS, 4-8 en 3.8 Flash Lite, 9-10 en 3.1; acento 10/10 en los dos 3.8. HeyGen: Avatar IV 720p, ~194 créditos los 10.
- 10 ads RETRATO-NO-01 a 10 (Marta Elvestad, 4 looks, 54 a 85 s) en `~/Desktop/retrato-del-amor/noruego/anuncios/` y en Drive [ADS NORUEGO](https://drive.google.com/drive/folders/1dOcNarjX0WMmWVcu8R0tjEdVTfrMjx6U). ✅ Los 10 a −14 LUFS y sincronizados. El 05 en HeyGen figuraba `pending` por el conector y era un **borrador sin generar**: si un video queda `pending` mucho rato, abrirlo en la web. Después pasó por moderación y se aprobó solo.
- ⚠️ **Mac compartida entre sesiones (21/12):** dos sesiones renderizando a la vez llevaron la carga a más de 300. Whisper va en **un solo proceso** (`transcribir.py`, carga el modelo una vez) y los montajes de a dos (`uno.sh`), con candado en `uso.json`.
- Falta (de Santiago): cobro, pixel y dominio.

## 🇫🇮 Versión finlandesa — *Rakkauden muotokuva* (22/12/2026) · palabra clave **RETRATO FI**
- Experta **Martta Jokinen** (Ríos → *joki* = río), finés con «sinä», «kultaseni», «kaksoisliekki», «syntymäkartta». Quiz **16,90 €** (salida 11,50 €), Impul US$ 17,90; bonos, UP y DS de siempre.
- ✅ **Tienda `rakkauden-muotokuva.impultienda.ar`** («🇫🇮 (RET) Rakkauden muotokuva»): quiz con los 2 videos, 8 productos con tapa y PDF en finés, checkout igual al argentino con cabecera propia por pospago. Embudo `985b6105…` **activo**: 8 TSL, demo recorrida rechazando todo (ruletas 40/40/28/50 %), gracias en finés.
- ✅ **App** `rakkauden-muotokuva-app.impultienda.ar`, link puesto en el principal. Textos de botones acortados («Katso hänet», «Tallenna») porque el finés es largo y tapaba la foto.
- **Voces (Leda, AI Studio web):** ad 1 en 3.8 Flash, 2-6 en 3.8 Flash Lite, 7-10 en 3.1 (cuota). HeyGen Avatar IV 720p, 203 créditos los 10; 3, 5 y 9 pasaron por revisión de moderación y se aprobaron solos (el 5 y el 9 en ~45 min, el 3 en ~1 h 40).
- ✅ 10 ads RETRATO-FI-01 a 10 (59 a 96 s, −14 LUFS, sincronizados) en `~/Desktop/retrato-del-amor/finlandes/anuncios/` y en Drive [ADS FINLANDES](https://drive.google.com/drive/folders/16M-lMq5UknsCqXZ9jSk77axc1tcjCYt1).
- ⚠️ **Disco lleno = iCloud vacía los archivos del Escritorio** (`dataless`) y el montaje corta con `TimeoutError: Operation timed out`. Ver con `find . -flags +dataless`; se recupera leyéndolos (`cat`) o con `brctl download`. Tener 3 GB libres antes de una tanda; `tubo.sh` baja, monta y limpia de a un video.
- En HeyGen `bulk_video_statuses` dice «completed» aunque el video esté retenido en moderación: vale lo que diga `get_video`.
- Falta (de Santiago): cobro, pixel y dominio.

## 🇯🇵 Versión japonesa — *愛の肖像画* (Ai no shōzōga, 23/12/2026) · palabra clave **RETRATO JA**
- Pedido de Santiago: «el avatar igual pero asiático, después todo igual». Experta **川瀬まり** (Mari Kawase, まり先生; 瀬 = rabión de río), misma ropa, turbante, mesa y fondos que Marta. Tono «です・ます», ツインレイ, ソウルメイト, ホロスコープ. Quiz **2.900 ¥** (salida 1.980 ¥), Impul US$ 17,90; bonos, UP y DS de siempre.
- ✅ **Tienda `ai-no-shozoga.impultienda.ar`** («🇯🇵 (RET) 愛の肖像画»), copiada de la finlandesa: quiz con las 2 voces, 8 productos con tapa y PDF en japonés, checkout con banner propio (base con la cara de Mari) y cabecera por pospago. El checkout sale en japonés para quien entra desde Japón (probado con «Ver como otro país»). Embudo `1a347608…` **activo**, demo recorrida rechazando todo (40/40/28/50 %) hasta la página de gracias.
- ✅ **App** `ai-no-shozoga-app.impultienda.ar`, link puesto en el principal, fotos de Mari.
- **Voces (Leda, AI Studio web):** 1-6 en 3.8 Flash, 7-10 en 3.8 Flash Lite (cuota). **HeyGen en la cuenta de ebooks**, Avatar 6 Estándar 720p (Avatar IV no aparece ahí): 247 créditos los 10. El 5 pasó por moderación y se aprobó solo.
- ⚠️ **HeyGen bloqueó la primera cara** («Protected identity: this face belongs to a real person who protected it»). No se verifica ni se esquiva: se descarta y se genera **otra persona inventada, bien distinta**. Subir la cara a HeyGen **antes** de hacer los looks, el banner y la foto del quiz, así no se rehacen.
- **Japonés, lo técnico:** no hay espacios, así que los guiones van partidos por frase (文節), la alineación es por carácter en kana (`pykakasi`), los renglones se cortan con BudouX y la fuente Noto JP va embebida. Los PDF de Impul se leen con `libro_ja.py` (PyMuPDF): el lector de siempre corta renglones.
- Las indicaciones para la IA que van en la descripción de cada producto hay que **sacarlas después de generar el ebook**: la app y el checkout muestran esa descripción.
- Siguen occidentales (se dejó «todo igual»): la pareja del testimonio, el retrato, las manos y el b-roll. Textos revisados con juez automático, no por un nativo.
- ✅ 10 ads RETRATO-JA-01 a 10 (54 a 95 s, 720×1280, sincronizados) en `~/Desktop/retrato-del-amor/japones/anuncios/` y en Drive [ADS JAPONES](https://drive.google.com/drive/folders/1acNYEMP53PC8upZXoD4AZ0R_qtgHPQN8).
- Falta (de Santiago): cobro, pixel y dominio.

## 🇸🇮 Versión eslovena — *Portret ljubezni* (24/12/2026) · palabra clave **RETRATO SL**
- Experta **Marta Potočnik** (Ríos → *potok* = arroyo), esloveno con «ti», «draga moja», «duša dvojčica», «natalna karta». Quiz **16,90 €** (salida 11,50 €), Impul US$ 17,90; bonos, UP y DS de siempre.
- ✅ **Tienda `portret-ljubezni.impultienda.ar`** («🇸🇮 (RET) Portret ljubezni»), copiada de la finlandesa: quiz con las 2 voces, 8 productos con tapa y PDF en esloveno, checkout con banner y cabecera por pospago (sale en esloveno desde Eslovenia, probado con «Ver como otro país»). Embudo `75b1e016…` **activo**, demo recorrida rechazando todo (ruletas 40/40/28/50 %) hasta la página de gracias.
- ✅ **App** `portret-ljubezni-app.impultienda.ar`, link puesto en el principal.
- **Voces (Leda, AI Studio web):** quiz y ads 1-4 en 3.8 Flash, 5-10 en 3.8 Flash Lite. HeyGen en la cuenta de ebooks: Avatar 6 Estándar 720p con los looks «RETRATO FR Martine» (L1 rosa, L6 azul, L8 bordó, L5 verde).
- «Kar kurjo polt dobim» parece comido y no lo está: «polt» se dice [pout] y se pega a «dobim». Whisper, Gemini y HeyGen lo escriben mal los tres.
- ⚠️ La IA de ebooks de Impul mezcla «ti» y «vi» (usted) en los 5 libros largos aunque se le pida tuteo: se probó dos veces y pasó en las dos. Los 3 PDF propios sí van todos de «ti».
- La letra ComingSoon no trae «č»: la hoja del quiz va en PatrickHand.
- ✅ 10 ads RETRATO-SL-01 a 10 (53 a 81 s, 720×1280, −14 LUFS, sincronizados) en `~/Desktop/retrato-del-amor/esloveno/anuncios/` y en Drive [ADS ESLOVENO](https://drive.google.com/drive/folders/16_H3aJP4W8-WhcuPQH3MKLr2whYSRe56).
- Falta (de Santiago): cobro, pixel y dominio.

## 🇸🇦 Versión árabe — *بورتريه الحب* (26/12/2026) · palabra clave **RETRATO ÁRABE**
- **Público elegido por Santiago: Golfo (Arabia Saudita, Emiratos).** Experta **مارتا نهرا** (Marta Nahra; Ríos → *nahr* = río), la cara de siempre. Árabe estándar simple, «أنتِ», «حبيبتي», «توأم الروح». Quiz **67 ر.س** (salida 45 ر.س), Impul US$ 17,90; bonos, UP y DS de siempre.
- ⚠️ **Riesgo:** en Arabia Saudita y Emiratos la adivinación se persigue por ley como brujería. Se le avisó antes de empezar y al entregar. En los looks rosa (01, 06, 10) y bordó (03, 07) se ve una imagen de la Virgen en el fondo: conviene arrancar por el azul (02, 05, 09) y el verde (04, 08).
- ✅ **Tienda `bortreh-alhob.impultienda.ar`** («🇸🇦 (RET) بورتريه الحب»), copiada de la eslovena: quiz de derecha a izquierda con las 2 voces, 8 productos con tapa y PDF en árabe, checkout con banner y cabecera por pospago. Embudo `6f45b98c…` **activo**, demo recorrida rechazando todo (ruletas 40/40/28/50 %) hasta la página de gracias.
- ✅ **App** `bortreh-alhob-app.impultienda.ar`, link puesto en el principal.
- **Voces (Leda, AI Studio web):** 3.8 Flash y Lite estaban sin cuota, así que los ads y casi todo el quiz van en **3.1 Flash TTS** (acento del Golfo, 10/10 en el control); el último pedazo del quiz salió en 3.8 Flash Lite. HeyGen en la cuenta de ebooks, Avatar 6 Estándar 720p.
- ✅ 10 ads RETRATO-AR-01 a 10 (55 a 83 s, 720×1280, sincronizados) en `~/Desktop/retrato-del-amor/arabe/anuncios/` y en Drive [ADS ARABE](https://drive.google.com/drive/folders/1lZa38aQkPHkJoCeUJZVafgLjZc-DWNDZ).
- Guiones y descripción: `OUTPUTS/2026-12-26-guiones-retrato-del-amor-arabe.md` y `OUTPUTS/2026-12-26-descripcion-ads-retrato-arabe.md`. Quiz para pegar: `~/Desktop/retrato-del-amor/arabe/quiz-bortreh-alhob.txt`.
- La IA de Impul puso la sombra de una cruz en una foto del bono 1: se cambió la imagen dentro del PDF. En el PDF principal, un libro con título en español: la versión corregida está en `~/Desktop/retrato-del-amor/arabe/pdf-principal-corregido.pdf` (sin subir: con el link de la app puesto, ese PDF no se entrega). **Mirar siempre las fotos de los ebooks**, sobre todo en países musulmanes.
- `build_gen.py` seguía sacando el quiz con el A/B viejo: corregido el 26/12, ahora arranca por las cartas en cualquier idioma nuevo.
- Falta (de Santiago): cobro, pixel y dominio.

## 🇰🇷 Versión coreana — *사랑의 초상화* (Sarang-ui chosanghwa, 27/12/2026) · palabra clave **RETRATO KO**
- Pedido de Santiago: *"retrato coreano, con los avatares que hicimos para japonés"*. Experta **강마리** (Kang Mari; Ríos → *kang* = río), con las fotos y los looks de la Mari japonesa. 해요체, «트윈플레임», «출생 차트». Quiz **23.900 ₩** (salida 15.900 ₩), Impul US$ 17,90; bonos, UP y DS de siempre.
- ✅ **Tienda `sarang-ui-chosanghwa.impultienda.ar`** («🇰🇷 (RET) 사랑의 초상화»), copiada de la japonesa: quiz con las 2 voces, 8 productos con tapa y PDF en coreano, checkout con banner y cabecera por pospago (visto desde Corea sale todo en coreano). Embudo `0bc3ffe9…` **activo**, demo recorrida rechazando todo (ruletas 40/40/28/50 %) hasta la página de gracias. Quiz en vivo recorrido completo: 0 errores y llega al checkout con los UTM.
- ✅ **App** `sarang-ui-chosanghwa-app.impultienda.ar`, link puesto en el principal.
- ✅ 10 ads RETRATO-KO-01 a 10 (48 a 83 s, 720×1280, −14 LUFS, sincronizados) en `~/Desktop/retrato-del-amor/coreano/anuncios/` y en Drive [ADS COREANO](https://drive.google.com/drive/folders/1rs-0NWpuU_3anW8u3b4N-l27itp8yyZz).
- **Voces (Leda, AI Studio web):** ads 1 a 4 en 3.8 Flash; 5 a 10 y el quiz en 3.8 Flash Lite (se agotó la cuota). HeyGen en la cuenta de ebooks.
- **Coreano, lo técnico:** la alineación es por jamo (`ko/alinear.py`). Al comparar palabras hay que pasar **las dos** por la misma normalización (NFD): si no, «아래» no se encuentra y la flecha del CTA falla. Los PDF de Impul cortan renglones a mitad de palabra: `uniones_ko.py` (Kiwi) decide si va espacio y `libro_ko.py` lo usa.
- **Impul, lo aprendido:** el guardado del quiz con 1,46 MB rebotó («Failed to fetch»); con el audio a 32k (`ABR=32k`, 1,28 MB) entró. Subir un PDF encima de otro **no lo reemplaza**: primero «Remover PDF» (borra también la tapa: hay que reponerla).
- **B-roll en Asia:** la lista común (`.taller/broll/pool.json`) trae una pareja con sari (`veo_C2`) y un hombre occidental de frente (`veo_N1`). Para Corea se usa `pool_ko.json`, sin esos dos. Mirar el b-roll en cada país nuevo; **la tanda japonesa salió con la lista común**.
- **Nombre de los ads en coreano = sólo el número (`01.mp4`), pedido de Santiago el 27/12/2026.** Meta le tiró «Finish request failed» al subir uno; el video estaba sano y el nombre con el hook pasaba los 255 bytes en NFD (cada letra coreana se separa en partes). Causa probable, sin confirmar. Renombrados en Drive; en la Mac están en `coreano/subir-a-meta/`.
- **Ley coreana (desde el 1/6/2026):** una persona hecha con IA que recomienda o da testimonio en un anuncio lleva «가상인물» cerca, mientras aparece ([fuente](https://chambers.com/articles/kftc-amends-regulations-and-guidelines-on-ai-related-advertising)). Los ads tienen «AI로 생성한 이미지입니다» chico abajo: se le ofreció cambiarlo, falta que decida.
- Fotos de los ebooks corregidas dentro del PDF y subidas: la del capítulo 9 del principal estaba rota, y en el Corte de Linaje había un libro con título en español.
- ⚠️ El UP1 (Ritual de Año Nuevo) dice «12월 31일이 코앞이에요» (el 31 está a la vuelta): cambiarlo después del 31/12. Fechas de luna tomadas de la versión japonesa. Ninguna persona nativa revisó los textos.
- Guiones y descripción: `OUTPUTS/2026-12-27-guiones-retrato-del-amor-KO.md` y `OUTPUTS/2026-12-27-descripcion-ads-retrato-KO.md`. Quiz para pegar: `~/Desktop/retrato-del-amor/coreano/quiz-sarang-ui-chosanghwa.txt`.
- Falta (de Santiago): cobro, pixel y dominio.

## 🃏 El quiz arranca SIEMPRE por las cartas (24/12/2026)
- **Regla de Santiago:** *"Tiene que empezar siempre con las cartas"*. El A/B 50/50 heredado del original (cartas / «¿Cómo está tu corazón?») queda **eliminado**, en todos los idiomas. Donde esta página diga «A/B 50/50», ya no corre.
- Dos cambios: `CARTAS_PCT:100` y `let variante='cartas'; ORIGEM.variante_cartas=variante;`. El segundo hace falta porque el navegador recuerda la portada que le tocó (`sq-origem`): sólo con el 100 % los que ya habían entrado seguían viendo la otra.
- Corregido en el repo (`build_retrato.py` y todos los `sitio_*`), en los archivos para pegar y en las 20 tiendas activas con quiz: AR, EN, FR, HU, PL, PT, CZ, SK, BG, NO, DK, SE, GR, NL, FI, JP, SI, IL, HR y CN (probadas en vivo). La lituana (`meilesportretas`) todavía tenía la plantilla: verificar que su quiz arranque por las cartas al pegarlo. **Archivadas, sin tocar:** DE, IT, UA, RO y ESP; si se reactivan, hay que pegar el archivo nuevo (RO: hacer el cambio a mano).
- Única excepción, a propósito: quien vuelve del checkout sin comprar (hasta 30 min) cae en la oferta de salida.

## 🛒 Checkout — igual al argentino en todos los idiomas (21/12/2026)
Regla y receta completa en [[quizzes-reglas-de-armado]]. Banners en `OUTPUTS/scripts-quiz/checkout-banners/`.

## 📝 Descripción de los anuncios — molde fijo para todos los idiomas (18/12/2026)
- **Regla de Santiago (18/12):** cuando pida «la descripción de los anuncios» de Retrato en otro idioma, se entrega **siempre este mismo texto** traducido a ese idioma, sin cambiar la estructura. La experta va con el nombre local del país (regla Marta Ríos a la local: HU = **Márta Rácz**, UA = **Марта Потоцька**, …), nunca «Marta Ríos».
- **Molde (húngaro, tal como lo pasó él, con el nombre corregido):**

```
🔮 Van egy arc, akit még nem láttál.

Márta Rácz vagyok, és évek óta vetek kártyát. A munkám kicsit olyan, mint egy rendőrségi fantomképrajzolóé: nem találok ki semmit, hanem abból állítok össze egy arcot, amit elmesélsz nekem.

Ami megjelenik, nem csupán egy szép rajz, amit kitehetsz a falra. Hanem annak az embernek a portréja, aki már úton van feléd. Mellette a csillagjegyével, a magasságával és azzal a hónappal, amikor találkozni fogtok.

🃏 Mindössze néhány egyszerű kérdésre kell válaszolnod, én pedig már rajzolok is, miközben válaszolsz.

👉 Kattints ide, és fedezd fel annak az embernek az arcát, akit a sors neked szánt.
```
- Traducciones hechas: UA → `OUTPUTS/2026-12-18-descripcion-ads-retrato-UA.md` · NO → `OUTPUTS/2026-12-21-descripcion-ads-retrato-NO.md` · FI → `OUTPUTS/2026-12-22-descripcion-ads-retrato-FI.md` · JA → `OUTPUTS/2026-12-23-descripcion-ads-retrato-JA.md`.
