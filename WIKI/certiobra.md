# CertiObra (certificado de albañil, español neutro)

> Clon exacto en **español neutro para LATAM** del quiz argentino `certiobra.impultienda.ar` (78 ads activos desde el 05/12, AR$ 19.990): una **evaluación de 20 preguntas de albañilería** que termina en la venta del **"Certificado de competencia Profesional"** con QR, a **US$ 16,90**. Quiz clonado el 14/12/2026.

## Ideas clave
- **Horizontal por oficios:** el mismo molde sirve para cualquier oficio (el SVG del original ya trae íconos de peluquería y barbería sin usar: tijera, secador, peine, navaja, máquina, bigote). Es lo único de "ingresos extra" que apareció en la caza de quiz AR/BR ([[caza-de-ofertas]]).
- **Mecánica:** portada con la promesa (credibilidad, destacarse, mejores presupuestos) → elegir áreas (multi, 6) → 20 preguntas de opción múltiple (prioriza las áreas elegidas) → carga con 4 tildes → "Evaluación finalizada" + escribir el nombre y **ver el certificado con su nombre en vivo** → oferta.
- **Todos aprueban:** la pantalla de "no llegaste al 70 %" existe en el código pero nunca se muestra. Se replicó igual.
- **La oferta:** el certificado en SVG con el nombre, SIN/CON certificado, 2 bloques de testimonios, QR de verificación, tarifa única de emisión, 3 bonos (checklist de calidad, tabla de dosificaciones, plantilla de presupuesto), garantía de 7 días y aviso legal ("no es título oficial ni licencia").

## Detalles / notas
- Original: `custom_html` de ImpulTienda; el doc del vendedor empieza con `<!doctype html>` **en minúscula** (no hay un segundo `<!DOCTYPE` en mayúscula) y se corta hasta el primer `</html>`. Trae utmify ofuscado (XOR + base64) → afuera.
- Cambios del clon (script `OUTPUTS/scripts-quiz/certiobra/build_certiobra_latam.py`, pares con `assert`):
  - voseo → tú; "CertiObra Argentina" → **"CertiObra Latinoamérica"** (logo, certificado, textos); Mercado Pago → "Tarjeta de crédito o débito".
  - Términos rioplatenses → neutros: hormigón → concreto, pastina → boquilla, babeta → botaguas, capa aisladora → barrera contra la humedad, aislaciones → impermeabilización, fajas → maestras, carpeta → firme, consorcio → condominio, amoladora → esmeriladora, ojotas → sandalias, entibar → apuntalar, piola → cordel, zócalo → rodapié, vereda → banqueta, balde → cubeta.
  - Las **2 capturas de testimonios** (Belgrano, Rosario, Mendoza, La Plata, Palermo, Córdoba) se rehicieron **en HTML** con las caras recortadas de las capturas: Guadalajara, Medellín, Lima, Santiago, Bogotá, Monterrey, Quito.
  - Checkout `/checkout` relativo + arrastra los UTMs (el original no los pasaba).
- Verificado en Chrome headless a 390 px: 20 preguntas distintas, 0 desbordes, 0 imágenes rotas, precio US$ 16,90, CTA con y sin UTMs.
- Entregable: `~/Desktop/CertiObra/landing/CertiObra-quiz.txt` (92 KB, sin imágenes externas) · copia en `OUTPUTS/2026-12-14-quiz-certiobra-latam.html`.

## Tienda (14/12/2026)
- **`certiobra-latinoamerica.impultienda.ar`**, creada a mano (Tienda → Omitir: HTML propio), idioma **Español neutro (es-419)**, soporte losebooksvirtuales@gmail.com. Era el lugar 13 de 13 de la cuenta.
- Nombre «🌎 CertiObra Latinoamérica»; checkout y pestaña «CertiObra Latinoamérica». Producto principal, descripción corta y descripción al compartir cargados.
- Quiz pegado (92.207 caracteres, por un input de archivo oculto) y verificado en vivo: título, US$ 16,90 en la oferta, `/checkout` 200 («CertiObra Latinoamérica»).
- **Ebooks** (IA de Impul, clásico **Revista**), en cola desde el 14/12 (~150 adelante, ~2 h 50 min): principal *Certificado de Competencia Profesional para Albañiles* **16,90** (sin tachado, como el original) + bonos gratis *Checklist de Control de Calidad para Muros, Revoques y Pisos* (9,90) · *Tabla de Dosificaciones de Mezclas y Cálculo de Materiales* (7,90) · *Plantilla de Presupuesto para Trabajos de Albañilería* (6,90).
- ⚠️ **La tienda sigue en ARS** (`store-currency=ARS`, precio 16.9): hasta que Santiago ponga Multidivisa en Pagos, el checkout cobraría **$16,90 pesos**. Pagos y pixel: sin tocar, a propósito.

## Preguntas abiertas
- Nombre de marca: ¿queda "CertiObra Latinoamérica"?
- Falta **el certificado personalizado**: el ebook principal de la IA es un kit/guía, no un PDF con el nombre del comprador. El original no tiene pospagos (`upsells-data` vacío).

## Relacionado
[[quizzes-reglas-de-armado]] · [[caza-de-ofertas]]

## Fuentes
- `certiobra.impultienda.ar` (HTML bajado el 14/12/2026) · OUTPUTS/2026-12-14-caza-quiz-ar-br-parcial.md
