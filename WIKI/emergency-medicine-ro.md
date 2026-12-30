# Emergency Medicine RO — Medicină de Urgență: Zero Dubii (Rumania)

> Clon rumano de la oferta de guardia (copia de la tienda DA): tienda `medicina-de-urgenta-zero-dubii` con landing RO, 8 ebooks de la IA de Impul, embudo 4 UP + 4 DS al 50 %, app de entrega sin login y 10 ads EM01-EM10 con voz Orus en rumano. Palabra clave: **EMERGENCY RO**.

> **Entregable desde el 30/12/2026:** app de las 180 tarjetas y bonos en PDF nuevos, ver [[emergency-app-tarjetas]].

## Ideas clave
- **Pedido (26/12/2026):** «Haceme la oferta de emergency, exactamente igual, pero para el idioma rumano, todo igual, creame la tienda en impul y alojame todo ahi».
- **Precio:** **99 lei** en ads y landing (tachado 485 lei). En Impul: principal **US$ 19,80** (tachado 97,02). Bonos tachados 15,80 / 10,40 / 7,80. UP 59,90 / 39,90 / 20,90 / 59,90 (tachados ×2), DS al 50 %.

## Detalles / notas
### Tienda
- «🇷🇴 (EM) Medicină de Urgență: Zero Dubii»; idioma `ro`; checkout, pestaña y SEO sin bandera ni siglas. Copiada de la DA (la DA no se tocó); los 8 PDF daneses heredados se removieron con el OK de Santiago.
- Landing (22 imágenes) y páginas del embudo en `~/Desktop/emergency-medicine/rumano/.taller/`.
- Embudo recorrido en la demo rechazando todo: UP1 → DS1 → UP2 → DS2 → UP3 → DS3 → UP4 → DS4 → «Comandă finalizată!». Quedó **Activo**.
- Checkout en vivo: US$ 19,80, total tachado 131,02, ahorro 111,22. Visto «como Rumania» sale en rumano; desde Argentina se ve en castellano.
- ⚠️ El **mail de entrega sale en castellano** (igual que en hebreo) y con «🇷🇴 (EM)» en el nombre. En la página de gracias queda fijo un «Gracias por tu compra» al pie: Impul no deja sacarlo.
### App de entrega
- Área `medicina-de-urgenta-zero-dubii-app` (`ro`), pegada en `/miembros/landing`; link en el principal. Los 4 `/checkout?p=` probados: título, precio y tachado correctos.
- Traducción `trad/em_ro.json`. Los PDF rumanos se leen con `libro_ro.py` (PyMuPDF): pypdf separa ă î ș ț («diferen ț e»).
### ⚠️ Ebooks (controlados el 26/12)
- Los 8 PDF en rumano, sin restos de danés. Dosis con número y unidad (conteo automático): guía principal **43**, pediátrico **3** y **«Doze de buzunar» 0**: lista los medicamentos sin ninguna dosis (en DA traía 72). La landing promete 150 medicamentos con dosis.
- La landing promete **5 bonos** (igual que la DA) y se entregan 3 libros. «Cei 25 pe care nu-i trimiți acasă» y la calculadora de perfusión son sólo una sección de la guía: no hay lista de 25 ni calculadora.
- Sin revisión médica ni de un nativo.
### Ads (10, `~/Desktop/emergency-medicine/anuncios-ro/`)
- Guiones: `OUTPUTS/2026-12-26-guiones-emergency-medicine-RO.md` (RO + ES). Descripción: `OUTPUTS/2026-12-26-descripcion-ads-emergency-medicine-RO.md` (título «Apasă pe „Află mai multe”», botón «Află mai multe»).
- Voz **Orus · AI Studio web · speed 1,00**. V01–V06 gemini-3.8-flash-tts, V07–V10 3.8-flash-lite. Verificadas con whisper contra el guion (cobertura 93–98 %).
- Scripts `_ro` en `OUTPUTS/scripts-vsl/`. Drive: EMERGENCY MUNDO / **ADS RUMANO** (id `1rXN4iUgpK3OxwiZlsy-HSjOTZk-E75T9`), copias a ≤ 9 MB nombradas con el hook (EM10 recortado por largo).
### Aprendizajes
- AI Studio 3.8 ya no deja el WAV en `<audio>`: se captura enganchando `BaseAudioContext.prototype.createBuffer`.
- El localStorage del panel está lleno: para guardar textos grandes, IndexedDB.
- Al copiar una tienda, la moneda salta a ARS al elegir la de origen: volver a USD antes de crear, y corregir los decimales después.

## Preguntas abiertas
- Cobro, pixel y dominio (Santiago).
- ¿Se rehacen «Doze de buzunar» y el pediátrico con dosis reales revisadas por alguien del rubro?
- ¿Se arman los bonos 4 y 5, o la landing pasa a decir 3?
- Hay tiendas EM en alemán, búlgaro y eslovaco en Impul que no tienen página en la WIKI.

## Relacionado
[[emergency-medicine-da]] · [[emergency-medicine-he]] · [[app-de-entrega-area-impul]] · [[guiones-y-anuncios]]

## Fuentes
- Pedido de Santiago en el chat (26/12/2026).
