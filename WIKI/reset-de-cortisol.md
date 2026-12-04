# Reset de Cortisol

> Oferta de bajada de peso por "cortisol" que corre **julifitness.lat** (ImpulTienda, tienda `resetdecortisol`, operada por ORIGIN ESTUDIO LLC). Clonada al español neutro para LATAM el 3/12/2026.

## Ideas clave
- **Mecanismo:** "Reset de Cortisol" = dieta mediterránea a base de plantas + grasas buenas, vendida como forma de *bajar la panza de cortisol* y manejar el estrés diario. Promete 0,5-1 kg por semana.
- **Formato:** quiz tipo Yazio/Noom, mobile-first (430 px), sin VSL y sin video. Toda la venta la hace el recorrido.
  El original tiene **58 pantallas** y **36 preguntas**; **el nuestro quedó en 39 pantallas y 20 preguntas**:
  el 3/12 se podaron 16 preguntas y 3 pantallas repetidas, **con las 8 placas intactas** (detalle en [[quizzes-reglas-de-armado]]).
- **Producto:** plan de comidas de 12 semanas + recetas + reto de 21 días + lista de compras + seguimiento. Pago único.
- **Precio original (AR):** AR$ 79.999 tachado → **AR$ 19.999**, 80% OFF, garantía de 7 días.
- **La raspadita es el truco del precio:** el 80% OFF no se anuncia, se "descubre" raspando un círculo (canvas) en el anteúltimo paso. Llega al precio con el descuento ya ganado.

## Estructura del quiz (los 58 pasos del original)
1. **Perfil (0-9):** género con dos fotos → objetivo de kilos → rueda de edad → altura (con casilla de consentimiento de datos de salud) → peso (muestra el IMC en vivo) → placa de riesgos del IMC → peso ideal → placa "¡Genial!" → actividad → tarjeta de perfil personal (IMC + ahora/objetivo + 4 datos + riesgos).
2. **Hábitos (10-35):** qué conoce del método → qué es el método (foto del plato) → historia con antes/después → zona donde vive → rebote → **pantalla de carga con gráfico animado** (4,3 s) → nombre → **predicción de fecha** ("vas a llegar a 70 kg el 12 de marzo") con reseñas que rotan cada 4 s → talla actual y deseada → hábitos de comida → alimentos y carnes (multi, con "Lo sumamos a tu plan de comidas") → alergias → agua → sueño → horario de trabajo → predicción otra vez.
3. **Salud (36-44):** medicación → restricciones → riesgos → energía → movilidad → ayuda → actividades que extraña.
4. **Metas (45-56):** beneficios por década → 3 frases de autoestima → motivación → con quién lo hace → metas extra → **foto de cómo cambia la cara** → pantalla de "preparando tu programa" con **3 preguntas sorpresa en popup** mientras carga → resumen con gráfico → **raspadita**.
5. **Oferta (57):** barra sticky de 10 minutos → comparativa ahora/objetivo con medidores → caja de precio → incluye → testimonios → garantía → caja de precio otra vez → FAQ.

## Motor (lo que se reusó)
- Un `<script>` inline de ~27 KB con `S[]` (el array de pasos), `render()`, `nx()`, `pick()`, y helpers (`bmiBar`, `chartSvg`, `prediccion`, `prep`, `scratch`, `timer`, `paywall`).
- CSS propio de ~7 KB, sin Tailwind ni dependencias. **No usa `localStorage`:** arranca siempre en el paso 0 y el contador en 10:00, así que no tiene el bug heredado de la regla del 14/11.
- Tipos de paso: `r` (render propio), `t:'single'`, `t:'multi'` (con `min` y opción excluyente), `t:'info'` (emoji + título + texto).
- 17 fotos: 6 caras (morph de 3 edades × 2 géneros), 2 tapas de género, 4 cuerpos ahora/objetivo, 4 de historia antes/después y el plato de macros. **Ninguna con texto quemado en argentino**, así que se reusaron todas.

