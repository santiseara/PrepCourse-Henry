# Numerología India IT — L'Antico Rituale della Numerologia Indiana (Italia)

> Réplica en italiano de [[numerologia-india-he]]: mismo quiz, mismo VSL plano por plano y misma tienda con pospagos. Hecho el 02/01/2027. VSL de Panda en vivo. Faltan cobro, pixel y dominio. Palabra clave: **NUMEROLOGIA IT**.

## Ideas clave
- **Pedido de Santiago:** «mismo proceso que utilizaste para hacer los otros idiomas». Sólo embudo y VSL: **los anuncios no** (lo aclaró el 02/01).
- **Precio:** US$ 16,90 en Impul. En el VSL y las placas dice 16,10 € porque el guion suma las cifras (1+6+1 = 8). Tachado 70 €, consulta 70 a 110 €. Mismos números que [[numerologia-india-fr]].
- Cambian sólo Verona, Bologna, Bari, Pescara y Patrizia, la moneda y el tramo del precio.

## Archivos
- VSL: `~/Desktop/numerologia/numerologia-it/vsl/vsl-numerologia-it.mp4` (720x1280, 1270,8 s (21:11)). **Botón: segundo 1189.**
- Quiz: `~/Desktop/numerologia/numerologia-it/landing/index.html`; copia en `OUTPUTS/2027-01-02-quiz-numerologia-IT.html`.
- Guion IT + ES: `OUTPUTS/2027-01-02-guion-vsl-numerologia-IT.md`.
- Ebooks: `~/Desktop/numerologia/numerologia-it/ebooks/`.
- Scripts: `OUTPUTS/scripts-vsl/numerologia-it-pl/` y `OUTPUTS/scripts-quiz/numerologia-it-pl/`; el taller compartido es `~/Desktop/numerologia/numerologia-fr/.taller/` (archivos terminados en 4; primer argumento `it` o `pl`).

## Tienda
- **https://numerologia-indiana.impultienda.ar** · copia de `indisk-numerologi`; checkout y pestaña sin bandera ni siglas.
- Principal US$ 16,90 + 3 regalos. Pospagos **activos**, recorridos en demo rechazando todo: 59,90 · 39,90 · 20,90 · 59,90, con ruleta al 50 %.
- Banner propio, botón «Ricevi il mio rituale», página de gracias en italiano.
- **VSL de Panda en vivo desde el 02/01/2027**, botón en el segundo 1189 (probado con el reproductor real: oculto 2 s antes, visible 1 s después). Para cambiarlo: el quiz de la tienda usa imágenes alojadas, así que se reemplaza sólo el iframe dentro de `<template id="vsl-template">` en el panel; copia local en `~/Desktop/numerologia/numerologia-it/.taller/quiz/embed.txt` + `quiz/arma4.py`.

## Producción
- Voz Despina, Gemini 3.8 Flash TTS en AI Studio web, un solo modelo.
- HeyGen Avatar 6 Estándar 720p, 4 tramos, **157 (43 + 43 + 37 + 34) créditos**.
- Controles: labios con 0 cuadros de desfase en los 44 planos; 9 de cada 10 subtítulos a 0,17 s o menos de la voz.

## Aprendizajes
- Los de [[numerologia-india-hr]] valen enteros. Nuevos de esta tanda:
- **El generador se saltea días en los diarios largos:** faltaban del 46 al 59. Contar del 1 al 90 antes de subir; los agrega `tienda/dias_it.py`.
- **En HeyGen, después de «Generar» esperar unos 20 s en la página.** Si se navega antes, queda en borrador y no se genera.
- **El plano 66 del original también deja una franja gris detrás del subtítulo.** En IT y PL se reemplazó por el 127. En HR se ve; HE, FR, DA y NL usan el mismo clip, revisar si se rehacen.
- Las subidas de PDF a Impul fallan a veces con «Failed to fetch»: bajar cada uno y compararlo con el local antes de darlo por subido.

## App de entrega (02/01/2027)
- **https://numerologia-indiana-app.impultienda.ar/** · sin login; es el «Link de descarga externa» del producto principal, así que el mail de compra manda la app y no el PDF. Los 3 regalos siguen como PDF y además están dentro de la app.
- La clienta pone nombre y fecha y sale su lectura: destino, día y planeta, nombre, los tres bloqueos medidos en sus letras, número maestro (**el mismo que le dio el quiz**), año personal 2027, ritual de 3 noches + 4.ª mañana + 7 días, calendario 2027 que se agrega al celular, revisión de nombre y firma, hojas y PDF para imprimir, y un video del ritual cortado del VSL.
- Los 4 pospagos van en la app con su link a `/checkout?p=<id>` y el checkout muestra la tapa, el título y el precio de cada uno. **Precios escritos a mano:** si cambian, regenerar app y checkout.
- Motor y pruebas: `OUTPUTS/scripts-quiz/numerologia-app/` (`build.py`, `checkout.py`, `prueba.py`, `prueba_ck.py`). Copia para pegar en `~/Desktop/numerologia/numerologia-it/app/`.
- Detalle del molde: [[app-de-entrega-area-impul]].

## Preguntas abiertas
- ⚠️ Testimonios inventados por el original, con rótulo «Storia illustrativa». La historia de Patrizia también es inventada y va sin rótulo. Reemplazar por reales antes de pautar.
- ⚠️ El guion dice que Anaya hace cada cálculo en persona, «no es un robot». La app sí da una lectura distinta para cada clienta, pero la calcula sola: esa frase sigue sin ser literal. Decide Santiago si se cambia.
- Sin revisión de hablante nativo.

## Relacionado
[[numerologia-india-he]] · [[numerologia-india-fr]] · [[numerologia-india-da]] · [[numerologia-india-hr]] · [[numerologia-india-nl]] · [[numerologia-india-pl]] · [[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat (02/01/2027) y taller de la versión hebrea.
