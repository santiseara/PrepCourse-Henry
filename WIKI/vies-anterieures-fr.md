# Vies Antérieures (Vidas Pasadas en francés)

> Esta es la oferta argentina de [[vidas-pasadas]] **copiada 1:1 al francés para Francia**: el quiz, el VSL, los ebooks y la tienda. La consigna de Santiago (11/12/2026) fue «todo igual, no le cambies absolutamente nada». Palabra clave para retomarla: **VIES ANTERIEURES**.

## Ideas clave
- **Todo igual al argentino.** Los únicos cambios son la moneda (€), las estaciones (hemisferio norte) y los nombres de los testimonios: Teresa pasa a ser Thérèse (de Limoges), Mirta pasa a ser Monique (de Nantes) y don Salim pasa a ser maître Salim. Elías Varela queda como está.
- **Precios:**
  - Rituel de Solde Karmique + Carte des Vies Antérieures a **14,90 €**, con un tachado de 338 €.
  - El stack es 247 + 27 + 37 + 27. El descuento se muestra como −96 % y las cuotas como «ou 3 × 4,97 € sans frais».
- **Tienda:** `ta-vie-anterieure.impultienda.ar`. La creé a mano, sin Clonar ni Markets ([[tienda-a-mano-sin-clonar]]). Ahí están el quiz y los ebooks; los pagos, el pixel y la moneda los configura Santiago.
- **VSL:** `~/Desktop/Vidas Pasadas/frances/vsl/VSL-VIES-ANTERIEURES.mp4`, de 10:55 y 720x1280. Santiago lo sube a Panda y pasa el embed ([[vsl-a-panda-lo-sube-el]]).
- **La oferta aparece a los 435 s (7:15).** Es la misma frase que en el 7:30 argentino: «laisse-moi te dire ce qui y sera écrit».

## Cómo se hizo el VSL (molde para clonar un VSL a otro idioma)
1. **Guion.** Se traduce con **el mismo número de párrafos y de oraciones por párrafo** que el original: eso permite el paso 4.
2. **Voz.** Voz Orus con `gemini-3.8-flash-tts`, sin estilo, en tramos de ≤260 palabras. Cuando se corta la cuota de la API, se sigue en AI Studio web con tramos de ≤90 palabras, el mismo modelo y la misma voz.
   - El master se arma como el argentino: 0,35 s entre tramos → ×1,20 → se recortan los silencios de más de 0,30 s → ×1,05 → loudnorm.
   - Resultado: 655 s, contra 658 s del argentino.
3. **Tiempos por palabra.** whisper `small` en francés sobre el master, alineado con difflib al texto del guion (`plan/palabras.json`).
4. **Montaje** (`plan/timeline_fr.py`).
   - Toma el `timeline2.json` argentino (194 cortes) y lo traslada al tiempo francés con un mapa lineal por tramos.
   - El mapa se ancla en el arranque de cada oración: 294 anclas, todas encontradas.
   - Los planos de b-roll se estiran hasta ×1,15; si hace falta más, se ralentizan (vel ≥ 0,8).
5. **Placas.**
   - Se rehicieron en francés sobre fondos limpios por color: la mediana de las placas originales con el texto tapado (`fondos.py`).
   - El texto es Montserrat ExtraBold con sombra dura (`placas_fr.py`).
   - Cada placa se coloca en la palabra francesa que la dice.
6. **Avatar.**
   - **Solo se renderizan las ventanas donde Elías está a cámara**, unos 346 s en dos audios de unos 3 min. Costó 129 créditos en la cuenta de ebooks, con Avatar 6 Estándar 720p.
   - El avatar se armó con la foto exacta `Elias Varela.png` y se llama «VA FR Elias Varela VSL».
   - `avatar_armar.py` vuelve a poner cada ventana en su tiempo.
7. **Render** con el mismo `render2.py` (`render_fr.py`) y subtítulos con el mismo estilo (`subs_fr.py`).
8. **Control.**
   - Sincronía labios/voz: el pico de correlación queda en −1/−2 cuadros. El argentino queda en −4.
   - Subtítulos contra whisper del final: coinciden.
   - Hoja de cuadros: revisada.

Los scripts están en `~/Desktop/Vidas Pasadas/frances/.taller/vsl/plan/`.

