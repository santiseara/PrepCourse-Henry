# Numerología India HE — הטקס העתיק של הנומרולוגיה ההודית (Israel)

> Clon hebreo de `numerologiaindia.online`: quiz + VSL de 20:42 con el mismo guion, frase por frase. Quiz y VSL terminados el 30/12/2026; faltan el embed de Panda y la tienda. Palabra clave: **NUMEROLOGIA HE**.

## Ideas clave
- **Pedido:** mismo guion que el original, mismo avatar (Anaya), HeyGen sólo donde habla a cámara y el resto reusado del original con los subtítulos borrados.
- **Precio:** Santiago pidió US$ 16,90 en shékels. Cambio del 30/12: 3,3175 → 56,07 ₪. En VSL y placas dice **56,60 ₪** porque el guion suma las cifras del precio (5+6+6 = 17 → 8). En Impul se carga **US$ 16,90**.
- Único cambio de texto: ciudades (Haifa, Beer Sheva, Netanya, Ashkelon), Graciela → Orit y moneda.

## Archivos
- VSL: `~/Desktop/numerologia-he/vsl/vsl-numerologia-he.mp4` (720x1280, 1241,8 s). **Botón: segundo 1156.**
- Quiz: `~/Desktop/numerologia-he/landing/index.html` (135 KB, RTL, sin mail, botón a `/checkout` con UTM). Copia en `OUTPUTS/2026-12-30-quiz-numerologia-HE.html`.
- Guion HE + ES: `OUTPUTS/2026-12-30-guion-vsl-numerologia-HE.md`.
- Taller: `.taller/`; scripts en `OUTPUTS/scripts-vsl/numerologia-he/` y `OUTPUTS/scripts-quiz/numerologia-he/`.

## Cómo se retoma
1. Santiago sube el VSL a Panda y pasa el embed → pegarlo (sólo el `<iframe>`) en `.taller/quiz/embed.txt` y correr `python3 .taller/quiz/arma.py`.
2. Crear la tienda «🇮🇱 (NI) הטקס העתיק של הנומרולוגיה ההודית», en hebreo y US$: principal 16,90 + «בדיקת השם» + «התאריכים הסודיים של הכסף 2027», garantía 30 días.
3. Cobro, pixel y dominio: de Santiago.

## Producción
- 202 planos: 44 de avatar (7:08), 143 de b-roll reusado, 15 placas nuevas en hebreo.
- HeyGen: Avatar 6 Estándar 720p, 4 tramos, **153 créditos** (40 + 41 + 37 + 35) en la cuenta de Damián. Avatar guardado: «NUMEROLOGIA Anaya».
- Voz Despina, AI Studio web: bloques 0-9 con 3.8 Flash TTS y 10-15 con 3.8 Flash Lite (se acabó la cuota). Tono +7 % en la segunda parte.
- Controles: labios 0 cuadros de desfase en los 44 planos; subtítulos a 0,05 s de mediana; sin restos de los viejos.

## Aprendizajes
- La web de HeyGen bloquea `127.0.0.1`: el audio entra creando un `<input type=file>` propio, `file_upload` ahí y soltando el archivo sobre el botón «Elige un archivo de audio».
- HeyGen agrega 0,8 s exactos al inicio de cada audio subido.
- Borrar subtítulos: máscara por color + contorno negro, relleno TELEA y desenfoque suave; sobre papel blanco no alcanza y conviene cambiar la toma. Revisar la franja ampliada de **todos** los planos, no sólo la hoja general.
- El plano del auto (120) ya trae una franja borrosa en el original.

## Preguntas abiertas
- ⚠️ Testimonios y la historia de Orit son inventados por el original. Los testimonios llevan el rótulo «סיפור להמחשה» (historia ilustrativa); Orit no. Reemplazar por reales antes de pautar.
- ⚠️ El guion promete que Anaya hace cada cálculo en persona, «no es un robot, no es un PDF igual para todos»: el producto tiene que cumplirlo, o hay que cambiar esas frases.
- Sin revisión de hablante nativo.

## Relacionado
[[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]] · [[emergency-medicine-he]] · [[internacionalizacion]]

## Fuentes
- https://www.numerologiaindia.online/ y pedido de Santiago en el chat (30/12/2026).
