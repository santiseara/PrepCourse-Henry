# Diagnóstico de checkout

> Qué revisar cuando hay muchos inicios de checkout y pocas compras (KPI: 25–30%), ordenado por impacto. (fuente: RAW/2026-10-10-wiki-previa/diagnostico-de-checkout.md)

Síntoma concreto: **muchos inicios de checkout y pocas compras aprobadas**. El KPI de referencia es **25–30% de compras sobre inicios de checkout** ([[metricas-y-kpis]]); por debajo, algo de esta lista está pasando.

## Las causas, en orden de impacto

### 🔴 1. El botón de checkout está demasiado arriba

La que Santiago marca en rojo como **razón principal**.

Muchas landings ponen el botón justo debajo del headline y la promesa. La persona hace clic **antes de ver la oferta**: no vio qué se lleva, no vio los bonus, no conectó con los dolores.

> Genera **inicios de checkout falsos**. La persona llega al pago sin estar lista para pagar.

Es un caso donde una métrica «buena» —muchos inicios de checkout— esconde el problema.

### 🔴 2. Valor percibido por debajo del precio

La otra razón de fondo. La analogía que usa:

> Te probás un pantalón en una tienda, te encanta, vas a pagar y valen 1.000 dólares. Lo dejás en el carrito.

Solución: construir una **oferta irresistible** ([[seleccion-y-modelado-de-oferta]]) o bajar el precio. También se puede probar a la inversa: hay un test de subir el ticket que suele no costar conversión ([[optimizacion-de-roas]]).

### 3. Página de ventas sin precios

La persona hace clic interesada y **se topa con el precio en el checkout**. Genera exactamente el mismo patrón de inicios falsos.

### 4. Falta de confianza

En la landing o en el propio checkout. Cómo se añade:

- **Dominio y URL que generen confianza**
- **Garantía** visible
- **Prueba social**: testimonios, casos de éxito, reseñas
- **Checkout personalizado**, no genérico

Ver [[psicologia-del-comprador]] — la confianza es el origen de la venta, no un extra.

### 5. Checkout mal optimizado

- **Pide demasiados datos** → fricción
- Sin urgencia

> «Hay checkouts que convierten más que otros.»

Shopify funciona bien pese a pedir bastantes datos porque su checkout está optimizado. Aun así, Santiago menciona estar **usando otro checkout** actualmente — hay un video dedicado (*I Tested a New Checkout for 30 Days*) **aún sin destilar**. Ver [[shopify-y-checkout]].

### 6. Creativos que traen curiosos, no compradores

El caso más engañoso, porque el síntoma aparece lejos de la causa:

> Tenés una oferta en profit, tirás una renovación de anuncios y el ratio compras/inicios de checkout se cae. **No es la oferta ni la landing ni el checkout: son los creativos.**

Están apuntando al **nivel de conciencia equivocado** y atraen curiosos. Ver [[angulos-publicitarios]] y [[renovacion-de-creativos]].

### 7. Falta de urgencia y escasez

En la página de ventas. De lo más fácil de arreglar. Ver [[pagina-de-ventas]].

### 8. Promesa imposible de cumplir

«Bajá 10 kg en 24 horas». Interesa, pero nadie se lo cree lo suficiente como para pagar.

### 9. Falta de claridad

La persona **no entiende bien qué está comprando**. Comunicación confusa en la landing.

## Cómo usar esta lista

El orden importa: antes de tocar el checkout, comprobar **dónde está el botón** y si **el valor percibido justifica el precio**. Esas dos explican la mayoría de los casos.

Y si el problema apareció **justo después de renovar creativos**, ir directo a la causa 6 — no se toca el funnel.

| Ratio que falla | Dónde mirar |
|---|---|
| Visita → inicio de checkout < 10% | La landing no persuade ([[pagina-de-ventas]]) |
| **Inicio de checkout → compra < 25%** | **Esta lista** |
| Se rompió tras renovar creativos | Causa 6 |

## Complementos prácticos

- **Elementos que suben la conversión del checkout:**
  - Banner de urgencia o escasez
  - Contador
  - «Personas comprando ahora»
  - Testimonios
  - **Sello de confianza tipo Trustpilot** («4.8/5»)
  - Logo de la marca
