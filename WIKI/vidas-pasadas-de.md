# Vidas Pasadas en alemán (Frühere Leben)

> La oferta de [[vidas-pasadas]] clonada a **alemán, 14,90 €** (propuesto igual que Francia, a confirmar por Santiago): 10 anuncios, quiz, VSL, producto y pospagos. Mismo molde que [[vidas-pasadas-pl]]. Palabra clave: **FRUEHERE LEBEN**. Pedido el 16/12/2026.

## Ideas clave
- **Precio:** 14,90 €. Stack tachado 338 € (247 + 27 + 37 + 27).
- **Personajes:** Elias Varela y Meister Salim. Garantía de 30 días. Ejemplo del VSL: Renate, de Kassel.
- **VSL:** mismo número de oraciones por párrafo que el polaco, para trasladar el montaje.

## Archivos (raíz `~/Desktop/Vidas Pasadas/aleman/`)
- `anuncios/`: VP-DE-01 a 10 (6 videos y 4 fotos, réplica de los 10 primeros de ADS FRANCES). Drive: *Test de vida pasada / ADS ALEMANIA*.
- `vsl/VSL-FRUEHERE-LEBEN.mp4`: 14:55, 720x1280. Labios y voz medidos con desfase 0.
- `landing/`: quiz y `PEGAR-EN-IMPULTIENDA.txt`. Con el embed de Panda: `build_idioma.py de <iframe.txt> 634` (la oferta se abre en 10:34).
- `producto/`: Karte der früheren Leben (26 pág.), Geschenk 1 (audio de 10:18, mp3 y mp4), Geschenk 2 (10 pág.), Geschenk 3 (12 pág.), con tapas.
- `producto/pospagos/`: Das Heft von Meister Salim (53 pág.), Die Schuld deiner Liebsten (59), Der Schnitt der Ahnenschuld (59), Elias, jeden Tag (69), con tapas.
- `pospagos/paginas/`: UP1-4 y DS1-4 (TSL, ruleta al 50 %).
- Guiones: `OUTPUTS/2026-12-16-ads-vidas-pasadas-DE.md`, `2026-12-16-guion-vsl-vidas-pasadas-DE.md`, `2026-12-16-descripcion-ads-vidas-pasadas-DE.md`.
- Scripts: `OUTPUTS/scripts-quiz/vidas-pasadas/ads-de-1216/` y `ebooks-de/`; pospagos en `OUTPUTS/scripts-vsl/` (`tsl_de.py`, `pp_vp_pdfs_de.py`, `pp_vp_tapas_de.py`).

## Estado (16/12/2026)
- ✅ Embudo y anuncios terminados.
- ⏳ Santiago: subir el VSL a Panda y pasar el embed, confirmar los 14,90 €, dar la orden de crear la tienda.
- ⏳ Tienda: a mano, en Deutsch, «🇩🇪 Frühere Leben (Vidas Pasadas)». Pospagos en US$: UP 59,90 / 39,90 / 20,90 / 59,90 y DS 35,90 / 23,90 / 14,90 / 29,90. El pie del quiz (Kontakt, Datenschutz, Nutzungsbedingungen) apunta a `#` hasta tener la tienda.

## Lecciones
- **Cuota de AI Studio por modelo:** alcanzó para ~26 tramos en 2.5 Flash; 2.5 Pro, 3.8 Flash y 3.8 Flash Lite tienen cada uno su cuota. Orden usado: 2.5 Flash → 2.5 Pro → 3.8 Flash → 3.8 Flash Lite. Un video, un solo modelo.
- **2.5 Pro bloquea textos de relajación y varios guiones** («bloq»); 3.8 Flash y Flash Lite los generaron sin cambios.
- **Subir JPG por el conector de Drive:** con `disableConversionToGoogleType: true`; si no, los convierte en documentos de Google.
- **Audio de relajación:** el TTS no respeta las pausas; se alargan después (párrafo a 3,4 s, frase a 1,6 s, velocidad 0,92).

## Preguntas abiertas
- Ningún texto tiene revisión de un nativo.
- El quiz promete un ritual personalizado y el entregable es un PDF igual para todos.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-vsl]] · [[vidas-pasadas-pl]] · [[vies-anterieures-fr]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]
