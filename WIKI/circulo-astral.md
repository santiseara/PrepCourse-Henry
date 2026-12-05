# Círculo Astral (quiz de alma gemela)

> Quiz funnel de tarot que corre **solo en Argentina** (`circuloastral.online/comenzar/`, checkout en `circulo-astral.impultienda.ar`) y que clonamos al **mercado LATAM** en español neutro el 2026-12-02. 17 pantallas, mini lectura personalizada y un low ticket de AR$ 17.990. (fuente: su HTML, leído el 2026-12-02)

## Ficha del original
| Campo | Valor |
|---|---|
| Mercado | 🇦🇷 Argentina (voseo) |
| Precio | AR$ 17.990 · valor tachado AR$ 49.950 · pago único con Mercado Pago |
| Persona | **Aldana Rivas**, "vidente de Círculo Astral" |
| Producto | **Lectura Completa de Alma Gemela** escrita con las respuestas del quiz, se abre en "tu Mapa" 8 h después |
| Regalos | 4: *El Mapa del Alma Gemela* (libro), *21 días de sincronicidad*, *El Diccionario de las Señales* y una meditación en audio |
| Promesa | Las **iniciales** de tu alma gemela, cómo es, cuándo y dónde se cruzan, y el bloqueo que lo frena |
| Link | https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&q=%22circuloastral.online%22&search_type=keyword_unordered&media_type=all |

## 🧠 Cómo está hecho el embudo
- **17 pantallas**: abanico de 10 cartas (barajado de verdad en cada entrada) → género → quién te interesa → signo → **situación** (la que define todo) → placa de pausa → qué querés manifestar (multi) → qué te desgasta → emoción → señales → qué probaste → carrusel + objeción → tu pregunta #1 → urgencia → "¿querés saber la verdad?" → **pantalla de carga con 3 popups** → **la mini lectura** → CTA al checkout.
- **El mecanismo es la bifurcación por arquetipo.** La pantalla 5 asigna `SB` (ex), `IS` (vínculo confuso), `SD` (sin pareja), `IR` (en pareja) u `Other`, y **ocho pantallas cambian de texto** según eso: la placa de pausa, las opciones de manifestación, la frustración, las emociones, la pregunta #1, la tarea 3 de la carga y el cuerpo entero de la lectura final.
- **La lectura final son dos bloques cosidos:** el de **la carta** que eligió (10 textos distintos) + el de **su situación** (5 textos), con `[Nombre]`, `[Signo]`, `[Rasgo]` y los pronombres (`[el]/[su]/[sus]`) resueltos según a quién le interesa. Por eso "no hay dos iguales" es verdad y no promesa vacía.
- **Corta justo antes de la respuesta.** La mini lectura diagnostica y lista con viñetas lo que *sí* está en la Lectura Completa (las iniciales, las fechas, el bloqueo). El clásico open loop del nicho psíquico.
- **Los 3 popups de la pantalla de carga** ("¿te sentís espiritual?", "¿creés en el amor a primera vista?", "¿te gustaría conocer a tu alma gemela?") son micro compromisos mientras el anillo llega al 100 %.
- **Sin urgencia falsa:** no hay contador, ni cupos, ni notificaciones de prueba social. Es la excepción al patrón del nicho.

## 🎨 El diseño (lo que hay que copiar)
- **Sistema de temas propio:** `index.html` es neutro y la piel la pone `temas/<tema>.css` sobre `html[data-tema]`, que gana por especificidad a las clases de Tailwind. El que corre es **`lana`**: azul medianoche `#050A17` con campo de estrellas en `radial-gradient`, filete champán `#EFCBA9`, títulos en **Playfair Display**, lectura en **Lora**, UI en **DM Sans**, botón en píldora oro rosa y cartas azul noche con un emblema en el dorso.
- Debajo del tema, el documento está escrito con el violeta `#8800A3` y Tailwind: **el tema lo reasigna todo por variable**. Si se cambia `data-tema`, cambia la piel entera sin tocar una línea del quiz.
- **Animaciones:** el abanico entra carta por carta con `cubic-bezier(.34,1.56,.64,1)` y 30 ms de desfase; la carta elegida hace `rotateY(180deg)` en 3D y después crece a `scale(1.6)` 2,5 s antes de avanzar; anillo de carga SVG por `stroke-dashoffset`; lista de tareas que se va tildando con un `pulse`; carrusel que pasa solo cada 2 s y se frena 4 s si lo tocan.
- 🐞 **En su página las dos animaciones de Tailwind están rotas:** las clases dicen `anímate-pulse` y `anímate-bounce` (con tilde). Se la metió su propio script de traducción al castellano. Nosotros las escribimos bien, así que el CTA late y la flecha rebota.

