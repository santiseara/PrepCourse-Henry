# Vidas Pasadas en portugués de Portugal (Vidas Passadas)

> La oferta de [[vidas-pasadas]] clonada a **portugués de Portugal (tú, euros), 15,90 €** (= US$ 17 al 0,9353 del 17/12/2026): 10 anuncios, quiz, VSL, producto, regalos y pospagos. Mismo molde que [[vidas-pasadas-de]]. Palabra clave: **VIDAS PASSADAS**. Pedido el 17/12/2026.

## Ideas clave
- **Precio:** 15,90 € (Santiago dijo 16 USD y corrigió a 17). Stack tachado 338 € (247 + 27 + 37 + 27), «Poupas 322,10 € · −95%».
- **Personajes:** Elias Varela y Mestre Salim. Ejemplos del VSL: Graça de Setúbal y Rosa de Coimbra. El precio se dice «quinze euros e noventa».
- **«Los dos videos»** se tomaron como el VSL y el audio-video del Presente 1.
- **La tienda NO se crea** hasta que Santiago avise.

## Archivos (raíz `~/Desktop/Vidas Pasadas/portugues/`)
- `anuncios/`: VP-PT-01 a 10 (6 videos + 4 fotos, réplica de los 10 primeros de ADS FRANCES).
- `landing/quiz-vidas-passadas.html` y `PEGAR-EN-IMPULTIENDA.txt`. Con el embed de Panda: `python3 build_idioma.py pt <iframe.txt> 672` (la oferta se abre en 11:12, en «Debaixo deste vídeo há um botão»).
- `vsl/VSL-VIDAS-PASSADAS.mp4` (voz maestra de 12:50).
- `producto/`: Mapa das Vidas Passadas (26 pág.), Presente 1 · O Alívio da Primeira Noite (audio de 10:17, MP3 + MP4 con tapa), Presente 2 · Mapa dos Vínculos Kármicos (10), Presente 3 · Calendário dos teus Dias de Maior Força 2027 (12), con tapas.
- `producto/pospagos/`: O Caderno do Mestre Salim (48), A Dívida dos Teus (58), O Corte da Dívida Ancestral (57), Elias Todos os Dias (66).
- `pospagos/paginas/`: UP1-4 y DS1-4 (TSL).
- Guiones: `OUTPUTS/2026-12-17-ads-vidas-pasadas-PT.md`, `2026-12-17-guion-vsl-vidas-pasadas-PT.md`, `2026-12-17-descripcion-ads-vidas-pasadas-PT.md`.
- Scripts: `OUTPUTS/scripts-quiz/vidas-pasadas/ads-pt-1217/` (MP3 de los ads y del avatar del VSL), `ebooks-pt/`; taller en `portugues/.taller/` (`chk_pt.py`, `ads/montar_pt.py`, `vsl/plan/`).

