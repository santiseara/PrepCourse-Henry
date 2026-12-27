# Vidas Pasadas en coreano (당신의 전생)

> La oferta de [[vidas-pasadas]] clonada al **coreano, 23,900원 en el quiz y US$ 17,90 en Impul**, con los avatares de [[vidas-pasadas-jp]]. Palabra clave: **VIDAS PASADAS KR**. Pedido el 27/12/2026.

## Ideas clave
- **Pedido de Santiago:** «Hacemela completa, usa los avatares que usamos para la de japones».
- **Precio:** US$ 17,90 en Impul; quiz y VSL **23,900원**, tachado 451,000원. Pospagos US$ 59,90 / 39,90 / 20,90 / 59,90; downsells 35,90 / 23,90 / 14,90 / 29,90. Garantía 30 días.
- **Personajes:** Elías Varela = **서정훈** (수비학자); maestro = **셀림 스승님** (nunca «살림», que es «tareas de la casa»).
- **Palabras fijas:** 전생 테스트 · 카르마 청산 의식 · 전생 지도 · la deuda 빚, saldarla 청산하다 · 징표 (señal) · 실천 (acto). Regalo 1 «오늘 밤의 평온», nunca «첫날밤» (noche de bodas). Botón del checkout «전생 지도 받기»; botón de Meta «더 알아보기» (sin verificar en la cuenta).
- **Pospagos:** 셀림 스승의 수첩 · 소중한 사람들의 빚 · 가문의 빚 끊기 · 서정훈과 함께하는 매일.
- El número kármico suma la **cantidad de sílabas del nombre sin apellido** (영숙 = 2).

## Archivos (raíz `~/Desktop/Vidas Pasadas/coreano/`)
- `landing/PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py ko <iframe.txt|-> 874` (el txt lleva sólo la etiqueta `<iframe>`, sin el `<div>` que la envuelve).
- Guiones: `OUTPUTS/2026-12-27-ads-vidas-pasadas-KR.md`, `OUTPUTS/2026-12-27-guion-vsl-vidas-pasadas-KR.md`, `OUTPUTS/2026-12-27-descripcion-ads-vidas-pasadas-KR.md`.
- Ebooks y TSL: `OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-ko/`. Videos, voces y glosario: `ads-ko-1227/`. Taller: `.taller/`.

## Estado (27/12/2026)
- ✅ Tienda `dangsinui-jeonsaeng.impultienda.ar` «🇰🇷 (VP) 당신의 전생» (USD): quiz, 8 productos con tapa y entregable, embudo **Activo** recorrido en la demo con los 8 precios correctos.
- ✅ Checkout igual al argentino, con cabecera por pospago: front y 4 pospagos probados en vivo, sin restos en japonés.
- ✅ App `dangsinui-jeonsaeng-app.impultienda.ar`, puesta como link del producto principal; audio del regalo 1 (11:56) probado ahí.
- ✅ 10 ads (6 videos + 4 fotos) en Drive [ADS COREA](https://drive.google.com/drive/folders/1XcBbvm0gbH4c0OcjIYrB0FgK0pcAyYOq), dentro de *Test de vida pasada*, y en `anuncios/`.
- ✅ **VSL `vsl/VSL-DANGSINUI-JEONSAENG.mp4`** (16:41, 187 MB, Avatar 6 Estándar 720p). Control: labios 0 cuadros en 17 puntos, voz 0 ms, subtítulos 14/14. La oferta («이 영상 아래에 버튼이 있습니다») arranca a los **874 s**, ya cargados en el quiz.
- ✅ Embed de Panda (`58d27dfe…`) pegado el 27/12: la oferta sigue tapada a los 873 s y se abre a los 874. El audio de Panda coincide con el VSL local.
- Falta (de Santiago): cobro, pixel y dominio.

## Lo aprendido
- **Nombre de los ads = sólo el número (`01.mp4`), pedido de Santiago el 27/12/2026**, igual que en Retrato coreano: con el hook en coreano el nombre es demasiado largo y Meta falla al subirlo (causa probable). Renombrados en Drive y en `anuncios/`; el número es el de los guiones.
- **AI Studio, 27/12:** 3.8 Flash y Lite agotados. **3.1 Flash corta los textos de más de ~270 caracteres**: partir en bloques. **2.5 Flash** con «hablá muy lento, con pausas largas» gastó los 655 s del tope en silencios y dejó el final sin leer; con «pausas cortas» salió bien, y las pausas las pone después `regalo1.py`.
- **La comparación contra el texto se hace por carácter:** el transcriptor separa las palabras coreanas distinto que el guion.
- **PDF a app en coreano:** los tramos en negrita dejan un espacio antes de la partícula («숫자 를»); `pack_vp.py` los junta contra la fuente, rearma tabla y nombres, y recalcula el calendario.
- **Cortes de renglón:** `word-break:keep-all`. Tipografía de la app: Noto Serif KR, porque Playfair no tiene coreano.
- **Subir archivos por Chrome:** con la Mac muy cargada, los de más de ~9 MB cortan la conexión a veces; mirar si entró, y si no, comprimir a ~7,5 MB.
- **Checkout:** el texto alternativo del banner se pisa al subir la imagen; cargarlo después y releerlo.

## Preguntas abiertas
- Ningún coreano nativo revisó los textos ni las voces.
- No se investigó la ley coreana: conviene revisar la venta basada en miedo espiritual, el precio tachado que nunca se cobró y los datos del vendedor.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-jp]] · [[app-de-entrega-area-impul]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 27/12/2026.
