# Volley Ready

> Oferta propia en inglés (US/CA/AU/UK/NZ): 465 ejercicios de vóley en video para entrenadoras, a US$19,90. Es un clon de Base Volley (volley-it.basesports.online), que en Italia corre 140 ads activos.

## Ideas clave
- **El competidor:** Base Volley, página "Valentina Conti". Tiene 140 ads activos (59 de video y 81 de imagen), el primero del 3/11/2026, y 135 usan el mismo texto. Landing en Hotmart: 465+ ejercicios a 5 €, bump "Completo" a 17 €, popup de salida a 12 €, 7 días de garantía y 5 bonos. El mismo operador corre ES/FR/PT y foot-it (Julien Mercier), que quedan afuera.
- **Su formato ganador (A):** avatar de coach arriba, b-roll de cancha abajo y un banner rojo de papel rasgado "465 ESERCIZI · 5 €" en la costura. Los otros formatos son: voz en off sobre drills con banner arriba (B), avatar bajo un recorte de diario (C), historia cinematográfica (D) y tipografía cinética naranja (E, el más nuevo).
- **Su cuerpo fijo:** "por eso junté 465 ejercicios en video, con progresiones, por objetivo, en un solo lugar. Abro el teléfono, elijo y respondo." Los hooks cambian y el cuerpo se repite.

## Tanda 1 (10/12/2026)
- 10 videos de 16 a 23 s, 720x1280, a −14 LUFS, en `~/Desktop/Volley Ready/anuncios/`.
  - **Con avatar (1, 3, 5 y 9):** clonan el formato A.
  - **Con voz en off (2, 4, 6, 7, 8 y 10):** clonan el formato B.
  - Guiones EN + ES y descripciones en `OUTPUTS/2026-12-10-volley-ready-analisis-y-guiones.md`.
- **Voz:** Leda (Gemini 2.5 flash TTS) con estilo de coach americana de unos 38 años, a speed 1,20 y sin silencios.
- **Avatar:** dos fotos de la misma coach hechas en gemini.google.com (Nano Banana): "VR Coach Volley Ready", en la cancha con jugadoras atrás, y "VR Coach Gradas". HeyGen web, **Avatar 6 Estándar 720p** (ver la nota de abajo).
- **B-roll:** 62 clips de TikTok (búsquedas, coachtango21 y cerisier.com). OCR cuadro por cuadro y quedan 25 clips limpios con su ventana sin texto en `.taller/pool/ventanas.json`.
- **Editor:** `OUTPUTS/scripts-vsl/vr_armar.py <split|vo> <voz> <guion.txt> <salida.mp4> [seed]`.
  - Subtítulos de 3 palabras con la palabra activa en amarillo, al 75 % de la altura.
  - Banner rojo "465 VOLLEYBALL DRILLS / ON VIDEO · WITH PROGRESSIONS".
  - Música nastelbom a −16 dB bajo la voz.
- **Drive:** no se subió. Los MP4 pesan de 8,6 a 12,8 MB y la regla del 10/12 es no recomprimir, así que los arrastra Santiago.

## Detalles / notas
- 🐞 **10/12 · HeyGen web ya no ofrece Avatar IV.** En "Entrega → Modelo de avatar" solo quedan Avatar 6 (Estándar o Pro, en 720p, 1080p o 2K) y Avatar III, que solo hace lipsync. Se usó **Avatar 6 Estándar 720p**, que es lo más barato con movimiento. Sigue viniendo en Pro por defecto, así que hay que cambiarlo en cada video. Los videos del flujo nuevo **no aparecen en la API** (`get_video` da 404) y HeyGen les suma unos 0,85 s de silencio al principio y 1 s al final, que hay que cortar.
- 🐞 **10/12 · Bajar los videos de HeyGen cuando Chrome bloquea las descargas.** Después de la primera descarga automática, Chrome bloquea las siguientes, tanto en app.heygen.com como en files2.heygen.ai. Lo que funciona:
  1. Inyectar un botón que copia al portapapeles el `src` del `<video>` y hacerle clic con el mouse (hace falta un gesto real).
  2. En bash, `curl -o <destino> "$(pbpaste)"`, chequeando antes que el texto tenga el id del video.
  3. Al terminar, volver a dejar en el portapapeles lo que había.

## Preguntas abiertas
- ¿Landing y tienda propia? Todavía no están armadas.
- Los estáticos (81 de los 140 del competidor) quedan para la tanda 2.

## Relacionado
[[guiones-y-anuncios]] · [[testeo-habla-inglesa]] · [[renovacion-de-creativos]]

## Fuentes
- Biblioteca de anuncios de Meta, q=volley-it.basesports.online (10/12/2026)
- `OUTPUTS/2026-12-10-volley-ready-analisis-y-guiones.md`
