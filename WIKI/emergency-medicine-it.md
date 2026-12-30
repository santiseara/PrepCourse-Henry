# Emergency Medicine IT — Medicina d'Urgenza: Zero Dubbi (Italia)

> Clon italiano de la oferta de guardia (copia de la tienda PL): tienda `medicina-d-urgenza-zero-dubbi` con landing IT, 8 ebooks regenerados por la IA de Impul, embudo 4 UP + 4 DS al 50 % y 10 ads EM01-EM10 con voz Orus en italiano. Palabra clave: **MEDICINA IT**.

> **Entregable desde el 30/12/2026:** app de las 180 tarjetas y bonos en PDF nuevos, ver [[emergency-app-tarjetas]].

## Ideas clave
- **Pedido (19/12/2026):** «el mismo procedimiento que utilizamos para polaco… en italiano»: ads, página, pospagos y tienda en Impultienda.
- **Precio:** 97 € → **19,90 €** en ads y landing. En Impul, en dólares convertidos: principal **US$ 21,28** (tachado 103,71), con EUR/USD 1,0692 del 19/12. Bonos tachados 15,93 / 10,59 / 8,45. UP 59,90 / 39,90 / 20,90 / 59,90 (tachados ×2), DS al 50 %.
- **Corrección de Santiago (19/12):** «el precio tiene que estar en euros y después en Impultienda, cuando vas a diseño de ebooks, lo pones en dólares con la conversión».

## Detalles / notas
### Tienda
- «🇮🇹 (EM) Medicina d'Urgenza: Zero Dubbi»; idioma `it`; checkout, pestaña y SEO sin bandera ni siglas.
- Landing e imágenes IT (22 webp) en `~/Desktop/emergency-medicine/italiano/.taller/` (`html_it/`, `imgs_it/`, `pdfs_it/`, `productos_it.json`).
- Embudo recorrido entero en la demo rechazando todo: UP1 59,90 → DS1 29,95 → UP2 39,90 → DS2 19,95 → UP3 20,90 → DS3 10,45 → UP4 59,90 → DS4 29,95 → gracias en italiano.
- En los UP (descuento 0) `{compare}` sale vacío: el tachado va escrito fijo.
- UP2 localizado: «perito» en vez de codificador.
- El email de entrega sale en italiano solo, pero muestra el nombre de la tienda con «🇮🇹 (EM)».
### ⚠️ Ebooks: no cumplen todo lo que promete la landing (controlado el 19/12)
- Los 8 PDFs están en italiano, sin restos de polaco. Pero la **guía principal (153 págs.) no tiene ninguna dosis en números** y remite a «protocollo locale»; la landing promete fármaco, dosis, vía y dilución.
- El **pediátrico (UP3, 68 págs.)** dice que trae mg y ml por fascia de peso y casi no los trae (8 cifras en todo el PDF).
- Pasa también en otros idiomas (cifras con mg/mcg/UI/ml por PDF principal / pediátrico): FR 0 / 0, PT 4 / 0, PL 19 / 1. El pediátrico inglés original tiene 635.
- Arreglo propuesto: rehacer guía y pediátrico con dosis reales, revisadas por alguien del rubro, y cargarlas con «Reemplazar PDF».
### Ads (10, `~/Desktop/emergency-medicine/anuncios-it/`)
- Guiones: `OUTPUTS/2026-12-19-guiones-emergency-medicine-IT.md` (IT + ES voseo). Descripción: `OUTPUTS/2026-12-19-descripcion-ads-emergency-medicine-IT.md`.
- Voz **Orus · gemini-3.8-flash-tts · AI Studio web**; speed 1,00. Texto comparado con el guion; **sin juez de acento**.
- Scripts: `em_voz_it.py`, `em_edit_it.py`, `em_gfx_it.py`, `em_planes_it.json` (lo genera `em_mk_planes_it.py`), `em_cierre_it.py` (nombres con el hook).
- Drive: EMERGENCY MUNDO / **ADS ITALIANO** (id `1wvL8u3ZTNTaITUsimsB9tRcP9LmNE1IP`, cuenta searasantiago58, /u/1/), los 10 recomprimidos a ~9 MB y nombrados con el hook.
- Subida rápida: input «acumulador» propio (un `file_upload` por archivo) y después un solo `DataTransfer` con los 10 al input de Drive.

- 21/12/2026: app de entrega sin login en el área `<tienda>-app` (link en el principal, pospagos dentro de la app). Ver [[app-de-entrega-area-impul]].

## Preguntas abiertas
- Cobro, pixel y dominio (Santiago).
- ¿Se rehacen la guía principal y el pediátrico con dosis reales?

## Relacionado
[[emergency-medicine-pl]] · [[emergency-medicine-pt]] · [[embudo-vsl-post-pago]] · [[guiones-y-anuncios]]

## Fuentes
- Pedido de Santiago en el chat (19/12/2026).
