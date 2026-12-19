# Emergency Medicine PT — Medicina de Urgência: Zero Dúvidas (Portugal)

> Clon en portugués de Portugal de la oferta de guardia francesa (*Médecine d'Urgence*): tienda `medicina-de-urgencia-zero-duvidas` con landing, 8 ebooks regenerados por la IA de Impul y embudo de 8 pospagos, más los 10 ads EM01-EM10 con voz Orus PT-PT. Palabra clave: **MEDICINA URGENCIA PT**.

## Ideas clave
- **Pedido (18/12):** *"agarrá los 10 ads que hicimos para francés de la oferta de guardia, hacelos en portugués, haceme toda la landing en portugués… creá la tienda, meté todo ahí, y con los pospagos también"*. Mercado elegido: **Portugal (PT-PT, euros)**. PDFs: **regenerarlos con la IA de Impul** (no traducirlos nosotros).
- **Precio:** 97 € → **19,90 €** en ads y landing; en Impul quedan los US$ de la tienda FR (principal US$ 27 / 72; upsells 59,90 / 39,90 / 20,90 / 59,90).
- **Tienda:** «🇵🇹 (EM) Medicina de Urgência: Zero Dúvidas», hecha con *Copiar una tienda que ya tengo* desde la FR; idioma de la tienda pt-PT; checkout y pestaña «Medicina de Urgência: Zero Dúvidas».

## Detalles / notas
### Tienda (TERMINADA, falta cobro y pixel, que son de Santiago)
- **Ebooks:** títulos y descripciones en PT-PT, y el contexto de la IA (Configuración → General) en portugués. Los PDFs franceses se sacaron con *Remover PDF* y se usó **Generar todos** en estilo **Editorial** (el mismo de los franceses). Salieron los 8 en portugués de Portugal (36-88 págs., «equipa», «registo», «telemóvel»), copia en `~/Desktop/emergency-medicine/portugues/.taller/pdfs_pt/`.
  - El botón **Generar con IA** sólo aparece cuando la tarjeta queda *Sin contenido*: hay que sacar el PDF primero.
  - Las descripciones de los upsells son el **prompt** del ebook: se traducen enteras (partes, listas de protocolos, idioma, vocabulario local).
- **Landing:** traducida por string (523 textos) sin tocar el HTML; **15 de las 18 imágenes tenían francés quemado** y se rehicieron sin IA (tapas reescritas con perspectiva, páginas de protocolo rehechas en HTML y pegadas con warp, carteles «URGÊNCIA» / «SAÍDA DE EMERGÊNCIA»). Subidas a Recursos y links reemplazados. Verificada en vivo.
- **Pospagos:** 4 UP + 4 DS en TSL, en PT-PT; gracias en portugués sin el aviso en español; embudo **Activo**, probado en demo.
  - ⚠️ La copia traía los **DS en «$ Off» (24/16/6/30)** y las ruletas del HTML cayendo en 40/40/28/50 %. Se pasaron los 4 a **50 % Off** y las ruletas a 50 % (`GANA = 50` + la etiqueta del gajo ganador). **La tienda FR tiene el mismo HTML: revisarla.**
### Ads (10, `~/Desktop/emergency-medicine/anuncios-pt/EMxx_PT.mp4`)
- **Drive:** Ebook Dami / *Ebook Emergency Medicine (PT)* / *Videos terminados* (https://drive.google.com/drive/folders/1eh6-lX9hT8PLBefbuFOa7qL2byh4LfNU), recomprimidos a ~9,5 MB en 2 pasadas (originales 14-23 MB, 1080x1920).
- Ojo al copiar `em_gfx` a otro idioma: la tarjeta de protocolo tiene el nombre del producto **quemado en el código** (salió «MÉDECINE D'URGENCE» en EM04/EM07 y se rehizo). Textos largos del plan (bajada del 180, filas de tarjetas) se salen del cuadro: mirar la hoja de cuadros.
- Guiones en `OUTPUTS/2026-12-18-guiones-emergency-medicine-PT.md` (PT + ES voseo), tuteo entre colegas («banco», «especialista», «interno», «telemóvel»).
- Voz **Orus, gemini-3.8-flash-tts, AI Studio web**. Estilo: *médico de urgência de Lisboa, 45 anos, português europeu nativo (nunca brasileiro), voz grave de peito*. F0 ≈ 105 Hz; juez de acento 10/10 PT-PT. Speed 1,00 (como el francés).
  - La cuota de 3.8 se terminó en la cuenta de Juan a la 3.ª voz: el mismo modelo siguió en la cuenta de Santiago (`/u/1/`), con el mismo resultado de acento.
- Montaje: `em_voz_pt.py` → `em_edit_pt.py` (+ `em_gfx_pt.py`, `em_planes_pt.json`), mismo b-roll plano por plano que EM01-EM10 (`portugues/.taller/match/mNN.json`, reconstruido por cuadros).

### Descripción de los ads
- Texto principal en PT-PT (traducido de la descripción US que pasó Santiago): `OUTPUTS/2026-12-18-descripcion-ads-emergency-medicine-PT.md`. Botón de Meta en PT-PT = «Saiba mais».

- 🆕 18/12: las 4 imágenes «full» del visor de páginas (19-22, `data-full`) seguían en francés; reemplazadas por las páginas PT (`pages_fork/r06-r09.png`).

## Preguntas abiertas
- Cobro y pixel de la tienda (Santiago).
- Las páginas de protocolo rehechas en las imágenes 06-09 de la landing tienen dosis puestas a mano: conviene que las mire alguien del rubro.

## Relacionado
[[emergency-medicine-us]] · [[embudo-vsl-post-pago]] · [[tsl-pospago]] · [[internacionalizacion]] · [[guiones-y-anuncios]]

## Fuentes
- Pedido de Santiago en el chat (18/12/2026).