## Lecciones (11/12/2026)
- **API de Gemini TTS, cuota gratis:** 10 pedidos por día y por modelo. Con un VSL entero se corta. La salida es **AI Studio web con el mismo modelo y la misma voz**, en tramos de ≤90 palabras; el audio se captura con un receptor local.
- **`gemini-2.5-flash-preview-tts` se rompe en bloques largos.**
  - En el regalo de audio pasó esto: silencios de 15 a 20 s, un bloque de 33 palabras que duró 655 s y otro de 270 palabras que quedó cortado a los 30 s.
  - Regla: tramos de ≤80 palabras y **verificar cada uno con whisper** (`revisar.py`: ratio texto/guion, palabras y último segundo hablado) antes de unirlos.
- **HeyGen web agrega 0,8 s al principio** del video cuando se le sube un audio. Hay que medirlo por correlación con el audio subido y compensarlo; si no, los labios quedan corridos.
- **ffmpeg concat:** si los pedazos tienen distinto tag de color (bt709 contra unknown), el filtro se reconfigura y `setpts=N` vuelve a 0, así que el video sale de 34 s. Todos los pedazos tienen que llevar el mismo `-colorspace bt709`. Los cuadros quietos se hacen desde un PNG con `-loop 1`, no con el filtro `loop`.
- **AI Studio web ya no deja el audio en un elemento `<audio>`** (ahora usa Web Audio). Se baja con su botón de descarga a ~/Downloads (`sig.sh` lo renombra y rechaza duplicados). Para silenciar la página se engancha `AudioNode.connect` a una ganancia 0.
- **Descarga de HeyGen:** el botón **Descargar** de la página del video lo deja en `~/Downloads`. El truco de copiar el src con un botón inyectado fue bloqueado esta vez.

## Estado (11/12/2026)
- ✅ Quiz FR construido (`OUTPUTS/scripts-quiz/vidas-pasadas/fr/build_fr.py`) y pegado en la tienda.
- ✅ Ebooks en la tienda: el principal, el Cadeau 2 y el Cadeau 3, con PDF y portada.
- ✅ VSL FR renderizado y controlado, en `frances/vsl/`.
- ✅ Cadeau 1 (audio «Le Soulagement de la Première Nuit»): son 9:10 de voz Orus con el modelo 3.8, sacados de AI Studio web en 15 tramos verificados con whisper.
  - Archivos: `frances/producto/Cadeau 1 - ….mp3/.mp4` y su portada. La portada ya está cargada en la tienda.
  - ⚠️ **El MP4 lo arrastra Santiago**, igual que en el argentino: el bono no acepta audio y el MP4 pesa 11 MB. Va en Diseño → Recursos, y la URL se pega en el link de descarga del Cadeau 1.
- ✅ Embed de Panda (`354f79ae…`) puesto en el quiz y pegado en la tienda (Diseño de tienda → Contenido → Guardar cambios). Verificado en vivo el 11/12: el VSL carga en el paso final, la oferta sale a los 435 s y /checkout abre con los 3 bonos.
  - Va **solo el `<iframe>`** con `style="border:none;"`, sin el `<div>` de padding de Panda: el quiz ya tiene su caja 9:16 (`iframe.txt` en la carpeta del script).
  - ⚠️ El primer pegado del quiz (antes del embed) no había quedado guardado: el editor mostraba el HTML por defecto. **Después de guardar, recargar el panel y confirmar.**
- ⏳ Lo que queda para Santiago:
  - El reproductor de Panda dice «Pulse aquí para activar el sonido» en castellano: hay que poner ese video en francés en Panda.
  - En el checkout la moneda está en AR$ y el texto en castellano: moneda EUR, pagos y pixel los configura él.
  - Subir el MP4 del Cadeau 1.

## Pospagos FR (activo desde el 12/12/2026)
Pedido de Santiago: *"Hacele los mismos pospagos que en español… hacelos exactamente igual para el francés, armame los VSL y te los paso a Panda"*.
- **Molde:** las 8 páginas y los 4 VSL del embudo AR «Disparar siempre» (UP1 → UP4, cada uno con su DS de ruleta). Están extraídos en `~/Desktop/Vidas Pasadas/.taller/pospagos-ar/` (HTML, VSL, transcripciones y los 4 PDF en `pdf/`).
- **Precios FR** (en proporción a 14,90 €):

  | Upsell | Tachado | Precio |
  |---|---|---|
  | Le Cahier de maître Salim | 41,80 € | 20,90 € |
  | Le Compte des Tiens | 57,80 € | 28,90 € |
  | La Coupure de Lignée | 29,80 € | 14,90 € |
  | Élias, Chaque Jour | 25,80 € | 12,90 € |

  Los DS van al 50 %, como en el AR.
