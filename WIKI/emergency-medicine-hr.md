# Emergency Medicine HR — Hitna medicina: Bez nagađanja (Croacia)

> Clon croata de la oferta de guardia (copia de la tienda RO): tienda `hitna-medicina-bez-nagadanja` con landing HR, 8 ebooks de la IA de Impul, embudo 4 UP + 4 DS al 50 %, app de entrega sin login y 10 ads EM01-EM10 con voz Orus en croata. Palabra clave: **EMERGENCY HR**.

> **Entregable desde el 30/12/2026:** app de las 180 tarjetas y bonos en PDF nuevos, ver [[emergency-app-tarjetas]].

## Ideas clave
- **Pedido (26/12/2026):** «Ahora haceme emergency pero para croata».
- **Precio:** **19,90 €** en ads y landing (tachado 97 €). En Impul: principal **US$ 21,29** (tachado 103,79). Bonos tachados 15,94 / 10,59 / 8,45. UP 59,90 / 39,90 / 20,90 / 59,90 (tachados ×2), DS al 50 %.

## Detalles / notas
### Tienda
- «🇭🇷 (EM) Hitna medicina: Bez nagađanja»; idioma `hr`; checkout, pestaña y SEO sin bandera ni siglas. Copiada de la RO (la RO no se tocó); los 8 PDF rumanos heredados se removieron de la tienda nueva.
- Landing (22 imágenes) y páginas del embudo en `~/Desktop/emergency-medicine/croata/.taller/`.
- Embudo recorrido en la demo rechazando todo: UP1 → DS1 → UP2 → DS2 → UP3 → DS3 → UP4 → DS4 → «Narudžba je dovršena!». Quedó **Activo**.
- Visto «como Croacia», el checkout sale en croata; desde Argentina, en castellano.
- ⚠️ El **mail de entrega sale en castellano** y con «🇭🇷 (EM)» en el nombre; en la página de gracias queda fijo un «Gracias por tu compra» al pie. Es de Impul, igual que en RO y HE.
### App de entrega
- Área `hitna-medicina-bez-nagadanja-app` (`hr`), pegada en `/miembros/landing`; link en el principal. Los 4 `/checkout?p=` probados: título, precio y tachado correctos.
- Traducción `trad/em_hr.json`. Los PDF se leen con `libro_hr.py`, que mide el interlineado por línea de base (con el bbox, las tildes de č š ž partían recuadros y listas).
### ⚠️ Ebooks (controlados el 26/12)
- Los 8 PDF en croata, sin restos de rumano. Dosis con número y unidad (conteo automático): guía principal **29**, «Džepne doze» **176**, pediátrico **0 dosis reales** (explica el método, no trae las dosis por zona que promete), invierno **0**.
- **Tres errores de unidad de la IA corregidos** en la app y en los PDF: noradrenalina en mg/kg/min (era µg/kg/min), adrenalina IM «5 ml» (eran 0,5 ml) y acetilcisteína «200 ml/kg» (eran 200 ml). Parche: PyMuPDF, originales guardados como `orig-00.pdf` y `orig-01.pdf`.
- El conteo y el control fueron de unidades groseras: **no hubo revisión médica** ni de un nativo.
- La landing promete 5 bonos y se entregan 3 libros (no hay lista de 25 pacientes ni calculadora de infusión), igual que en RO y DA.
### Ads (10, `~/Desktop/emergency-medicine/anuncios-hr/`)
- Guiones: `OUTPUTS/2026-12-26-guiones-emergency-medicine-HR.md` (HR + ES). Descripción: `OUTPUTS/2026-12-26-descripcion-ads-emergency-medicine-HR.md` (título «Dodirni „Saznaj više”», botón «Saznaj više»).
- Voz **Orus · AI Studio web · speed 1,00**. V01–V05 gemini-3.8-flash-tts, V06–V10 3.8-flash-lite.
- Scripts `_hr` en `OUTPUTS/scripts-vsl/`. Drive: EMERGENCY MUNDO / **ADS CROATA** (id `1PNKK3S7PBMTRtpa_uH9mP0FZFZ9QbCfh`), copias a ≤ 9 MB nombradas con el hook (EM10 recortado por largo).
### Aprendizajes
- **Controlar unidades en todo ebook médico de la IA de Impul** antes de publicar: buscar `mg/kg/min`, `ml/kg` y volúmenes de adrenalina.
- Al clonar los scripts de ads, `grep` del idioma anterior en `em_gfx_*` (quedaba el rótulo «realitate»). Las tarjetas quedan en caché en `TMP/_tNN`: si se corrige un texto, renderizar con otra carpeta TMP o sale la tarjeta vieja.

## Preguntas abiertas
- Cobro, pixel y dominio (Santiago).
- ¿Se rehace el pediátrico con dosis reales revisadas por alguien del rubro?
- ¿Se arman los bonos 4 y 5, o la landing pasa a decir 3?

## Relacionado
[[emergency-medicine-ro]] · [[emergency-medicine-da]] · [[app-de-entrega-area-impul]] · [[guiones-y-anuncios]]

## Fuentes
- Pedido de Santiago en el chat (26/12/2026).
