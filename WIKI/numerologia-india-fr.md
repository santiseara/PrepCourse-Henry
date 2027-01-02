# Numerología India FR — L'Ancien Rituel de Numérologie Indienne (Francia)

> Réplica en francés de [[numerologia-india-he]]: mismo quiz, mismo VSL plano por plano y misma tienda con pospagos. Hecho el 31/12/2026. VSL de Panda en vivo. Faltan cobro, pixel, dominio y anuncios. Palabra clave: **NUMEROLOGIA FR**.

## Ideas clave
- **Pedido de Santiago:** «el mismo embudo y VSL que hicimos, exactamente igual».
- **Precio:** US$ 16,90 en Impul. En el VSL y las placas dice 16,10 € porque el guion suma las cifras (1+6+1 = 8). Tachado 70 €, consulta 70 a 110 €. Al cambio del 31/12 (0,9431) US$ 16,90 son 15,94 €.
- Cambian sólo Lille, Toulouse, Nantes, Brest y Martine, la moneda y el tramo del precio.

## Archivos
- VSL: `~/Desktop/numerologia/numerologia-fr/vsl/vsl-numerologia-fr.mp4` (720x1280, 1157,8 s (19:18)). **Botón: segundo 1087.**
- Quiz: `~/Desktop/numerologia/numerologia-fr/landing/index.html`; copia en `OUTPUTS/2026-12-31-quiz-numerologia-FR.html`.
- Guion FR + ES: `OUTPUTS/2026-12-31-guion-vsl-numerologia-FR.md`.
- Ebooks: `~/Desktop/numerologia/numerologia-fr/ebooks/`.
- Scripts: `OUTPUTS/scripts-vsl/numerologia-fr-da/` y `OUTPUTS/scripts-quiz/numerologia-fr-da/`; el taller compartido es `~/Desktop/numerologia/numerologia-fr/.taller/` (primer argumento `fr` o `da`).

## Tienda
- **https://numerologie-indienne.impultienda.ar** · copia de `numerologia-hodit`; checkout y pestaña sin bandera ni siglas.
- Principal US$ 16,90 + 3 regalos. Pospagos **activos**, recorridos en demo rechazando todo: 59,90 · 39,90 · 20,90 · 59,90, con ruleta al 50 %.
- Banner propio, botón «Recevoir mon rituel», página de gracias en francés.
- **VSL de Panda en vivo desde el 31/12/2026**, botón en el segundo 1087. Para cambiarlo: iframe (sin el div de afuera) en `~/Desktop/numerologia/numerologia-fr/.taller/quiz/embed.txt`, correr `quiz/arma.py` y pegar de nuevo.

## Producción
- Voz Despina, Gemini 3.8 Flash TTS en AI Studio web, un solo modelo. Coincidencia con el guion: 97,3 a 99,2 %.
- HeyGen Avatar 6 Estándar 720p, 4 tramos, **145 (39 + 39 + 35 + 32) créditos**.
- Controles: labios con 0 cuadros de desfase en los 44 planos; subtítulos a menos de 0,15 s; sin restos de los viejos.
- El plano 142 del original dejaba un parche gris detrás del subtítulo: se reemplazó por el 68. El hebreo todavía lo tiene.

## Aprendizajes
- **Copiar una tienda deja el idioma de la original.** Cambiarlo en Configuración → General **antes** de generar ebooks: la IA escribe en el idioma de la tienda, y si viene del hebreo la landing sale de derecha a izquierda.
- **La IA de Impul escribe el francés en «vous»** aunque se le prohíba. Se corrige sobre el PDF con `tienda/repasa.py`, que reescribe cada párrafo en su lugar y rechaza cambios de números.
- **Controlar siempre la corrección con IA:** `chkrep.py` (párrafos corridos al vecino) y `largo.py` (textos cortados que la IA completó y quedan duplicados). En francés, «vous» es correcto cuando habla de la pareja («Ensemble, vous pouvez»): `pareja.py`.
- **Subir PDF a Impul de a uno:** varios a la vez dan «Failed to fetch» y queda el viejo sin que se note. Bajar cada uno y comparar el tamaño exacto.
- Poner en la ficha los datos ya resueltos (tabla de 10 terminaciones, 12 nombres calculados, 45 combinaciones, 90 días) evita que la IA corte o invente.

## App de entrega (31/12/2026)
- **https://numerologie-indienne-app.impultienda.ar/** · sin login; es el «Link de descarga externa» del producto principal, así que el mail de compra manda la app y no el PDF. Los 3 regalos siguen como PDF y además están dentro de la app.
- La clienta pone nombre y fecha y sale su lectura: destino, día y planeta, nombre, los tres bloqueos medidos en sus letras, número maestro (**el mismo que le dio el quiz**), año personal 2027, ritual de 3 noches + 4.ª mañana + 7 días, calendario 2027 que se agrega al celular, revisión de nombre y firma, hojas y PDF para imprimir, y un video del ritual cortado del VSL.
- Los 4 pospagos van en la app con su link a `/checkout?p=<id>` y el checkout muestra la tapa, el título y el precio de cada uno. **Precios escritos a mano:** si cambian, regenerar app y checkout.
- Motor y pruebas: `OUTPUTS/scripts-quiz/numerologia-app/` (`build.py`, `checkout.py`, `prueba.py`, `prueba_ck.py`). Copia para pegar en `~/Desktop/numerologia/numerologia-fr/app/`.
- Detalle del molde: [[app-de-entrega-area-impul]].

## Preguntas abiertas
- ⚠️ Testimonios inventados por el original, con rótulo «Histoire illustrative». La historia de Martine también es inventada y va sin rótulo. Reemplazar por reales antes de pautar.
- ⚠️ El guion dice que Anaya hace cada cálculo en persona, «no es un robot». Desde el 31/12 la app sí da una lectura distinta para cada clienta, pero la calcula sola: esa frase sigue sin ser literal. Decide Santiago si se cambia.
- Sin revisión de hablante nativo.

## Relacionado
[[numerologia-india-he]] · [[numerologia-india-da]] · [[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat (31/12/2026) y taller de la versión hebrea.
