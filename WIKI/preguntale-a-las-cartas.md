# Preguntale a las Cartas (Argentina)

> Embudo en forma de **chat con la tarotista** que termina en 2 preguntas por un solo precio (**$17.990**); la tercera es el primer pospago. Modelado de `astrolog.live` («la verdad sobre la relación»). Palabra clave: **PREGUNTALE CARTAS AR**.

## Ideas clave
- **Competidor (29/12/2026):** Astrolog.Live, en polaco, italiano, checo, húngaro, francés e indonesio. No tiene versión en español. ~350 resultados en la Biblioteca para `astrolog.live` (incluye ajenos); en los que cargaron, Polonia es el más fuerte.
- **Su oferta:** 1, 2 o 3 preguntas a precio creciente (FR 9,50 / 12 / 14 €; IT 8 / 10 / 13 €; PL 38 / 43 / 51 zł).
- **Decisión de Santiago (29/12):** un solo precio para todo, y la tercera pregunta va como pospago.
- **Cómo se resolvió:** las tarjetas cambian por **tema**, no por cantidad. Elige su pregunta en el chat, suma otra **de regalo** en la oferta, y el pospago ofrece una de las que quedaron.

## Qué está armado (29/12/2026, primera versión para que la vea)
- `~/Desktop/preguntale-a-las-cartas/landing/`: `1-VER-embudo.html` (demo, salta al pospago sin checkout), `2-VER-pospago.html`, y `para-la-tienda/` (chat con `/checkout` y pospago con `data-pp-accept`).
- Código: `OUTPUTS/scripts-quiz/preguntale-cartas-ar/` (`datos.js`, `chat.html`, `pospago.html`, `armar.py`, `recorrido.py`).
- Recorrido: pregunta (6) → nombre → situación → fecha (saca el signo) → ciudad → datos de él (opcional, compara signos) → mezcla → 1 carta abierta y 2 tapadas → regalo → oferta.
- Cartas: Rider-Waite de 1909, dominio público (Wikimedia). Una distinta por pregunta. Tarotista: Marta Ríos.
- **Distinto del original:** sin mail, sin pregunta libre, sin años de experiencia, cantidad de consultas ni reseñas (en su lugar, un ejemplo de respuesta marcado como ejemplo).

## Tienda en ImpulTienda (29/12/2026)
- **Tienda:** «🇦🇷 (PC) Preguntale a las Cartas», `preguntale-a-las-cartas.impultienda.ar`, copiada de Retrato del Amor AR. Chat como HTML propio.
- **App de entrega:** `preguntale-a-las-cartas-app.impultienda.ar`, sin login. La clienta pone nombre, signos y sus 2 preguntas; recibe 10 cartas por pregunta (la primera es la misma que se abrió en el chat), respuesta, lo que puede esperar el año que viene, consejo de la semana y compatibilidad de signos. Con `?p=tercera` abre sólo la tercera pregunta. Código: `app.html` + `lectura.js`; prueba: `prueba_app.py`.
- **Productos:** principal $17.990 (35.990) y 3 bonos con link a la app; upsells: tercera pregunta $17.990 (35.990), Asistente $23.990, 7 Señales $15.990, Corte de Linaje $16.990.
- **Checkout:** banner propio (`tapas.py`), sellos, garantía de 30 días y cabecera propia para cada pospago.
- **Embudo activo:** tercera pregunta → Asistente → 7 Señales → Corte de Linaje, cada uno con su downsell al 50 %. Demo recorrida rechazando todo.
- 🔑 En Impul, esperar a que «Guardar» o «Crear área» termine antes de cambiar de página: si no, no se guarda.

## Anuncios
- Título y descripción (29/12/2026): `OUTPUTS/2026-12-29-descripcion-ads-preguntale-a-las-cartas-AR.md`. Faltan los videos.

## Correcciones de Santiago
- **29/12/2026 — Sin pie aclaratorio.** Sacar «conversación guiada con respuestas automáticas»; lo quiere aclarar más adelante, él avisa cuándo.
- **29/12/2026 — Ejemplo de respuesta (idea del socio).** El texto del ejemplo tiene que ser **más sencillo** y el blur tiene que tapar **algo llamativo**, por ejemplo «el año que viene te puede esperar ▒▒▒», con filas tapadas como en los pospagos. Regla: título corto a la vista + dato tapado, y lo tapado tiene que existir en la app. Ahora el ejemplo usa la pregunta que eligió la clienta (`EJ` en `datos.js`).

## Preguntas abiertas
- (Resuelto 29/12) Precio de la tercera pregunta: **$17.990**, igual que el principal; lo confirmó Santiago. Downsell al 50 %: $8.995.
- De Santiago: cobro, pixel y dominio.
- Faltan los anuncios.

## Relacionado
[[carta-canalizada]] · [[lectura-alma-gemela]] · [[tsl-pospago]] · [[quizzes-reglas-de-armado]] · [[app-de-entrega-area-impul]]

## Fuentes
- `astrolog.live/fr/verite-sur-la-relation` y sus versiones IT, PL, HU y CZ (29/12/2026). RAW: nada procesado.
