# Pilates con María (Argentina)

> Pilates sin impacto rezando el Rosario, 33 días, a **$17.990**. Versión argentina de la oferta que Santiago corre en Brasil. Experta: **Maestra Caro**. Palabra clave: **PILATES CON MARIA AR**.

## Ideas clave
- **Pedido (26/12/2026):** los 10 mejores videos hechos «exactamente igual» con acento argentino, más quiz, VSL y embudo. El producto «lo armamos después con Impul».
- Original: Biblioteca `view_all_page_id=1471939919337785` (Maria Clara · Pilates com Fé). Santiago confirmó que es suya.
- La cara de la Maestra Caro es la foto que pasó Santiago; los ángulos que faltaban salieron de ChatGPT.

## Qué se cambió respecto del original
- Las tomas a cámara van con la Maestra Caro; los ejercicios y las historias actuadas son los del original, con voz argentina y subtítulos nuevos.
- Leyenda «Dramatización · Personajes creados con IA». Los maniquíes llevan ropa deportiva.
- Promesas médicas suavizadas, sin cupos falsos y sin testimonios inventados. La prueba social del quiz queda afuera hasta tener capturas reales.
- En las historias actuadas la voz se alinea por frase; no hay sincronización de labios.

## Estado (26/12/2026)
- ✅ 10 anuncios en `~/Desktop/maestra-caro-ar/anuncios/` y en Drive (Ebook Dami / Ebook Pilates con María (ARGENTINA) / Videos terminados).
- ✅ VSL final en `~/Desktop/maestra-caro-ar/vsl/`. Falta que Santiago lo suba a Panda y pase el embed (va en `quiz/panda.txt` y se corre `armar.py`).
- ✅ Quiz, 8 páginas de pospago, tapas, banner y bloque del checkout.
- ⏳ **Tienda en Impul sin crear:** la sesión estaba cerrada y tiene que entrar Santiago. Plan: copiar `lectura-alma-gemela`, sacar PDF y links heredados, cargar todo lo de `.trabajo/tienda/`, garantía de 30 días y cupón MARIA10.
- ⏳ Producto, los 3 regalos y los 4 pospagos sin contenido: **no prender anuncios** hasta cargarlos. Cobro, pixel y dominio los pone Santiago.

## Embudo
- **Quiz** de 29 pantallas y oferta al final. El precio del VSL se dice en el segundo **305**: ahí aparece la oferta (`segundosParaLiberarOferta`). Para verla sin esperar: `?previa=oferta`.
- **VSL** de 5:44, vertical.
- Cuentas iguales en VSL y quiz: 33 clases $235.000 · Rosario guiado y 33 oraciones $93.000 · alimentación $69.000 · chat $46.000 · regalos $28.000 = $471.000 → **$17.990**.
- 3 regalos: Menú Liviano de los Viernes, Guía del Sueño con Oración de la Noche, Entrenamiento Express de 6 Minutos.
- **Pospagos** (molde argentino, DS al 50 %): Asistente de Caro → Rostro Sereno (gimnasia facial) → Reír sin Miedo (piso pélvico) → Piernas Livianas. Son dolores que el front no toca.
- **Checkout:** banner, bloque de abajo con preguntas y garantía, y cartel del 10 % a los 2 minutos (cupón `MARIA10`, $16.191).

## Aprendizajes de producción
- **Texto viejo sobre video:** borrar sólo las letras (componentes con contorno negro), no la franja entera; dilatar bastante y unir la máscara de varios cuadros vecinos. Las palabras del karaoke que se desvanecen quedan fantasma si la máscara mira un solo cuadro (`ad.py`, función `limpia`).
- **Cajas negras translúcidas:** se aclaran dividiendo por la opacidad medida, en vez de taparlas (`sincaja`).
- Buscar banderas de Brasil en objetos chicos: apareció una en un esmalte.
- `h264_videotoolbox` falla si hay varios renders juntos: agregar `-allow_sw 1` y no pasar de 2 a la vez.
- **Sincronía del VSL:** si la primera toma no arranca en 0, toda la imagen queda adelantada. Comparar la duración del video con la de la voz antes de unir (acá eran 8 cuadros).
- Revisar también los nombres: quedó un «Cida» (apodo brasileño) en PM10 y se sacó.
- Placas y precios: el subtítulo sube arriba de la placa, nunca encima.
- Una espera con `pgrep -f "texto"` se encuentra a sí misma y no termina nunca: esperar por el contenido del log.

## Relacionado
[[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]] · [[tsl-pospago]] · [[jericho-protocol-en]] · [[lectura-alma-gemela]] · [[guiones-y-anuncios]]

## Fuentes
- Biblioteca de Anuncios y quiz original (26/12/2026). RAW: nada procesado.
- OUTPUTS/2026-12-26-guiones-pilates-con-maria-AR.md · OUTPUTS/2026-12-26-quiz-pilates-con-maria-AR.html
- Scripts: OUTPUTS/scripts-quiz/pilates-con-maria-ar/ · OUTPUTS/scripts-vsl/tsl_pilates_maria_ar.py