## Estado (17/12/2026)
- ✅ **Todo terminado.** Quiz, ebooks, regalos (audio de 10:17), pospagos y sus TSL.
- ✅ **10 ads** en `anuncios/` y en Drive: *Test de vida pasada / ADS PORTUGAL* (videos recomprimidos a ~9,3 MB para subir).
- ✅ **VSL** `vsl/VSL-VIDAS-PASSADAS.mp4`: 12:50, 720x1280. Labios con desfase 0 en los 14 puntos medidos; subtítulos verificados (las 2 diferencias del control eran errores del whisper chico).
- Los ads 1-5 se renderizaron en la cuenta Ebooks; el ad 6 y el avatar del VSL, en la **cuenta de Santiago** (searasantiago58), que ya tenía los mismos avatares: «AR-VP Elias Varela numerologo» y «BR-AR V6 hombre living». Los 2 VSL costaron 80 + 75 créditos y el ad 6, 24.
- ✅ **VSL en Panda** `c287a984-3881-407b-abac-655cf5911442` (embed en `vsl/iframe-panda.txt`); quiz armado con `build_idioma.py pt … 672`.
- ✅ **Tienda `vidas-passadas.impultienda.ar`** (17/12), «🇵🇹 Vidas Passadas (Vidas Pasadas)», idioma Português (PT), checkout y pestaña «Vidas Passadas». **Copiada de la alemana** con «Copiar una tienda que ya tengo» (USD): trae los 4 UP + 4 DS y el embudo «Disparar siempre» **Activo**.
  - Quiz pegado en Contenido y verificado en vivo (lang pt, embed de Panda, 0 imágenes rotas).
  - Principal «Ritual de Saldo Kármico + Mapa das Vidas Passadas» **US$ 17** (tachado 264,09 = 247 €); regalos 28,87 / 39,56 / 28,87. Checkout: total tachado US$ 361,39 (= 338 €), paga US$ 17.
  - Presente 1: MP4 recomprimido a 2,7 MB (540 px, 1 fps, AAC 48k mono) en Recursos, como link externo del bono. El de 8 MB dio «Failed to fetch».
  - Upsells 59,90 / 39,90 / 20,90 / 59,90 (tachados al doble); downsells $ Off 24 / 16 / 6 / 30 (ruletas 40 / 40 / 28 / 50). Las 8 páginas TSL en portugués, verificadas una por una. Página de gracias en portugués.
- ⏳ **Santiago:** cobro, pixel y dominio.

## Lecciones
- **Cuota de AI Studio:** el 3.8 Flash y el 3.8 Flash Lite se agotaron el 17/12. El 2.5 Flash Preview TTS (Orus, hombre, pt-PT 10/10) **no transmite por WebAudio**: deja el WAV en el `<audio>` como data URL, así que hay que bajarlo de ahí. Además tiene 3 cuadros de texto (Scene, Sample Context, Text) y el texto va en el último.
- **La cola del runner es `[clave, texto]`**: con `[clave, voz, texto]` lee el nombre de la voz («Orus») y sale un audio de menos de 1 s.
- **TTS que se corta:** una parte salió con 33 s de silencio y sin el último párrafo (ratio whisper 0,77): se regenera.
- **Audio de relajación:** las pausas cortas (< 0,5 s, las comas) quedan como vienen; las de frase pasan a 1,6 s y las de párrafo a 3,4 s. Con eso dura lo mismo que el alemán.
- **HeyGen lento:** cuando la biblioteca de avatares no carga, el creador (`/avatar-video/new` → desplegable → «Todos los avatares» → buscador) sí anda. Un render que queda en «Borrador» con el botón «Generar» activo y sin audio nunca se generó: hay que volver a mandarlo. Si el botón está gris, está procesando.
- **Antes de generar, mirar «Este video usará N créditos / Te quedan M»** en el paso Entrega: si no alcanza, HeyGen deja el borrador colgado en «Borrador» sin avisar.
- **Bajar de HeyGen:** en la página del video se toma el `src` del `<video>` y se guarda con un `<a download>`.

- **Copiar tienda de otro idioma:** la copia trae todo en el idioma de origen: hay que cambiar título, descripción, tapa y PDF de los 8 productos, las 8 páginas, la página de gracias y en Configuraciones el idioma, el nombre del checkout y el título de la pestaña. Los precios de la copia salen redondeados (60/40/21) y los tachados de los bonos ×100 (US$ 2.900): corregirlos todos.
- **PDFs de a uno:** si una tanda se corta, no queda claro cuáles entraron. Se verifica con «Ver más opciones → Descargar PDF»: el nombre es un timestamp, y los viejos tienen el de la tienda de origen.
- **Pegar HTML largo en Impul:** pbcopy y cmd+v en el textarea (más barato que pasarlo por JS).

## Preguntas abiertas
- Ningún texto tiene revisión de un nativo de Portugal.
- El pie del quiz (contacto y legales) sigue en `#`.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-de]] · [[vidas-pasadas-vsl]] · [[vidas-pasadas-pl]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]
