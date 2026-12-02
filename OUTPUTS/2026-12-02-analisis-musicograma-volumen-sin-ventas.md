# Musicograma Interactivo — por qué el volumen no se convirtió en plata (2/12/2026)

Datos: panel de Impultienda (320 visitas, 12 checkouts, 7 compras, ticket 17.990, bumps 0%),
el estático ganador y los 6 videos de la tanda 1. Relacionado: [[musicograma-interactivo]],
[[lectura-de-resultados]], [[diagnostico-de-checkout]], [[metricas-y-kpis]], [[aumento-de-aov]].

## Los números, puestos contra el KPI de la casa

| Paso | Lo que dio | KPI | Veredicto |
|---|---|---|---|
| Visita → inicio de checkout | **3,75 %** (12 de 320) | ≥ 10 % | 🔴 el cuello de botella |
| Inicio de checkout → compra | **58,33 %** (7 de 12) | 25–30 % | ✅ el doble del KPI |
| Compras ÷ visitas (comprate) | **2,19 %** | ≥ 2 % | ✅ justo en el piso |
| AOV ÷ front | **1,00** (7 × 17.990 exactos) | ≥ 1,5 · ideal 2 | 🔴 no hay backend |
| Bumps | **0 %** | — | 🔴 |

## Lo que los datos descartan (y lo que NO descartan)

**No es el checkout ni el procesador.** 58,33 % de cierre es el doble del KPI. El que llega al checkout,
paga. Después del botón no hay nada roto.

**No es que "convirtió poco".** Convirtió en el piso del comprate. El problema es que un 2,19 % con
**AOV igual al front** da break-even por aritmética: en low ticket la ganancia nunca sale del front.

⚠️ **Corrección de la primera lectura: el 58 % NO descarta que el tráfico sea ancho.** Los 12 que
iniciaron el pago son los que ya se auto-seleccionaron; que ese puñado cierre bien no dice **nada** de
los 308 que se fueron antes. Es sesgo de selección puro. Lo mismo con el precio: el que llegó al
checkout ya aceptó los 17.990, y los que se fueron en la landing pueden haberse ido justamente por eso
sin dejar rastro en ese ratio. **El precio vuelve a estar sobre la mesa; el checkout no.**

## Por qué 3,75 % y no 20 %: esto no es "una landing floja"

El benchmark propio, de [[lectura-de-resultados]]: de cada 100 que ven la landing, los **ganadores**
llevan ~15 al pago, los **neutros** ~12,5, los **perdedores** ~10, y las buenas ofertas de la casa
llegan a **20**. Acá: **3,75**. Está **por debajo de la peor landing medida, a un tercio.**

Una landing con copy flojo te deja en 8-10, no en 3,75. Cuando un número se sale del rango entero, lo
que falla casi nunca es el copy: es el **match entre lo que promete el ad y lo que vende la página.**
Tres candidatos, en orden de probabilidad:

### A. El creativo es un imán de curiosos (lo más probable)

El musicograma es el creativo más scroll-stopper que existe: una línea de color que se dibuja con Mozart.
**Hipnotiza a cualquiera, no solo a una maestra.** Y el clic que provoca es *"quiero ver más de ese
video"*, no *"quiero comprar eso"*. De ahí sale exactamente lo que viste: CPM barato, volumen brutal de
golpe (35 en vivo), clic baratísimo y una llegada al pago de un quinto de lo normal.

Por qué las otras ofertas dan 20 %: ahí el creativo es **un dolor** (me pincho el dedo, no bajo de peso).
El que clickea ya tiene el problema encima. Acá el creativo no tiene dolor: tiene espectáculo.

El fenómeno ya está medido en casa, al revés: *"los relevos tenían un hook rate más bajo (0,45 contra
0,60) pero casi el doble de gente que pasaba al pago — atraían menos gente, pero gente mejor"*
([[lectura-de-resultados]]). Acá pasó lo contrario: muchísima gente, mucho peor.

