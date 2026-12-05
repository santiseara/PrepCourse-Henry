# Entre Almas — la última slide, bloque por bloque (5/12/2026)

`entrealmas.online`: la misma oferta que [[circulo-astral]] (quiz de tarot de 17 pantallas, mini
lectura de alma gemela, mismo molde) corriendo en **la misma plataforma**, Impultienda. Su pantalla
final no manda al checkout: **vende**. Leído del HTML servido y recorrido en el navegador.

## 🔴 Lo que corrige el diagnóstico de esta mañana

**Su checkout cobra exactamente igual que el nuestro:** `impulpay-enabled=true` (Whop), y
`stripe-enabled`, `paypal-enabled`, `whop-enabled`, `dlocal-card-enabled` y `mp-marketplace-enabled`
todos en `false`, moneda **USD**. Con ese mismo stack venden a **US$ 14.99**, un 25 % más caro que
nosotros, en el mismo mercado.

> **El medio de pago no explica los 26 inicios de checkout con 0 ventas.** La "causa 0" que escribí
> esta mañana queda descartada para este caso. Lo que queda en pie es el otro agujero: el precio
> aparece recién dentro del checkout.

## Los 10 bloques de su pantalla final, en orden

1. **Chips de contexto** debajo de la carta: `🃏 Los Enamorados` · `♏ Escorpio` · `🔍 Buscando a tu persona`.
2. **La mini lectura** (texto de la carta + texto de la situación) y un bloque de IA: *"✦ Lo que veo
   en lo que me contaste"*.
3. **Los 4 candados**, como tarjetas con 🔒 y el texto **borroso de verdad** (no viñetas): iniciales
   (con **A · R · S** a la vista), quién es y su energía, cuándo y dónde se cruzan, el bloqueo.
4. 🎁 **EL RETRATO DEL ALMA GEMELA · "SOLO POR HOY · INCLUIDO GRATIS".** Una cara dibujada a lápiz y
   borroneada, con candado, y al lado una ficha: Género **Masculino** / Edad **3·–4·** (tapada) /
   Origen **Latino**. Cierra con *"El retrato normalmente cuesta ~~US$ 30~~ · hoy va GRATIS"*, donde
   los 30 se calculan solos: **precio × 2**. Lo metieron el **30/11/2026** — está fechado en un
   comentario del código.
5. 📹 **El upsell sembrado antes de pagar:** *"¿Y si pudieras mirar a Alma y preguntarle?"* —
   videollamada en vivo con la vidente, dentro de la app, "sin turnos ni listas de espera".
6. **El precio con ancla: ~~US$ 59.96~~ → US$ 14.99 · "Pago único · sin suscripción".** Ancla de **×4**.
7. **Botón:** "Desbloquear mi Lectura Completa →".
8. **Barra de confianza:** ⚡ Acceso inmediato · 🔒 Pago 100 % seguro · ↩️ Garantía de 7 días.
9. **Prueba social:** "+32.500 mujeres ya abrieron su lectura con Alma" con tres avatares. Más 3
   **capturas de reseñas reales** cargadas en `CFG.capturas`.
10. **Cierre emocional + firma**, y por encima de todo una **barra fija abajo** con el precio tachado,
    el precio y "Desbloquear →", presente desde el primer scroll.

**Y además:** popup de salida (*"¡Esperá! Tenemos un regalo para vos 🎁"*) que lleva a
`/checkout?upsells=2`, cupones por URL (`?cupon=`) y **Microsoft Clarity** instalado — están viendo
las grabaciones y los mapas de calor de cada sesión.

## Qué se hizo con esto

`OUTPUTS/2026-12-05-quiz-circulo-astral-LATAM-v2.html`: los 10 bloques calcados sobre nuestro quiz,
con el tema `lana` y nuestra oferta (US$ 12, ancla US$ 48, retrato US$ 24, Selene). Ver
[[circulo-astral]] y [[quizzes-reglas-de-armado]].

## Fuentes
- https://www.entrealmas.online/ y /checkout (HTML servido, 5/12/2026)
