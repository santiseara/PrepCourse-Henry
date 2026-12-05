# Círculo Astral LATAM — 26 inicios de checkout, 0 ventas (5/12/2026)

> ⚠️ **CORRECCIÓN del mismo día.** El competidor **Entre Almas** (`entrealmas.online`), la misma oferta
> en la misma plataforma, cobra con **el mismo stack**: ImpulPay (Whop), en USD, con Stripe, PayPal,
> dLocal y Mercado Pago en `false`. Y vende a **US$ 14.99**, más caro que nosotros. **El medio de pago
> no explica el 0 %** — el arreglo 1 de abajo deja de ser la prioridad. Lo que queda en pie es el
> salto al checkout sin mostrar el precio. Ver `OUTPUTS/2026-12-05-ultima-slide-entrealmas.md`.

Datos: panel de Impultienda (61 landing · 26 checkout · 0 compras · bumps 0 %) y la inspección en vivo
del quiz y del checkout hechos hoy. Relacionado: [[circulo-astral]], [[diagnostico-de-checkout]],
[[procesadores-de-pago]], [[internacionalizacion]], [[metricas-y-kpis]].

## Los números contra el KPI de la casa

| Paso | Lo que dio | KPI | Veredicto |
|---|---|---|---|
| Landing → inicio de checkout | **42,62 %** (26 de 61) | ≥ 10 % · ganadores 15-20 % | 🟡 "demasiado bueno" (ver abajo) |
| Inicio de checkout → compra | **0 %** (0 de 26) | 25-30 % | 🔴 el agujero |
| Compras ÷ visitas | **0 %** | ≥ 2 % | 🔴 |

**Esto no es mala suerte.** Con el KPI mínimo (25 %), la probabilidad de hacer 0 ventas en 26 intentos
es 0,75^26 = **0,056 %**: 1 caso cada 1.800. Con 26 inicios deberían haber salido **6 a 8 ventas**.
Algo está roto estructuralmente, no "convirtió poco".

Y el 42,62 % no es una buena noticia: es el síntoma clásico de **inicios de checkout falsos**
(causa 1 y 3 de [[diagnostico-de-checkout]]). El quiz tiene `PRECHECKOUT:false`, así que la mini
lectura salta **directo al checkout sin pasar por una página de venta y sin mostrar el precio**.
La persona se entera de que cuesta plata —y en dólares— recién adentro del pago. Métrica linda,
problema escondido.

## Lo que verifiqué en el checkout en vivo (5/12, HTML servido)

`https://circuloastral.impultienda.ar/checkout` → US$ 12, carga bien, no está roto.
Los medios de pago habilitados:

| Medio | Estado |
|---|---|
| **ImpulPay (Whop) · tarjeta crédito/débito** | ✅ **el único**, marcado por defecto |
| Stripe | `stripe-enabled = false` |
| PayPal | `paypal-enabled = false` |
| dLocal | `dlocal-card-enabled = false` (y la SDK apunta a `checkout-sbx` = sandbox) |
| Mercado Pago | `mp-marketplace-enabled = false` |

El embed es de `cdn.whop.com`, el botón dice **PAGAR $12US** y el pie dice "Con la tecnología de Whop".

> **Traducción: el único modo de comprar es una tarjeta que acepte un cobro internacional en dólares.**

Eso en LATAM es el asesino número uno:
- La mayoría de la gente de LATAM paga con **débito local**, que de fábrica **no tiene habilitadas las
  compras internacionales**. El banco lo rechaza sin que el comprador entienda por qué.
- El cargo sale **en USD y desde el exterior** → segundo filtro del emisor (y en AR, impuestos encima).
- **No hay un solo medio local**: ni PIX, ni OXXO/SPEI, ni PSE/Nequi, ni Mercado Pago del país, ni cuotas.
- La wiki ya lo tenía escrito: *"Whop: más pagos rechazados que Stripe en varios casos"*
  ([[procesadores-de-pago]]).

