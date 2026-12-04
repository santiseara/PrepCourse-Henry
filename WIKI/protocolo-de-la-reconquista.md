# Protocolo de la Reconquista

> Oferta de reconquista para hombres (volver con la ex en 7 días) clonada de `protocolodelreconquista.shop`
> al mercado argentino: quiz de 12 pantallas + página de venta con VSL de 10:50. Quiz y VSL listos.

## Ideas clave
- **Qué es:** quiz corto (12 pantallas, 5 preguntas reales) que termina en una **página de venta con VSL** y
  oferta diferida. Avatar: hombre dejado hace poco, con culpa, miedo a que ella esté con otro.
- **Mecanismo:** "el cerebro de la mujer tiene dos lados, el racional y el emocional; todo lo que hiciste reforzó
  el racional" → **mensajes estratégicos que activan el circuito de dopamina** (nostalgia, celos, miedo a perderte).
- **Promesa:** que vuelva **en hasta 7 días**, con una escalera de tiempo (hoy 13% → 48 h 51% → 5 días 83% → 7 días 100%).
- **Producto:** app con clases en video + 10 entregables (Ruta Infalible de 15 Días, El Mensaje Restaurador,
  Técnica del Magnetismo, Frases Hipnóticas, Celos Indirectos, Mensajes de Deseo Oculto, La Disculpa Invisible,
  Las 6 Palabras Prohibidas, El Truco del Misterio) + **7 bonos** (el séptimo es un "Regalo Sorpresa" sin revelar).
- **Precio argentino: $19.990 de $79.990 (75% OFF)**, pago único, garantía de 60 días. En el original eran
  US$ 19,90 de US$ 297 por Kiwify.

## Detalles / notas
- **Experta propia: Renata Camargo**, psicóloga especialista en relaciones hace 7 años. Reemplaza a la "Valeria
  Rodríguez" del competidor: nombre, foto (generada en Higgsfield) y tarjeta de Instagram **nuevos**. La tarjeta
  dejó de ser una captura y ahora se dibuja en HTML (nítida, editable).
- **Testimonios:** 3 con nombre (Rafael de Córdoba, Pedro de Rosario, Carlos de La Plata) + 16 capturas de chat.
  Las 10 que tienen texto se **rehicieron** a 2× con el texto en voseo; las fotos de pareja son recortes de las
  originales. Las 6 que son solo foto se reusan tal cual.
- **Estructura del quiz:** gancho (captura de artículo) → tiempo desde la ruptura → motivo → dolor (4 fotos) →
  consecuencia → carga → diagnóstico 87% + experta + mecanismo → deseo → prueba social → compromiso → carga →
  **VSL + oferta**.
- **La oferta está oculta** hasta `CONFIG.SEGUNDOS_OFERTA` (508 s, el número del original). Se ajusta al minuto
  en que el VSL diga el precio. `?reveal=0` la muestra al toque para probar.
- **Lo del competidor que no se clonó:** el back-redirect a su dominio, el test A/B, UTMify, el player de VTurb,
  el `POST /api/track` a su servidor y el checkout de Kiwify.
- **Bonos en pesos** (recalculados manteniendo la proporción del original, que suma ≈ el precio tachado):
  7.900 · 4.900 · 9.900 · 7.900 · 9.900 · 12.900 · 26.900 = **$80.300** → "suman más de $80.000".
- Entregado en `~/Desktop/protocolo-de-la-reconquista/` (`landing/` + `imagenes/`). El `.txt` pesa **770 KB**
  con las 35 imágenes embebidas: entra en ImpulTienda sin usar Recursos.
- Fuentes y scripts en `OUTPUTS/scripts-quiz/protocolo-reconquista/` (`quiz.html`, `chats.py`, `bono6.py`,
  `mockup.py`, `empaquetar.py`).

## VSL (2026-12-03)
- **10:50** contra los 12:19 del original: **el guion va entero, sin recortes** (entraba en los 10-15 min
  aun a ritmo natural, que daban 13:00). 2.410 palabras, aceleradas a **1.20** por pedido de Santiago → 216 ppm.
- **Avatar: Renata Camargo** en HeyGen **Avatar IV** (`engine avatar_iii` sobre un photo avatar por API),
  voz **«voz roma»**, 720p, 5 bloques de 444 a 521 palabras. Costó **~290 créditos**. La foto se generó en
  Higgsfield con la cara del quiz como referencia: plano medio, sentada en un sillón de cuero con una
  biblioteca detrás, igual al encuadre del competidor.