## 🇦🇷→🌎 Lo que cambió en nuestro clon (2026-12-02)
- **Acento:** voseo → español neutro, verificado contando formas sobre el texto renderizado, no leyendo. Los dos diccionarios largos (10 cartas + 5 situaciones) se reescribieron enteros; el resto salió con 40 pares de reemplazo con `assert`.
- **Marca:** se mantiene **Círculo Astral** (decisión suya), así que el logo y el emblema se reusan tal cual.
- **Vidente: Selene Vargas** (antes Aldana Rivas).
- **Precio: US$ 12**, con el multiplicador del original (×2,78): valor total US$ 33, regalos US$ 21 (9 / 5 / 4 / 3).
- **Medios de pago:** Mercado Pago es solo Argentina → "tarjeta de crédito, débito o el medio de pago de tu país".
- **Lo que no se copia:** su Utmify (UTMs y pixel ofuscados), su player de vturb/ConverteAI, su `window.__RUNTIME__` de Railway y su checkout.
- **Lo que se agrega:** `CONFIG` arriba de todo (CHECKOUT relativo, PIXEL_ID, PRECHECKOUT, PRECIO, LECTORA), pixel de Meta opcional con `AddToCart` + `InitiateCheckout`, y el **arrastre de UTMs y `fbclid`** al checkout, que su versión no hace.
- **Checkout (puesto el 2/12):** `https://circuloastral.impultienda.ar/checkout` — subdominio **sin guion**, verificado con UA de navegador (200, 0 redirecciones) y probado sobre copia instrumentada: los 4 CTAs salen con el host completo y los 6 parámetros.
- **La página de venta (pantalla 18) viene incluida y apagada** (`PRECHECKOUT:false`), igual que en el original. Con `true` la mini lectura lleva a la oferta completa y recién ahí al checkout. Le falta la foto de la vidente (`CONFIG.FOTO_LECTORA`).

## 📉 Registro 2026-12-05 · 26 inicios de checkout y 0 ventas

Primeros días en LATAM: **61 landing → 26 checkout (42,62 %) → 0 compras**. Con el KPI de la casa
(25-30 % de cierre) deberían haber salido 6-8 ventas; 0 de 26 tiene una probabilidad de **0,056 %**.
No es "convirtió poco", está roto. Verificado hoy sobre el HTML servido del checkout:

- **El único medio de pago es ImpulPay (Whop) con tarjeta, cobrando en dólares.** `stripe-enabled=false`,
  `paypal-enabled=false`, `dlocal-card-enabled=false` (y su SDK en `checkout-sbx`, sandbox),
  `mp-marketplace-enabled=false`. En LATAM eso exige una tarjeta habilitada para compras
  internacionales: el débito local, que es con lo que paga la mayoría, rebota. Ni PIX, ni OXXO/SPEI,
  ni PSE/Nequi, ni MP local, ni cuotas.
- **El 42,62 % de landing → checkout no es una buena métrica: son inicios falsos.** Con
  `PRECHECKOUT:false` la mini lectura salta directo al pago, así que **el precio aparece recién adentro
  del checkout, y en dólares**.
- **El checkout sigue siendo argentino:** teléfono con **+54 y bandera argentina fijos** y voseo en el
  copy de pago ("o pagá con tarjeta"), adentro de un embudo escrito en neutro.
