# Carta Canalizada (FR)

> Oferta nueva para **todos los países francófonos**: la *lettre canalisée*, una lectura de tarot que llega en forma de **carta de amor escrita en primera persona, como si fuera él**. Es un clon de `cartacanalizada.com` (Brasil). Se cobra **15,90 €**. El 9/12/2026 se arrancó la primera tanda de 10 videos de test.

## Ideas clave
- **El producto del competidor.** Una tirada de tarot que se entrega como carta de amor escrita "por él", en PDF. Trae las cartas, la energía de la lectura, la carta y un consejo al final. Antes de tirar, la clienta responde preguntas de contexto.
- **Tres anunciantes con el mismo producto** en la Biblioteca (búsqueda `cartacanalizada.com`): **Yeda Serena**, **Carta Canalizada** y **Nogueira**. En total hay 66 ads: 40 videos y 15 imágenes.
- **El formato más fuerte es el de respuesta a pregunta** de Yeda. Su ad 00, *"funciona mesmo sem eu falar nada?"*, es el n.º 1 en impresiones y tiene 3 duplicados. La tarotista habla a cámara en su mesa. Los primeros ~2–3 s aparece el **sticker de preguntas de IG** con el header negro "Faça uma pergunta", y los subtítulos van **de a una palabra, amarillos con borde**.
- **Los otros formatos que se repiten:**
  - **Podcast**: mujer con micrófono (ads 10 y 20).
  - **B-roll de cartas, lacre y velas con voz en off** (ads 03, 05 y 13).
  - **Historia de clienta en voz en off** sobre vela y cartas (Nogueira).
  - **UGC testimonial**: el mismo cuerpo con varios hooks (ads 08, 11, 32 y siguientes).
  - **Demo en celular** ("Como funciona").
- **⚠️ La oferta a clonar es SOLO la de Yeda Serena: `cartacanalizada.yedaserena.com`** (corrección de Santiago, 9/12/2026: *"la página del ads library que yo te mandé tiene varias ofertas, hacé siempre los ads de esa"*). La búsqueda por `cartacanalizada.com` mezcla 3+ ofertas distintas (Yeda, `cartacanalizada.com.br`, Nogueira `cartacanalizada.online`, y cuentas sueltas). **Ningún guion, formato ni hook sale de Nogueira ni de cartacanalizada.com.br.** Los anuncios de Yeda en `competencia/ads.json` son los índices 00, 09, 10, 12, 14, 15, 19, 20, 21, 22, 23, 26, 37, 45 y 57.
  - Los videos 7-10 de la primera versión salieron de Nogueira y de cartacanalizada.com.br: se descartaron (`anuncios/_descartados_no_yeda/`) y se rehicieron sobre los ads 22, 37, 23 y 15 de Yeda.
- **Regla de Santiago para esta oferta:** *"alinearnos 100 % a su comunicación, a sus guiones. No tratemos de inventar nada. Adaptémonos a todo, al francés."*
  - El CTA "segue o meu perfil" quedó como *"clique sur le lien juste en dessous"*.
  - La entrega "no WhatsApp en 2 horas" quedó como *"directement chez toi"*: no se promete plazo ni canal.

## Tanda 1 (9/12/2026): 10 videos de test

| # | Formato | Clon de | Archivo |
|---|---|---|---|
| 1 | pregunta (sticker) | 00 Yeda | `1-ca-marche-sans-rien-raconter.mp4` |
| 2 | pregunta (sticker) | 09 Yeda | `2-revele-meme-ce-quil-cache.mp4` |
| 3 | pregunta (sticker) | 21 Yeda | `3-toutes-les-situations-amoureuses.mp4` |
| 4 | pregunta (sticker) | 19 Yeda | `4-peut-elle-se-tromper.mp4` |
| 5 | podcast | 10 Yeda | `5-comment-savoir-si-elle-a-vu-juste.mp4` |
| 6 | podcast | 20 Yeda | `6-trois-choses-que-personne-ne-te-dit.mp4` |
| 7 | pregunta (sticker) | 22 Yeda | `7-apres-la-lettre-je-fais-quoi.mp4` |
| 8 | pregunta (sticker) | 37 Yeda | `8-cest-quoi-une-lettre-canalisee.mp4` |
| 9 | título "mythe ou vérité" | 23/45 Yeda | `9-mythe-ou-verite.mp4` |
| 10 | título "de l'intérieur" | 15 Yeda | `10-comment-ca-se-passe-de-linterieur.mp4` |

