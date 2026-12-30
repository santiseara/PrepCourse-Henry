# Emergency Medicine DA — Akutmedicin: Intet Gætværk (Dinamarca)

> Clon danés de la oferta de guardia (copia de la tienda IT): tienda `akutmedicin-intet-gaetvaerk` con landing DA, 8 ebooks regenerados por la IA de Impul, embudo 4 UP + 4 DS al 50 %, app de entrega sin login y 10 ads EM01-EM10 con voz Orus en danés. Palabra clave: **AKUTMEDICIN DA**.

> **Entregable desde el 30/12/2026:** app de las 180 tarjetas y bonos en PDF nuevos, ver [[emergency-app-tarjetas]].

## Ideas clave
- **Pedido (21/12/2026):** «la oferta de emergency para el idioma de danés. El mismo proceso de siempre… exactamente igual».
- **Precio:** **149 kr** en ads y landing (tachado 729 kr). En Impul, en dólares convertidos con USD/DKK 0,143158 del 22/12 00:02 UTC: principal **US$ 21,33** (tachado 104,36). Bonos tachados 17,04 / 11,31 / 8,45. UP 59,90 / 39,90 / 20,90 / 59,90 (tachados ×2), DS al 50 %.

## Detalles / notas
### Tienda
- «🇩🇰 (EM) Akutmedicin: Intet Gætværk»; idioma `da`; checkout, pestaña y SEO sin bandera ni siglas. Copiada de la IT con «Copiar una tienda que ya tengo» (USD); PDFs italianos heredados borrados antes de «Generar todos» (Editorial).
- Productos: b1 «Doser i lommen», b2 «40 akutscorer», b3 «30 ordinationsark»; up1 «Personlig 1:1-assistent 🤖✨», up2 «Vandtæt Journal™ ⚖️🩺», up3 «Børnedoser i Akutten™ 👶💉», up4 «Vinterpres-systemet™ ❄️🚑».
- Landing e imágenes DA (22 webp, rehechas sobre las IT) en `~/Desktop/emergency-medicine/danes/.taller/` (`html_da/`, `imgs_da/`, `scripts_imgs/`, `productos_da.json`, `config_da.json`).
- Config General: los campos 7–8 se guardan con «Guardar contexto» y el 9 con «Guardar descripción», no con «Guardar cambios».
- Embudo recorrido en la demo rechazando todo: UP1 → DS1 → UP2 → DS2 → UP3 → DS3 → UP4 → DS4 → «Køb gennemført!» en danés.
- Checkout en vivo: US$ 21,33, bonos con nombre danés, total tachado 141,16, ahorro 119,83. Mail de entrega en danés (con «🇩🇰 (EM)» en el nombre, igual que la IT).
### App de entrega
- Área `akutmedicin-intet-gaetvaerk-app` (idioma `da`; en CREA el código es `da`, no `da-DK`: con `da-DK` el formulario queda en es-AR y da «Error al crear»).
- Link en el principal; checkout con bloque «HTML personalizado» propio por pospago. ⚠️ La tienda copiada traía el bloque de la IT con IDs italianos mezclados: `CK` dice «YA TIENE bloque» y no lo toca, hay que reemplazar el texto a mano.
- Traducción `trad/em_da.json`; garantía **7 días** (como la landing). Las 6 apps EM anteriores dicen 30 días: pendiente de decisión de Santiago.
### ⚠️ Ebooks (controlados el 21/12)
- Los 8 PDF en danés, sin restos de italiano. Igual que en IT: la **guía principal casi sin dosis en números (6)** y el **pediátrico sin ninguna (0)**; el bono «Doser i lommen» sí trae (72).
### Ads (10, `~/Desktop/emergency-medicine/anuncios-da/`)
- Guiones: `OUTPUTS/2026-12-21-guiones-emergency-medicine-DA.md` (DA + ES). Descripción: `OUTPUTS/2026-12-21-descripcion-ads-emergency-medicine-DA.md` (título «Se en side gratis», botón «Læs mere»).
- Voz **Orus · AI Studio web · speed 1,00**. Cuota: V01–V05 gemini-3.8-flash-tts, V06–V09 3.8-flash-lite, V10 3.1-flash-tts-preview (en dos tramos; de un tirón salió cortada). Verificadas con whisper `medium` contra el guion (cobertura 87–94 %).
- Scripts `_da` en `OUTPUTS/scripts-vsl/` (whisper `medium`, tarjeta anterior se apaga al entrar la siguiente). Render 1080x1920 → 720x1280.
- Drive: EMERGENCY MUNDO / **ADS DANES** (id `1WwxoeH9LX0g1vWDJhuyCfQqbjSkWwlSO`, cuenta searasantiago58, en este Chrome es `/drive/u/0/`), copias a ≤ 9 MB nombradas con el hook.

## Preguntas abiertas
- Cobro, pixel y dominio (Santiago).
- ¿Se rehacen la guía principal y el pediátrico con dosis reales (también IT/PL/FR/PT)?
- ¿Se corrige a 7 días la garantía de las otras 6 apps EM?

## Relacionado
[[emergency-medicine-it]] · [[emergency-medicine-pl]] · [[app-de-entrega-area-impul]] · [[guiones-y-anuncios]]

## Fuentes
- Pedido de Santiago en el chat (21/12/2026).
