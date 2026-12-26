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
- ✅ VSL de 4:35 en `~/Desktop/maestra-caro-ar/vsl/` y en Panda (`a4367a2b-88f1-4f62-b479-3702dd65917a`), puesto en el quiz.
- ✅ **Tienda** `pilates-con-maria` («🇦🇷 (PM) Pilates con María»): https://pilates-con-maria.impultienda.ar/ · copiada de Retrato del Amor AR (`lectura-alma-gemela` no aparece en la cuenta). Quiz, principal + 3 regalos + 4 pospagos con tapa, checkout con banner, cabecera propia por pospago, garantía de 30 días y cupón MARIA10. Embudo activo y recorrido en la demo rechazando todo.
- ✅ **26/12: PDF de Retrato borrados y 8 ebooks generados con la IA de Impul** (estilo Editorial, provisorios, pedido de Santiago): principal 57 págs. con los 33 días, menú 35, sueño 30, express 31, Asistente 52, Rostro 37, Reír 61, Piernas 42. Copias en `~/Desktop/maestra-caro-ar/producto/`; descripciones usadas en `OUTPUTS/scripts-quiz/pilates-con-maria-ar/descripciones-ebooks.json`.
- 📝 Título y descripción de los ads (traducción del único texto que usan los 132 de Brasil): `OUTPUTS/2026-12-26-descripcion-ads-pilates-con-maria-AR.md`.
- ⏸️ **26/12: Santiago lo deja así por ahora.** Próximo paso cuando lo retome: app de entrega con los 33 días completos (varios del final, como 25, 31 y 32, casi no traen ejercicios) y Rosario en audio.
- ⚠️ El quiz y el VSL prometen **aplicación, Rosario guiado en audio con la voz de Caro y chat**: el PDF no los trae. Resolver antes de prender anuncios. Mercado Pago ya está conectado; pixel y dominio los pone Santiago.

## Embudo
- **Quiz** de 29 pantallas y oferta al final. El precio del VSL se dice en el segundo **244**: ahí aparece la oferta (`segundosParaLiberarOferta`). Para verla sin esperar: `?previa=oferta`.
- **VSL** de 4:35, vertical. Santiago pidió acelerarlo a ×1,25 (26/12/2026).
- Cuentas iguales en VSL y quiz: 33 clases $235.000 · Rosario guiado y 33 oraciones $93.000 · alimentación $69.000 · chat $46.000 · regalos $28.000 = $471.000 → **$17.990**.
- 3 regalos: Menú Liviano de los Viernes, Guía del Sueño con Oración de la Noche, Entrenamiento Express de 6 Minutos.
- **Pospagos** (molde argentino, DS al 50 %): El Asistente de la Maestra Caro $32.990 → Rostro Sereno (gimnasia facial) $23.990 → Reír sin Miedo (piso pélvico) $15.990 → Piernas Livianas $16.990. Son dolores que el front no toca. En las estadísticas de Impul las etiquetas «UpSell 1/2» y «DownSell 1/2» quedaron cruzadas por la copia; el orden real es éste.
- **Checkout:** banner, bloque de abajo con preguntas y garantía, y cartel del 10 % a los 2 minutos (cupón `MARIA10`, $16.191).

## Aprendizajes de producción
- **Música:** 9 de los 10 originales copiados son voz sola; sólo el de PM04 tiene música muy baja. Medido por el silencio entre frases.
- `file_upload` no lee el Escritorio: copiar antes a `.subida/`.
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