- Los guiones están en francés y en español: `OUTPUTS/2026-12-09-guiones-carta-canalizada-fr.md`.
- **Voz:** 1-6 ElevenLabs **Loulou**; 7, 8 y 10 Google AI (Leda / Aoede, `gemini-3.1-flash-tts-preview`, estilo en francés, juez 10, 10 y 9,5/10); 9 HeyGen **Chantal** (se agotó el cupo diario de Gemini).
- **Avatares (cuenta HeyGen searasantiago58, por API, Avatar III a 720p ≈ 3 créditos por video):** **Sylvie** (tarotista rubia, look `fc674d5a8c007d95eac88a966500f1d8`) en 1-4 y 7-9; **Monique** (podcast, `2bcbab71262e5d8065d7a878c6ef2dc5`) en 5-6; **Claire** (morocha en escritorio luminoso, como la del ad 15, `d95748f52256f76c080ea0d70f41e1af`) en 10. Ninguna Martine. El 9/12 la web de HeyGen estuvo caída ("All workflows impaired") y Chrome no respondía: se hizo todo por la API.
- **`montar.py`** suma el formato `titulo` (serif blanco con sombra, `titulo.py`, como los ads 23 y 15 de Yeda) y pega los signos franceses ("?") a la palabra anterior para que la pregunta se detecte.
  - El juez Gemini le da 5/10 de acento. Es la voz que Santiago fijó ("usala siempre"), así que se mantuvo.
  - El plan de ElevenLabs es **Free**, que no tiene licencia comercial. Quedan ~500 créditos.
- **Avatares (HeyGen, cuenta Ebooks, motor "Sincronización de labios", 720p, ~5 créditos el video):**
  - Videos 1–4: Martine en los looks de tarot.
  - Videos 5–6: la mujer del podcast, por ahora pendiente.
- **Sticker hecho por código** (`.taller/sticker.py`): calcado de su ad 21, con "Pose-moi une question" como header.
- **B-roll:**
  - Clips de TikTok de los tags waxseal, loveletter, handwrittenletter, tarotreading y candlemagic.
  - Filtrados con OCR y caras de Vision a 2 cuadros/s (`broll/ventanas.py`): se descarta el texto quemado y las caras.
  - Igual hay que mirar cada clip: un tutorial de "carta vieja" tenía **0,7 s de cafetera** a mitad de clip, y el OCR no la ve.
- **Montaje** (`.taller/montar.py N`): un solo script para los 3 formatos.
  - Pausas apretadas y subtítulos amarillos de a una palabra a ~75 % del alto.
  - Desenfoque y flecha en el "clique".
  - Música con ducking, −14 LUFS y salida 720x1280.


## Landing + VSL en francés (9/12/2026)
Pedido: *"Haceme esta página… exactamente igual, pero en francés, y el VSL también"*, sobre `cartacanalizada.yedaserena.com` (Yeda Serena, R$ 37,90). Precio nuestro: **15,90 €** (tachado 39,90 €, ancla de consulta 120 €).

