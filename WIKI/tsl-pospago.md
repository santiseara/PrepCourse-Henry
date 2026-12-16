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

## Precios fijos de pospagos internacionales (regla, 16/12/2026)
- **Santiago:** todas las tiendas internacionales (todas menos las dos argentinas) van con **4 upsells** y estos precios, **siempre en US$** («por más que sea una tienda con otra moneda, porque después al cliente se le convierte automáticamente»):

  | N.º | Upsell | Tachado | Downsell | `$ Off` en Impul | La ruleta canta |
  |---|---|---|---|---|---|
  | 1 | 59,90 | 119,80 | 35,90 | 24 | 40 % |
  | 2 | 39,90 | 79,80 | 23,90 | 16 | 40 % |
  | 3 | 20,90 | 41,80 | 14,90 | 6 | 28 % |
  | 4 | 59,90 | 119,80 | 29,90 | 30 | 50 % |

- El tachado es el doble del precio (criterio de siempre; la tabla de Santiago no lo trae) y va escrito a mano en la línea legal de cada UP.
- El número va por **posición en el embudo** (UpSell 1-4), no por producto.
- La ruleta se cambia en 3 lugares: gajo de `WIN`, `GANA` y `MAX` (el mayor gajo).
- **Aplicado el 16/12** en 12 tiendas, releído y OK: VP PL, NL, HU y FR; Retrato EN, HU, FR, IT, PL y NL; Emergency EN y Médecine FR.
- **4.º upsell nuevo** en Retrato FR, IT, PL y NL: *El Corte de Linaje* (como en EN y HU). Textos y armador: `OUTPUTS/scripts-vsl/up4_retrato_1612.js` (arma UP4/DS4 sobre UP3/DS3 en vivo, y saca «es la última pantalla» del UP3).
- **Sin embudo:** Psoas Release, Akai Ito y CertiObra LATAM. Decisión de Santiago (16/12): **se quedan sin upsells**. El precio principal de Médecine FR tampoco se toca.
- **Agregar un 4.º upsell:** en el árbol, «Copiar de una oferta existente» → UpSell 3 (la copia queda en vivo al instante: cambiarle producto y HTML enseguida); después DownSell 3 en la rama de rechazo, `$ Off` 30, y DS3 → UP4 en las dos ramas. Cada conexión se guarda sola y recarga el árbol.
- La cola de ebooks de Impul puede marcar 2 h; el producto se crea primero y la oferta recién con el PDF «Listo».
- 🐞 **Precio por código:** el campo de Impul es `type=number`: por JavaScript va con **punto** (59.90); con coma queda vacío y se guarda sin precio. A mano, con coma.
- 🐞 **Tiendas holandesas** (`vorige-levens`, `liefdesportret`): los downsells no estaban conectados al upsell siguiente. Conectados el 16/12. Al duplicar una tienda, contar los «↗ Salto a esta oferta»: 6 con 4 upsells, 4 con 3.

## Downsell: 50 % (regla del 12/12; desde el 16/12 sólo vale para las tiendas argentinas)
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