### B. El producto parece gratis

25 videos de una línea con música clásica: la maestra piensa *"esto lo busco en YouTube"*. Y el polaco
cobra **29 zł ≈ 7 USD** en un mercado con varias veces el poder de compra argentino; nosotros 17.990
≈ 12-13 USD acá. **Medido en poder adquisitivo le estamos cobrando varias veces más que el ganador.**
Eso no aparece en el 58 % de cierre y **sí** aparece en landing → checkout, que es justo el ratio roto.

### C. La landing

Hay que arreglarla igual (los 6 puntos de abajo siguen en pie), pero sola no explica un factor 5.

## Los 4 chequeos que separan A de B y C (10 minutos, con datos que ya tenés)

1. 🥇 **¿De qué ad salieron las 7 ventas?** Con 6 videos corriendo: si 1 o 2 ads se llevaron todas las
   ventas y los otros trajeron 150 visitas y cero, el problema **no es la landing ni el precio**, son
   los ads que traen curiosos — y se arregla **apagando**, no reescribiendo. Es el chequeo número uno.
2. **CTR del enlace y CPC contra lo normal de la casa.** CTR arriba de ~3 % con el CPC en el piso = A
   confirmado: el ad está vendiendo el video, no la oferta. CTR y CPC normales = el problema es la página.
3. **Breakdown de edad, género y plataforma.** Si no es mayoría mujeres de 25 a 55, o si entra mucho por
   Audience Network o Reels de público joven, no son maestras. Es la prueba definitiva de A.
4. **Hasta dónde bajan en la landing.** Si se van arriba, a los pocos segundos, sin llegar al precio:
   *"no era para mí"* (A). Si llegan abajo, leen el precio y no clickean: oferta y precio (B).

## Si es A, lo que se hace (y es lo más barato de todo)

- **Precalificar en los primeros 2 segundos del ad.** Que suene *"maestras de jardín"* o *"para tu sala"*
  antes del espectáculo. Los 3 ads de la tanda con voz en off precalifican; los 3 clonados del formato
  sin locución son espectáculo puro. Mirá el chequeo 1 con eso en la cabeza.
- **El precio dentro del creativo.** Baja el CTR y sube la calidad: es el filtro más barato que existe.
  El ganador lo hace (pastilla con "29 zł de 59") y los 4 estáticos nuevos ya lo llevan.
- **Cortar el inventario que no es:** excluir Audience Network, edad 24-60, solo mujeres.
- ⛔ **No se corta la oferta.** Traer volumen barato es la parte difícil y ya está resuelta. Falta un
  filtro, no otro producto.

## Los dos agujeros, con la plata que cuestan

### 🔴 1. El paso landing → checkout: 3,75 % en vez de 10 %

Es el único ratio roto, y está roto a menos de la mitad. Ojo: ese paso lo arruinan **dos cosas distintas**
— a quién trae el ad (arriba) y qué dice la página (acá abajo). Con las **mismas 320 visitas** y el
**mismo 58 %** de cierre que ya demostró el checkout:

- 320 × 10 % = **32 checkouts** → × 58,33 % = **18–19 ventas** en vez de 7.
- Facturación: **336.000** en vez de 125.930 (**2,7×**), con el mismo gasto.

Qué revisar, en este orden (de [[pagina-de-ventas]] y [[diagnostico-de-checkout]]):
1. **El producto es un video y la landing probablemente no lo muestra arriba.** Esto no se vende
   explicando: se vende poniendo **30 segundos de un musicograma corriendo** en el Hero, en loop y en
   silencio. Es lo único que hace entender en 3 segundos qué se compra.
