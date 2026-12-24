# Ton Code de Naissance (Francia)

> Test de numerología por fecha de nacimiento, en francés: quiz, libro personalizado, 3 bonos y pospagos. 15,90 € en la landing, US$ 17 en Impul. Palabra clave: **CODE NAISSANCE FR**.

## Ideas clave
- Nació de analizar Sinais Universais; el contenido es propio (quiz, libro, cartas, personaje, anuncios). No se copió ni tradujo nada de ese sitio: sus términos lo prohíben.
- Experto: **Henri Lavigne**, 68 años, ex profesor de matemática, francés. Personaje inventado.
- Línea del copy: sin maldiciones ni números para ganar plata. El número es un espejo, no una predicción.

## Estado (23/12/2026)
- ✅ Tienda `ton-code-de-naissance.impultienda.ar` publicada: quiz, 8 productos, checkout con banner, 4 UP + 4 DS activos (embudo `a6f1d804…`).
- ✅ 10 anuncios CN01 a CN10 (21 a 28 s) en `~/Desktop/code-de-naissance-fr/anuncios/` y en Drive: Ebook Dami / Ebook Ton Code de Naissance (FR) / Videos terminados.
- ⏳ De Santiago: cobro (Multidivisa), pixel, dominio.
- ⚠️ Sin revisar por un francés nativo. Control de acento con Gemini: aprobadas 4, 5, 7, 8, 9 y 10; 1, 2, 3 y 6 quedaron sin control por límite de la clave.

## Los 10 ángulos
1 último dígito del año · 2 la cuenta en vivo (14/06/1958 = 7) · 3 generación 1940 a 1975 · 4 tu año 2027 · 5 «siempre te llaman a vos» · 6 el nieto y el cuaderno · 7 nacidos el 11, 22 o 29 · 8 honestidad · 9 dos hermanas · 10 el documento de identidad

## Cómo se hicieron los anuncios
- Henri a cámara + **hoja cuadriculada donde la cuenta se escribe sola**, sincronizada con cada palabra (`hoja_mano.py`: no gasta créditos).
- 5 escenas de Henri en ChatGPT (ApiMart sin saldo), dos anuncios por escena. HeyGen web, cuenta de ebooks, Avatar 6 Estándar 720p: **84 créditos** los 10.
- Voz: Google AI Studio. Silencios recortados y velocidad por anuncio (1,00 a 1,20): algunas voces ya salen rápidas.

## Aprendizajes técnicos
- **HeyGen web, subir audio:** no hay campo de archivo en la página. Parchear `HTMLInputElement.prototype.click` para que el input quede primero en el DOM (`body.prepend`), y subir a `ref_1`.
- **HeyGen web, descarga:** el ícono abre un cuadro; hay que confirmar «Descargar» (720p).
- HeyGen agrega 0,80 s al principio, sin deriva.
- **Whisper:** no pasarle el guion como `initial_prompt`: se saltea ese tramo.
- **ffmpeg:** al unir tramos de orígenes distintos, poner la misma etiqueta de color (bt709, tv) en todos; si no, los filtros se reinician y el video queda congelado o el proceso se cuelga. Mezclar los efectos de sonido en un paso aparte.
- **AI Studio:** el audio completo aparece recién cuando termina de sonar; 3.1 Flash corta. Chrome bloquea descargas automáticas seguidas: juntar todo en un archivo y bajarlo con un clic.
- **tikwm:** la búsqueda por palabra pide verificación; por hashtag responde normal.

## Preguntas abiertas
- Tachados y ruletas siguen el molde de la casa; revisar contra la norma francesa de precios de referencia.

## Relacionado
[[vies-anterieures-fr]] · [[constelaciones-familiares-fr]] · [[guiones-y-anuncios]]

## Fuentes
- OUTPUTS/2026-12-23-analisis-ads-sinais-universais.md
- OUTPUTS/2026-12-23-guiones-ton-code-de-naissance-FR.md
- Scripts: OUTPUTS/scripts-quiz/code-naissance-fr/