## Qué se cambió para LATAM
- **77 pares de localización con `assert`** (voseo → tuteo neutro, léxico y testimonios). Detalle en [[quizzes-reglas-de-armado]].
- Léxico: palta→aguacate, manteca→mantequilla, panceta→tocino, carne vacuna→carne de res, TACC→gluten, talle→talla, panza→abdomen, súper→supermercado, mail→correo, compu→computadora, cachetes→mejillas, "y pico"→"y tantos", "todo bárbaro"→"todo excelente", "mi mujer"→"mi esposa". Sacado el **mate** de la pregunta de bebidas.
- Testimonios: 10 nombres y ciudades argentinas → Bogotá, Guadalajara, Ciudad de México, Lima, Santiago, Monterrey, Quito, Medellín, Guayaquil y Puebla.
- **Precio:** AR$ → **US$ 60 tachado / US$ 12 hoy / ahorro US$ 48**, el mismo 80% OFF de la raspadita. Vive en `CONFIG`, no hardcodeado.
- **Checkout:** `CONFIG.LINK_CHECKOUT = 'https://reset-de-cortisol.impultienda.ar/checkout'` (puesto y verificado el
  3/12: **200 y 0 redirecciones**), con los UTMs y el `fbclid` de la URL pegados, y un `ligarCTAs()` idempotente que
  engancha **los 5 CTAs de la última slide** (el original llevaba `href="/checkout"` pelado, sin un solo UTM).
  Verificado con clicks reales sobre una copia instrumentada: los 5 aterrizan en el checkout con los 6 parámetros, y
  sin parámetros dan la URL exacta, sin un `?` colgado.
- **Pie legal:** el del competidor traía razón social, domicilio, teléfono y correo de **ORIGIN ESTUDIO LLC** y nombraba a Mercado Pago. Se reemplazó por un bloque neutro sin datos de empresa, para pegarle el de la tienda propia.

## Las 19 que se sacaron (3/12)
**16 preguntas** — no cambian el plan: `conoce` · `zona` · `talle` · `talle_meta` · `habitos_comida` · `agua` ·
`finde` · `horarios` · `trabajo` · `solo`; redundantes: `restricciones` (con alergias) y `ultima_vez` (con rebote);
de otro avatar: `movilidad` · `ayuda` · `extrana`; y `frase2`, porque de tres frases de autoestima seguidas quedan dos.
**3 pantallas repetidas:** `riesgos_imc` · `prediccion2` · `resumen`.
**Las 8 placas se quedan todas** (`genial` · `distinto` · `mitad` · `rico` · `casi` · `gracias` · `motivacion` ·
`metas_realidad`): *"esas están buenas, no las saques"*.
Quedó: perfil 4 pasos · hábitos 13 · salud 3 · metas 3, y de la pantalla de carga se salta a la raspadita y a la oferta.

## Anuncios
- **Descripción (storytime) del 3/12:** `OUTPUTS/2026-12-03-descripcion-reset-de-cortisol.md`. 1.054 palabras
  en neutro, con la DNA del 23/11 para nichos de peso: abre **la modista que devuelve el pantalón sin tocarlo**
  (un tercero que nota el cambio, nunca una promesa), el producto llega al 65 % traído por una compañera de 27,
  metáfora propia ("sacar el agua de la tina con la llave abierta") y **el precio no se dice**, para no quemar
  el 80 % OFF que se descubre raspando.

## Preguntas abiertas
- Falta **relevar la Ads Library de julifitness.lat** y contar cuántos `body` distintos corre: si corre uno solo,
  la tanda se diferencia por imagen y no por copy (regla del 23/11).
- ¿Qué precio final va a tener? (hoy el quiz dice US$ 12 de US$ 60; se cambia en una línea del `CONFIG`). El checkout ya está puesto.
- La historia de la mujer dice "bajó 25 kg" y la del hombre titula "34 kg" pero el texto dice 32: **es un error del original y se respetó**. ¿Se corrige?

## Relacionado
[[quizzes-reglas-de-armado]] · [[quiz-funnel]] · [[nervio-vago]] · [[circulo-astral]] · [[internacionalizacion]]

## Fuentes
- https://www.julifitness.lat/ (bajado el 3/12/2026)
- OUTPUTS/2026-12-03-quiz-reset-cortisol-LATAM.html
- OUTPUTS/scripts-quiz/reset-cortisol-latam/
