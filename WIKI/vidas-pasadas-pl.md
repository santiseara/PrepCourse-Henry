# Vidas Pasadas en polaco (Poprzednie Wcielenie)

> La oferta de [[vidas-pasadas]] clonada a **polaco, 66,90 zł** (los 14,90 € de Francia convertidos): 10 anuncios, quiz y VSL. Mismo molde que [[vies-anterieures-fr]] y [[vidas-pasadas-en-hu]]. Palabra clave para retomarla: **POPRZEDNIE**. Pedido de Santiago el 15/12/2026.

## Ideas clave
- **Qué entró en el pedido:** quiz, VSL y 10 ads. Después, el mismo día, tienda y ebooks. Más tarde, pospagos.
- **Precio:** 66,90 zł. En Impul se carga en dólares (unos US$ 16-17 al cambio del día; multidivisa).
- **Stack tachado 1 506 zł (−96 %):** Rytuał Spłaty Karmicznej 1 099 + Ulga Pierwszej Nocy 119 + Mapa Więzi Karmicznych 169 + Kalendarz Twoich Najsilniejszych Dni 119. Incluye la Mapa Poprzednich Wcieleń.
- **Personajes:** Elias Varela y mistrz Salim. Garantía de 30 días.
- **Guion del VSL:** mismo número de oraciones por párrafo que el AR, para trasladar el montaje. Se sacaron los testimonios inventados con plata y fechas: Teresa de Radom y Monika de Toruń van como ejemplos.

## Archivos
- Ads: `~/Desktop/Vidas Pasadas/polaco/anuncios/` (VP-PL-01 a 10) y Drive *Test de vida pasada / ADS POLONIA*.
- Guiones: `OUTPUTS/2026-12-15-ads-vidas-pasadas-PL.md`.
- Quiz: `OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py pl [iframe.txt] [segundos_oferta]` → `~/Desktop/Vidas Pasadas/polaco/landing/`.
- VSL: `~/Desktop/Vidas Pasadas/polaco/.taller/vsl/`; final en `polaco/vsl/`.
- Scripts copiados: `OUTPUTS/scripts-quiz/vidas-pasadas/ads-pl-1215/`.

## Estado
**Terminado el 15/12/2026:** 10 anuncios, quiz y VSL.
- ✅ Ads VP-PL-01 a 10 (6 videos y 4 fotos) en la carpeta y en Drive.
- ✅ VSL `polaco/vsl/VSL-POPRZEDNIE-WCIELENIE.mp4`: 13:14, 720x1280. Avatar «VA FR Elias Varela VSL», Avatar 6 Estándar 720p, 161 créditos, sin freno de moderación. Labios y voz medidos con desfase 0.
- ✅ Quiz con `SEGUNDOS_OFERTA` = 554 (9:14).
- ✅ Embed de Panda puesto (`polaco/vsl/embed-panda.txt`, id `fffd4381…`). En vivo la oferta se abre a los 554 s y el botón va a `/checkout`.
- ✅ **Ebooks** en `polaco/producto/`: Mapa Poprzednich Wcieleń (26 pág.), Prezent 2 · Mapa Więzi Karmicznych (10) y Prezent 3 · Kalendarz 2027 (12), con tapas. Generadores: `OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-pl/`.
- ✅ **Tienda** `poprzednie-wcielenie.impultienda.ar` («🇵🇱 Poprzednie Wcielenie (Vidas Pasadas)»), creada a mano en Polski: quiz, principal a US$ 16,10 (66,90 zł al cambio de 4,1541) y 2 bonos.
- ✅ **Pospagos (15/12, TSL, embudo Activo):** 4 UP + 4 DS, en US$ (tachado): *Zeszyt mistrza Salima* 22,60 (45,20) · *Dług Twoich Bliskich* 31,27 (62,54) · *Odcięcie Długu Rodowego* 16,10 (32,20) · *Elias, Każdego Dnia* 13,94 (27,88). DS con ruleta al 50 %. Demo recorrida por los dos caminos. PDFs y tapas en `polaco/producto/pospagos/`, páginas en `polaco/pospagos/paginas/`.
- ⚠️ **Distinto a los otros países, a propósito:** UP2 y UP4 describen lo que trae el PDF (no prometen trabajo de Elias en 24 h ni que conteste mensajes) y no van el testimonio de «Margaret» ni «primer dinero al día 30».
- ⏳ **Falta (Santiago):** cobro y moneda (hoy muestra «AR$ 16»), pixel y dominio.
- ⏳ **Falta:** audio del Prezent 1 «Ulga Pierwszej Nocy»; quiz y VSL lo prometen «od razu».
- ⚠️ El checkout de Impul muestra «7-dniowa gwarancja» y la oferta promete 30 días. No encontré dónde cambiarlo en Diseño de checkout.

## Lecciones
- **AI Studio web corta los tramos largos si se captura antes de que termine el run.** Todos los audios salían de ~45 s y parecían buenos. El runner tiene que esperar a que termine la generación y a que el `src` quede estable. Control obligatorio: whisper contra el guion, palabra por palabra, antes de mandar nada al avatar.
- **La voz de 2.5 Flash sale despareja entre tramos** (ritmo de 11 a 16 car/s, volumen al doble). Se empareja por tramo con `master_voz2.py`: silencios, velocidad propia (×1,05 a ×1,38) y volumen.
- **Limpiar el subtítulo quemado del b-roll:** máscara generosa (dilatación 25x27) y franja más alta para los acentos; si el fondo se mueve mucho (agua), usar otro tramo del clip.
- **Subir a Drive web:** hasta 9,36 MB entró y con 9,38 MB se cortó la carga. Recomprimir a ~8,9 MB.

- **Un tramo puede traer silencio en lugar de la última frase.** A w03 le faltaban dos oraciones y tenía 24 s mudos al final; el largo del audio parecía correcto. Controlar con `silencedetect` (silencios de más de 3 s) además de whisper. Se regeneró sólo la frase y se pegó con el volumen igualado.
- **El demuxer `concat` descartó 1 cuadro por tramo** al pegar el avatar con `setpts` (67 cuadros, 2,7 s de corrimiento al final). Pegar en H.264 crudo y exigir el número exacto de cuadros (`avatar_armar.py`, `render_fr.py`).
- **`subs_fr.py` pone el espacio francés antes de «: ? !».** En otros idiomas hay que sacarlo y mirarlo en el video.
- Control final reutilizable: `ads-pl-1215/vsl/ctrl_final.py`.

- **El checkout de Impul sale en el idioma del país del comprador.** Desde Argentina se ve en español; para controlarlo: Diseño de checkout → «Ver como otro país».
- **No reproducir videos de Panda para probar:** suenan y no se pueden mutear desde la página. Simular `panda_timeupdate` con `postMessage`.

## Preguntas abiertas
- El quiz promete un ritual personalizado y el entregable de las otras tiendas es un PDF igual para todos.
- Los 4 libros de pospago no tienen revisión de un nativo.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-vsl]] · [[vies-anterieures-fr]] · [[vidas-pasadas-en-hu]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]
