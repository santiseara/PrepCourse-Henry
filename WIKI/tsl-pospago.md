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

## Preguntas abiertas
- ¿Pasa también a los downsells y a las otras ofertas (Vidas Pasadas, Retrato EN/HU/FR)? Por ahora sólo Retrato AR.

## Relacionado
[[embudo-vsl-post-pago]] · [[retrato-del-amor]] · [[quizzes-reglas-de-armado]]

## Fuentes
- `OUTPUTS/moldes/tsl-pospago-ejemplo.html` (Santiago, 12/12/2026)