- Si la conversión del checkout es baja, **antes de bajar el precio**, mejorar la oferta con **bonos estratégicos** que resuelvan un problema real. No sirve sumar bonos por cantidad.

Relacionado: [[shopify-y-checkout]] · [[metricas-y-kpis]] · [[pagina-de-ventas]] · [[psicologia-del-comprador]] · [[optimizacion-de-roas]]

## Conexiones con tu operación actual
- **Causa 1 en tu landing estándar:** la estructura de [[landings-funnels-y-upsells]] pone el precio en el bloque 9. Si el Hero tiene botón de compra, puede estar generando inicios de checkout falsos. Revisalo en la landing de Scented Stones.
- **Causa 8 (promesa imposible):** tus guiones prometen $1,200–3,500 al mes. Funcionan porque vienen con cuentas creíbles (costo menor a $1, 200 piezas, 2 tardes). Mantener siempre las cuentas junto a la cifra.
- **Causa 6:** si el ratio cae justo después de una tanda nueva de variables, el problema es el nivel de conciencia de los creativos, no la landing.

## Registro · 2026-12-05 · La causa 0: el medio de pago no existe en ese mercado

Antes de las 9 causas de arriba hay una que las precede y que en una oferta recién clonada a otro
mercado es la primera a mirar: **que el único medio de pago habilitado no sirva en el país al que le
estás tirando.**

**Síntoma inconfundible: cierre 0 % redondo con 20+ inicios de checkout.** Ninguna de las 9 causas de
arriba da 0 %; dan 5, 10, 15 %. El 0 absoluto es siempre algo binario: o nadie puede pagar, o el botón
no anda. (Círculo Astral LATAM: 26 inicios, 0 ventas, probabilidad por azar 0,056 %.)

**Por qué es invisible en el panel:** el recuadro "Métodos de pago" muestra *ventas aprobadas*. Sin
ventas dice "sin datos para este período", justo donde uno va a buscar el problema. Y "el método de
pago está bien" suele querer decir "el checkout carga", que es otra cosa.

**La regla:** en LATAM, cobrar sólo con **tarjeta internacional en dólares** (Whop, Stripe sin moneda
local) deja afuera a la mayoría, que paga con **débito local sin compras internacionales habilitadas**.
Un mercado nuevo necesita **un medio local** (PIX, OXXO/SPEI, PSE/Nequi, Mercado Pago del país) o al
menos **moneda local**. Ver [[procesadores-de-pago]] e [[internacionalizacion]].

⚠️ **Corrección del mismo día, y es la parte importante:** en Círculo Astral esta causa quedó
**descartada**. El competidor que sí vende la misma oferta (`entrealmas.online`) cobra con **el mismo
ImpulPay/Whop en dólares**, sin un solo medio local, y lo hace a un precio **25 % más alto**. O sea:
en LATAM el cobro internacional en USD **sí vende** cuando la página construyó el valor antes. La
regla útil que queda no es "el medio de pago no sirve" sino **mirar siempre al competidor que vende
antes de culpar a la pasarela**: si corre con tu mismo stack, el problema está en tu página.

**El chequeo de 2 minutos que parte el diagnóstico:** el recuadro **"Estado de órdenes"**.
Rechazados/fallidos → es el medio de pago. Abandonados → es precio, moneda y valor percibido.

**El test de 5 minutos y 12 dólares:** comprar tu propio producto con tu tarjeta. Si rebota, listo.

(fuente: OUTPUTS/2026-12-05-circulo-astral-26-checkouts-cero-ventas.md · [[circulo-astral]])

## Fuentes
- RAW/2026-10-10-wiki-previa/diagnostico-de-checkout.md (página de la wiki previa, actualizada el 2026-08-10)
- Fuentes originales citadas (todavía no están en este cerebro): RAW/youtube/many-initiated-checkouts-but-zero-sales-how-to-fix-it-in-less-than-5-minutes.md, RAW/youtube/how-to-increase-your-checkout-conversion-rate-digital-products.md, RAW/youtube/i-tested-a-new-checkout-to-sell-my-digital-products-for-30-days-and-this-was.md
