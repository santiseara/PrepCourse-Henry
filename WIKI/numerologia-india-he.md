# Numerología India HE — הטקס העתיק של הנומרולוגיה ההודית (Israel)

> Clon hebreo de `numerologiaindia.online`: quiz + VSL de 20:42 con el mismo guion, frase por frase. Quiz, VSL y tienda publicados el 30/12/2026; faltan cobro, pixel, dominio y anuncios. Palabra clave: **NUMEROLOGIA HE**.

## Ideas clave
- **Pedido:** mismo guion que el original, mismo avatar (Anaya), HeyGen sólo donde habla a cámara y el resto reusado del original con los subtítulos borrados.
- **Precio:** Santiago pidió US$ 16,90 en shékels. Cambio del 30/12: 3,3175 → 56,07 ₪. En VSL y placas dice **56,60 ₪** porque el guion suma las cifras del precio (5+6+6 = 17 → 8). En Impul se carga **US$ 16,90**.
- Único cambio de texto: ciudades (Haifa, Beer Sheva, Netanya, Ashkelon), Graciela → Orit y moneda.

## Archivos
- VSL: `~/Desktop/numerologia/numerologia-he/vsl/vsl-numerologia-he.mp4` (720x1280, 1241,8 s). **Botón: segundo 1156.**
- Quiz: `~/Desktop/numerologia/numerologia-he/landing/index.html` (135 KB, RTL, sin mail, botón a `/checkout` con UTM). Copia en `OUTPUTS/2026-12-30-quiz-numerologia-HE.html`.
- Guion HE + ES: `OUTPUTS/2026-12-30-guion-vsl-numerologia-HE.md`.
- Taller: `.taller/`; scripts en `OUTPUTS/scripts-vsl/numerologia-he/` y `OUTPUTS/scripts-quiz/numerologia-he/`.

## Tienda (30/12/2026)
- **https://numerologia-hodit.impultienda.ar** · «🇮🇱 (NI) הטקס העתיק של הנומרולוגיה ההודית»; checkout y pestaña sin bandera ni siglas. Quiz con el embed de Panda pegado y verificado en vivo.
- Principal US$ 16,90 + 3 regalos: nombre, fechas 2027 y hojas de cálculo para imprimir.
- Pospagos **activos** y recorridos en demo rechazando todo: 21 rituales 59,90 · números de la familia 39,90 · cortar el lazo familiar 20,90 · diario de 90 días 59,90. Downsells con ruleta al 50 %.
- Checkout con banner propio, botón «לקבל את הטקס שלי» y vista de Israel en hebreo. Página de gracias en hebreo. El mail de entrega de Impul no se revisó como llega a un comprador de Israel (la vista previa sale en español).
- Ebooks en `~/Desktop/numerologia/numerologia-he/ebooks/`. Textos y scripts en `OUTPUTS/scripts-quiz/numerologia-he/tienda/`.
- **Falta (de Santiago):** pixel y dominio. El checkout ya mostraba Google Pay y tarjeta el 31/12/2026 (cobro conectado).

## Ebooks: qué se corrigió
- La IA dejó sin tabla la página 27 del principal (número maestro): rehecha con las 10 terminaciones.
- Regalos 2 y 3 hechos por script (`libros.py`): las fechas de 2027 se calculan, no las inventa la IA.
- El diario de 90 días venía cortado en el día 75: agregados los días 76 a 90 y el cierre.
- Mezcla de masculino y femenino («את/ה») corregida en las páginas encontradas, y 3 fotos fuera de tema cambiadas (`parche.py`, `fotos.py`).

## Producción
- 202 planos: 44 de avatar (7:08), 143 de b-roll reusado, 15 placas nuevas en hebreo.
- HeyGen: Avatar 6 Estándar 720p, 4 tramos, **153 créditos** (40 + 41 + 37 + 35) en la cuenta de Damián. Avatar guardado: «NUMEROLOGIA Anaya».
- Voz Despina, AI Studio web: bloques 0-9 con 3.8 Flash TTS y 10-15 con 3.8 Flash Lite (se acabó la cuota). Tono +7 % en la segunda parte.
- Controles: labios 0 cuadros de desfase en los 44 planos; subtítulos a 0,05 s de mediana; sin restos de los viejos.

## Aprendizajes
- La web de HeyGen bloquea `127.0.0.1`: el audio entra creando un `<input type=file>` propio, `file_upload` ahí y soltando el archivo sobre el botón «Elige un archivo de audio».
- HeyGen agrega 0,8 s exactos al inicio de cada audio subido.
- Borrar subtítulos: máscara por color + contorno negro, relleno TELEA y desenfoque suave; sobre papel blanco no alcanza y conviene cambiar la toma. Revisar la franja ampliada de **todos** los planos, no sólo la hoja general.
- **Ebooks con IA de Impul:** releer siempre índice, tablas, último capítulo y fotos. Fallan en tablas, listas numeradas largas y fechas; eso conviene hacerlo por script y subir el PDF.
- Reemplazar un PDF: cada tarjeta de «Diseño de ebooks» tiene un `input` de PDF oculto; `file_upload` de a uno y comprobar el tamaño bajándolo.
- Al copiar una tienda revisar también el texto del botón del checkout y la página de gracias: quedan los de la oferta vieja.
- El plano del auto (120) ya trae una franja borrosa en el original.

## App de entrega (31/12/2026)
- **https://numerologia-hodit-app.impultienda.ar/** · sin login; es el «Link de descarga externa» del producto principal, así que el mail de compra manda la app y no el PDF. Los 3 regalos siguen como PDF y además están dentro de la app.
- La clienta pone nombre y fecha y sale su lectura: destino, día y planeta, nombre, los tres bloqueos medidos en sus letras, número maestro (**el mismo que le dio el quiz**), año personal 2027, ritual de 3 noches + 4.ª mañana + 7 días, calendario 2027 que se agrega al celular, revisión de nombre y firma, hojas y PDF para imprimir, y un video del ritual cortado del VSL.
- Los 4 pospagos van en la app con su link a `/checkout?p=<id>` y el checkout muestra la tapa, el título y el precio de cada uno. **Precios escritos a mano:** si cambian, regenerar app y checkout.
- Motor y pruebas: `OUTPUTS/scripts-quiz/numerologia-app/` (`build.py`, `checkout.py`, `prueba.py`, `prueba_ck.py`). Copia para pegar en `~/Desktop/numerologia/numerologia-he/app/`.
- Detalle del molde: [[app-de-entrega-area-impul]].

## Preguntas abiertas
- ⚠️ Testimonios y la historia de Orit son inventados por el original. Los testimonios llevan el rótulo «סיפור להמחשה» (historia ilustrativa); Orit no. Reemplazar por reales antes de pautar.
- ⚠️ El guion dice que Anaya hace cada cálculo en persona, «no es un robot». Desde el 31/12 la app sí da una lectura distinta para cada clienta, pero la calcula sola: esa frase sigue sin ser literal. Decide Santiago si se cambia.
- Sin revisión de hablante nativo.

## Relacionado
[[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]] · [[emergency-medicine-he]] · [[internacionalizacion]]

## Fuentes
- https://www.numerologiaindia.online/ y pedido de Santiago en el chat (30/12/2026).
