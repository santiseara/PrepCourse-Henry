# Vidas Pasadas en checo (Minulé životy)

> La oferta de [[vidas-pasadas]] clonada a **checo (tykání), 409 Kč en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-pt]]. Palabra clave: **MINULE ZIVOTY**. Pedido el 17/12/2026.

## Ideas clave
- **Precio:** US$ 17,90 en Impul; en el quiz y el VSL **409 Kč** (17,90 × 22,869, cambio de Frankfurter/BCE del 17/12/2026). Stack tachado **8 260 Kč** (5 990 + 690 + 890 + 690), «Ušetříš 7 851 Kč · −95%».
- **Personajes:** Elias Varela y Mistr Salim. Ejemplos del VSL: Jarmila de Kladno y Věra de Olomouc (maestra jubilada). El precio se dice «čtyři sta devět korun».
- **Género en checo:** el pasado se conjuga por género. El quiz usa «byl/a» antes de elegir sexo y preguntas neutras («Ve kterém měsíci máš narozeniny?»). En los ads, el oyente va en femenino si habla una mujer y en masculino si habla un hombre; el VSL, en femenino (como el original).
- Botón de Meta en checo: «Další informace».

## Archivos (raíz `~/Desktop/Vidas Pasadas/checo/`)
- `landing/quiz-minule-zivoty.html` y `PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py cs <iframe.txt> <segundos>`.
- Guiones: `OUTPUTS/2026-12-17-ads-vidas-pasadas-CZ.md`, `OUTPUTS/2026-12-17-guion-vsl-vidas-pasadas-CZ.md`.
- `producto/`: Mapa minulých životů (26 pág.), Dárek 2 · Mapa karmických pout (10), Dárek 3 · Kalendář tvých nejsilnějších dní 2027 (12), con tapas (+ tapa del Dárek 1 · Úleva první noci, que es audio). Scripts: `OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-cs/`.
- `producto/pospagos/`: Sešit Mistra Salima (47), Dluh tvých blízkých (53), Přetnutí rodového dluhu (55), Elias každý den (65), con tapas. Scripts: `OUTPUTS/scripts-vsl/pp_vp_pdfs_cs.py`, `pp_vp_tapas_cs.py`; textos en `checo/.taller/pospagos/pdf/`.
- `pospagos/paginas/`: UP1-4 y DS1-4 (TSL, precios en USD como la PT, ruletas 40/40/28/50). Script: `OUTPUTS/scripts-vsl/tsl_cs.py` + `tsl_textos_cs.py`.
- Voces: `checo/.taller/cola.json` (VSL en tramos de ~150 palabras, ads, audio a0-a6 del Dárek 1) y `vsl/voz/q_vsl9.json` (el VSL en 9 tramos largos, para que entre en la cuota de un solo modelo).

## Estado (17/12/2026)
- ✅ Quiz en checo (sin VSL todavía).
- ✅ Guiones de los 10 ads (VP-CZ-01 a 10) y del VSL.
- ✅ Ebooks, tapas, PDFs de pospagos y las 8 páginas TSL en checo.
- ⛔ **Voces frenadas por cuota (17/12, 15:50):** la tanda PT del mismo día gastó AI Studio. Se agotaron 3.8 Flash, 3.8 Flash Lite, 3.1 Flash y 2.5 Flash TTS. Orus en checo suena bien (whisper: checo 98 %). Quedan 2 tramos de prueba en Lite (`vsl/voz/lite/`, descartables).
- ⏳ **Próximo paso (después de las 5 AM AR):** VSL con `q_vsl9.json` en **3.8 Flash TTS**, Orus, un solo modelo; después ads (Orus: v1, v6, v3e; Leda: v2, v3s, v4, v5) y el audio a0-a6. Luego HeyGen (Avatar 6 Estándar 720p), montaje, fotos 7-10 y Drive.
- ✅ Tienda creada el 17/12 (ver «Tienda»).

