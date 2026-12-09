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
| 7 | b-roll + VO | historia Nogueira | `7-on-fait-la-lettre-de-cette-cliente.mp4` |
| 8 | b-roll + VO | cuerpo UGC 08 | `8-fatiguee-dattendre-quil-decide.mp4` |
| 9 | b-roll + VO | 05 | `9-et-si-le-tarot-traduisait-son-coeur.mp4` |
| 10 | b-roll + VO | 04 (dice el precio) | `10-une-lettre-damour-de-lui.mp4` |

- Los guiones están en francés y en español: `OUTPUTS/2026-12-09-guiones-carta-canalizada-fr.md`.
- **Voz:** ElevenLabs **Loulou** (Multilingual v2, los deslizadores de siempre) en los 10.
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
