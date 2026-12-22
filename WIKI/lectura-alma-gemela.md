# Lectura del Alma Gemela (Argentina)

> Quiz de elegir una carta que da una mini lectura gratis y vende la lectura completa a **$17.990**. Clon del formato de «Letras del Alma» (página **Mia Dubois**), con Marta Ríos. Palabra clave: **ALMA GEMELA**.

## Ideas clave
- **Pedido de Santiago, 22/12/2026:** embudo, quiz y anuncios iguales a los del competidor, en argentino; 10 ads de sus mejores, sin impresiones bajas; tienda en Impul con todo; precio $17.990.
- **Competidor:** marca Letras del Alma (INFOLN LLC). 55 anuncios activos y sólo 10 sin el cartel «impresiones bajas»: esos fueron las 10 referencias.
- ⚠️ **Ya tiene quiz argentino publicado** (`ar.letrasalma.com`), también en Impul y también a $17.990. El 22/12 no tenía anuncios activos hacia ese dominio; los que tiene en español van a `latam.letrasalma.com`.
- Se copió la estructura, no los textos ni los dibujos: cartas, copy, historias y avatares son propios.

## Qué quedó armado (22/12/2026)
- **Tienda** `lectura-alma-gemela` («🇦🇷 (LAG) Lectura del Alma Gemela»), copiada de `retrato-del-amor`: https://lectura-alma-gemela.impultienda.ar/
- **Quiz** de 17 pasos: carta → preguntas → mini lectura → oferta. Pasa los UTM al checkout. Garantía de 30 días en quiz, checkout y pospagos.
- **Oferta:** lectura completa + 4 regalos (Mapa del Alma Gemela 12.990 · 21 Días de Sincronicidad 7.990 · Diccionario de las Señales 5.990 · Meditación del Encuentro 4.990).
- **Entrega:** app sin login en https://lectura-alma-gemela-app.impultienda.ar/ (lectura, regalos y audio de 4:13). El principal y la meditación apuntan a ese link.
- **Pospagos** (activos, probados en la demo): Asistente $23.990 → Ritual de Año Nuevo $32.990 → 7 Señales $15.990 → Corte de Linaje $16.990, cada uno con downsell al 50 %. Checkout con cabecera propia por pospago.
- **10 anuncios** LA01-LA10 (34-67 s) en Drive: `Ebook Dami / Ebook Lectura del Alma Gemela (AR) / Videos terminados`. Guiones, título y descripción en `OUTPUTS/2026-12-22-guiones-alma-gemela-AR.md`.

## Pendiente
- De Santiago: método de cobro, pixel y dominio.
- Los PDF de los 4 pospagos son los de Retrato del Amor: están escritos para mujeres y pueden nombrar el retrato. Las páginas de venta sí se adaptaron.
- El principal conserva guardado el PDF viejo de Retrato, tapado por el link de la app. Si se quita el link, vuelve a entregarse ese PDF.
- El Ritual de Año Nuevo vence solo después de las fiestas: pensar el reemplazo en enero.

## Aprendizajes técnicos
- La landing de un área de Impul acepta **hasta 1,5 MB**. Con audio adentro, pasarlo a mp3 mono de 32 kb/s.
- Para cargar las 8 páginas del embudo, `sessionStorage` en vez de `localStorage` (el del panel está lleno y corta sin avisar).
- Al copiar una tienda, revisar **Configuración → General → Nombre en el checkout**: queda el de la tienda vieja y sale en la pestaña y en la página de gracias.
- El conector de Drive falla con videos de 8 MB; por Drive web suben enteros.

## Archivos
- `OUTPUTS/scripts-quiz/alma-gemela-ar/` (quiz, app, tapas, banner) · `OUTPUTS/scripts-vsl/tsl_hs_ar/lectura-alma-gemela/` (8 páginas) · `~/Desktop/alma-gemela/` (anuncios, landing, producto).

## Relacionado
[[retrato-del-amor]] · [[app-de-entrega-area-impul]] · [[embudo-vsl-post-pago]] · [[tsl-pospago]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Biblioteca de anuncios de Meta, página Mia Dubois (22/12/2026). RAW: nada procesado.
