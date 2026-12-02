# Lectura de resultados

> Si no hay ganancia, casi nunca es el anuncio. Orden de diagnóstico con datos reales: números completos, landing → pago, tarjetas rechazadas, backend, cuenta, horario y reglas de corte. (fuente: RAW/2026-10-10-wiki-previa/lectura-de-resultados.md)

**Cuando una oferta no da ganancia, lo primero que se culpa es el anuncio. En las ofertas medidas, casi nunca era el anuncio: era la landing.** Estas son las lecturas que salieron de analizar semanas reales, con el orden en que conviene revisar.

## 1. Antes de leer: que los números sean reales

- **Cargá comisiones, impuestos y costo de producto en UTMify.** Si están en 0, la ganancia que muestra es bruta. En un caso, una semana que figuraba con +800 USD daba pérdida con el 8–10% de comisión de la plataforma.
- **Mirá las ventas pendientes.** En una oferta había 109 pendientes contra 232 aprobadas. Cortar sin mirarlas es decidir con la mitad de los datos.
- **El país del comprador en UTMify no es confiable** ([[tracking-y-atribucion]]).

## 2. ¿Es el anuncio o la landing?

Cuando el CTR del link está en **4–7%** y el hook rate en **40–60%**, el anuncio está por encima del promedio. El problema está más abajo en el embudo.

**La métrica que separa a los ganadores de los perdedores es cuánta gente pasa de ver la landing a iniciar el pago.** No el hook, no la retención:

| Anuncios | ROAS | Inician el pago (de cada 100 que ven la landing) |
|---|---|---|
| Ganadores | ≥ 1,14 | **~15** |
| Neutros | ~1,0 | ~12,5 |
| Perdedores | ≤ 0,69 | ~10 |

- El anuncio con **mejor retención** de una semana **vendió cero**. El de mejor hook dio un ROAS normal.
- **Los relevos de un ganador cansado** tenían un hook rate más bajo (0,45–0,52 contra 0,60), pero **casi el doble de gente que pasaba al pago**. Atraían menos gente, pero gente mejor.
- **Cuánto vale arreglarlo:** en una oferta, llevar ese paso de 8,8% a 12% con la misma inversión daba **+83 ventas por semana** y el ROAS pasaba de 1,04 a 1,42.

Qué tocar en la landing: [[pagina-de-ventas]].

## 3. Las tarjetas rechazadas

- En una oferta, **1 de cada 4 pagos se rechazaba** (23%), y cada semana peor.
- Subir la aprobación del 75% al 88% valía casi lo mismo que arreglar la landing. **Las dos cosas juntas llevaban el ROAS de 1,05 a 1,53.**
- Causas y soluciones: [[diagnostico-de-checkout]] y [[procesadores-de-pago]].

## 4. El backend

- **Ratio AOV / precio del front: objetivo 1,5.** Las ofertas sanas medidas dieron **1,94 y 2,02**.
- Mirá cuántos compran cada OTO. En una oferta, **el OTO más caro casi no vendía** (2,6%) mientras el primero llegaba al 30%. Ese OTO es el que hay que revisar.
- Ver [[aumento-de-aov]].

## 5. La cuenta

- **Las cuentas no rinden igual.** Con los mismos anuncios, una cuenta perdía plata porque su **CPM era 45% más caro** que el de otra, no por el creativo. Compará el CPM entre cuentas antes de culpar al anuncio.
- **Un solo creativo sosteniendo casi todo el gasto es una alarma.** En una oferta, un anuncio era el 79% de la inversión semanal y estaba cayendo. Hay que tener los relevos listos antes ([[renovacion-de-creativos]]).

## 6. El horario y el presupuesto

- **Mirá el ROAS por franja horaria.** En una oferta, de 12 a 20 h se perdía toda la plata (ROAS 0,78 con el 34% del presupuesto), y de 20 a 00 h se ganaba (1,36) con solo el 9%. El nicho compraba de noche. Ver [[escalado-en-meta-ads]].
- **El ROAS baja cuando sube el gasto diario.** En una misma oferta: 178 USD/día → 1,30 · 306 → 1,17 · 652 → 0,98 · 1.232 → 0,93. Escalar tiene un costo: medí dónde está tu techo.

## 7. Las reglas automáticas de corte

**Una regla que corta muy temprano mata tests buenos por azar.** Con un CPA real de ~20 USD, una regla que cortaba a los 8 USD sin venta tenía **67% de probabilidad de matar un conjunto sano**. Mataba dos de cada tres tests buenos y se llevó casi el 9% del gasto de la semana.

- **Corte sano: ~2 veces el ticket**, o 2–3 veces el CPA objetivo ([[metodo-v3]]).
- La cuenta: la probabilidad de cero ventas en un conjunto sano es más o menos e^(−gasto ÷ CPA). A 8 USD con CPA de 20 USD da 0,67. A 40 USD da 0,14.

## 🆕 2026-12-02 · Un cierre alto en el checkout NO dice que el tráfico sea bueno

Con el [[musicograma-interactivo]] leí **58 % de checkout → compra** (el doble del KPI) y concluí que
eso descartaba "tráfico malo, precio y confianza de una sola vez". **Está mal, y Santiago lo marcó:**
*"es muy raro que de 330 personas solo 12 lleguen al checkout, es un 3 %, nosotros ahí con buenas
ofertas tenemos el 20 % más o menos"*.

**La regla:** el ratio checkout → compra se calcula **sobre los que ya se auto-seleccionaron**. Es sesgo
de selección: habla del puñado que decidió comprar, no del 96 % que se fue antes. Un cierre del 58 %
convive perfectamente con un tráfico ancho y curioso.