- Lo que **sí** está bien: el checkout carga y el formulario de tarjeta aparece, hay Google Pay, el
  pixel `2953542721694953` está en el quiz y en el checkout con `InitiateCheckout` y `Purchase`, y los
  CTAs salen al checkout correcto (el `__RUNTIME__` con guion que quedó en el HTML **no se usa**).
- ⚠️ **La tienda vieja `circulo-astral.impultienda.ar` sigue viva**, con Aldana y AR$ 11.990 por
  Mercado Pago. Ningún ad ni link viejo puede estar apuntando ahí.

Análisis completo y los arreglos por orden de plata: `OUTPUTS/2026-12-05-circulo-astral-26-checkouts-cero-ventas.md`.

## 🥊 El competidor que sí vende: Entre Almas (5/12/2026)

`entrealmas.online` corre **la misma oferta en la misma plataforma** (Impultienda) y a **US$ 14.99**,
un 25 % más caro que nosotros.

- **Cobra con el mismo stack que nosotros:** ImpulPay (Whop) en USD, con Stripe, PayPal, dLocal y
  Mercado Pago en `false`. **Esto descarta la pasarela como causa de nuestro 0 %.**
- **La diferencia está entera en la última pantalla:** la suya no salta al checkout, vende. Chips,
  4 candados con texto borroso, **el retrato del alma gemela gratis** (valor = precio × 2, agregado
  el 30/11), la videollamada con la vidente sembrada antes de pagar, el precio con ancla ×4, barra de
  confianza, prueba social, barra fija y popup de salida. Radiografía completa en
  `OUTPUTS/2026-12-05-ultima-slide-entrealmas.md`.
- Tienen **Clarity** instalado (grabaciones y mapas de calor) y cupones por URL (`?cupon=`).

## 🆕 Quiz v2 (5/12/2026) · la última slide calcada

`OUTPUTS/2026-12-05-quiz-circulo-astral-LATAM-v2.html` (copia para subir en
`~/Desktop/circulo-astral/landing/circulo-astral-quiz-v2.txt`). **Solo cambia la pantalla 17**; las
otras 16 y el precheckout quedan intactos.

- Bloques nuevos: chips, 4 candados con blur e iniciales **A·R·S**, **retrato del alma gemela**,
  videollamada con Selene, precio **~~US$ 48~~ → US$ 12**, barra de confianza, prueba social,
  barra fija abajo y popup de salida (escritorio por `mouseout`, celular por el botón atrás).
- **Los dos retratos a lápiz van embebidos en base64** (el de hombre es el `borrado.webp` de
  [[retrato-del-amor]]; el de mujer se generó con z_image y se borroneó con ffmpeg, 0,15 créditos).
  El quiz sigue siendo **un solo archivo**: no hay que subir ninguna imagen.
- Todo sale de `CONFIG`: `PRECIO_TACHADO`, `RETRATO_VALOR`, `VIDEOLLAMADA`, `SOCIAL`, `EXIT_POPUP`,
  `CUPON_SALIDA`.
- ⚠️ **Dos promesas que hay que poder cumplir:** el **retrato** (hay que producirlo y entregarlo con
  la lectura) y la **videollamada con Selene** (`VIDEOLLAMADA:false` la saca). Y `SOCIAL` arranca
  **vacío**: el número de compradoras se pone cuando sea real, nunca inventado.

## Preguntas abiertas
- ¿Vamos con la página de venta prendida o con el salto directo al checkout, como él? (el 5/12 el salto directo quedó señalado como uno de los sospechosos)
- ¿Cómo terminaron los 26 checkouts del panel: rechazados o abandonados? Es lo que parte el diagnóstico en dos.
- Los 4 regalos hay que producirlos (PDF + un audio).

## Relacionado
[[quizzes-reglas-de-armado]] · [[tarot-2-dias]] · [[internacionalizacion]] · [[embudo-post-compra]]

## Fuentes
- https://circuloastral.online/comenzar/ (HTML, tw.css, temas/base.css, temas/lana.css, iconos.js, logo.png, temas/emblema.png)
- OUTPUTS/2026-12-02-quiz-circulo-astral-LATAM.html · OUTPUTS/scripts-quiz/build_circulo_astral_latam.py
