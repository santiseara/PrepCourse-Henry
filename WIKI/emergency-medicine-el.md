# Emergency Medicine EL — Επείγουσα Ιατρική: Χωρίς Εικασίες (Grecia)

> Clon griego de la oferta de guardia (copia de la tienda HR): tienda `epeigousa-iatriki-xoris-eikasies` con landing EL, 8 ebooks de la IA de Impul, embudo 4 UP + 4 DS al 50 %, app de entrega sin login y 10 ads EM01-EM10 con voz Orus en griego. Palabra clave: **EMERGENCY EL**.

> **Entregable desde el 30/12/2026:** app de las 180 tarjetas y bonos en PDF nuevos, ver [[emergency-app-tarjetas]].

## Ideas clave
- **Pedido (27/12/2026):** «Haceme la oferta de emergency pero en griego, completa, con todo, como siempre, subime todo a impultienda».
- **Precio:** **19,90 €** en ads y landing (tachado 97 €). En Impul: principal **US$ 21,30** (tachado 103,81). Bonos tachados 15,95 / 10,59 / 8,45. UP 59,90 / 39,90 / 20,90 / 59,90 (tachados ×2), DS al 50 %.

## Detalles / notas
### Tienda
- «🇬🇷 (EM) Επείγουσα Ιατρική: Χωρίς Εικασίες»; idioma `el`; checkout, pestaña y SEO sin bandera ni siglas. Copiada de la HR (la HR no se tocó); los 8 PDF croatas heredados se removieron de la tienda nueva.
- Landing (22 imágenes) y páginas del embudo en `~/Desktop/emergency-medicine/griego/.taller/`.
- Embudo recorrido en la demo rechazando todo: UP1 → DS1 → UP2 → DS2 → UP3 → DS3 → UP4 → DS4 → «Η παραγγελία σου ολοκληρώθηκε!». Quedó **Activo**.
- Visto «como Grecia», el checkout sale en griego; desde Argentina, en castellano.
- ⚠️ El **mail de entrega sale en castellano** y con «🇬🇷 (EM)» en el nombre, y la página de gracias deja fijo un «Gracias por tu compra» al pie. Es de Impul, igual que en HR, RO y HE.
### App de entrega
- Área `epeigousa-iatriki-xoris-eikasies-app` (`el`), pegada en `/miembros/landing`; link en el principal. Los 4 `/checkout?p=` probados: título, precio y tachado correctos.
- Traducción `trad/em_el.json`; los PDF se leen con `libro_el.py`.
### ⚠️ Ebooks (controlados el 27/12)
- Los 8 PDF en griego, sin restos de croata. Menciones de dosis con número y unidad (conteo automático): guía principal **22** (casi todas la concentración de adrenalina), «Δόσεις τσέπης» **107**, pediátrico **49** (acá sí hay dosis por kilo), invierno **4**.
- **Tres errores corregidos** en la app y en los PDF: adrenalina en paro rotulada «1 mg/ml, intramuscular» (dosis de bolsillo) y «1 mg/ml» (guía), que pasó a 0,1 mg/ml endovenosa; y los líquidos de mantenimiento 4-2-1 del pediátrico en ml/kg/**24 h**, que son por **hora**. Parche: `parche_unidades_el.py`; originales guardados como `orig-00/01/06.pdf`.
- «Δόσεις τσέπης» promete 150 fármacos con dosis: los capítulos 1 y 2 (50 fármacos) describen el uso pero casi no traen dosis.
- El control fue de unidades groseras: **no hubo revisión médica** ni de un nativo.
- La landing promete 5 bonos y se entregan 3 libros (faltan la lista de 25 pacientes y la calculadora de infusión), igual que en HR, RO y DA.
### Ads (10, `~/Desktop/emergency-medicine/anuncios-el/`)
- Guiones: `OUTPUTS/2026-12-27-guiones-emergency-medicine-EL.md` (EL + ES). Descripción: `OUTPUTS/2026-12-27-descripcion-ads-emergency-medicine-EL.md` (título «Πάτα «Μάθετε περισσότερα»»).
- Voz **Orus · AI Studio web · gemini-3.8-flash-tts · speed 1,00**, las 10 en una sola pasada.
- Scripts `_el` en `OUTPUTS/scripts-vsl/`. Drive: EMERGENCY MUNDO / **ADS GRIEGO** (id `15pp6i-9fVEOHIxSabBjyZTfuTPb8qCzl`).
### Aprendizajes del griego
- **Fuentes:** Poppins y Montserrat no tienen griego → **Inter**. Las mayúsculas griegas van **sin tilde**: con `lang="el"` en el contenedor, `text-transform:uppercase` las saca solo.
- **PDF de Impul:** griego y números están en subconjuntos de fuente distintos; al parchear, elegir la fuente letra por letra y no usar Georgia para los números («0,1» se lee «o,1»).

## Preguntas abiertas
- Cobro, pixel y dominio (Santiago).
- ¿Se arman los bonos 4 y 5, o la landing pasa a decir 3?
- ¿Se completa «Δόσεις τσέπης» con las dosis que faltan, revisadas por alguien del rubro?

## Relacionado
[[emergency-medicine-hr]] · [[emergency-medicine-ro]] · [[app-de-entrega-area-impul]] · [[guiones-y-anuncios]]

## Fuentes
- Pedido de Santiago en el chat (27/12/2026).