2. **El botón va después de presentar la oferta**, nunca en el Hero (el Hero vende el scroll).
3. **El precio visible en la landing**, antes del checkout.
4. **Prueba social**: capturas de WhatsApp de maestras, comentarios de IG, "4.8/5".
5. **Garantía de 7 días** y **FAQ con la objeción madre**: "no sé música / no tengo tiempo".
6. **La fuga de carga**: él contó ~400 personas en la landing y el panel marca **320 visitas**. Ese ~20 %
   es tráfico pagado que nunca llegó a ver nada. Con 35 en vivo al mismo tiempo, pesa. Comprimir todo
   (Squoosh → TinyPNG) y lazy-load de los videos ([[metricas-y-kpis]]).

### 🔴 2. No hay backend: AOV = front

7 ventas × 17.990 = 125.930 **exacto**. Cero bumps, cero OTOs. Con el ratio de las ofertas sanas
medidas (1,94 y 2,02):

- Mismas 7 ventas, con bump + escalera: **~240.000** en vez de 125.930 (**+90 %**), sin una visita más.
- Con los dos arreglos juntos: 18,7 ventas × 17.990 × 1,9 ≈ **639.000** sobre el mismo gasto → **~5×**.

Es el arreglo más barato de los dos porque **no necesita tráfico nuevo ni tocar la landing**. Se clona
el molde de los 4 OTOs de [[scented-stones]] ([[embudo-vsl-post-pago]]), con producto de este nicho:

| Pieza | Qué | Precio |
|---|---|---|
| **Bump** (en el checkout) | Pack de 8 bonos imprimibles / "el pack de fiestas y actos" | ~5.990 |
| **OTO 1** (el más caro va segundo) | "Año escolar resuelto": 100 musicogramas + planificación por mes | 29.990 |
| **OTO 2** | Kit de la sala: canciones, cintas, fichas de seguimiento visual | 19.990 |
| **Downsell del OTO 2** | Solo las fichas | 7.990 |
| **OTO 3** | "Musicogramas para casa": versión para mandarles a los papás | 9.990 |

### 🟡 3. De paso: los 5 checkouts que no cerraron

De 12 iniciados, 5 no terminaron. Con 7 aprobadas no se puede separar "abandonó" de "tarjeta
rechazada", y en Argentina el rechazo se come 1 de cada 4 pagos en las ofertas medidas. Mirar en el
procesador cuántos de esos 5 fueron **rechazos** antes de culpar a la página ([[procesadores-de-pago]]).

## El tamaño de la muestra

320 visitas y 7 ventas es una muestra chica: el 3,75 % y el 58 % tienen margen de error ancho. Pero
12 de 320 da un intervalo de **~2 % a ~6,5 %**: incluso el techo del margen de error queda **debajo
del KPI de 10 y a un tercio del 20 % de las buenas ofertas**. La brecha es real, no ruido. Y el
AOV = 1,00 **no es estadística, es un hecho**: los bumps y los OTOs no existen. Las dos cosas se arreglan sin esperar más
data. **La oferta no se corta**: trajo volumen barato y cerró el 58 % de los checkouts, que es la parte
difícil de conseguir.

## El orden de trabajo

0. **Los 4 chequeos de arriba**, arrancando por de qué ad salieron las 7 ventas. Son 10 minutos y
   deciden si lo que sigue es apagar ads o reescribir la landing.
1. **Backend** (bump + 4 OTOs clonados del molde). Sube la plata por visita sin tocar nada más.
2. **Landing**: musicograma en loop arriba, botón abajo de la oferta, precio visible, prueba social,
   garantía, FAQ de "no sé música".
3. **Técnico**: comprimir y lazy-load → recuperar el ~20 % que se pierde antes de cargar.
4. **Creativos**: el estático ganador + las 4 variables nuevas, y que el copy diga **"25 videos listos"**
   para que la persona llegue sabiendo qué compra (eso mismo empuja el paso landing → checkout).
5. **No tocar**: el checkout. (El precio sí entra en discusión si el chequeo 4 dice que llegan abajo
   y no clickean.)
