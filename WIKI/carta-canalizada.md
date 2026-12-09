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