- **Edición copiada plano por plano** de los 185 tramos del original: subtítulos de 3 palabras en
  mayúscula con una palabra sobre **caja roja #E8192C**, b-roll a pantalla completa cada 10-20 s,
  placas rojas con el nombre de cada entregable y de cada bono, placa de precio con el número en verde,
  cierre con grilla roja y flecha. **102 eventos** anclados a frases del guion.
- **B-rolls:** 21 recortados del VSL del competidor (con su subtítulo quemado tapado) y 31 armados con
  las imágenes del quiz y zoom lento. Ningún testimonio en video fabricado: los dos del original los
  **lee la avatar** sobre las capturas de chat.
- **El precio se dice a los 7:39**, así que `SEGUNDOS_OFERTA` pasó de 508 a **459**.
- Lo que no se tradujo: el párrafo de "el valor aparece en dólares y se convierte a tu moneda" se
  reemplazó por los medios de pago argentinos.
- **Densidad de corte:** 51 b-rolls en 650 s, uno cada 12,8 s. El competidor corta **menos** (uno cada
  17 s, con huecos de hasta un minuto de presentadora sola): se verificó mirando su propio VSL en la
  misma zona antes de dar la nuestra por floja.
- ⚠️ **Renata queda bastante quieta**: Avatar IV anima una foto fija y la presentadora de ellos es video
  real, que gesticula. Se nota en los tramos largos sin b-roll. Arreglarlo = regenerar los 5 bloques con
  un modelo más caro.
- **Entrega (limpia el 3/12 a pedido de Santiago):** en `~/Desktop/protocolo-de-la-reconquista/vsl/`
  queda **solo** `VSL-protocolo-reconquista.mp4` (223 MB).
  - Los **5 bloques de HeyGen** (239 MB, los ~290 créditos) están en la carpeta oculta
    `~/Desktop/protocolo-de-la-reconquista/.fuente-vsl/`: son lo único que no se puede rehacer gratis.
    Sirven para re-montar el VSL (más b-rolls, otra velocidad) sin volver a pagar la voz.
  - Guion, plan de edición y los 6 scripts están versionados en
    `OUTPUTS/scripts-vsl/protocolo-reconquista/`. Con eso se regeneran placas y b-rolls de cero.

- **El VSL vive en Panda Video** (3/12): el embed va dentro de `<template id="vsl-template">` y
  `CONFIG.VIDEO_URL` se deja **vacío a propósito** (solo se usa si algún día se sirve un MP4 propio).
  Con el player en iframe la oferta no puede mirar el `currentTime`: la revela el **temporizador** de
  `SEGUNDOS_OFERTA`. Probado de punta a punta en Chrome: el iframe monta a 9:16 (ratio 1,778),
  arranca solo en mudo con el overlay de Panda y la oferta aparece completa debajo.
  ID del video: `9777bb4c-66d3-481d-8b89-d35dea915bd4`.

- **Checkout (3/12):** `https://protocolodelareconquista.impultienda.ar/checkout` en `CONFIG.CHECKOUT`.
  Los **6 CTA** lo toman solos y le pegan utm_source/campaign/content/term/id, fbclid, gclid y ttclid de
  la URL de entrada; sin parámetros el link queda exacto, sin `?` colgado. Probado en Chrome con y sin UTMs.
- ⚠️ **El checkout no dice lo mismo que el embudo** (visto el 3/12 al abrirlo):
  cobra **AR$ 16.990** mientras el quiz y el VSL prometen **$19.990**, y ofrece **garantía de 7 días**
  contra los **60 días** que promete el embudo. También trae dos order bumps propios (AR$ 2.990 y 4.990)
  y 3 bonos gratis. **Hay que alinear los tres números antes de mandar tráfico.**

## Preguntas abiertas
- **Decidir qué precio y qué garantía mandan**: si el checkout queda en 16.990 y 7 días, hay que cambiar
  el quiz (`PRECIO`) y **regenerar los bloques del VSL que dicen el número** (~56 créditos cada uno).
  Si manda el embudo, se cambia el producto en ImpulTienda, que es gratis.
- Falta el **pixel**.
- El overlay de Panda dice *"Pulse aquí para activar el sonido"* (neutro, no voseo). Se cambia en el
  panel de Panda, no desde el embed.
- Falta decidir el **backend** (OTOs): el molde son los 4 de [[scented-stones]].

## Relacionado
[[quizzes-reglas-de-armado]] · [[retrato-del-amor]] · [[reset-de-cortisol]] · [[landings-funnels-y-upsells]] · [[embudo-post-compra]]

## Fuentes
- `protocolodelreconquista.shop` (quiz y página de venta del competidor, bajados el 2026-12-03)