## Tienda (17/12/2026)
- ✅ **`minule-zivoty.impultienda.ar`** · «🇨🇿 Minulé životy (Vidas Pasadas)», checkout y pestaña «Minulé životy», idioma **Čeština**. **Copiada de la portuguesa** (`vidas-passadas`) con «Copiar una tienda que ya tengo» en USD.
- **Contenido:** quiz checo pegado (pbcopy + cmd+v) y verificado en vivo: `lang=cs`, 0 imágenes rotas (van embebidas), CTAs a `/checkout`. **Todavía sin el embed de Panda del VSL**: se rearma con `build_idioma.py cs <iframe.txt> <seg>` y se vuelve a pegar.
- **Productos:** principal «Rituál karmického vyrovnání + Mapa minulých životů» **US$ 17,90** (tachado 261,93 = 5 990 Kč); «Dárek 1: Úleva první noci» 30,17, «Dárek 2: Mapa karmických pout» 38,92, «Dárek 3: Kalendář tvých nejsilnějších dní 2027» 30,17 (tachados = 690 / 890 / 690 Kč). Checkout: total tachado **US$ 361,19**, paga US$ 17,90. Títulos, descripciones y tapas en checo.
- **Dárek 1:** MP4 de 9:49 recomprimido a 2,5 MB (540 px, 1 fps, AAC mono) en Recursos y puesto como link externo del bono (`…/1797540340643_darek-1-uleva-prvni-noci.mp4`, 200).
- **Pospagos:** Sešit Mistra Salima 59,90 · Dluh tvých blízkých 39,90 · Přetnutí rodového dluhu 20,90 · Elias, každý den 59,90 (tachados al doble). Downsells $ Off 24 / 16 / 6 / 30 → 35,90 / 23,90 / 14,90 / 29,90 (ruletas 40 / 40 / 28 / 50). Las 8 páginas con el HTML checo.
- **PDFs verificados** con «Ver más opciones → Descargar PDF»: los 7 tienen timestamp nuevo y el mismo peso en bytes que el archivo checo.
- **Embudo «Disparar siempre» Activo**, recorrido entero con «Compartir demo»: UP1 → DS1 (40 %, 35,90) → UP2 → DS2 (40 %, 23,90) → UP3 → DS3 (28 %, 14,90) → UP4 → DS4 (50 %, 29,90) → gracias en checo («Tvůj nákup je dokončený!»). 0 imágenes rotas.
- ⏳ **Santiago:** cobro, pixel y dominio. ⏳ Embed de Panda en el quiz.
- Ojo: en el demo, el recuadro fijo de la página de gracias («Revisá tu bandeja de entrada…») y el pie salen en castellano: los pone Impul según el país del comprador, no se editan.

## Lecciones
- **La cuota de AI Studio es por día y por modelo, y se comparte entre ofertas:** si otra oferta ya generó voces ese día, no alcanza para un VSL. Antes de arrancar, contar los pedidos.
- **El 3.x en AI Studio deja el WAV completo en el `<audio>` como data URL** al terminar (aunque reproduzca por WebAudio): se baja con un `<a download>`.
- **Un bucle JS dentro de la página se frena** (el timer se ralentiza en segundo plano y un Worker choca con Trusted Types). Funciona manejar la tanda desde afuera: cargar el tramo, Run, esperar y revisar con llamadas cortas.
- Con texto cargado por JS, el primer Run a veces no dispara: si no cambió el audio y el botón no dice «Stop», se vuelve a tocar.

## Preguntas abiertas
- Ningún texto tiene revisión de un nativo checo.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-pt]] · [[vidas-pasadas-de]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]

