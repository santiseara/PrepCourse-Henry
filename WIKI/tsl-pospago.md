# TSL de pospago (estructura ganadora)

> Desde el 12/12/2026 los pospagos (upsells) se hacen como **TSL**: página de texto, **sin VSL**, con el precio sólo abajo de todo, en la línea legal. Molde original: `OUTPUTS/moldes/tsl-pospago-ejemplo.html` (fuente: Santiago, `upsell-ejemplo.html`, 12/12/2026).

## Ideas clave
- **Sin video.** Todo el argumento va en texto corto. El VSL de los pospagos se reemplaza.
- **El precio NO va en el botón ni arriba.** Aparece una sola vez, en la línea legal chiquita del final: *«Precio: {price}. Pago único. Al tocar el botón aceptás…»*.
- **Dos botones «Sí»** iguales (a mitad de página y en el cierre), grandes, con el nombre del producto y sin precio. **Un solo «No, gracias»**, chico y subrayado, abajo de todo, pero siempre visible.
- Todo se siente como **la continuación de la compra**, no como otra venta: «guardando tu…», «falta una sola cosa».

## Estructura (en orden)
1. **Pantalla de carga** (1,7 s): ruedita + «Guardando tu retrato…». Conecta con lo que acaba de pagar.
2. **Relato**: 3 líneas cortas que aparecen una por una (≈0,65 s entre cada una). Línea 1: lo que ya tiene. Línea 2: «Pero falta una sola cosa». Línea 3: qué es, con la palabra clave resaltada.
3. **Titular**: flechita ↓, eyebrow naranja/dorado «Esperá · todavía no cierres», H1 *«Si te llevás algo más, que sea esto.»* y una bajada de una línea.
4. **Tarjeta bloqueada**: ícono + nombre del producto, una **línea de tiempo de 3 puntos** (hoy → el momento clave → el resultado) y 2-3 **datos clave borrosos** (`filter: blur(5px)`) + «🔒 Se desbloquea al agregarlo». Debajo, un **texto que se escribe solo** (3 frases que se tipean y se borran, la última «Solo falta agregarlo.»).
5. **Argumento**: 2 párrafos. Qué pasa si no lo tiene, y por qué va aparte (en negrita).
6. **Primer botón «Sí»**.
7. **Qué incluye**: tarjeta con 3-4 ítems (título + una línea) y un remate gris.
8. **Cita** en recuadro: dos frases que contrastan (hacerlo bien una vez vs. improvisar siempre).
9. **Cierre**: *«Si te quedás con una sola cosa extra, que sea <resaltado>…</resaltado>»* + **segundo botón «Sí»**.
10. **P. D.**: con borde de color a la izquierda: se suma en el mismo acceso, sin volver a poner la tarjeta (y la urgencia, si la hay).
11. **Legal con el precio** + **«No, gracias»**.

## Detalles / notas
- Los elementos aparecen con *fade* al hacer scroll (IntersectionObserver). Los botones se ven siempre.
- **En Impultienda** no hace falta el bloque oculto de hilvapay del molde: cualquier elemento con `data-pp-accept` cobra y `data-pp-decline` rechaza. Tokens: `{price}`, `{compare}`, `{product-title}`, `{product-image}`. Las páginas van como fragmento (sin `<html>`), con el CSS dentro de un `#id` propio para no pisar el de Impul.
- Los downsells siguen con su ruleta (decisión de Santiago, 12/12/2026, Retrato AR).
- Aplicado primero en **Retrato del Amor AR** (12/12/2026): generador `OUTPUTS/scripts-vsl/tsl_retrato_ar.py`.
- **12/12/2026 — pasado a todas las tiendas** con los mismos productos que ya tenían: Vidas Pasadas AR, LATAM y FR; Retrato EN, HU y FR; Emergency EN (27 upsells). Textos en `OUTPUTS/scripts-vsl/tsl_textos.py`, armado en `tsl_pospagos_todas.py` → `tsl_todas/<tienda>/UPn.html`. Tres paletas: *bordo* (Retrato), *claro* (Vidas Pasadas y Retrato EN/HU, Urbanist) y *teal* (Emergency, Poppins).
- **Precio tachado**: sale del VSL viejo, escrito a mano en la línea legal. Ojo con la moneda: en LATAM los VSL tenían pesos ($47.980) pero la tienda cobra en US$, así que se corrigió al doble del precio en dólares. Revisar siempre que el tachado esté en la misma moneda que `{price}`.

## Downsell: siempre 50 % (regla fija)
- **Registro 12/12/2026, Santiago:** «El downsell siempre tiene que ser de 50 % de descuento. Nada más, no le pongas más.»
- En Impul: oferta → **Descuento** → `% Off` = **50** (nunca `$ Off`). Y la ruleta del HTML tiene que caer en 50: `GANA = 50` y el gajo de `WIN` dice «50 %». Si el gajo decía 52/53/55/47, se cambia el número del gajo, no el resto de la rueda.
- Corregidos ese día: Retrato FR (DS $15/$11/$7 Off → 50 %, ruedas 52 y 47 → 50) y Emergency (DS $19/$54/$15/$9 Off → 50 %, ruedas 55, 53 y 47 → 50). Las otras 5 tiendas ya estaban en 50 %.

## Polonia y lecciones del 15/12
- **Polonia (15/12/2026):** `poprzednie-wcielenie` (4+4) y `portret-milosci` (3+3). Textos en `OUTPUTS/scripts-vsl/tsl_textos_pl.py`, armado con `tsl_pl.py` (Python: en esta Mac no hay node).
- **Página de gracias:** sale en castellano por defecto, pero título, mensaje y botón se editan en el embudo → «Página de Agradecimiento» (en las dos polacas ya están traducidos). El resumen y el aviso los pone Impul.
- **Subir PDFs a Impul:** menos de 10 MB por tanda y de a uno; a veces falla sin avisar, así que recargar y mirar que diga «Listo».

## Preguntas abiertas
- Retrato AR (el modelo) tiene downsells de $15.990/$10.990/$7.990 (≈48–52 %), no exactamente 50: no se tocó porque no estaba en el pedido.
- Retrato DE (das-portrat-der-liebe) no tiene funnel de post-compra: falta armarlo.

## Relacionado
[[embudo-vsl-post-pago]] · [[retrato-del-amor]] · [[quizzes-reglas-de-armado]]

## Fuentes
- `OUTPUTS/moldes/tsl-pospago-ejemplo.html` (Santiago, 12/12/2026)
