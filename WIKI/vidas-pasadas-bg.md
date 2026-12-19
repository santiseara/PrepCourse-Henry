# Vidas Pasadas en búlgaro (Минали животи)

> La oferta de [[vidas-pasadas]] clonada a **búlgaro (forma «ти»), 16,90 € en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-ua]]. Palabra clave: **MINALI ZHIVOTI**. Pedido el 19/12/2026.

## Ideas clave
- **Precio:** US$ 17,90 en Impul; en el quiz y el VSL **16,90 €** (Bulgaria usa euro). Stack tachado **338 €** (247 + 27 + 37 + 27), «Спестяваш 321,10 €». Pospagos US$ 59,90 / 39,90 / 20,90 / 59,90; downsells 35,90 / 23,90 / 14,90 / 29,90.
- **Personajes:** Elías Varela = **Илия Василев**; maestro = **Учителят Салим**. Ejemplos del VSL: Стоянка от Плевен y Вера от Сливен.
- **Palabras fijas:** «Тест за минал живот», «Ритуал за кармично изчистване», «Карта на миналите животи», el cobrador es **«събирач»**. Botón de Meta: «Научете повече».
- **Voces:** con la cuota de Gemini 3.8 Flash TTS agotada, el 3.1 cortaba los textos (7-26 s). Lo que funcionó fue **Gemini 3.8 Flash Lite TTS** en AI Studio web, con las mismas voces Orus y Leda.
- **Checkout en castellano:** abierto desde Argentina los campos salen en castellano, igual que en la tienda ucraniana; el idioma cambia según el país del visitante.
- **Recursos de Impul:** un MP4 de 8 MB falló con «Failed to fetch»; a 2,3 MB (540 px, 5 cuadros por segundo, audio a 32k) subió a la primera.

## Archivos (raíz `~/Desktop/Vidas Pasadas/bulgaro/`)
- `landing/quiz-minali-zhivoti.html` y `PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py bg <iframe.txt> <segundos>`.
- Guiones: `OUTPUTS/2026-12-19-ads-vidas-pasadas-BG.md`, `OUTPUTS/2026-12-19-guion-vsl-vidas-pasadas-BG.md`, descripción `OUTPUTS/2026-12-19-descripcion-ads-vidas-pasadas-BG.md`.
- `anuncios/`: VP-BG-01 a 06 (avatar HeyGen Avatar IV 720p + b-roll + subtítulos) y 07 a 10 (fotos). Scripts: `.taller/ads/montar_bg.py N`, `.taller/ads/fotos_bg.py`.
- `producto/`: Карта на миналите животи, Подарък 1 (audio 9:15, MP3 + MP4), Подарък 2, Подарък 3, con tapas.
- `producto/pospagos/`: Тетрадката на Учителя Салим, Дългът на твоите близки, Прекъсване на родовия дълг, Илия всеки ден, con tapas.
- VSL: `.taller/vsl/plan/`: voz final de 15:03, placas, subtítulos, y los audios del avatar `avatar_parte1.mp3` (4:42) y `avatar_parte2.mp3` (4:23).

## Estado (19/12/2026)
- ✅ Tienda `minali-zhivoti.impultienda.ar` «🇧🇬 (VP) Минали животи» (copiada de la ucraniana): quiz en vivo, 8 productos, Подарък 1 como link externo, 8 páginas TSL, página de gracias en búlgaro. Embudo **Activo**, recorrido en el demo por la rama de rechazo completa.
- ✅ 10 ads en Drive *Test de vida pasada / ADS BULGARIA*.
- ⏳ **VSL: falta el avatar.** La cuenta de HeyGen de Santiago quedó en 4 créditos y hacen falta **147** (76 + 71, Avatar IV 720p). Hay un borrador de la parte 1 con el audio ya subido (`0f4b030793f14fc4a77a7d27ae94af14`); volver a elegir Avatar IV 720p, quedó en Avatar 6 Pro.
  - Después: bajar a `.taller/vsl/plan/heygen_parte1.mp4` y `heygen_parte2.mp4` → `avatar_armar.py` → `render_fr.py` → `ctrl_final.py`. Salida `vsl/VSL-MINALI-ZHIVOTI.mp4`. La oferta arranca en «Под това видео има бутон».
  - Luego Santiago lo sube a Panda, pasa el embed, y se rearma y pega el quiz (hoy está en vivo sin VSL).
- Falta (de Santiago): cobro y pixel.

## Preguntas abiertas
- El control automático de acento no pudo correr (la API de Gemini devolvía error 429): las voces de los ads 2 a 6 y del Подарък 1 no tienen puntaje de acento. La única medida fue el primer tramo del VSL: 8,5/10.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-ua]] · [[vidas-pasadas-cz]] · [[retrato-del-amor]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 19/12/2026.
