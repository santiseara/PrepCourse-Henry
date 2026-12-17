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
- La tienda NO se crea hasta que Santiago avise.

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
