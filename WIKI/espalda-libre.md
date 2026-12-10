# Espalda Libre

> Oferta nueva 🇦🇷 Argentina: quiz de dolor de columna clonado de **Postureletics** (`assessment.postureletics.com/q/quiz-qtr-start-web`, app de terapia postural por suscripción en EE. UU.), en voseo y con **pago único de AR$ 18.990**.

## Ideas clave
- **El original:** 47 pantallas en un JSON (`window.QUIZ`) que pinta su propio player, más un paywall aparte (`/pw/posture-quiz-pw`) con 3 planes de suscripción a US$ 15,19 / 36,99 / 99,99 (61 % OFF) y un downsell si cierran el checkout. Diseño blanco, Urbanist, opciones en gris claro, botón negro y placas rojas a sangre.
- **Su mecanismo:** la *terapia postural* contra los tratamientos que "solo calman" (analgésicos, kinesio, quiropraxia), apoyado en un ensayo real (SPINE CARE, JAMA 2022: 77 % más de mejora del dolor). Sus tres golpes son el **74 % de riesgo de que el dolor se vuelva crónico**, las **4 placas rojas** (se vuelve crónico / se extiende / te desgasta / te roba el futuro) y la **predicción de fecha**.
- **Nuestro quiz (7/12): 40 pantallas.** Sacados: mail + consentimiento de datos + términos (pedido de Santiago) y 5 de relleno: *¿te lo recomendó un médico?*, *¿movés libre las articulaciones?*, *¿qué tan satisfecho estás con tu cuerpo?*, *¿cuánto te preocupa?* y la placa *Bienvenido a Postureletics, +10.000 usuarios*. La de *8 de cada 10 eliminaron el dolor* se fundió con los testimonios: son cifras de usuarios de ellos, no se clonan.
- **Última slide en nuestro estilo** (no su paywall de planes): reloj de reserva, chips con sus respuestas, "Ahora / Con tu plan", caja de precio de lanzamiento ($48.990 tachado → $18.990, 61 % OFF, 3 cuotas de $6.330, pago único), todo lo que te llevás, 2 regalos, garantía de 7 días, resultados antes/después, FAQ, cierre y barra fija.

## Detalles / notas
- Marca inventada: **Espalda Libre** · producto **Plan de Terapia Postural** (12 semanas, 15 min por día, sin aparatos). Se cambia en el `CONFIG`.
- Imágenes de ellos, reusadas y embebidas (27, 421 KB el archivo entero). Rehechas con Pillow: las chapitas BEFORE/AFTER → ANTES/DESPUÉS y las 4 etiquetas del análisis de postura; recortados los ejes "1 week / 4 weeks". **No se usaron:** logos de Stanford/Harvard, laureles de App Store, estrellas de Trustpilot, el mapa de testimonios en inglés.
- Checkout relativo `/checkout` con UTMs. Slot de VSL opcional (`<template id="vsl-template">`).
- Entrega: `~/Desktop/Espalda Libre/landing/PEGAR-EN-IMPULTIENDA.txt` · scripts en `OUTPUTS/scripts-quiz/espalda-libre/`.

- **Tienda — CREADA (7/12):** **`espalda-libre-ar.impultienda.ar`** (`espalda-libre` estaba tomado), es-AR, pesos, soporte **losebooksvirtuales@gmail.com**. Era el último lugar libre de la cuenta (10/10).
  - Creada con *"Omitir: voy a pegar mi propio HTML"* en el paso de contenido del asistente. Quiz pegado en *Contenido → HTML propio* (429.626 caracteres) y verificado en vivo: 40 pantallas, 0 imágenes rotas por los dos géneros, CTAs a `/checkout` con UTMs, `/checkout` da 200 ("Checkout - Espalda Libre"). **Al guardar, la plataforma mudó sola 13 de las 27 fotos embebidas a `cdn.impultienda.ar/store-resources/…/inline/…`**: no hay que subirlas a mano.
  - Diseño de ebooks: principal *Plan de Terapia Postural: 12 semanas para vivir sin dolor de espalda* **$18.990 tachado $48.990**; bonos *Rutina SOS de 5 minutos* y *Guía de postura para el día a día* (valor $12.990 c/u = los $25.980 del quiz). Upsells: ninguno. Generados con IA en estilo clásico **Revista**.
  - Pagos y pixel: sin tocar, a propósito.

