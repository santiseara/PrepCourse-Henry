# Vidas Pasadas en esloveno (Tvoje preteklo življenje)

> La oferta de [[vidas-pasadas]] clonada a **esloveno («ti»), 16,90 € en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-fi]]. Palabra clave: **TVOJE PRETEKLO ZIVLJENJE**. Pedido el 24/12/2026.

## Ideas clave
- **Precio:** US$ 17,90 en Impul; quiz y VSL **16,90 €**, tachado 338 €. Pospagos US$ 59,90 / 39,90 / 20,90 / 59,90; downsells 35,90 / 23,90 / 14,90 / 29,90.
- **Personajes:** Elías Varela = **Elijas Vrhovec** («numerolog»); maestro = **Mojster Salim**.
- **Palabras fijas:** «Test preteklega življenja», «Obred karmične poravnave», «Zemljevid preteklih življenj», regalos «Darilo 1-3». Evitar «zaprtje» suelto (también es estreñimiento): «zaključek». Botón del checkout: «ŽELIM SVOJ ZEMLJEVID». El botón de Meta en esloveno no está confirmado: los guiones dicen «Tapni gumb tukaj spodaj».
- **Pospagos:** Zvezek Mojstra Salima · Dolg tvojih bližnjih · Prekinitev rodbinskega dolga · Elijas, vsak dan.

## Archivos (raíz `~/Desktop/Vidas Pasadas/esloveno/`)
- `landing/PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py sl <iframe.txt|-> <segundos>`.
- Guiones: `OUTPUTS/2026-12-24-ads-vidas-pasadas-SI.md`, `OUTPUTS/2026-12-24-guion-vsl-vidas-pasadas-SI.md`, `OUTPUTS/2026-12-24-descripcion-ads-vidas-pasadas-SI.md`.
- `producto/` y `producto/pospagos/` (`OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-sl/`). Scripts de video en `ads-si-1224/`. Taller: `.taller/`.

## Estado (24/12/2026)
- ✅ Tienda `tvoje-preteklo-zivljenje.impultienda.ar` «🇸🇮 (VP) Tvoje preteklo življenje» (copiada de la finlandesa, USD): quiz, 8 productos con tapa y entregable, 8 páginas y gracias. Embudo **Activo**, recorrido en la demo por la rama de rechazo con los 8 precios correctos.
- ✅ Checkout igual al argentino, con cabecera propia por pospago, probado en vivo.
- ✅ App `tvoje-preteklo-zivljenje-app.impultienda.ar`, puesta como link del producto principal; audio del Darilo 1 (9:32) probado ahí.
- ✅ 10 ads (6 videos + 4 fotos) en Drive *Test de vida pasada / ADS ESLOVENIA* y en `anuncios/`: 720x1280, decodifican completos.
- ✅ **VSL `vsl/VSL-TVOJE-PRETEKLO-ZIVLJENJE.mp4`** (13:43, 155 MB, Avatar 6 Estándar 720p). Control: labios 0 cuadros en 15 puntos, voz 0 ms, subtítulos 12/15 (los otros 3 son errores del transcriptor). La oferta («Pod tem videom je gumb») arranca a los **716,5 s**.
- ✅ Embed de Panda (`20cb8516…`) pegado el 24/12: la oferta sigue tapada a los 715 s y se abre a los 716. El audio de Panda coincide con el VSL local.
- Falta (de Santiago): cobro, pixel y dominio.

## Lo aprendido
- **`file_upload`: el tope de 10 MB es por lote entero.** Si se pasa, no sube nada del lote y los productos quedan con el PDF del idioma viejo. Medir el tamaño de cada PDF publicado contra el local.
- **Controlar cada voz contra su propio texto** (`voz_ctl.py`): una salió con el guion de otra y sólo lo detectó la comparación.
- **PDF a app en esloveno:** el PDF separa š č ž («ž enska»); `unir_sc.py` las junta comparando con la fuente.
- **HeyGen, cuenta de ebooks:** avatares «VP FR v1..v6» y «VA FR Elias Varela VSL». El conector es de otra cuenta: se baja con el botón Descargar en `/avatar-video/<id>/magic-edit` (el video arranca solo: mutear). Avatar IV no aparecía: Avatar 6 Estándar 720p.
- **Quiz sin VSL:** `SEGUNDOS_OFERTA` se puede publicar antes del embed; sin video no se aplica. Al llegar el embed se toca sólo el template.

## Preguntas abiertas
- Ningún nativo revisó el esloveno. El acento se puntuó sólo en la voz del ad 1 (9/10); el resto se controló contra el guion.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-fi]] · [[app-de-entrega-area-impul]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 24/12/2026.
