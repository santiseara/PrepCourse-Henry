# Vidas Pasadas en inglés y en húngaro

> La oferta argentina de [[vidas-pasadas]] clonada a **inglés (EE. UU., US$ 17,90)** y a **húngaro (5 990 Ft)**: el quiz y el VSL. Es el mismo molde que [[vies-anterieures-fr]]. Palabra clave para retomarla: **PAST LIVES** (o **ELŐZŐ ÉLETEK**). Pedido de Santiago el 12/12/2026: «el quiz y el VSL, todo traducido a la perfección; el VSL te lo paso a Panda y vos ponés el embed».

## Ideas clave
- **Qué entra:** solo el quiz y el VSL. Tienda, ebooks y pospagos no entran en este pedido.
- **Inglés:**
  - Precio US$ 17,90, elegido por Santiago. El stack tachado es US$ 338 (247 + 27 + 37 + 27), un −95 %.
  - No hay cuotas: donde el AR dice «tres cuotas con Mercado Pago», el EN dice «less than a single dinner out».
  - Testimonios: Teresa de Morón pasa a ser **Theresa, from Ohio**; Mirta de La Plata, **Margaret, retired schoolteacher from Tennessee**. Norma queda igual y don Salim pasa a ser **Master Salim**.
  - La plata del relato: 3 800 US$ que debía un cliente y una herencia de 74 000 US$. La espera del cardiólogo es «through her insurance».
- **Húngaro:**
  - Precio 5 990 Ft. El stack tachado es 134 700 Ft (97 900 + 10 900 + 14 900 + 10 900), un −96 %.
  - **Elías pasa a ser Varga Gábor**, pedido de Santiago: «un nombre más conocido de ahí». El avatar es el mismo.
  - Testimonios: Teresa pasa a ser **Teréz Debrecenből**, Mirta pasa a ser **Margit, nyugdíjas tanítónő Szegedről** y Norma pasa a ser **Ilona**. Don Salim es **Salim mester**.
  - La plata: másfél millió forint y una herencia de huszonnyolc millió forint. El turno del cardiólogo es «TB-s időpont».
  - Va en tegezés, con comillas húngaras „…”.
  - El producto se llama **A Korábbi Életeid Térképe**, igual en la voz, las placas y el quiz.
- **Guiones:** tienen **el mismo número de párrafos y de oraciones por párrafo** que el AR (controlado bloque por bloque). Eso permite trasladar el montaje con `timeline_fr.py`.

## Archivos
- Quiz: `OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py en|hu [iframe.txt] [segundos_oferta]`.
  - Salida EN: `~/Desktop/Vidas Pasadas/ingles/landing/quiz-past-life.html`.
  - Salida HU: `~/Desktop/Vidas Pasadas/hungaro/landing/quiz-elozo-elet.html`.
  - Cada uno queda también como `PEGAR-EN-IMPULTIENDA.txt`.
- VSL: `~/Desktop/Vidas Pasadas/{ingles,hungaro}/.taller/vsl/`.
  - `voz/b1..b6.txt` son los guiones.
  - `placas.json` y `placas_ancla.json` son los textos de las placas y la frase donde entra cada una.
  - `plan/` tiene los scripts del FR adaptados.
- Herramientas: `OUTPUTS/scripts-vsl/vp_idiomas/`.
  - `generar_api.sh`: TTS por bloques.
  - `chequeo.py`: whisper medium contra el guion, marca lo que sobra y lo que falta.
  - `timbre.py`: tono medio y espectro, para comparar tomas.
  - `voz/web/sign.sh`: asigna las descargas de AI Studio en orden.

## Estado (12/12/2026, mediodía)
- ✅ Guiones EN y HU escritos y revisados.
- ✅ Quizzes EN y HU construidos, con control de que no quede castellano. Falta el embed de Panda y `SEGUNDOS_OFERTA`: es el segundo del VSL donde dice «let me tell you what will be written inside it» / «hadd mondjam el, mi lesz benne leírva».
- ✅ Placas EN y HU renderizadas (44 cada una).
- ✅ **Voz EN completa:** 6 bloques por API, Orus con `gemini-3.8-flash-tts`, cobertura de whisper 98–99 % y sin repeticiones. El master dura 704,9 s.
- ⏳ **Voz HU, en curso.**
  - Primero salieron los bloques 1–4 por API (el b1 tenía el último párrafo repetido y se cortó) y el 5–6 en 11 tramos web.
  - Al compararlos, los tramos cortos de AI Studio daban unos 10 Hz más de tono que los bloques largos de la API. Por la regla de Santiago («que sea la misma voz; si es distinta, hacela de 0»), **se rehace todo el HU en tramos cortos de AI Studio**.
  - Llevo `web/v00..v12` de 27, más `web/w00..w10` (los bloques 5–6).
  - **Falta v13..v26**, que es el final del b2, el b3 y el b4. La cuota de AI Studio web se agotó el 12/12 a las 10:08.
  - Los `b1..b4.wav` de la API quedan sin usar. `plan/master_voz.py` ya toma `v*` + `w*`.