## 💸 Pospagos (10/12/2026): escalera aprobada
Propuesta completa: `OUTPUTS/2026-12-10-propuesta-upsells-espalda-libre.md`. Cada OTO ataca una placa roja del quiz que el plan de 12 semanas no cierra:
| # | Nombre | Precio (tachado) | Dolor |
|---|---|---|---|
| OTO1 | Tu Kinesióloga de Bolsillo 24/7 (asistente IA) | $34.990 ($89.990) | el día que duele más no sabe qué hacer y abandona |
| OTO2 | Protocolo Articulaciones Libres: cadera, rodillas y hombros | $24.990 ($59.990) | "se extiende" a otras articulaciones |
| OTO3 | Cocina Desinflamante para la Columna | $16.990 ($39.990) | "te desgasta": inflamación, kilos que cargan la lumbar |
| OTO4 | Espalda sin Tensión: estrés y sueño | $9.990 ($24.990) | nervios que se cargan en la espalda y el dolor que no la deja dormir |
DS con ruleta 50 / 53 / 47 / 55 %. Dos entregables por OTO. ❌ Rebotado: *Fiestas y Vacaciones sin Dolor* ("no sirve de nada, si el producto principal ya resuelve ese dolor").

### VSLs y árbol en Impul (10/12/2026)
- **4 VSL de voz en off** (Despina, 1,20, sin cara, solo los b-rolls de Santiago): 57 / 49 / 50 / 42 s. En `~/Desktop/Espalda Libre/pospagos/`. Guiones: `OUTPUTS/2026-12-10-guiones-vsl-pospagos-espalda-libre.md`. Taller y scripts en `.taller/pospagos/` (`montar.py`, `render.sh`, `plan_v1..4.json`).
- Pool de b-roll: se sacaron los clips con subtítulos o etiquetas en inglés, logos y glitches; los de la competencia van con zoom 1,32 para tapar su banda de subtítulos borrosa.
- **Entregables PDF** (`OUTPUTS/scripts-vsl/pp_el_pdfs.py`) en `~/Desktop/Espalda Libre/producto/pospagos/`.
- **Impul**: 4 upsells "solo post-compra"; funnel *Disparar siempre* (id `c6ace92a…`) con UP a precio lleno y DS con $ Off fijo (17.500 / 13.500 / 8.000 / 5.500 → $17.490 / $11.490 / $8.990 / $4.490); DS1→UP2, DS2→UP3, DS3→UP4 en las dos ramas; HTML de los 4 DS pegado (`OUTPUTS/scripts-vsl/pp_el_paginas.py`). UP1-4 con los embeds de Panda (botón al terminar el video: delay 56/48/49/41 s, que es la duración de cada uno). Probado con demo el 10/12 (rechazar → DS con ruleta, aceptar → siguiente UP, total y descargas bien) y **ACTIVO**.

### Renovaciones del AD3 (10/12/2026)
- 5 renovaciones, variable única = hook verbal (guiones en `OUTPUTS/2026-12-10-renovaciones-espalda-libre.md`). Hook con voz Orus (gemini-3.8, 1,20, sin silencios, normalizado a -14 LUFS como el cuerpo) sobre b-roll del pool de pospagos, + cuerpo del AD3 (EL-v03) cortado a 8,12 s, justo cuando entra "Cuando tuve dolor".
- Subtítulos del hook al estilo del ganador (Montserrat ExtraBold, palabra clave en amarillo); **el texto sale del guion y Whisper solo da los tiempos** (Whisper escribió "tenías" por "tenía" y se comió las tildes del voseo).
- Script: `OUTPUTS/scripts-vsl/el_armar_renov.py`. MP4 en `~/Desktop/Espalda Libre/renovaciones/semana-2026-12-10/`, subidos al Drive (carpeta `Espalda Libre`, sueltos como los de Dami) a ~5,3 MB.

## Preguntas abiertas
- Pagos y pixel de la tienda (los configura Santiago).

## Relacionado
[[quizzes-reglas-de-armado]] · [[quiz-funnel]] · [[limpia-dolor]]

## Fuentes
- `assessment.postureletics.com/q/quiz-qtr-start-web` y `/pw/posture-quiz-pw` (bajados el 7/12)
- Pedido de Santiago, conversación del 2026-12-07
