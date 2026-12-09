# Púlpito Claro (clon de Biblioteca del Predicador · Argentina)

> App de IA para pastores y predicadores (comentario bíblico, sermones, diccionario, enciclopedia, quién es quién, escuela dominical), clonada de Biblioteca del Predicador para el mercado argentino. Primera tanda: 10 videos con avatar de HeyGen (Avatar IV) y voz de Google AI, con su misma edición.

## Ideas clave
- **El competidor:** bibliotecadelpredicador.lat. El 08/12 tenía **915 ads activos y 62 creativos únicos**, repartidos en 3 fanpages de "pastores": Pastor Salvador Luis (387), Pastor Daniel Díaz (366) y Pastor Alejandro Reyes (162).
  - Un solo texto del anuncio, título "Pago único · Acceso vitalicio", CTA "Más información".
- **Lo que escala es el formato largo de ~2:43:**
  - 42 creativos largos (161–165 s). Los más duplicados son todos de Salvador Luis, lanzados del 2 al 6/12.
  - Top: Isaías 9:2 (49 dup), Lucas 2:14 (47), Mateo 2:13 (44), Mateo 2:11 (44), tórtolas (41), José justo (36), dos blancas (34).
  - Los cortos de 42–52 s (noviembre, página de Díaz) quedaron con ~20 duplicados cada uno.
- **Fórmula del guion largo** (siempre la misma; sólo cambian el hook y el pasaje):
  1. Pregunta bíblica con título en pantalla: "¿Por qué…?"
  2. "Casi ningún predicador lo sabe".
  3. "Si lo predicaste como X, no estás solo: yo también".
  4. "Lo prediqué N veces, hasta que [persona con nombre y edad] me paró en la puerta y me preguntó [pregunta de vida]".
  5. "No supe qué decirle".
  6. "Busqué en Google, en dos videos, tomé el comentario… ninguno explicaba".
  7. "Mirá: abro [cita] y le pido el contexto histórico" (pantalla de la app).
  8. Revelación "No es X: es Y" en cartel grande.
  9. Cuerpo fijo: el creador de sermones, el hijo de 16 / profesor de seminario, "no reemplaza la Biblia", hebreo y griego, "da lo que sabe y calla lo que no sabe", testimonio por WhatsApp, mapa de "42 países", sin mensualidad, pago único, sello de 15 días y "¡Haz clic en más información!".
- **Edición** (720x900, 4:5, 25 fps):
  - Banda azul con el título del hook (palabra clave en amarillo) durante 3–5 s.
  - Pastor recortado sin fondo, abajo a la derecha, sobre b-roll bíblico de IA.
  - Pastor a cámara en una biblioteca con micrófono; carteles blancos condensados.
  - Grabaciones de la app (oscura y dorada) con la frase clave resaltada en amarillo.
  - Sello dorado "15 días", CTA con flecha roja y subtítulos blancos chicos en una franja negra abajo.
- **Producto y precio (Hotmart):** Básico USD 5 (tachado 19) y Completo USD 15 (tachado 37).
  - 4 bonos: Checklist, Materiales Visuales, Guía de Sermones, Ministrar con Autoridad.
  - Extras pagos y 2 herramientas PRO. Garantía de 15 días.

## Detalles / notas
- **Nuestra versión (08/12):**
  - Marca "Púlpito Claro", vendemos la misma app.
  - Avatar propio "PULPITO Pastor AR": foto generada en ChatGPT y videos con Avatar IV 720p desde la web de HeyGen.
  - Voz: Gemini TTS `gemini-3.8-flash-tts`, Orus con estilo de pastor argentino, F0 121–125 Hz (la de ellos: 163 Hz).
- **Guiones:**
  - Mismos 10 hooks que sus ganadores; historia, revelación y cuerpo reescritos y más cortos (72–86 s, tope 1:30).
  - Sacamos los testimonios de WhatsApp inventados, los "12/42 países" y el precio.
  - Archivo: `OUTPUTS/2026-12-08-guiones-pulpito-claro.md`.
  - Banco para la tanda 2: Salmo 23 (la mesa), la lámpara del Salmo 119, el samaritano (Lc 10:30), Apocalipsis 3:20.
- **Montaje automático** (`~/Desktop/pulpito-claro/.taller/edit/montar.py`):
  - Su b-roll del hook (cortado por detección de escenas y filtrado para que nunca aparezca su pastor) con nuestro avatar recortado encima.
  - Nuestras pantallas de la app (`.taller/app/pantallas.py`, contenido real generado con Gemini).
  - Carteles, sello y CTA en voseo ("¡TOCÁ EN MÁS INFORMACIÓN!").
  - Subtítulos medidos contra la voz final: desfase mediano de 0 ms, p90 de 20 ms.
- El hook del Salmo 91 viene de un original de ellos en 9:16 con el pastor grande: se usa sólo la mitad izquierda de la escena, ampliada.

- **Tanda 1 entregada (08/12):** 10 videos de 1:14–1:26 en Drive (Ebook Púlpito Claro (AR) / Videos terminados). Unos 23 créditos de HeyGen por video.
- **Lecciones del montaje:** dos de sus originales (Yugo, Salmo 91) vienen en 9:16 con el 4:5 metido adentro, corrido 190 px; el de la Madrugada trae el pastor más grande. Con esos originales se recorta distinto o se agranda nuestro avatar. Revisar siempre la hoja de fotogramas: que no asome su pastor.

## Preguntas abiertas
- Precio y checkout en Argentina (¿ImpulTienda en ARS?) y si armamos el producto real (la app) o lo revendemos.
- Descripción del anuncio en voseo.
- Backend: clonar sus extras con el molde de los 4 OTOs de Scented Stones.

## Relacionado
[[caza-de-ofertas]] · [[guiones-y-anuncios]] · [[scented-stones]] · [[heygen]]

## Fuentes
- Biblioteca de anuncios de Meta, búsqueda "bibliotecadelpredicador" (08/12/2026), 15 videos bajados y transcriptos.
- Landing bibliotecadelpredicador.lat
