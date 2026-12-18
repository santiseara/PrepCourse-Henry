# Vidas Pasadas en ucraniano (Минулі життя)

> La oferta de [[vidas-pasadas]] clonada a **ucraniano (forma «ти»), 799 грн en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-cz]]. Palabra clave: **MYNULI ZHYTTIA**. Pedido el 18/12/2026.

## Ideas clave
- **Precio:** US$ 17,90 en Impul; en el quiz y el VSL **799 грн** (17,90 × 45,30 del 18/12/2026). Stack tachado **16 560 грн** (11 990 + 1 390 + 1 790 + 1 390).
- **Personajes:** Elías Varela = **Ілля Варченко**; Mistr Salim = **Майстер Салім**. Ejemplos del VSL: Галина з Житомира y Віра з Полтави.
- **Palabras fijas:** el cobrador de la deuda kármica es **«колектор»** en todo (VSL, ebook, pospagos, placas); nunca «стягувач». Apóstrofo siempre ’ (U+2019). Botón de Meta: «Детальніше».
- **Tipografía con cirílico:** Barlow Condensed y Fraunces no tienen cirílico. Fotos de ads → **DIN Condensed Bold** (sistema); ebooks → Literata + Inter; TSL → Manrope + Montserrat; subtítulos y placas → Montserrat (sí tiene).
- **Scripts con cirílico:** toda normalización de texto va con `re.sub(r'[^\w]', '', …)` (la de los scripts checos, `[^a-z0-9]`, borra el cirílico entero y rompe anclas y alineaciones). Los heredocs `python3 - <<EOF` con cirílico fallan por encoding: escribir el script a un archivo y correr con `PYTHONIOENCODING=utf-8`.

## Archivos (raíz `~/Desktop/Vidas Pasadas/ucraniano/`)
- `landing/quiz-mynuli-zhyttia.html` y `PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py uk <iframe.txt> <segundos>`.
- Guiones: `OUTPUTS/2026-12-18-ads-vidas-pasadas-UA.md`, `OUTPUTS/2026-12-18-guion-vsl-vidas-pasadas-UA.md`, descripción `OUTPUTS/2026-12-18-descripcion-ads-vidas-pasadas-UA.md`.
- `anuncios/`: VP-UA-01 a 06 (avatar HeyGen Avatar IV 720p + b-roll del PT + subtítulos) y 07 a 10 (fotos). Scripts: `.taller/ads/montar_uk.py N`, `.taller/ads/fotos_uk.py`.
- `producto/`: Карта минулих життів (26 pág.), Подарунок 1 · Полегшення першої ночі (audio 9:13, MP3 + MP4), Подарунок 2 · Карта кармічних зв’язків (10), Подарунок 3 · Календар твоїх найсильніших днів 2027 (12), con tapas. Scripts: `OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-uk/` (`build_uk.py`), `.taller/producto/regalo1.py`.
- `producto/pospagos/`: Зошит Майстра Саліма, Борг твоїх рідних, Розрив родового боргу, Ілля щодня, con tapas. `pospagos/paginas/`: UP1-4 y DS1-4 (TSL; `ebooks-uk/tsl_uk.py`).
- VSL: `.taller/vsl/` (voz en 9 tramos `voz/web/W0-W8.wav`, `plan/` con la cadena checa adaptada, 44 placas en `placas/`). Salida `vsl/VSL-MYNULI-ZHYTTIA.mp4`.

## Estado (18/12/2026)
- ✅ Quiz en ucraniano (sin VSL de Panda todavía).
- ✅ 10 ads montados y en Drive *Test de vida pasada / ADS UCRANIA* (videos a ~9,3 MB por Drive web).
- ✅ Ebooks, Подарунок 1, PDFs de pospagos y 8 páginas TSL.
- ✅ VSL `vsl/VSL-MYNULI-ZHYTTIA.mp4` (14:10, 151 MB): control final con labios 0 cuadros en 15 puntos, voz 0 ms, subtítulos 14/15 (el único «falso» es whisper escribiendo «1790» en cifras). La oferta («Під цим відео є кнопка») arranca a los **731 s**.
- ✅ Tienda `mynuli-zhyttia.impultienda.ar` «🇺🇦 (VP) Минулі життя» (copiada de la checa): quiz, idioma, los 8 productos en ucraniano (título, descripción, tapa, PDF; el PDF del principal se comparó byte por byte), Подарунок 1 como link externo al MP4 de Recursos, las 8 páginas TSL pegadas y verificadas, página de gracias en ucraniano (sin el aviso fijo en castellano «Revisá tu bandeja»). Embudo **Activo**, probado en el demo por la rama de rechazo: ruletas 60→36, 40→24, 21→15, 60→30.
- Falta (de Santiago): subir el VSL a Panda y pasar el embed; cobro y pixel.

## Preguntas abiertas
- Segundo de la oferta para el quiz: **731** → `build_idioma.py uk <iframe.txt> 731` cuando Santiago pase el embed de Panda, y repegar el quiz.
- Precios de pospagos heredados de la checa: US$ 60 / 40 / 21 / 60 (no 59,90 / 39,90 / 20,90 / 59,90).

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-cz]] · [[vidas-pasadas-pt]] · [[retrato-del-amor]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 18/12/2026.
