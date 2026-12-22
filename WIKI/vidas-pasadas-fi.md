# Vidas Pasadas en finlandés (Edellinen elämäsi)

> La oferta de [[vidas-pasadas]] clonada a **finlandés («sinä»), 16,90 € en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-no]]. Palabra clave: **EDELLINEN ELAMASI**. Pedido el 22/12/2026.

## Ideas clave
- **Precio:** US$ 17,90 en Impul; quiz y VSL **16,90 €**, tachado 338 € (247 + 27 + 37 + 27). Pospagos US$ 59,90 / 39,90 / 20,90 / 59,90; downsells 35,90 / 23,90 / 14,90 / 29,90.
- **Personajes:** Elías Varela = **Elias Varjola** («numerologi»); maestro = **Mestari Salim**. Ejemplos del VSL: Raija de Hämeenlinna y Marjatta de Kuopio.
- **Palabras fijas:** «Edellisen elämän testi», «Karmisen tilinteon rituaali», «Edellisten elämiesi kartta», la deuda «velka», saldarla «kuitata», el cobrador «velanperijä», regalos «Lahja 1-3». Botón de Meta: «Lue lisää». Botón del checkout: «HANKI KARTTASI».
- **Pospagos:** Mestari Salimin muistikirja · Läheistesi velka · Sukuvelan katkaisu · Elias, joka päivä.

## Archivos (raíz `~/Desktop/Vidas Pasadas/finlandes/`)
- `landing/PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py fi <iframe.txt|-> <segundos>`.
- Guiones: `OUTPUTS/2026-12-22-ads-vidas-pasadas-FI.md`, `OUTPUTS/2026-12-22-guion-vsl-vidas-pasadas-FI.md`, `OUTPUTS/2026-12-22-descripcion-ads-vidas-pasadas-FI.md`.
- `producto/` (`OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-fi/`) y `producto/pospagos/` (`OUTPUTS/scripts-vsl/pp_vp_{tapas,pdfs}_fi.py`). Taller: `.taller/`.

## Estado (22/12/2026)
- ✅ Tienda `edellinen-elamasi.impultienda.ar` «🇫🇮 (VP) Edellinen elämäsi» (copiada de la noruega, USD): quiz, 8 productos con tapa y entregable, 8 páginas y gracias. Embudo **Activo**, recorrido en la demo por la rama de rechazo con los 8 precios correctos.
- ✅ Checkout igual al argentino (banner y botón en finlandés, sellos, 30 días) con cabecera propia por pospago, probado en vivo.
- ✅ App de entrega `edellinen-elamasi-app.impultienda.ar`, puesta como link del producto principal.
- ✅ Lahja 1 en audio (9:48), enlazada en la tienda y en la app.
- ✅ 10 ads (6 videos + 4 fotos) en Drive *Test de vida pasada / ADS FINLANDIA* y en `anuncios/`.
- ✅ **VSL `vsl/VSL-EDELLINEN-ELAMASI.mp4`** (15:28, 166 MB, Avatar IV 720p). Control: labios 0 cuadros en 17 puntos, voz 0 ms, subtítulos 11/14 (los otros 3 son cifras o cortes del transcriptor). La oferta («Tämän videon alla on painike») arranca a los **810,0 s**.
- ✅ Embed de Panda (`4c6b9e43…`) pegado el 22/12: la oferta sigue tapada a los 809 s y se abre a los 810. El audio de Panda coincide con el VSL local.
- Falta (de Santiago): cobro, pixel y dominio.

## Lo aprendido
- **App: palabras cortadas.** El PDF parte palabras al final del renglón («si - nulle») y la app las copiaba así. `unir_guiones.py <tienda> <fuentes.py>` las recompone contra el texto fuente, antes de `generar.py`. La app noruega publicada tiene el mismo defecto («skyl - des»).
- **App: regalo de audio** decía «0 / 0 leído»; `app.js` ahora muestra «escuchá el audio». Las apps ya publicadas no cambian hasta volver a pegarlas.
- **Drive web:** un input propio acumula los archivos (un `file_upload` por archivo) y un solo `DataTransfer` sube los 6 juntos.
- **HeyGen** abre con el último avatar usado, aunque sea de otra sesión: verificar que diga Elias Varela.
- **Pestaña dormida** («zero size 0x0»): abrir otra y cerrar la vieja.
- **Pegar el embed:** el quiz publicado usa las imágenes alojadas en la tienda (47 KB; el archivo local pesa 108 KB). Cambiar sólo el `<template id="vsl-template">` y `SEGUNDOS_OFERTA` en el editor, sin repegar todo. `build_idioma.py` quiere el `<iframe>` sin el `<div>` de afuera.
- `localStorage` del panel puede estar lleno: usar `sessionStorage`.

## Preguntas abiertas
- El acento se puntuó sólo en cinco voces (10/10 en VSL W0 y W4 y en los ads 1, 4 y el entrevistador del 3). El resto se controló contra el guion, no por acento.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-no]] · [[app-de-entrega-area-impul]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 22/12/2026.
