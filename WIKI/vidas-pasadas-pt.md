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
- ✅ Quiz, ebooks, regalos, pospagos, Presente 1, 4 fotos, ads 2-5 montados y controlados.
- ✅ VSL: voz, 44 placas en PT, línea de tiempo (294 anclas), subtítulos (912 bloques), audio del avatar en 2 partes.
- ✅ Ads 1-5 y las 4 fotos montados y en Drive: *Test de vida pasada / ADS PORTUGAL* (videos recomprimidos a ~9,3 MB).
- ⛔ **HeyGen sin créditos (17/12, quedan 8):** otra sesión (Retrato del Amor PT, «chama gémea») gastó la cuenta Ebooks. Faltan el **ad 6** (24 créditos, `ads-pt-1217/v6.mp3`, avatar «VP FR v6 hombre living») y las **2 partes del VSL** (~155 créditos, `vsl_parte1.mp3` / `vsl_parte2.mp3`, avatar «VA FR Elias Varela VSL»). Los borradores viejos quedaron en «Borrador» sin generarse.
- **17/12: Santiago pasa lo que falta a su otra cuenta de HeyGen (la de searasantiago58)** y avisa cuando tenga créditos. Todo lo necesario está en `portugues/heygen-pendiente/`: las 2 fotos de avatar (ad 6 y Elías, la foto exacta del avatar del VSL) y los 3 audios. En esa cuenta hay que crear los 2 avatares de foto y renderizar con Avatar 6 Estándar 720p. Los 6 videos ya hechos están en `.taller/ads/hg/`.
- **Lanzados en la cuenta de Santiago** (17/12): VSL parte 1 `5d206e163b6c4bf4944dbad48c6414c8` y parte 2 `b14303a12af74f2aafa29560710c05ff` con «AR-VP Elias Varela numerologo» (misma foto); ad 6 `3ac3f744aa244616bb201c77120f5014` con «BR-AR V6 hombre living». Bajar de `app.heygen.com/avatar-video/<id>`.
- Después: `montar_pt.py 6`; en `vsl/plan/` guardar `heygen_parte1/2.mp4` y correr `avatar_armar.py`, `render_fr.py <carpeta>` y `ctrl_final.py`; subir el ad 6 al Drive.
- ⏳ Santiago: subir el VSL a Panda y pasar el embed; avisar cuándo armar la tienda.

## Lecciones
- **Cuota de AI Studio:** el 3.8 Flash y el 3.8 Flash Lite se agotaron el 17/12. El 2.5 Flash Preview TTS (Orus, hombre, pt-PT 10/10) **no transmite por WebAudio**: deja el WAV en el `<audio>` como data URL, así que hay que bajarlo de ahí. Además tiene 3 cuadros de texto (Scene, Sample Context, Text) y el texto va en el último.
- **La cola del runner es `[clave, texto]`**: con `[clave, voz, texto]` lee el nombre de la voz («Orus») y sale un audio de menos de 1 s.
- **TTS que se corta:** una parte salió con 33 s de silencio y sin el último párrafo (ratio whisper 0,77): se regenera.
- **Audio de relajación:** las pausas cortas (< 0,5 s, las comas) quedan como vienen; las de frase pasan a 1,6 s y las de párrafo a 3,4 s. Con eso dura lo mismo que el alemán.
- **HeyGen lento:** cuando la biblioteca de avatares no carga, el creador (`/avatar-video/new` → desplegable → «Todos los avatares» → buscador) sí anda. Un render que queda en «Borrador» con el botón «Generar» activo y sin audio nunca se generó: hay que volver a mandarlo. Si el botón está gris, está procesando.
- **Antes de generar, mirar «Este video usará N créditos / Te quedan M»** en el paso Entrega: si no alcanza, HeyGen deja el borrador colgado en «Borrador» sin avisar.
- **Bajar de HeyGen:** en la página del video se toma el `src` del `<video>` y se guarda con un `<a download>`.

## Preguntas abiertas
- Ningún texto tiene revisión de un nativo de Portugal.
- El pie del quiz (contacto y legales) sigue en `#`.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-de]] · [[vidas-pasadas-vsl]] · [[vidas-pasadas-pl]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]