Esto **no se ve en el panel**: el recuadro "Métodos de pago" muestra *ventas aprobadas*, y sin ventas
dice "sin datos". El agujero es invisible justo donde él lo buscó.

## Las otras 3 cosas que encontré

1. **El precio no aparece nunca antes del pago.** `PRECHECKOUT:false`. El original argentino hace lo
   mismo, pero él cobra AR$ 17.990 **en su moneda, con su medio local**. Nosotros copiamos la
   estructura y le sacamos la pasarela local: el salto directo a un cargo en dólares.
2. **US$ 12 es una cifra que nadie piensa en LATAM.** Son ~$220 MXN, ~$48.000 COP, ~$11.000 CLP. Ver
   dólares en el checkout dispara el "esto es del exterior, me van a cobrar raro".
3. **El checkout sigue siendo argentino.** Teléfono con **+54 y bandera argentina fijos**
   (placeholder `9 11 2345-6789`) y voseo en el copy de pago ("o **pagá** con tarjeta"), adentro de un
   embudo que se escribió entero en neutro. Para un mexicano o un colombiano es fricción y una señal de
   "esto no es de mi país" en la pantalla donde más confianza hace falta.

## Lo que SÍ está bien (descartado)

- El checkout carga, el formulario de tarjeta aparece, el botón funciona, hay Google Pay.
- El pixel `2953542721694953` está puesto en el quiz y en el checkout, con `InitiateCheckout` y `Purchase`.
- Los CTAs del quiz salen al checkout **correcto** (el sin guion, USD 12 / Selene). El `__RUNTIME__`
  que quedó apuntando a `circulo-astral` (con guion) no se usa: el quiz lee `CONFIG.CHECKOUT`.
- Garantía de 7 días y "pago único" visibles arriba del botón.
- ⚠️ Pero la tienda vieja **`circulo-astral.impultienda.ar` sigue viva y cobrando AR$ 11.990 por
  Mercado Pago, con Aldana**. Hay que asegurarse de que ningún ad ni link viejo esté yendo ahí.

## El chequeo que parte el diagnóstico en dos (2 minutos)

En el panel, **"Estado de órdenes · cómo terminaron los checkouts"** (el recuadro que quedó cortado en
la captura):

- **Mayoría "rechazados / fallidos"** → es el medio de pago. La gente quiso pagar y el banco la rebotó.
  Arreglo: habilitar **Stripe** o **dLocal con medios locales y moneda local** en esa tienda.
- **Mayoría "abandonados"** (ni intentaron cargar la tarjeta) → es precio, moneda y valor percibido.
  Arreglo: **`PRECHECKOUT:true`** (página de venta con el precio, antes del checkout) y precio en
  moneda local.
- **Mitad y mitad** → los dos, y se hacen los dos.

## Los arreglos, por orden de plata

1. 🥇 **Sumar un medio de pago local** (dLocal o Stripe con moneda local). Es el único que puede
   explicar un 0 % redondo. Con las **mismas 26 iniciaciones** y el KPI de 25 %: **6-8 ventas**
   = US$ 72-96 del mismo tráfico ya pagado.
2. **Comprar tu propio producto con tu tarjeta.** US$ 12 y te sacás la duda hoy: si tu propia tarjeta
   rebota, está confirmado en 5 minutos. Es el test más barato que existe.
3. **Prender `PRECHECKOUT:true`.** Mata los inicios falsos, pone el precio antes del pago y precalifica.
   Baja el 42,6 % a algo normal y sube lo que pasa después.
4. **Localizar el checkout:** prefijo de teléfono según el país del visitante (ya tenés `buyer-geo`),
   precio en moneda local y sacar el voseo del copy de pago.
5. Cuando haya ventas: bump + los 4 OTOs clonados del molde de piedras (bumps hoy 0 %).