- ⏳ **VSL EN, avatar en HeyGen (12/12, cuenta de ebooks, avatar «VA FR Elias Varela VSL», Avatar 6 Estándar 720p):**
  - Parte 1 (206 s): ✅ renderizada (69 créditos) y bajada a `plan/heygen_parte1.mp4`.
  - ⛔ **Sin créditos (12/12, 11:15):** a la cuenta de ebooks le quedan 16 y a la del conector, 3. Faltan unos 68 para la parte 2 EN y unos 130 para el HU. Los compra Santiago.
  - Parte 2 (202 s, la de los precios y las cifras de plata): quedó en **«Moderation review triggered»**, esperando la revisión humana de HeyGen. No se parte para esquivarla: se espera o decide Santiago.
  - Ya están hechos `timeline_fr.json` (294 anclas, 44 placas), `subs.ass` y `avatar_parte1/2`. La oferta entra a los **495 s (8:15)** y el quiz EN ya tiene `SEGUNDOS_OFERTA` = 495.
- (plan original del VSL EN:) falta whisper del master → `timeline_fr.py` → `avatar_audio.py` → HeyGen web, cuenta de ebooks, avatar «VA FR Elias Varela VSL», Avatar 6 Estándar 720p, unos 130 créditos → `avatar_armar.py` → `subs_fr.py` → `render_fr.py`.

## Lecciones
- **Gemini 3.8 en bloques largos (~470 palabras) puede repetir el último párrafo** al final del audio. El chequeo con whisper medium lo detecta.
- **Los tramos cortos (≤85 palabras) salen más cantados y algo más agudos** que los bloques largos. En una misma voz no hay que mezclar tramos largos y cortos.
- La cuota de AI Studio web también se termina: hoy fueron unas 24 generaciones.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-vsl]] · [[vies-anterieures-fr]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]

## Fuentes
- Conversación con Santiago del 12/12/2026.

## 12/12/2026 — El avatar pasa a Grok
- HeyGen frenó la parte 2 del inglés por moderación. Santiago pagó **Grok Premium** (cuenta Ebooks Virtuales), vio un clip de prueba de Elías («quedó impecable») y pidió hacer **todo el avatar en Grok**, con más velocidad al editar.
- Método: el guion se corta en tramos de ~45 palabras (inglés: 80; húngaro: 85 de ~36). Cada tramo es un clip de 15 s de Grok con la foto de Elías adjunta. Al editar: puntas recortadas, pausas >0,3 s cortadas a 0,2 s y ×1,2 → ~3,9 palabras/s. La voz del VSL pasa a ser la de Grok; las placas van encima con el mismo timeline (anclas por frase).
- Scripts: `.taller/vsl/grok/cortar.py`, `procesar.py`; montaje en `.taller/vsl/plan_grok/` (copias de whisper_master, timeline_fr, subs_fr, render_fr).
- Grok deja ~2 generaciones a la vez: ~2 min por clip → ~2 h 30 por idioma.
- Lo de HeyGen (parte 1 en Avatar 6) queda descartado.

## 12/12/2026 (tarde) — VSL EN terminado
- Grok se quedó sin créditos en el clip 58 de 80 (se renuevan el 19/12). Santiago: «hacé lo que falta con HeyGen y unilo».
- Final (tramos 58-79) en HeyGen web (cuenta ebooks), Avatar 6 Estándar 720p, con la **voz de Grok clonada** en HeyGen («Elias EN Grok», muestra de 150 s de los clips).
- HeyGen frenó por moderación el cierre tal cual (2 veces). Santiago: «decí algo distinto para que no lo bloqueen». Se sacaron las promesas con plazo (7/30/90 días, «tu vida cambia por completo»), la urgencia falsa («mañana puede no haber lugar»), el ancla de «no te cobro 150 / 50» y «vi tu deuda». Precio, regalos y garantía quedan. Pasó la moderación (79 créditos).
- Bug del runner de Grok: al mandar el clip siguiente a veces anotaba el chat del anterior → dos números con el mismo video. Arreglo: exigir chat id nuevo y bajar sólo chats con un único video.
- Deriva de sincronía: concatenar segmentos con atempo/setpts deja el audio ~4 s más largo en 13 min. `grok/alinear.py` recorta/rellena el audio de cada segmento al largo exacto de su video.
- Resultado: `ingles/vsl/VSL-PAST-LIVES.mp4`, 13:04. Oferta a los **567 s**; quiz EN reconstruido con ese segundo.
- HU: voz completa (v15+ con 3.8 Flash Lite, tono bajado ×0,945; cierre suavizado igual que el EN). Falta avatar HeyGen y montaje.

