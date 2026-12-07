# Vidas Pasadas (quiz)

> Clon argentino del quiz de vida pasada de Astranumerica (`quiz.astranumerica.com/vidas-passadas`, Brasil, 1.541 anuncios activos). Mismo embudo de 9 pasos, copy propio en voseo, precio AR$ 16.999, cierre con VSL.

## Ideas clave
- **El embudo es cortísimo y eso es el producto.** 9 pantallas, "menos de 2 minutos": género → mes → día → década → año → estado civil → área trabada → el patrón → nombre → carga → resultado. No hay placas intermedias y no hay que agregarlas: el gancho es la velocidad.
- **La mecánica que vende es el tercer número.** De la fecha salen dos números a la vista (camino de vida y número del día) y un tercero con candado y blur ("tu número kármico"). Se calcula igual que los otros, pero solo se revela pagando. Es el mismo truco de los candados con blur de [[circulo-astral]], aplicado a un dato numérico en vez de a un párrafo.
- **La fecha se pide en cuatro pantallas, no en una.** Mes → día → década → año. Cuatro clics en vez de un selector: cuadruplica el compromiso y no cuesta nada.
- **Ellos cierran con VSL de VTurb y el precio aparece recién en el checkout.** Eso contradice la regla del 5/12 (ver más abajo). El nuestro cierra con VSL igual, pero la oferta con precio se destapa debajo del video.

## Detalles / notas
- **Paleta medida del original:** fondo `linear-gradient(#1A0A2E, #2D1B4E)`, tarjetas `#06060D`, violeta `#8B5CF6`, texto mutado `#9A93A8`, tipografía Poppins. En el nuestro la base es la misma pero con **Fraunces + Inter** (regla de la casa) y dorado `#E9C476` como acento, que ellos no usan.
- **Dónde se les ve mal** (Santiago: *"el de ellos algunas partes se ven medio mal"*), y qué se hizo en el nuestro:
  1. Las 12 píldoras **blancas** del mes sobre fondo oscuro: chillan. → tarjetas oscuras con borde violeta, **agrupadas por estación** con etiqueta.
  2. La grilla de días son tiles grises con la última fila huérfana. → grilla de 7 prolija, mismo tamaño de celda, y subtítulo con el mes elegido.
  3. El emoji va **pegado** al texto en las listas (`💰Dinero`). → chip de 40 px + gap de 13 px + marca circular a la derecha.
  4. Media pantalla vacía debajo de las opciones. → "Paso N de 8" y pie compacto.
  5. Aro de carga pelado al 65 %. → anillo con degradé, porcentaje real y lista de 4 ítems que se van tildando.
- **El pie legal de ellos no se clona:** la página lleva aviso de copyright propio de "Vidana Astranumerica" (INPI/Biblioteca Nacional) y datos de otra empresa real. El nuestro lleva marca propia y el descargo de entretenimiento.
- **Aritmética del precio:** ~~tachado $49.990 (66 % OFF)~~ → desde el 2026-12-07 el tachado es el **stack del VSL, $374.700** (270.000 + 29.900 + 44.900 + 29.900). Ahorro $357.701 = **95 % OFF**. Cuotas: 3 × $5.666.
- **El retrato de vida pasada es regalo visual**, borroneado y con candado, "normalmente $33.998 · hoy GRATIS" (precio × 2, regla del 5/12). Las dos fotos salieron del banco de [[circulo-astral]]: cero créditos.
- **Peso: 105 KB** con las 3 imágenes embebidas. Muy por debajo del tope de 800 KB de ImpulTienda.
- Verificado: 11 pantallas, 0 desbordes a 390 px, 0 imágenes rotas, 0 errores de consola, los dos géneros, y los CTAs resueltos a `/checkout`.

## Preguntas abiertas
- El **VSL está terminado** ([[vidas-pasadas-vsl]]) y la oferta del quiz ya está alineada a él (2026-12-07: Ritual de Saldo Kármico, stack $374.700 → $16.999, garantía de 30 días, `SEGUNDOS_OFERTA = 570` con el VSL v2 de 10:58). Falta subirlo a Panda/VTurb y pegar el `<iframe>` en el `<template id="vsl-template">`.
- Falta decidir la **tienda de ImpulTienda** (el checkout va relativo, así que funciona apenas se pegue).
- Falta el **backend**: los 4 OTOs se clonan del molde de Scented Stones.

## Relacionado
[[circulo-astral]] · [[quizzes-reglas-de-armado]] · [[caza-de-ofertas]] · [[quiz-funnel]]

## Fuentes
- `quiz.astranumerica.com/vidas-passadas` recorrido entero el 06/12/2026
- OUTPUTS/2026-12-06-quiz-vidas-pasadas-ar.html
