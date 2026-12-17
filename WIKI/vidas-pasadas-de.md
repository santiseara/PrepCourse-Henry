# Vidas Pasadas en alemán (Frühere Leben)

> La oferta de [[vidas-pasadas]] clonada a **alemán, 14,90 €**: 10 anuncios, quiz, VSL, producto y pospagos. Mismo molde que [[vidas-pasadas-pl]]. Palabra clave: **FRUEHERE LEBEN**. Pedido el 16/12/2026.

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
- `pospagos/paginas/`: UP1-4 y DS1-4 (TSL; la ruleta canta 40 / 40 / 28 / 50 %, el descuento real de cada downsell).
- Guiones: `OUTPUTS/2026-12-16-ads-vidas-pasadas-DE.md`, `2026-12-16-guion-vsl-vidas-pasadas-DE.md`, `2026-12-16-descripcion-ads-vidas-pasadas-DE.md`.
- Scripts: `OUTPUTS/scripts-quiz/vidas-pasadas/ads-de-1216/` y `ebooks-de/`; pospagos en `OUTPUTS/scripts-vsl/` (`tsl_de.py`, `pp_vp_pdfs_de.py`, `pp_vp_tapas_de.py`).

## Estado (16/12/2026)
- ✅ Embudo y anuncios terminados.
- ✅ **Tienda creada y publicada:** `fruehere-leben.impultienda.ar` («🇩🇪 Frühere Leben (Vidas Pasadas)», Deutsch, checkout y pestaña «Frühere Leben»).
  - Quiz pegado con el VSL de Panda (`8c54555c-46d5-482d-ac29-701ca96d5a9f`, embed en `vsl/iframe-panda.txt`); la oferta se abre a los 634 s, probado.
  - Principal US$ 16,03 (= 14,90 € al cambio 1,0756), tachado 265,67 (247 €). Regalos 29,04 / 39,80 / 29,04. El checkout suma el tachado del principal con el de los regalos: total 363,55 = 338 €.
  - Geschenk 1 (audio): MP4 de 4,1 MB en Diseño → Recursos, pegado como link externo del bono.
  - Embudo «Disparar siempre»: 4 UP + 4 DS, 6 saltos, **Activo**, recorrido en demo aceptando y rechazando. Página de gracias en alemán.
- ⏳ **Santiago:** cobro (elegir **dólares o multidivisa**; mientras no se configure, la tienda está en AR$ y muestra «AR$ 16»), pixel y dominio.
- ⏳ Con el cobro: revisar que el checkout muestre ≈14,90 €.
- ⚠️ El pie del quiz (Kontakt, Datenschutz, Nutzungsbedingungen) sigue en `#`: la tienda no trae páginas legales propias. El checkout dice «Garantía 7 días» (no se puede editar) y la oferta promete 30.

## Lecciones
- **Cuota de AI Studio por modelo:** alcanzó para ~26 tramos en 2.5 Flash; 2.5 Pro, 3.8 Flash y 3.8 Flash Lite tienen cada uno su cuota. Orden usado: 2.5 Flash → 2.5 Pro → 3.8 Flash → 3.8 Flash Lite. Un video, un solo modelo.
- **2.5 Pro bloquea textos de relajación y varios guiones** («bloq»); 3.8 Flash y Flash Lite los generaron sin cambios.
- **Subir JPG por el conector de Drive:** con `disableConversionToGoogleType: true`; si no, los convierte en documentos de Google.
- **Audio de relajación:** el TTS no respeta las pausas; se alargan después (párrafo a 3,4 s, frase a 1,6 s, velocidad 0,92).

- **Tienda nueva en Impul:** el PDF a veces da «Failed to fetch» o no entra sin avisar (pasó en 2 de 7); recargar, mirar «Listo» y reintentar.
- **Tachado del principal:** va sólo su valor, no el stack entero; el checkout le suma los regalos.

- **Probar el VSL sin sonido:** la tienda en vivo frena al Chrome invisible con Cloudflare; se prueba el mismo HTML en un servidor local, con `--headless --mute-audio` y un mensaje `panda_timeupdate`. `build_idioma.py` quiere sólo el `<iframe>`, sin el `<div>` de Panda.

## Preguntas abiertas
- Ningún texto tiene revisión de un nativo.
- El quiz promete un ritual personalizado y el entregable es un PDF igual para todos.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-vsl]] · [[vidas-pasadas-pl]] · [[vies-anterieures-fr]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]