**Decisiones de Santiago (9/12, regla para esta oferta):**
- **Tarotista con nombre inventado que NO aparece nunca**: *"inventale otro nombre, pero no quiero que aparezca, quiero que sea solo voz en off"*. Es **Céleste Moreau**. En la landing no hay foto: va un sello SVG con su nombre. En el VSL, los 13 s de las dos mujeres a cámara (3:07–3:20 del original) se taparon con b-roll del mismo video.
- **Entrega: "al instante"** (*"El producto se lo enviamos al instante"*). En toda la página y en el VSL dice *instantanément dans ta boîte mail*. Por eso se sacaron del original las frases que la contradicen: "cada carta escrita a mano, una por una", "cuidado con los resultados demasiado instantáneos" y el WhatsApp.
- **Voz del VSL: Google, no ElevenLabs.** Loulou no alcanzaba (~500 créditos en el plan Free, sin licencia comercial). Se usó **Leda con `gemini-3.8-flash-tts` SIN estilo**, porque la cuota diaria del 3.1 estaba gastada y el 3.8 lee el estilo en voz alta. El juez dio París 9/10 y naturalidad 8/10. Va a 1.20 y dura 5:17, contra 5:26 del original.
- **Panda:** el VSL se deja solo en `~/Desktop/carta-canalizada/vsl/`. Santiago lo sube y pasa el embed, que va en `<template id="vsl-template">` de la landing.
- **Tienda:** cuando está todo, crear la tienda en ImpulTienda y pegarle la landing completa.

**Cómo se hizo el VSL** (`.taller/vsl/`):
- El original está en `/assets/vsl-karyne-fast.mp4`, en 404x720: no hay una versión más grande.
- `guion_fr.py`: 85 tramos anclados al tiempo del original, más las 22 placas con su caja.
- `limpiar.py`: borra sus subtítulos cuadro por cuadro con **inpainting por componentes de letra** (franja y 462–612) y blur suave. Queda mucho mejor que una franja blureada. Las placas se borronean con una caja difuminada y nuestra placa va encima.
- `placas.py`: Cinzel blanco, verde o rojo, y un sello de garantía propio.
- `lista.py`: "Tu vas recevoir :" hecho por código (cielo de estrellas, ítems que se escriben, destello dorado).
- `armar.py`: cada tramo del original se estira al largo de su frase francesa, con cuadros absolutos. Los subtítulos salen de transcribir la voz final y van alineados al guion. La música es la del original, separada con demucs, y va con ducking.
- 🐞 **Hay un `ffprobe` falso en `~/.local/bin`** (solo da la duración): demucs por línea de comando se cae. Hay que correrlo desde Python (`work/separar.py`).
- 🐞 Un tramo que cae dentro de la zona "no limpiar" (la lista) arrastra sus subtítulos. Y reusar un plano que tenía placa trae la mancha de la placa: se elige otro plano.

**Landing** (`.taller/landing/`, `build.py` → `out/index.html`, ~155 KB):
- Es su HTML y su CSS traducidos al francés con tuteo.
- Imágenes WEBP en base64 y sello SVG en lugar de su foto y su logo.
- Antes del `/checkout`, el formulario de ellos (4 pasos, **sin mail**) en overlay.
- **Tienda `lettre-canalisee.impultienda.ar`** (francés, HTML propio): landing pegada y verificada en vivo, con el formulario completo hasta `/checkout`. Producto principal "Lettre Canalisée" a 15,90 (tachado 39,90) con portada. **VSL en Panda (9/12):** video `b9138736-f9f6-417b-b359-bc7a360aa761`, pull zone `vz-c3e8527f-c25`. En `<template id="vsl-template">` va solo el `<iframe>`, con `&autoplay=true`; se monta al tocar el póster en francés. Se verificó en vivo: el player mide 360x640. El cartel de Panda sale en español (*Pulse aquí para activar el sonido*): hay que pasar el player a francés en el panel de Panda. Impul sube solo las imágenes base64 grandes a su storage (el HTML guardado mide ~75 K caracteres en vez de 157 K): no es un corte. **Falta el PDF del producto**: sin contenido, `/checkout` vuelve a la portada. La moneda EUR y los pagos los configura Santiago.

## Detalles / notas
- **HeyGen web, 9/12:** después del primer audio, todos los que se subieron quedaron en "Transcribiendo…" / gris y no se pueden elegir. Pasó en los dos editores, con mp3 y wav y con el archivo renombrado. La descarga del video terminado también se colgó en "Procesando…".
  - El video se bajó desde el `<video>` de la página.
