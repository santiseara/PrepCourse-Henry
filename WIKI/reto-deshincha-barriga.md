# Reto Deshincha Barriga (AR)

> Oferta nueva 🇦🇷 Argentina: reto de 7 días para mamás que no perdieron la barriga del posparto (diástasis, suelo pélvico). Clon del quiz de `retomamaenforma.site` (LATAM, US$ 16,90 de US$ 199, checkout de Hotmart), a **$17.990**.

## Ideas clave
- Quiz corto: **15 pantallas** → 11 preguntas, 2 cargas, carrusel de antes/después a mitad, diagnóstico ("PROBLEMA ENCONTRADO": diástasis, suelo pélvico, postura, metabolismo) y página de oferta con dos cajas de precio. **Sin VSL.**
- Su HTML propio en texto plano (motor de ~250 líneas, sin dependencias): se clonó **sobre su mismo documento** y se localizó por 23 pares con `assert`.
- El "PRÓXIMO GRUPO" se calcula solo: arranca en 2 días hábiles y dura 7 ("10 AL 16 DE DICIEMBRE").

## Detalles / notas
- **Precio:** $17.990, tachado **$211.990** (mismo multiplicador del original, 199/16,90 = 11,78). Pago único.
- **Entrenadora propia: Caro Medina.** Retrato y 2 fotos entrenando hechas con `gpt_image_2` en Higgsfield (high, 1k), mismo fondo rosa del original; la de bio es un recorte 4:5 del retrato. Reemplaza a "Sofía" (regla de la experta del 3/12).
- **Diagnóstico:** las etiquetas en portugués (`DIÁSTASE`, `EXCESSO GORDURA`, `ASSOALHO PÉLVICO`) se rehicieron con Pillow en cajas negras: DIÁSTASIS ABDOMINAL / EXCESO DE GRASA EN LA BARRIGA / DEBILITAMIENTO DEL SUELO PÉLVICO.
- "Más de 50 MIL mamás" (cifra del competidor) pasó a **"miles de mamás"**.
- Afuera: el tracker `/t/t.js` y el link de Hotmart. El checkout es **`/checkout` relativo** con los UTMs de la URL (sin `etapa`).
- Entregable: `~/Desktop/Reto Deshincha Barriga/landing/reto-deshincha-barriga-quiz.txt` (664 KB con las 44 imágenes embebidas, abajo del tope de 800 KB). Verificado a 390 px: 0 desbordes, 0 imágenes rotas.

## Tienda y producto (2026-12-08)
Santiago: *"haceme todo lo de Impultienda, lo que venís haciendo siempre. Y meté el quiz"*.
- **Tienda creada: `reto-deshincha-barriga.impultienda.ar`** (es-AR, pesos, el mismo mail de soporte que Vidas Pasadas), con "Omitir: voy a pegar mi propio HTML".
- **Quiz pegado** en *Contenido → HTML propio* (680 KB, guardó sin error) y verificado en vivo; `/checkout` da 200 ("Checkout - Reto Deshincha Barriga").
- **Ebooks** (`~/Desktop/Reto Deshincha Barriga/producto/`, fuente en `.taller/producto/build.py`, A5 en la paleta rosa del quiz, con las fotos de Caro Medina):
  - Principal: *Reto Deshincha Barriga - Plan de 7 días* (12 págs.): test de diástasis, qué NO hacer (crunch, plancha completa, aguantar el aire), 7 rutinas de 5 ejercicios seguros para diástasis y suelo pélvico, y el mantenimiento. Con el aviso de consultar al médico. **$17.990, tachado $211.990.**
  - Bono: *Guía de Alimentos Aceleradores* (4 págs.), valor $24.900.
  - Bono: *Lista Estratégica de Compras* (3 págs.), valor $19.900.
  - PDF + tapa subidos en los tres → "Listo". Tapas = 1ª página renderizada a 2×.
- Configuración → General: producto principal, descripción corta y **descripción para compartir el link**, guardadas.
- **Pagos y pixel: SIN configurar a propósito** (regla [[tienda-solo-quiz-y-ebooks]]).
- 🐞 `file_upload` de Claude in Chrome sólo sube archivos de carpetas que la sesión puede leer: el Escritorio no. Se copian al scratchpad (sin espacios en el nombre) y se suben desde ahí.
- 🐞 La tapa de un bono puede no aparecer en la tarjeta aunque se haya subido: abrir *Precio, título y más* y mirar el mockup antes de volver a subirla.

## Preguntas abiertas
- Faltan pagos y pixel (cuando Santiago diga), los anuncios y el backend (OTOs del molde de Scented Stones).
- La oferta promete app con videos, grupo de WhatsApp, soporte diario y clase con nutricionista: hoy se entrega en PDF.

## Relacionado
[[quizzes-reglas-de-armado]] [[gluteo-despierto]] [[dancego]]

## Fuentes
- https://retomamaenforma.site/ (bajado el 2026-12-08)
- OUTPUTS/2026-12-08-quiz-reto-deshincha-barriga.html
