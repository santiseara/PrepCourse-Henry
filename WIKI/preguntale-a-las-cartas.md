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

## Preguntas abiertas
- Precio del pospago: propuesto **$8.990**, a confirmar por Santiago.
- Falta la **app de entrega**. Tiene que cumplir lo que promete la oferta: tirada de 10 cartas por pregunta, respuesta escrita con el nombre, consejo de la semana y compatibilidad de signos, para las 6 preguntas. Base: la app de [[carta-canalizada]].
- Falta tienda, los demás pospagos, downsells y anuncios.

## Relacionado
[[carta-canalizada]] · [[lectura-alma-gemela]] · [[tsl-pospago]] · [[quizzes-reglas-de-armado]] · [[app-de-entrega-area-impul]]

## Fuentes
- `astrolog.live/fr/verite-sur-la-relation` y sus versiones IT, PL, HU y CZ (29/12/2026). RAW: nada procesado.
