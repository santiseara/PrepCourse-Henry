# Solar Studio (mercado inglés) — clon de Studio Solaire

> La **misma tanda** de [[studio-solaire-fr]], en inglés. Pedido de Santiago del 29/11/2026: *"los anuncios de la oferta de solar que hicimos ayer… exactamente iguales, pero en vez de para Francia, para el mercado inglés, que suene en inglés nativo"*. Mismo visual, misma cama, mismo largo, mismos 6 ganchos: **lo único que cambia es el idioma**.

## Decisiones del pase
- **Nombre: Solar Studio** (lo eligió Santiago entre *Solar Studio* / dejar *Studio Solaire* / *Solar Project Pro*). Studio Solare (IT) → Studio Solaire (FR) → **Solar Studio** (EN). Landing implicada: `solar-studio.impultienda.ar`.
- **Acento: británico** (lo eligió Santiago sobre el americano). Eso fija la localización: *quote*, *site survey*, *programme*, *licence*, *catalogue*, *van*, y **PVGIS se queda** porque cubre el Reino Unido.
- Países del testeo: US · CA · UK · AU · NZ ([[internacionalizacion]], tier 1).
- Texto principal, uno solo como el original: *"☀️ From the town and the kWh on your bill to a complete solar PV design, in 10 minutes."*

## Tanda 1 (29/11): los 6, un gancho distinto cada uno
| # | Clon de | Gancho | Dur. | Tempo VO |
|---|---|---|---|---|
| 1 | r00 (duplicado) | *Are you an electrician doing solar PV?* + lista de 4 | 22,4 s | 1,11 |
| 2 | r04 | historia: *It is nine in the evening…* el cliente firmó con otro | 50,8 s | 1,17 |
| 3 | r06 (cuadrado) | objeción: *you do not need an overpriced CAD programme* | 17,8 s | 1,07 |
| 4 | r08 | arrepentimiento: *I wasted so much time…* | 26,8 s | 1,23 |
| 5 | r09 | comparación: *On the left… on the right…* | 20,0 s | 1,03 |
| 6 | r11 | advertencia: *Before you order panels and an inverter* | 20,3 s | 0,97 |

- Guiones EN + ES: `OUTPUTS/2026-11-29-solar-studio-en-guiones.md`. Videos: `~/Desktop/solar-studio/anuncios/29-11 - N … (EN).mp4`.
- Motor: **`OUTPUTS/scripts-vsl/render_en_ss.py`** (copia de `render_ss.py` con las etiquetas en inglés, `language='en'` y el tope de ancho por etiqueta). Control de voz: **`voz_en_control.py`** (corte del estilo leído, F0 y juez de acento británico).
- **Nada del video se rehizo:** las fuentes recortadas (`work/S1…S6.mp4`), los stems de la cama y el OCR de Vision se copiaron de la carpeta francesa. El pase fue **guion + voz + etiquetas**, como dice la regla del 3/11 en [[internacionalizacion]].

## Lo que se aprendió acá
- ⭐ **2026-11-29 · El F0 delata el modelo de TTS antes que el oído.** Las voces del `gemini-3.1-flash-tts-preview` en inglés salieron a **159, 180 y 203 Hz** con la misma voz Orus y el mismo estilo de pecho; las del `gemini-3.8-flash-tts`, a **133-148 Hz**. 203 Hz es registro de mujer. Confirma la regla del 27/11 de [[tesoro-del-soldador]] (la voz grave de hombre sale del 3.8) y la extiende: **el F0 se mide siempre antes de renderizar**, aunque el modelo "bueno" sea el que no lee el estilo en voz alta. Costó tres voces regeneradas y un render abortado.
- ⭐ **2026-11-29 · El inglés se lee MÁS LENTO que el francés, y el arreglo va en el Style.** Con el estilo traducido tal cual, el ad 1 dio **35,1 s de voz para un video de 22,5 s** (tempo 1,6, muy arriba del tope de 1,35). Agregando al estilo *"He speaks fast, at advert pace, with no pauses between sentences…"* la misma voz y el mismo guion bajaron a **24,6 s** (tempo 1,11). Es la regla del 3/11 del pase polaco, ahora medida en inglés: **se le pide ritmo al Style, no se recorta el guion**.
- 🐞 **2026-11-29 · Una frase inglesa no entra en el globo que el italiano llenaba.** *"I've already signed with someone else,"* (38 caracteres) se salía del globo de chat del ad 2, que el italiano llenaba con 31. `render_en_ss.py` suma la opción **`maxw`** por etiqueta (el tope de ancho deja de ser el fijo de 690 px) y el texto se acortó al largo de la línea italiana medida en el OCR (434 px y 346 px). Regla: **al traducir una etiqueta que vive dentro de un globo o una caja dibujada, el largo se mide contra la caja del OCR**, no contra la pantalla.
- **2026-11-29 · Los cuadros de transición con italiano asomando NO son un defecto del pase inglés.** En el ad 5 la hoja de contactos muestra *"A OCCHIO"* y *"14 pannelli 440 W"* mezclados con el inglés durante el deslizamiento de la lámina. Se comparó cuadro a cuadro con el video francés entregado: **está igual ahí**. Es el límite del motor (la caja del OCR sigue al cartel por muestras, no por cuadro) y dura una fracción de segundo. Antes de "arreglar" un defecto en un clon, se mira el mismo cuadro del idioma anterior.
- **Juez de acento (`voz_en_control.py juez`, gemini-3.5-flash):** ad 4 → *Estuary English, native, 10/10*; ad 2 → *Standard Southern British, AI, 7/10*; ad 6 → *SSBE, ai, 6/10*. Los otros tres devolvieron 503 (modelo saturado). La tanda francesa se entregó con 5/10, así que esta sale mejor.
- ⚠️ **Cuota de Gemini TTS:** el 3.1 dejó pasar dos pedidos y después devolvió 429 "per day". Da igual: el modelo que sirve para voz de hombre es el 3.8.

- **Descripción de los ads (29/11):** A = el texto único del ganador, B larga con la lista de lo que hace, C corta. Sin precio: solo "pay once, no subscription". `OUTPUTS/2026-11-29-descripcion-ads-solar-studio-EN.md`.

## Preguntas abiertas
- ¿La landing en inglés ya existe? Los guiones y la tarjeta final dicen **Solar Studio**; falta confirmar la URL.
- ¿Se corre también la versión americana de la voz, o el testeo arranca solo con la británica?

## Relacionado
[[studio-solaire-fr]] · [[studio-quadri-fr]] · [[internacionalizacion]] · [[guiones-y-anuncios]] · [[voces-con-google-ai-studio]] · [[solar-installer-pro]] · [[testeo-de-creativos]]

## Fuentes
- `~/Desktop/studio-solaire-fr/` (tanda francesa del 28/11, material de origen).
- Pedido de Santiago del 29/11/2026.
