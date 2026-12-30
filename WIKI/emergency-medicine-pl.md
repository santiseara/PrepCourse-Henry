# Emergency Medicine PL — Medycyna Ratunkowa: Zero Wątpliwości (Polonia)

> Clon polaco de la oferta de guardia (copia de la tienda PT): tienda `medycyna-ratunkowa-zero-watpliwosci` con landing PL, 8 ebooks regenerados por la IA de Impul, embudo 4 UP + 4 DS al 50 % y 10 ads EM01-EM10 con voz Orus en polaco. Palabra clave: **MEDYCYNA PL**.

> **Entregable desde el 30/12/2026:** app de las 180 tarjetas y bonos en PDF nuevos, ver [[emergency-app-tarjetas]].

## Ideas clave
- **Pedido (18/12/2026):** «la oferta de emergency para el idioma polaco… los ads, la página, los postpago, todo».
- **Precio:** 399 zł → **79,99 zł** en ads y landing (decisión mía, ≈ 19,90 €; avisado a Santiago). En Impul, US$ como la PT: principal 27/72 (19,30/72 desde el 19/12), bonos tachados 14,90/9,90/7,90, UP 59,90/39,90/20,90/59,90 (tachados ×2), DS al 50 %.
- **Tienda:** «🇵🇱 (EM) Medycyna Ratunkowa: Zero Wątpliwości», *Copiar una tienda que ya tengo* desde la PT; idioma `pl`; checkout/pestaña/SEO «Medycyna Ratunkowa: Zero Wątpliwości».

## Detalles / notas
### Tienda (TERMINADA, falta cobro y pixel, que son de Santiago)
- Contexto y descripción de la IA en polaco (Configuración → General). Productos con título/descr. PL (`~/Desktop/emergency-medicine/polaco/.taller/productos_pl.json`), PDFs sacados y **Generar todos · Editorial**: 8 PDFs en polaco (42-95 págs., 0 palabras en portugués), copia en `polaco/.taller/pdfs_pl/`.
- Landing traducida (466 strings) + 15 imágenes rehechas sin IA (`polaco/.taller/imgs_pl/`) + las 4 páginas «full» del visor (19-22) en polaco.
- 8 páginas TSL en polaco, gracias en polaco («Zakup zakończony!»), embudo activo; demo: DS1 ruleta 50 % → US$ 30.
- ⚠️ **La copia de tienda rompe precios con decimales:** los UP quedaron 60/40/21/60 y el valor percibido de los bonos 1500/990/790. Se corrigieron a mano. El campo «Valor percibido» de los bonos no toma el setter de JS: hay que tipearlo.
- **Corrección de Santiago (19/12/2026):** los 3 bonos habían quedado titulados «14.90 / 9.90 / 7.90» (el precio escrito en el campo Título). Corregidos a Dawki w Kieszeni, 40 Skal Ratunkowych y 30 Kart Zleceń. **Regla:** después de tocar precios, releer los títulos en el checkout en vivo, no sólo en el panel.
- **Precio corregido (19/12/2026, OK de Santiago):** principal de US$ 27 a **US$ 19,30** (= 79,99 zł de la landing); tachado sigue en 72. Verificado en el checkout.
- **Tienda francesa (`medecine-d-urgence-zero-approximation`), 19/12/2026:** los bonos estaban cargados 14990/9990/7990 (miles de dólares); corregidos a 14,90/9,90/7,90 y portada nueva para «Doses de poche». Checkout OK (ahorro US$ 77,70). El principal cobra US$ 27 y la landing dice 19,90 € (≈ US$ 21,28): pendiente de decisión.
- **Regla de Santiago («dejá de tener esos errores»):** al guardar un producto en Impul, comprobar título Y precio ANTES de apretar Guardar (si no coinciden, no guardar) y después mirar el checkout en vivo: nombres, valores, ahorro, portadas y que el precio en US$ equivalga al de la landing.
### Ads (10, `~/Desktop/emergency-medicine/anuncios-pl/`)
- Guiones: `OUTPUTS/2026-12-18-guiones-emergency-medicine-PL.md` (PL + ES voseo). Tuteo, SOR/dyżur/rezydent, números en letras, mmHg (180/110 en vez de 18/11).
- Voz **Orus · gemini-3.8-flash-tts · AI Studio web (searasantiago58, /u/1/)**, estilo «Lekarz SOR-u z Warszawy, 45 lat…» (`anuncios-pl/work/estilo_orus_pl.txt`). Juez de acento: **10/10 polaco nativo**. Speed 1,00; quedan 41-54 s.
- Scripts: `em_voz_pl.py`, `em_edit_pl.py`, `em_gfx_pl.py`, `em_planes_pl.json` (mismo b-roll que PT).
- Descripción de los ads: `OUTPUTS/2026-12-18-descripcion-ads-emergency-medicine-PL.md`.

## ✅ Estado (18/12/2026): TERMINADO
- Tienda completa y verificada (landing, ebooks, precios, 8 pospagos, gracias, demo).
- 10 ads renderizados, revisados en hoja de cuadros, nombrados con el hook («EMxx - <2 frases>.mp4») y subidos a Drive **EMERGENCY MUNDO / ADS POLACO** (id `1c0aKvaLM_tmb21vvJ_lcNl1gd62RvX4Q`, cuenta searasantiago58 = Drive /u/1/).
- Falta solo lo de Santiago: cobro, pixel y dominio.

- 21/12/2026: app de entrega sin login en el área `<tienda>-app` (link en el principal, pospagos dentro de la app). Ver [[app-de-entrega-area-impul]].

## Preguntas abiertas
- Cobro y pixel (Santiago).
- UP2 habla de «niveles de codificación» (en Polonia el SOR no se factura así); se puede localizar a «rozliczenie z NFZ».

## Relacionado
[[emergency-medicine-pt]] · [[emergency-medicine-us]] · [[embudo-vsl-post-pago]] · [[guiones-y-anuncios]]

## Fuentes
- Pedido de Santiago en el chat (18/12/2026).
