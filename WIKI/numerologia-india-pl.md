# Numerología India PL — Starożytny Rytuał Numerologii Indyjskiej (Polonia)

> Réplica en polaco de [[numerologia-india-he]]: mismo quiz, mismo VSL plano por plano y misma tienda con pospagos. Hecho el 02/01/2027. VSL de Panda en vivo. Faltan cobro, pixel y dominio. Palabra clave: **NUMEROLOGIA PL**.

## Ideas clave
- **Pedido de Santiago:** «mismo proceso que utilizaste para hacer los otros idiomas». Sólo embudo y VSL: **los anuncios no** (lo aclaró el 02/01).
- **Precio:** US$ 16,90 en Impul. En el VSL y las placas dice 71,90 zł porque el guion suma las cifras (7+1+9+0 = 17 → 8). Tachado 300 zł, consulta 300 a 500 zł. Cambio del 02/01: 1 US$ = 4,199 zł.
- Cambian sólo Bydgoszcz, Poznań, Szczecin, Gdynia y Bożena, la moneda y el tramo del precio.

## Archivos
- VSL: `~/Desktop/numerologia/numerologia-pl/vsl/vsl-numerologia-pl.mp4` (720x1280, 1307,8 s (21:48)). **Botón: segundo 1224.**
- Quiz: `~/Desktop/numerologia/numerologia-pl/landing/index.html`; copia en `OUTPUTS/2027-01-02-quiz-numerologia-PL.html`.
- Guion PL + ES: `OUTPUTS/2027-01-02-guion-vsl-numerologia-PL.md`.
- Ebooks: `~/Desktop/numerologia/numerologia-pl/ebooks/`.
- Scripts: `OUTPUTS/scripts-vsl/numerologia-it-pl/` y `OUTPUTS/scripts-quiz/numerologia-it-pl/`; el taller compartido es `~/Desktop/numerologia/numerologia-fr/.taller/` (archivos terminados en 4; primer argumento `it` o `pl`).

## Tienda
- **https://numerologia-indyjska.impultienda.ar** · copia de `indisk-numerologi`; checkout y pestaña sin bandera ni siglas.
- Principal US$ 16,90 + 3 regalos. Pospagos **activos**, recorridos en demo rechazando todo: 59,90 · 39,90 · 20,90 · 59,90, con ruleta al 50 %.
- Banner propio, botón «Chcę mój rytuał», página de gracias en polaco.
- **VSL de Panda en vivo desde el 02/01/2027**, botón en el segundo 1224 (probado con el reproductor real: oculto 2 s antes, visible 1 s después). Para cambiarlo: el quiz de la tienda usa imágenes alojadas, así que se reemplaza sólo el iframe dentro de `<template id="vsl-template">` en el panel; copia local en `~/Desktop/numerologia/numerologia-pl/.taller/quiz/embed.txt` + `quiz/arma4.py`.

## Producción
- Voz Despina, Gemini 3.8 Flash TTS en AI Studio web, un solo modelo.
- HeyGen Avatar 6 Estándar 720p, 4 tramos, **160 (42 + 45 + 38 + 35) créditos**.
- Controles: labios con 0 cuadros de desfase en los 44 planos; 9 de cada 10 subtítulos a 0,15 s o menos de la voz.

## Aprendizajes
- Los de [[numerologia-india-hr]] valen enteros. Nuevos de esta tanda:
- **El generador rompe el polaco:** corre las tildes y separa letras. `tienda/repasa3.py` recompone todos los párrafos; mirar las páginas igual.
- **Una foto del generador no tenía nada que ver con el tema** (salía un dentista): mirar todas las fotos del libro. Se cambian con `fotos.json`.
- **En HeyGen, después de «Generar» esperar unos 20 s en la página.** Si se navega antes, queda en borrador y no se genera.
- **El plano 66 del original también deja una franja gris detrás del subtítulo.** En IT y PL se reemplazó por el 127. En HR se ve; HE, FR, DA y NL usan el mismo clip, revisar si se rehacen.
- Las subidas de PDF a Impul fallan a veces con «Failed to fetch»: bajar cada uno y compararlo con el local antes de darlo por subido.

## App de entrega (02/01/2027)
- **https://numerologia-indyjska-app.impultienda.ar/** · sin login; es el «Link de descarga externa» del producto principal, así que el mail de compra manda la app y no el PDF. Los 3 regalos siguen como PDF y además están dentro de la app.
- La clienta pone nombre y fecha y sale su lectura: destino, día y planeta, nombre, los tres bloqueos medidos en sus letras, número maestro (**el mismo que le dio el quiz**), año personal 2027, ritual de 3 noches + 4.ª mañana + 7 días, calendario 2027 que se agrega al celular, revisión de nombre y firma, hojas y PDF para imprimir, y un video del ritual cortado del VSL.
- Los 4 pospagos van en la app con su link a `/checkout?p=<id>` y el checkout muestra la tapa, el título y el precio de cada uno. **Precios escritos a mano:** si cambian, regenerar app y checkout.
- Motor y pruebas: `OUTPUTS/scripts-quiz/numerologia-app/` (`build.py`, `checkout.py`, `prueba.py`, `prueba_ck.py`). Copia para pegar en `~/Desktop/numerologia/numerologia-pl/app/`.
- Detalle del molde: [[app-de-entrega-area-impul]].

## Preguntas abiertas
- ⚠️ Testimonios inventados por el original, con rótulo «Historia ilustracyjna». La historia de Bożena también es inventada y va sin rótulo. Reemplazar por reales antes de pautar.
- ⚠️ El guion dice que Anaya hace cada cálculo en persona, «no es un robot». La app sí da una lectura distinta para cada clienta, pero la calcula sola: esa frase sigue sin ser literal. Decide Santiago si se cambia.
- Sin revisión de hablante nativo.

## Relacionado
[[numerologia-india-he]] · [[numerologia-india-fr]] · [[numerologia-india-da]] · [[numerologia-india-hr]] · [[numerologia-india-nl]] · [[numerologia-india-it]] · [[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat (02/01/2027) y taller de la versión hebrea.
