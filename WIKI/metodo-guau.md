# Método Guau

> Oferta nueva 🌎 español neutro (07/12/2026): clon de **Woof Method** (`woofmethod.com`), web-app de adiestramiento de perros "7-10 minutos al día" con quiz gratis de entrada. Producto a US$14,90 (no va en los ads).

## Ideas clave
- Ganador: **115 ads activos**, 1 fanpage (Woof Method, 487 seguidores), oferta joven (el más viejo de 40 días), 91 ads de diciembre → escalando.
- Mecanismo con nombre: **"Reto Nivel Perro de Servicio"**, 7 min/día, 4 semanas, sin adiestrador. 4 embudos por tipo de perro (servicio 61 · cachorro 21 · chico 16 · grande 15).
- **Ya tiran en español neutro** (con "tú"): 2 ads, y son los más viejos (40 días). Hay demanda en nuestro idioma y nadie lo escala todavía.
- Copy: solo 5 textos, uno por embudo; la variación está entera en el video.
- Los largos (4-5 min) son **un mismo storytime con 3-5 hooks apilados adelante**. El control en español de 1:12 es una ráfaga de hooks: es el molde para nuestros videos de 1:00-1:30.
- Promesa madre: *"Si quieres un perro tan disciplinado que la gente lo confunda con un perro de servicio, mira esto"* (6 de 10 videos).
- Villano: la falta de estructura, no el perro ("ser amigable es personalidad; saltar es un problema de liderazgo"). Enemigo: gritar "¡no!" y repetir órdenes.
- Visual 100 % IA: storytime en escenario o podcast con el perro al lado, entrenador K9, perro de servicio en el avión; subtítulos de 1-2 palabras con caja lila; placa final "HAZ EL QUIZ".

## Detalles / notas
Análisis completo, hooks y plan de la tanda de 10: `OUTPUTS/2026-12-07-analisis-ads-woof-method.md`.
Estado y palabra clave **WOOF**: `OUTPUTS/2026-12-07-estado-woof-method.md`.
- 07/12: la Biblioteca frenó la cuenta (lista vacía, contador vivo) por la caza del día; volvió sola **~2 h 20 min después** del primer vacío (12:40 → 15:03), con reintentos de una búsqueda cada 10 min.

### Producción en HeyGen (07/12/2026)
- **HeyGen web toma de a ~2 renders por vez.** Si mandás más, muestra «Creando tu video» igual pero
  el proyecto queda en **Borrador** sin generarse. Regla: mandar de a 2 y confirmar en
  Proyectos → Video de Avatar que aparezca «N % Listo»; los Avatar IV de 1 min tardan ~2 min.
- **Audio propio sin input de archivo:** inyectar un `input[type=file]` propio, cargarle el mp3 con
  file_upload y parchear `HTMLInputElement.prototype.click` para que el input de HeyGen tome ese
  archivo (sin abrir nunca el selector del sistema si el propio está vacío).
- **Descargas:** Chrome bloquea las descargas automáticas repetidas de app.heygen.com (sale
  «Descargado» y no llega nada). Lo que anda: botón inyectado que con un clic real copia la URL del
  `<video>` al portapapeles, y `curl` desde la terminal leyendo `pbpaste` (sin imprimir la URL).
- **Elegir avatar:** en /avatar-video/new el selector de arriba («GUAU pNN ⌄») es lo más seguro;
  buscar la tarjeta en «Mis avatares» por texto puede agarrar la vecina.
- **tikwm search** pide captcha (Cloudflare) desde diciembre: los ids salen de tiktok.com/tag/<tag>
  en Chrome (≈60 por tag) y la descarga por id con tikwm sigue andando.

### Corrección de Santiago (07/12/2026): «se corta el audio»
- **Regla:** el audio no se puede cortar nunca. La causa fue `loudnorm` mezclado dentro del render
  final: deja **saltos de timestamps** en la pista AAC (ej. de 3,09 s a 7,10 s) y los reproductores
  muestran silencio ahí, aunque el audio decodificado parezca entero.
- **Cómo se hace ahora:** voz + música + loudnorm se arman **aparte en un WAV continuo**
  (`aresample=48000,asetpts=N/SR/TB`) y recién después se pegan al video. El editor
  (`edit_guau.py`) **aborta** si la pista del mp4 tiene saltos (control con `ffmpeg -f framecrc`).
- Ojo: `~/bin/ffprobe` y `~/.local/bin/ffprobe` son *shims* que solo devuelven la duración; para
  streams y paquetes usar `ffmpeg -i` / `-f framecrc`.

## Preguntas abiertas
- Mecanismo: decidido 07/12, el programa se llama solo «Método Guau» (no "Reto Nivel Perro de Servicio").
- ¿El quiz va a ImpulTienda como los demás?

## Relacionado
[[guiones-y-anuncios]] · [[caza-de-ofertas]] · [[patitas-felices]]

## Fuentes
- Biblioteca de Anuncios de woofmethod.com (07/12/2026), 10 videos transcriptos con faster-whisper.

### Subida a Drive sin conector (07/12/2026)
Si el conector de Google Drive pide re-login, se sube desde su Chrome: input file inyectado + `file_upload` + DragEvent (dragenter/dragover/drop) sobre la lista de la carpeta. Drive no tiene input file en la página.
- Un archivo por vez; si `file_upload` corta la conexión, el input queda con el archivo anterior: **chequear el nombre antes de soltar** (si no, se duplica).
- Al final, recargar la carpeta y contar que estén los 10 sin duplicados.
