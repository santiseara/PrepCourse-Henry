# Emergency Medicine HE — רפואה דחופה: אפס ספקות (Israel)

> Clon hebreo de la oferta de guardia (copia de la tienda danesa): tienda `refua-dhufa-efes-sfekot` con landing HE de derecha a izquierda, 8 ebooks regenerados por la IA de Impul, embudo 4 UP + 4 DS al 50 %, app de entrega sin login y 10 ads EM01-EM10 con voz Orus en hebreo. Palabra clave: **EMERGENCY HE**.

> **Entregable desde el 30/12/2026:** app de las 180 tarjetas y bonos en PDF nuevos, ver [[emergency-app-tarjetas]].

## Ideas clave
- **Pedido (24/12/2026):** «haceme la oferta de emergency para hebreo. Hacela completa… los mismos anuncios que venís haciendo siempre. No cambies absolutamente nada».
- **Precio:** **69.90 ₪** en ads y landing (tachado 339 ₪). En Impul, en dólares (3,305524 ILS por US$, 24/12): principal **US$ 21,15** (tachado 102,55). Bonos tachados 16,64 / 11,80 / 8,77. UP 59,90 / 39,90 / 20,90 / 59,90 (tachados ×2), DS al 50 %.
- Se le habla al lector en plural (אתם); botones en primera persona. Los ebooks de la IA usan singular masculino.

## Detalles / notas
### Tienda
- «🇮🇱 (EM) רפואה דחופה: אפס ספקות»; idioma `he`; checkout y pestaña sin bandera ni siglas. Copiada de la DA; PDF heredados borrados antes de «Generar todos» (Editorial, unos 30-60 min).
- Productos: b1 «מינונים בכיס», b2 «40 מדדים קליניים למיון», b3 «30 דפי הוראות»; up1 «עוזר אישי 1:1 🤖✨», up2 «רשומה חסינה™ ⚖️🩺», up3 «מינוני ילדים במיון™ 👶💉», up4 «ערכת עומס החורף™ ❄️🚑».
- Landing e imágenes HE (22 webp) en `~/Desktop/emergency-medicine/hebreo/.taller/` (`html_he/`, `imgs_he/`, `scripts_imgs/`, `GLOSARIO_HE.md`).
- Embudo recorrido en la demo rechazando todo: UP1 → DS1 → … → DS4 → «הרכישה הושלמה!». Checkout en vivo US$ 21,15 y los 4 `/checkout?p=<id>` con cabecera propia.
- ⚠️ **Mail de entrega en español:** Impul no lo traduce al hebreo. La tienda israelí de Retrato (`ha-portret-shel-haahava`) manda el mismo.
### App de entrega
- Área `refua-dhufa-efes-sfekot-app` (`he`), link en el principal. Primera app **de derecha a izquierda**: `rtl.css` y `trad/em_he.json`.
- **Los PDF en hebreo salen con las palabras al revés** con pypdf. Extractor propio `libro_he.py` (PyMuPDF por letra + orden bidi). Control: 1.463 renglones con cifras o latín comparados con el PDF; sólo difieren 4, por una marca invisible en «aPTT/PT» y «MRCP/CT».
### ⚠️ Ebooks (controlados el 24/12)
- Los 8 PDF en hebreo, sin restos de danés. Dosis con número y unidad (conteo automático): guía principal **53** en 180 protocolos, «מינונים בכיס» 59, pediátrico 44. Más que en IT/DA, pero la guía sigue sin número en muchos protocolos y la landing promete dosis.
- Sin revisión médica ni de hablante nativo.
### Ads (10, `~/Desktop/emergency-medicine/anuncios-he/`)
- Guiones: `OUTPUTS/2026-12-24-guiones-emergency-medicine-HE.md` (HE + ES). Descripción: `OUTPUTS/2026-12-24-descripcion-ads-emergency-medicine-HE.md` (título «הציצו בעמוד אחד בחינם», botón «מידע נוסף»).
- Voz **Orus · AI Studio web · speed 1,00**, tres modelos por cuota: gemini-3.8-flash-tts, 3.8-flash-lite-tts y 3.1-flash-tts-preview. **El 3.1 corta el hebreo largo**: V09 y V10 van por párrafos y se unen con 0,45 s de pausa. Las 10 controladas con whisper.
- Scripts `_he` en `OUTPUTS/scripts-vsl/`. Drive: EMERGENCY MUNDO / **ADS HEBREO** (id `1PFIkI5UCyN_jRaHPqE1t2tJGrZftxRRz`), copias a ≤ 9 MB nombradas con el hook (EM10 recortado por largo).

## Preguntas abiertas
- Cobro, pixel y dominio (Santiago).
- Garantía: landing y app dicen 7 días; UP2 y DS2 dicen 30, como en todos los idiomas.
- ¿Se completan las dosis de la guía principal?

## Relacionado
[[emergency-medicine-da]] · [[emergency-medicine-it]] · [[app-de-entrega-area-impul]] · [[internacionalizacion]]

## Fuentes
- Pedido de Santiago en el chat (24/12/2026).
