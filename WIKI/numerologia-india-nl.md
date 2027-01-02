# Numerología India NL — Het Oude Indiase Numerologieritueel (Países Bajos)

> Réplica en neerlandés de [[numerologia-india-he]]: mismo quiz, mismo VSL plano por plano y misma tienda con pospagos. Hecho el 01/01/2027. VSL de Panda en vivo. Faltan cobro, pixel, dominio y anuncios. Palabra clave: **NUMEROLOGIA NL**.

## Ideas clave
- **Pedido de Santiago:** «exactamente igual, no le cambies absolutamente nada».
- **Precio:** US$ 16,90 en Impul. En el VSL y las placas dice 16,10 € porque el guion suma las cifras (1+6+1 = 8). Tachado 70 €, consulta 70 a 110 €. Mismos números que [[numerologia-india-fr]].
- Cambian sólo Groningen, Eindhoven, Tilburg, Breda e Ingrid, la moneda y el tramo del precio.

## Archivos
- VSL: `~/Desktop/numerologia/numerologia-nl/vsl/vsl-numerologia-nl.mp4` (720x1280, 1227,4 s (20:27)). **Botón: segundo 1154.**
- Quiz: `~/Desktop/numerologia/numerologia-nl/landing/index.html`; copia en `OUTPUTS/2027-01-01-quiz-numerologia-NL.html`.
- Guion NL + ES: `OUTPUTS/2027-01-01-guion-vsl-numerologia-NL.md`.
- Título y descripción de los ads (NL + ES): `OUTPUTS/2027-01-01-descripcion-ads-numerologia-NL.md`.
- Ebooks: `~/Desktop/numerologia/numerologia-nl/ebooks/`.
- Scripts: `OUTPUTS/scripts-vsl/numerologia-hr-nl/` y `OUTPUTS/scripts-quiz/numerologia-hr-nl/`; el taller compartido es `~/Desktop/numerologia/numerologia-fr/.taller/` (archivos terminados en 2 o 3; primer argumento `hr` o `nl`).

## Tienda
- **https://indiase-numerologie.impultienda.ar** · copia de `indisk-numerologi`; checkout y pestaña sin bandera ni siglas.
- Principal US$ 16,90 + 3 regalos. Pospagos **activos**, recorridos en demo rechazando todo: 59,90 · 39,90 · 20,90 · 59,90, con ruleta al 50 %.
- Banner propio, botón «Ontvang mijn ritueel», página de gracias en neerlandés.
- **VSL de Panda en vivo desde el 01/01/2027**, botón en el segundo 1154. Para cambiarlo: iframe (sin el div de afuera) en `~/Desktop/numerologia/numerologia-nl/.taller/quiz/embed.txt`, correr `quiz/arma2.py` y pegar de nuevo.

## Producción
- Voz Despina, Gemini 3.8 Flash TTS en AI Studio web, un solo modelo.
- HeyGen Avatar 6 Estándar 720p, 4 tramos, **149 (37 + 38 + 42 + 32) créditos**.
- Controles: labios con 0 cuadros de desfase en los 44 planos; subtítulos a menos de 0,15 s; sin restos de los viejos.
- El plano 142 del original dejaba un parche gris detrás del subtítulo: se reemplazó por el 68. El hebreo todavía lo tiene.

## Aprendizajes
- Los de [[numerologia-india-fr]] valen enteros. Nuevos de esta tanda:
- **Con «Link de descarga externa» puesto, el PDF que se sube no reemplaza al anterior** y el menú deja de mostrar «Descargar PDF». Orden: sacar el link, subir, verificar el tamaño y volver a poner el link.
- **Chrome limita la subida a unos 10 MB por tanda:** con varios PDF juntos no sube ninguno.
- **Orden de los pospagos:** controlar que cada id de `tiendas.json` muestre su tapa; en NL habían quedado corridos un lugar.
- En croata la IA mezcla «vi» con «ti»: revisar verbos terminados en -ite/-ate/-ete después de corregir (plural legítimo sólo con «oboje»).

## App de entrega (01/01/2027)
- **https://indiase-numerologie-app.impultienda.ar/** · sin login; es el «Link de descarga externa» del producto principal, así que el mail de compra manda la app y no el PDF. Los 3 regalos siguen como PDF y además están dentro de la app.
- La clienta pone nombre y fecha y sale su lectura: destino, día y planeta, nombre, los tres bloqueos medidos en sus letras, número maestro (**el mismo que le dio el quiz**), año personal 2027, ritual de 3 noches + 4.ª mañana + 7 días, calendario 2027 que se agrega al celular, revisión de nombre y firma, hojas y PDF para imprimir, y un video del ritual cortado del VSL.
- Los 4 pospagos van en la app con su link a `/checkout?p=<id>` y el checkout muestra la tapa, el título y el precio de cada uno. **Precios escritos a mano:** si cambian, regenerar app y checkout.
- Motor y pruebas: `OUTPUTS/scripts-quiz/numerologia-app/` (`build.py`, `checkout.py`, `prueba.py`, `prueba_ck.py`). Copia para pegar en `~/Desktop/numerologia/numerologia-nl/app/`.
- Detalle del molde: [[app-de-entrega-area-impul]].

## Preguntas abiertas
- ⚠️ Testimonios inventados por el original, con rótulo «Illustratief verhaal». La historia de Ingrid también es inventada y va sin rótulo. Reemplazar por reales antes de pautar.
- ⚠️ El guion dice que Anaya hace cada cálculo en persona, «no es un robot». La app sí da una lectura distinta para cada clienta, pero la calcula sola: esa frase sigue sin ser literal. Decide Santiago si se cambia.
- Sin revisión de hablante nativo.

## Relacionado
[[numerologia-india-he]] · [[numerologia-india-fr]] · [[numerologia-india-da]] · [[numerologia-india-hr]] · [[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat (01/01/2027) y taller de la versión hebrea.