- **Carpeta:** `~/Desktop/carta-canalizada/` tiene `anuncios/` y `.taller/`. Adentro de `.taller/` están `competencia`, `voz`, `heygen`, `broll`, `gfx` y `build`.

## Preguntas abiertas
- El checkout y el producto en francés: el PDF de la carta y la tienda.
- ¿Pasamos ElevenLabs a un plan pago para tener licencia comercial?

## Relacionado
[[retrato-del-amor]] · [[guiones-y-anuncios]] · [[caza-de-ofertas]]

## Fuentes
- Biblioteca de anuncios, búsqueda `cartacanalizada.com` (9/12/2026), raspada en `~/Desktop/carta-canalizada/.taller/competencia/ads.json`.

## 🇦🇷 Versión argentina (23/12/2026)
Clon de la landing, el formulario y el video de Yeda (`cartacanalizada.yedaserena.com`) a **$17.990** (tachado $45.990). Tarotista: **Marta Ríos**. Garantía 30 días. Palabra clave: CARTA CANALIZADA AR.
- **Tienda:** `carta-canalizada-tarot` «🇦🇷 (CC) Carta Canalizada» (`carta-canalizada` estaba ocupada), copiada de `lectura-alma-gemela`, en pesos.
- **Landing + formulario:** 5 pasos (nombre, nombre de él, situación, pregunta, confirmación). Sin paso de mail, por pedido de Santiago. Los UTM pasan al checkout.
- **Entrega al instante** (decisión de Santiago): app `carta-canalizada-tarot-app`, sin login. Arma la tirada de 3 cartas, la carta escrita como si hablara él, la respuesta y el consejo. Link puesto en el producto principal.
- **Embudo activo:** UP1 Asistente $23.990, UP2 Ritual de Año Nuevo $32.990, UP3 7 Señales $15.990, UP4 Corte de Linaje $16.990; los 4 downsells al 50 %. Recorrido entero en la demo rechazando todo.
- **VSL** de 5:21 (voz Despina, tomas del original con los textos en portugués tapados): `~/Desktop/carta-canalizada-ar/vsl/`. El precio aparece a los 268,8 s. En la landing el botón se ve desde el inicio, igual que en la de Yeda.
- **Sin publicar a propósito:** reseñas, «+7.000 mujeres» y años de experiencia. El video del original dice 12 años y la página 16, y Marta Ríos es un personaje nuevo. En su lugar hay fragmentos de una carta marcada como ejemplo. Si Santiago pasa capturas reales, van ahí.
- **Falta (de él):** reemplazar en Panda el VSL por la versión v2 (la v1, `d6625300…`, está puesta en la landing pero muestra restos en portugués al arrancar), cobro, pixel y dominio. No se hicieron anuncios argentinos.
- **Vence:** el Ritual de Año Nuevo hay que cambiarlo después de las fiestas.
- **Pegar el embed:** guardar el iframe en un archivo, `python3 armar.py iframe-panda.txt` en `OUTPUTS/scripts-quiz/carta-canalizada-ar/` y volver a pegar la landing.

### Aprendizajes técnicos
- Copiar una tienda en USD a una en pesos **convierte los precios** (quedan en millones): corregir los 5 a mano.
- Al sacar el PDF heredado del principal hay que revisar a qué producto quedó pegado el link externo.
- Probar la app **tocando el botón en la página publicada**: el botón «abrir» compartía identificador con el sello y no hacía nada, aunque las capturas se veían bien.
- ⚠️ `lectura-alma-gemela` quedó en **USD**: cobra «US$ 17.990». El 23/12 tenía 15 carritos, 0 ventas y un rechazo «Invalid transaction_amount». Pendiente que Santiago decida.

Guion: `OUTPUTS/2026-12-23-guion-vsl-carta-canalizada-AR.md`.
