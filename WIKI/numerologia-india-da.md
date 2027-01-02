# Numerología India DA — Det Gamle Indiske Numerologiritual (Dinamarca)

> Réplica en danés de [[numerologia-india-he]]: mismo quiz, mismo VSL plano por plano y misma tienda con pospagos. Hecho el 31/12/2026. VSL de Panda en vivo. Faltan cobro, pixel, dominio y anuncios. Palabra clave: **NUMEROLOGIA DA**.

## Ideas clave
- **Pedido de Santiago:** «el mismo embudo y VSL que hicimos, exactamente igual».
- **Precio:** US$ 16,90 en Impul. En el VSL y las placas dice 119,60 kr. porque el guion suma las cifras (1+1+9+6 = 17 → 8). Tachado 500 kr., consulta 500 a 800 kr. Al cambio del 31/12 (7,0524) US$ 16,90 son 119,19 kr..
- Cambian sólo Aarhus, Odense, Aalborg, Esbjerg y Kirsten, la moneda y el tramo del precio.

## Archivos
- VSL: `~/Desktop/numerologia/numerologia-da/vsl/vsl-numerologia-da.mp4` (720x1280, 1191,5 s (19:51)). **Botón: segundo 1112.**
- Quiz: `~/Desktop/numerologia/numerologia-da/landing/index.html`; copia en `OUTPUTS/2026-12-31-quiz-numerologia-DA.html`.
- Guion DA + ES: `OUTPUTS/2026-12-31-guion-vsl-numerologia-DA.md`.
- Título y descripción de los ads (DA + ES): `OUTPUTS/2026-12-31-descripcion-ads-numerologia-DA.md`.
- Ebooks: `~/Desktop/numerologia/numerologia-da/ebooks/`.
- Scripts: `OUTPUTS/scripts-vsl/numerologia-fr-da/` y `OUTPUTS/scripts-quiz/numerologia-fr-da/`; el taller compartido es `~/Desktop/numerologia/numerologia-fr/.taller/` (primer argumento `fr` o `da`).

## Tienda
- **https://indisk-numerologi.impultienda.ar** · copia de `numerologia-hodit`; checkout y pestaña sin bandera ni siglas.
- Principal US$ 16,90 + 3 regalos. Pospagos **activos**, recorridos en demo rechazando todo: 59,90 · 39,90 · 20,90 · 59,90, con ruleta al 50 %.
- Banner propio, botón «Få mit ritual», página de gracias en danés.
- **VSL de Panda en vivo desde el 31/12/2026**, botón en el segundo 1112. Para cambiarlo: iframe (sin el div de afuera) en `~/Desktop/numerologia/numerologia-da/.taller/quiz/embed.txt`, correr `quiz/arma.py` y pegar de nuevo.

## Producción
- Voz Despina, Gemini 3.8 Flash TTS en AI Studio web, un solo modelo. Coincidencia con el guion: 95,6 a 99,1 %.
- HeyGen Avatar 6 Estándar 720p, 4 tramos, **142 (38 + 39 + 35 + 30) créditos**.
- Controles: labios con 0 cuadros de desfase en los 44 planos; subtítulos a menos de 0,15 s; sin restos de los viejos.
- El plano 142 del original dejaba un parche gris detrás del subtítulo: se reemplazó por el 68. El hebreo todavía lo tiene.

## Aprendizajes
- **Copiar una tienda deja el idioma de la original.** Cambiarlo en Configuración → General **antes** de generar ebooks: la IA escribe en el idioma de la tienda, y si viene del hebreo la landing sale de derecha a izquierda.
- **La IA de Impul escribe el francés en «vous»** aunque se le prohíba. Se corrige sobre el PDF con `tienda/repasa.py`, que reescribe cada párrafo en su lugar y rechaza cambios de números.
- **Controlar siempre la corrección con IA:** `chkrep.py` (párrafos corridos al vecino) y `largo.py` (textos cortados que la IA completó y quedan duplicados). En francés, «vous» es correcto cuando habla de la pareja («Ensemble, vous pouvez»): `pareja.py`.
- **Subir PDF a Impul de a uno:** varios a la vez dan «Failed to fetch» y queda el viejo sin que se note. Bajar cada uno y comparar el tamaño exacto.
- Poner en la ficha los datos ya resueltos (tabla de 10 terminaciones, 12 nombres calculados, 45 combinaciones, 90 días) evita que la IA corte o invente.

## App de entrega (31/12/2026)
- **https://indisk-numerologi-app.impultienda.ar/** · sin login; es el «Link de descarga externa» del producto principal, así que el mail de compra manda la app y no el PDF. Los 3 regalos siguen como PDF y además están dentro de la app.
- La clienta pone nombre y fecha y sale su lectura: destino, día y planeta, nombre, los tres bloqueos medidos en sus letras, número maestro (**el mismo que le dio el quiz**), año personal 2027, ritual de 3 noches + 4.ª mañana + 7 días, calendario 2027 que se agrega al celular, revisión de nombre y firma, hojas y PDF para imprimir, y un video del ritual cortado del VSL.
- Los 4 pospagos van en la app con su link a `/checkout?p=<id>` y el checkout muestra la tapa, el título y el precio de cada uno. **Precios escritos a mano:** si cambian, regenerar app y checkout.
- Motor y pruebas: `OUTPUTS/scripts-quiz/numerologia-app/` (`build.py`, `checkout.py`, `prueba.py`, `prueba_ck.py`). Copia para pegar en `~/Desktop/numerologia/numerologia-da/app/`.
- Detalle del molde: [[app-de-entrega-area-impul]].

## Preguntas abiertas
- ⚠️ Testimonios inventados por el original, con rótulo «Illustrativ historie». La historia de Kirsten también es inventada y va sin rótulo. Reemplazar por reales antes de pautar.
- ⚠️ El guion dice que Anaya hace cada cálculo en persona, «no es un robot». Desde el 31/12 la app sí da una lectura distinta para cada clienta, pero la calcula sola: esa frase sigue sin ser literal. Decide Santiago si se cambia.
- Sin revisión de hablante nativo.

## Relacionado
[[numerologia-india-he]] · [[numerologia-india-fr]] · [[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat (31/12/2026) y taller de la versión hebrea.