## Estado 17/12 tarde (palabra clave MINULE ZIVOTY)
- ✅ Voces todas en AI Studio, cuenta de Juan Piñeiro (3.8 Flash): VSL `checo/.taller/vsl/voz/web/vpCZ_W0..W8.wav`; ads `ads/voz/` (crudo) y `ads/voz/fin/` (×1,2); Dárek 1 `producto/audio/aA..aC.wav`.
- ✅ HeyGen ads (cuenta de Santiago, avatares «BR-AR V1..V6»): `ads/hg/*.mp4`, 139 créditos (v3s salió en Pro por un doble clic: 29).
- ✅ Fotos 07-10 en `checo/anuncios/` (`ads/fotos_cz.py`). Descripción: `OUTPUTS/2026-12-17-descripcion-ads-vidas-pasadas-CZ.md`.
- ⏳ En curso (agentes, verificar al retomar): montaje de ads (`ads/montar_cz.py` → `checo/anuncios/VP-CZ-01..06`); plan del VSL en `vsl/plan/` + Dárek 1 MP3/MP4; tienda copiada de la PT (`minule-zivoty`).
- Falta: avatar del VSL en HeyGen («AR-VP Elias Varela numerologo», audios `checo/heygen-pendiente/audio VSL parte 1/2.mp3`), render final del VSL, Drive (ADS CHEQUIA), embed de Panda → `build_idioma.py cs`.
- Lección: en HeyGen, «Siguiente: Entrega» no avanza hasta terminar de transcribir; un segundo clic cae en «Generar video» con el modelo por defecto (Pro). Esperar a que se habilite, un solo clic, y confirmar «Avatar 6 · Estándar» antes de generar.

## Estado 17/12 noche
- ✅ **10 ads** en `checo/anuncios/` y en Drive *Test de vida pasada / ADS CHEQUIA* (1-3 a ~9,4 MB por Drive web; 4-6 a ~5,7 MB por el conector porque su Chrome se desconectaba).
- ✅ **VSL** `checo/vsl/VSL-MINULE-ZIVOTY.mp4`: 12:31, 720x1280. Labios con desfase 0 en 15 puntos, voz 0 ms, subtítulos 14/15 (el que falla es whisper escribiendo «890»). Avatar «AR-VP Elias Varela numerologo», Avatar 6 Estándar 720p, 77 + 72 créditos.
- ✅ **Dárek 1**: 8:51 (MP3 + MP4), cargado en la tienda.
- ✅ **Tienda** `minule-zivoty.impultienda.ar` (ver sección Tienda).
- ⏳ **Santiago:** subir el VSL a Panda y pasar el embed → `build_idioma.py cs <iframe.txt> 652` (la oferta se abre en «Pod tímhle videem je tlačítko», 10:52) y volver a pegar el quiz. Cobro, pixel y dominio.
- HeyGen en total: ads 139 + VSL 149 = 288 créditos (cuenta de Santiago).

## Lecciones (17/12)
- **Ad 1:** la voz unida (`voz/fin/v1.wav`) repetía el último párrafo; se cortó en el montaje. Revisar el final de cada voz antes de mandarla a HeyGen.
- **HeyGen:** «Siguiente: Entrega» no avanza hasta que termina de transcribir; un segundo clic cae en «Generar» con el modelo por defecto (Pro). Esperar a que se habilite, un solo clic, y confirmar «Avatar 6 · Estándar» antes de generar.
- **Chrome:** con dos navegadores conectados, la sesión quedó en el que no es de Santiago (Drive con otra cuenta, descargas que no llegaban). Regla: siempre su compu (memoria chrome-browser-1). Si su Chrome se desconecta, bajar los videos de HeyGen con el conector (`lookup_videos` → `video_url` → curl) y subir al Drive por el conector a ≤ 6 MB.
- **Checo hablado:** el VSL dura 12:31 aunque se aceleró a ×1,22-1,31, y el Dárek 1 dura 8:51 con las mismas pausas que el PT: el checo sale más corto.

- ✅ 17/12 noche: embed de Panda (`9c58529c…`) puesto en el quiz con la oferta a los 652 s; quiz repegado en Contenido y verificado en vivo (lang cs, embed y 652 presentes). Ojo: `build_idioma.py` quiere solo el `<iframe>`, sin el `<div>` que trae Panda.
