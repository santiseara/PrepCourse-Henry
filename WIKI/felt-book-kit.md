# Felt Book Kit — libros sensoriales de fieltro (mercado inglés)

> Clon de **FeltProfit MasterKit** (página Feltprofit, `view_all_page_id=1124883217371581`, ~170 ads activos desde el 27/11/2026, ya corriendo en EN, FR, IT, PT, ES, NL y TH). Kit digital de moldes de fieltro a tamaño real para hacer libros sensoriales (quiet books). Tanda 1: 10 guiones en inglés el 11/12/2026.

## Ideas clave
- **El cuerpo ganador es el "first book weekend plan"**: viernes imprimís, sábado cortás (cada pieza numerada), domingo cierre/botones/tapa, domingo a la noche el libro terminado. Es el más duplicado (el POV "Sunday night" corre 9 veces).
- Entregables que nombran siempre: **300+ moldes a tamaño real, 10 planes de libro, kit de tapa y encuadernado, curso en video para 6 libros**.
- Objeción que matan: "no sé coser" → "si sabés cortar papel, podés hacer esto", sin máquina de coser.
- El primary text dominante es corto: *"The felt book you saved on Pinterest? Here's the full pattern…"* (Pinterest como enemigo, igual que [[christmas-stitch-kit]]).
- Ellos dicen precio ($27 en US, R$47, 19 €); en nuestros guiones se saca y su marca pasa a "this kit".
- Dominios: shop./za./br./fr./pt./es.feltprofitmasterkit.com y `feltprofit-it.impultienda.ar` (también usan Impul).

## Tanda 1 (11/12/2026)
- Pedido de Santiago: *"Agarrá sus mejores guiones y hagámoslos exactamente iguales, variando un poquito el hook, pero el resto tiene que ser igual."*
- Se transcribieron sus 12 videos en inglés de más impresiones (whisper local) y se clonaron sus **10 guiones distintos**, uno por video, con el hook apenas reescrito y estructuras de apertura todas distintas ([[guiones-y-anuncios]]). Se descartó el que abre con la garantía porque repite el cuerpo de "I can't sew".
- Archivo: `OUTPUTS/2026-12-11-guiones-felt-book-kit-EN.md` (EN + ES voseo).

## Videos tanda 1 (11/12/2026) — entregados
- Santiago: *"Queda eso, las cifras tmb, haceme los videos"* → el producto se llama **"this kit"** y se mantienen sus cifras (300+ moldes, 10 planes, curso para 6 libros).
- **10 videos de voz en off**, 23 a 50 s, 720x1280. Masters en `~/Desktop/Felt Book Kit/anuncios/` (`1-…` a `10-…`) y copias livianas (~5-6 MB) en Drive `Ebook Dami / Ebook Felt Book Kit (EN) / Videos terminados` (`11-12 - N <hook>.mp4`).
- **Voz:** Despina, `gemini-3.1-flash-tts-preview`, inglés americano (estilo "mujer grabándose para una amiga, rápida y viva, nunca susurrada"). F0 190-209 Hz en las 10; el juez de Gemini le dio US nativo 9/10. 2 salieron por API y 8 por AI Studio web (cuota agotada); la 1 se rehízo porque la de API daba 216 Hz (+10 %).
- **B-roll: TikTok, no el de ellos.** Todos sus creativos son clips IA con **subtítulos quemados en cada cuadro**: no queda un plano limpio. Pool: 508 ids de `#quietbook`, `#busybook`, `#feltquietbook`, `#feltbook` → 217 bajados → filtro OCR/caras → revisión a ojo: **32 clips de fieltro, 677 s**. Afuera los quiet books **de papel** (la mitad del tag), los de personajes con licencia (Mickey, Kuromi, Hello Kitty, Bob Esponja), los letterbox y los que tienen texto.
- **Edición:** `edit_cs.py` (la de [[christmas-stitch-kit]]): hook de dos renglones blancos con borde negro arriba (y=300), subtítulos de 2 palabras en mayúscula con la que suena en amarillo a y=1440/1920, cortes de ~2,4 s, música `nastelbom` a −9. Taller y planes en `~/Desktop/Felt Book Kit/.taller/` (`hacer_planes.py`, `render.sh`, `usage.json`).

## 🐞 Lo que se aprendió en la producción
- **La búsqueda de tikwm (`/api/feed/search`) quedó detrás de Cloudflare** ("Just a moment…"); la descarga (`/api/?url=`) sigue andando. Los ids se juntan desde **las páginas de tag de TikTok en su Chrome** (`tiktok.com/tag/<tag>`, scroll + `a[href*="/video/"]`, guardados en `localStorage`). El `<a download>` desde tiktok.com no baja nada y el JS devuelve como mucho ~1000 caracteres: se sacan los ids en base36 de a 65.
- Dos descargadores en paralelo sobre la misma carpeta **se pisan el `_autores.tsv`**: uno solo, o un archivo de autores por proceso.
- En zsh los arrays empiezan en 1: el renombrado `names[$n]` corrió todos los nombres uno. Renombrar con Python.

## Preguntas abiertas
- Landing y precio de nuestra versión.

## Relacionado
[[christmas-stitch-kit]] · [[guiones-y-anuncios]] · [[scented-stones]]

## Fuentes
- Biblioteca de anuncios de Feltprofit (11/12/2026), transcripciones propias.