- ✅ Guiones FR: `OUTPUTS/2026-12-11-vsl-pospagos-vies-anterieures-FR.md`, partidos en tramos en `frances/.taller/pospagos/voz/`.
- ✅ Voz Orus 3.8 de los 4 (`voz/upN_master.wav`, 55 a 62 s, verificada con whisper). Salió de AI Studio web en el navegador de Santiago, que dejaba pasar 1 a 3 generaciones por vez con la cuota agotada.
- ✅ **4 VSL FR terminados** (12/12, madrugada): `frances/pospagos/vsl/VSL-UP1-FR.mp4` … `VSL-UP4-FR.mp4`, 720x1280.
  - Avatar «VP OTO Elias Varela» (el mismo de los OTO AR), Avatar 6 Estándar, cuenta de ebooks: 81 créditos los 4. HeyGen agrega 0,8 s al principio y el script lo compensa.
  - Montaje con `OUTPUTS/scripts-vsl/pp_vp_vsl_fr/` (`whisper.py` → `alinear.py` → `montar.py upN`). El b-roll va por frase según `cues.json`, que mezcla fotos de `.taller/vsl/broll`, fotos del PDF de cada upsell y la tapa FR del producto cuando se lo presenta.
  - El precio tachado sale en blanco con raya roja y el rebajado en amarillo, arriba de la cabeza. Los subtítulos van en mayúsculas al ~75 % de la altura.
  - Botón de las páginas en `paginas/delays.json` (cuando dice el precio rebajado): 53 / 55 / 45 / 49 s.
- ✅ 8 páginas FR: `frances/pospagos/paginas/` (generadas con `OUTPUTS/scripts-vsl/pp_vp_paginas_fr.py`). Faltan los embeds de Panda: se pasan con `panda.json`, y los segundos del CTA van en `delays.json`.
- ✅ PDFs FR: los 4 traducidos completos (12.400 a 16.600 palabras cada uno) y renderizados con el mismo diseño que los AR, con sus fotos: `frances/producto/pospagos/` (52, 58, 57 y 67 páginas). Generador: `OUTPUTS/scripts-vsl/pp_vp_pdfs_fr.py` (lee `.taller/pospagos/pdf/upN_fr.md`). Adaptaciones: el mate pasa a ser una infusión de hierbas secas, el colectivo un bus y el kiosco un tabac.
- ✅ Tapas FR de los 4 upsells (mismo molde que las tapas FR): `frances/producto/pospagos/tapa - ….jpg`, armadas con `frances/.taller/producto/tapas_upsells.py`.
- ✅ **Embudo FR ACTIVO (12/12/2026)** en ta-vie-anterieure: funnel «Disparar siempre» `5b46e41a…`.
  - **Productos:** 4 upsells «solo post-compra» con tapa y PDF FR. La tienda cobra en **US$** (el principal está a US$16.06 = 14,90 €), así que van al mismo cambio:

    | Upsell | Precio | Tachado |
    |---|---|---|
    | UP1 | US$ 22,53 | 45,06 |
    | UP2 | US$ 31,15 | 62,30 |
    | UP3 | US$ 16,06 | 32,12 |
    | UP4 | US$ 13,90 | 27,81 |

  - **Ofertas:** los UP van sin descuento y los DS al 50 % (la ruleta cae en 50 %). DS1 → UP2, DS2 → UP3 y DS3 → UP4 en las dos ramas.
  - **Páginas:** las 8 están pegadas en HTML propio, con los embeds de Panda de Santiago. El tachado está fijo en US$, porque con descuento 0 `{compare}` no muestra nada.
  - **Botón:** aparece a los **30 s de llegar a la página** (pedido de Santiago).
  - **Prueba:** recorrí el árbol entero con «Compartir demo» (rechazar → DS → UP siguiente, aceptar → UP siguiente, total y descargas OK).
  - **Pendiente de Santiago:** el cartel de sonido de Panda sale en español («Pulse aquí…»; hay que pasar el player a francés), y la página de gracias de Impul también sale en español.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-vsl]] · [[frances-nativo]] · [[quizzes-reglas-de-armado]] · [[vsl-reglas-de-armado]]

## Fuentes
- Conversación con Santiago del 11/12/2026.
- `~/Desktop/Vidas Pasadas/frances/`.

> **12/12/2026 — Pospagos pasados a TSL** (sin VSL, mismos productos) y downsells fijos en 50 %. Detalle en [[tsl-pospago]]. Los VSL FR de los upsells quedan fuera de uso en Impul.