## 12/12/2026 — Tienda EN
- Santiago pasó el embed de Panda del VSL EN (`105c2714…`, en `ingles/vsl/embed-panda.txt`) y pidió «dejalo todo completo en la tienda».
- Ebooks EN hechos con el molde FR (`ingles/.taller/producto/build_en.py`): Map of Past Lives (26 p.), Gift 2 The Map of Karmic Bonds (10 p.), Gift 3 The Calendar of Your Most Powerful Days 2027 (12 p.), con tapas. Ejemplo: Linda; testimonio Gift 2: Margaret.
- **Tienda `past-lives-map.impultienda.ar`**, nombre «Past Lives (Vidas Pasadas)», idioma English, creada a mano (Omitir → HTML propio). Quiz pegado (embed + oferta 567 s) y verificado en vivo.
- Ebooks: principal «Karmic Debt Settlement Ritual + Map of Past Lives» 17,90 (tachado 247) + bonos Gift 2 (37) y Gift 3 (27), con PDF y tapa, todos «Listo». En el precio de Impul va coma decimal (17,90; con punto queda 1790).
- ⚠️ Pendiente de Santiago: moneda USD (hoy sale AR$), pagos y pixel. Falta el **Gift 1** (audio The Relief of the First Night en inglés): no existe todavía.

## 12/12/2026 (noche) — VSL HU terminado
- Voz: AI Studio web, Orus; v00–v14 en Gemini 3.8 Flash TTS, el resto en **3.8 Flash Lite TTS** (la cuota del 3.8 se agotó), con corrección de tono ×0,945 para igualar el timbre. Master 780,48 s.
- Avatar: HeyGen web (cuenta ebooks), «VA FR Elias Varela VSL», Avatar 6 Estándar 720p, 2 partes (3:55 + 3:42, 79 + 74 créditos). Pasaron moderación con el cierre suavizado (sin «si cerrás este video…», sin anclas de deuda).
- Truco: la concatenación de `avatar_armar.py` dejaba timestamps estirados (798 s para 19 512 cuadros) → re-sellar con `setpts=N/25/TB -r 25` antes de renderizar.
- Final: `hungaro/vsl/VSL-ELOZO-ELETEK.mp4`, 13:00, 720x1280. Oferta («hadd mondjam el, mi lesz benne leírva») en 555 s → quiz HU reconstruido con `build_idioma.py hu - 555`, falta el embed de Panda.

## 12/12/2026 (noche) — Tienda HU
- Embed Panda HU `6c8e0123…` (en `hungaro/vsl/embed-panda.txt`); quiz reconstruido con `build_idioma.py hu <iframe> 555`.
- **Tienda `elozo-eletek-terkep.impultienda.ar`**, «Előző Életek (Vidas Pasadas)», idioma Magyar, creada a mano. Quiz pegado y verificado en vivo.
- Ebooks HU (`hungaro/.taller/producto/build_hu.py`, molde del EN, autor Varga Gábor): principal «Karmikus adósságrendező rituálé + Előző Életeid Térképe» 5 990 (tachado 97 900) + bonos A Karmikus Kötelékek Térképe (14 900) y A Legerősebb Napjaid Naptára 2027 (10 900), todos «Listo».
- ⚠️ Pendiente de Santiago: moneda HUF, pagos y pixel. Falta el regalo 1 (audio) igual que en EN. Ojo: el quiz nombra el producto «A Korábbi Életeid Térképe» y el ebook «Előző Életeid Térképe».

## 12/12/2026 (noche) — Pospagos EN y HU + precios HU en dólares
- **Pospagos (molde AR, estructura TSL):** 4 upsells de texto + 4 downsells con ruleta al 50 % en `past-lives-map` y `elozo-eletek-terkep`. Funnel «Disparar siempre» en las dos, DS1→UP2, DS2→UP3, DS3→UP4 en las dos ramas, ambos **ACTIVOS**. Páginas: `OUTPUTS/scripts-vsl/tsl_textos_vp2.py` + `tsl_vp2.py` (UP) y `pp_vp_ds_en_hu.py` (DS) → `{ingles,hungaro}/pospagos/paginas/`. PDFs: `pp_vp_pdfs_en/hu.py`, tapas `pp_vp_tapas_en/hu.py`.
- **Productos EN:** Master Salim's Notebook 24,90 (49,80) · Your Family's Account 34,90 (69,80) · The Lineage Cut 17,90 (35,80) · Elías, Every Day 15,90 (31,80).
- **⚠️ Corrección de Santiago (12/12):** las tiendas están en **Multidivisa con base US$**: el precio se carga **en dólares** y el comprador ve la conversión a su moneda. Yo había cargado 5990 «Ft» y el checkout cobraba **US$ 5,990**. Convertido a 340,58 Ft/US$ (open.er-api, 12/12) y redondeado a ,90: principal **17,90** (tachado 287,90), bonos 43,90 y 31,90, upsells **24,90 / 34,90 / 17,90 / 14,90** (tachados 49,80 / 69,80 / 35,80 / 29,80). El tachado de las páginas UP también pasó a US$.
- `{price}` de Impul sale con coma («US$ 24,90») también en inglés: el tachado escrito a mano va igual, con coma.
- Pendiente: **Retrato del Amor HU (`a-szerelem-portreja`) tiene el mismo error** (US$ 5,990), y el tachado de sus páginas UP está en Ft. El quiz HU dice 5990 Ft; con US$ 17,90 el comprador ve ≈ 6100 Ft.