- **El cierre del checkout solo descarta lo que pasa DESPUÉS del botón:** pasarela, formulario, confianza
  del checkout, rechazo de tarjeta. Nada más.
- **El precio tampoco queda descartado:** el que llegó al checkout ya lo aceptó. Los que se fueron en la
  landing pueden haberse ido por el precio sin dejar rastro en ese ratio.
- **Para la calidad del tráfico hay tres lugares donde mirar, y ninguno es el checkout:** de qué ad
  salieron las ventas, el CTR del enlace y el CPC contra lo normal de la casa, y el breakdown de
  edad / género / plataforma.
- 📐 **Fuera de rango ≠ flojo.** Ganadores ~15 de cada 100 al pago, neutros ~12,5, perdedores ~10, las
  buenas ofertas de la casa 20. Un **3,75 %** está debajo de la peor landing medida. Cuando un número se
  sale del rango entero, lo primero que se revisa es el **match ad ↔ oferta**, no el copy de la página:
  una landing floja te deja en 8-10, no en 3.
- ⭐ **El creativo que hipnotiza no es el creativo que vende.** Un visual-espectáculo (el musicograma
  dibujándose con Mozart) trae a cualquiera; un creativo de **dolor** trae al que tiene el problema.
  Mismo corolario que los relevos de la sección 2: menos gente y mejor supera a muchísima gente y peor.

### 📊 Medido el mismo día: la correlación CTR → ventas salió INVERSA

Los 9 conjuntos del [[musicograma-interactivo]] (304 clics, 93 USD) ordenados por CTR: los **dos de CTR
más alto** (6,28 % a 0,15 USD y 4,93 % a 0,16 USD) dieron **cero ventas con 117 clics**, y el único que
vendió tiene **CTR 2,51 % y el clic a 0,37**, el doble de caro.

- 📏 **Regla: en una oferta con visual-espectáculo, el CTR no se lee como calidad.** El ranking por CTR
  puede ser el ranking **al revés**. Se apaga por ventas o por paso al checkout, nunca por CTR o CPC.
- 💸 **El ad de descuento trae cazadores de descuento.** Los dos estáticos que gritaban "−79 %" y
  "$17.990 en vez de $84.950" trajeron 79 clics baratos y cero ventas. El que vendió lleva el mismo
  precio, pero **en una pastilla al pie y sin gritar oferta**: lo que cambia no es mostrar el precio, es
  que el titular prometa un **beneficio** en vez de un descuento.
- 🎯 **Lo que tenía el ganador y ninguno de los otros 8:** beneficio concreto en el usuario final + el
  producto **funcionando** en pantalla + precio sin estridencia. Los videos explicaban el **mecanismo**,
  que es contenido, no oferta.
- 🧮 **Cómo se juzga un conjunto sin ventas en una tanda chica:** si el mejor conviertió 4 de 63 (6,3 %),
  la probabilidad de que otro con 241 clics saque cero por azar es (1−0,063)^241 ≈ **1 en 7 millones**.
  Esa cuenta de un renglón convierte "no vendió todavía" en "no vende".
- ⚠️ **Antes de la cuenta, mirar cuántas ventas NO se trackearon.** Acá Impultienda marcó 7 y Meta
  atribuyó 4: **43 % sin atribuir**. No alcanza para dar vuelta la conclusión, pero sí para que la
  magnitud sea discutible — y significa que la CBO está optimizando con la mitad de la señal.

## El orden para revisar

1. ¿Los números están completos (comisiones y pendientes)?
2. ¿El anuncio trae clics baratos? Si sí, pasá al siguiente punto. **Clics baratos no es lo mismo que
   clics buenos:** si el paso landing → pago está fuera del rango (menos de ~8 de cada 100), mirá de qué
   ad salieron las ventas y el breakdown demográfico **antes** de tocar la página.
3. ¿Cuántos pasan de la landing al pago? Si son menos de ~12 de cada 100, el trabajo está en la landing.
4. ¿Cuántos pagos se aprueban? Si son menos del ~85%, el trabajo está en el checkout.
5. ¿El AOV llega a 1,5 veces el front?
6. ¿Alguna cuenta o franja horaria está perdiendo?

Relacionado: [[metricas-y-kpis]] · [[diagnostico-de-checkout]] · [[pagina-de-ventas]] · [[tracking-y-atribucion]] · [[metodo-v3]]

## Conexiones con tu operación actual
- **Para cuando quieras escalar (no ahora):** con un ticket de $27, el corte sano de un conjunto es ~**$54** (2× el ticket). Una regla que corta a los $10 mata la mayoría de los tests buenos.
- **"Un solo creativo sosteniendo casi todo el gasto es una alarma."** Con 3 guiones ganadores, [[scented-stones]] depende de pocos creativos. Conviene tener los relevos listos antes de que se cansen.
- **Los relevos atraen menos gente pero mejor:** un hook rate más bajo no descalifica una variable si lleva más gente al pago.
- **Casi nunca es el anuncio, es la landing.** Equilibra el foco en ads de [[guiones-y-anuncios]]: si los números flojean, mirar primero landing → pago ([[diagnostico-de-checkout]]).

## Fuentes
- RAW/2026-10-10-wiki-previa/lectura-de-resultados.md (página de la wiki previa, actualizada el 2026-09-24)
- Fuentes originales citadas (todavía no están en este cerebro): análisis semanales de ofertas reales en UTMify y Meta Ads, septiembre 2026
