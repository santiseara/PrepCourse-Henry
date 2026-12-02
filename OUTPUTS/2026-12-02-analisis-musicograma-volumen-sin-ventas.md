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

## Lo que los datos descartan

**No es el tráfico.** Un tráfico "malo, que ni siquiera quiere comprar" no cierra el **58 %** de los
checkouts ni deja un comprate de 2,19 % (el KPI es 2 %). La gente que llega está interesada: el ad hizo
su trabajo y lo hizo barato.

**No es el checkout ni el precio.** 58,33 % es el doble del KPI. Nadie se está cayendo por desconfianza
ni porque 17.990 le parezca caro. Si el valor percibido estuviera por debajo del precio, ese número
estaría en 20 % ([[diagnostico-de-checkout]], causa 2). **No tocar el precio ni el checkout.**

**No es que "convirtió poco".** Convirtió en el piso del KPI. El problema es que un comprate de 2,19 %
con **AOV igual al front** da break-even sí o sí, por aritmética: en low ticket la ganancia nunca sale
del front, sale del backend.

## Los dos agujeros, con la plata que cuestan

### 🔴 1. La landing: 3,75 % en vez de 10 %

Es el único ratio que está roto, y está roto a menos de la mitad. Con las **mismas 320 visitas** y el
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

320 visitas y 7 ventas es una muestra chica: el 3,75 % y el 58 % tienen margen de error ancho. Pero la
brecha de la landing (3,75 contra 10) es demasiado grande para ser azar, y el AOV = 1,00 **no es
estadística, es un hecho**: los bumps y los OTOs no existen. Las dos cosas se arreglan sin esperar más
data. **La oferta no se corta**: trajo volumen barato y cerró el 58 % de los checkouts, que es la parte
difícil de conseguir.

## El orden de trabajo

1. **Backend** (bump + 4 OTOs clonados del molde). Sube la plata por visita sin tocar nada más.
2. **Landing**: musicograma en loop arriba, botón abajo de la oferta, precio visible, prueba social,
   garantía, FAQ de "no sé música".
3. **Técnico**: comprimir y lazy-load → recuperar el ~20 % que se pierde antes de cargar.
4. **Creativos**: el estático ganador + las 4 variables nuevas, y que el copy diga **"25 videos listos"**
   para que la persona llegue sabiendo qué compra (eso mismo empuja el paso landing → checkout).
5. **No tocar**: el precio y el checkout.
