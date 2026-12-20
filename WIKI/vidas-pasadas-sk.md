# Vidas Pasadas en eslovaco (Tvoj minulý život)

> La oferta de [[vidas-pasadas]] clonada a **eslovaco (forma «ty»), 16,90 € en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-bg]] y textos de base de [[vidas-pasadas-cz]]. Palabra clave: **TVOJ MINULY ZIVOT**. Pedido el 20/12/2026.

## Ideas clave
- **Precio:** US$ 17,90 en Impul; en el quiz y el VSL **16,90 €** (Eslovaquia usa euro). Stack tachado **338 €** (247 + 27 + 37 + 27), ahorro 321,10 €. Pospagos US$ 59,90 / 39,90 / 20,90 / 59,90; downsells 35,90 / 23,90 / 14,90 / 29,90.
- **Personajes:** Elías Varela = **Eliáš Varga**; maestro = **Majster Salim**. Ejemplos del VSL: Jarmila z Nitry y Viera z Prešova.
- **Palabras fijas:** «Test minulého života», «Rituál karmického vyrovnania», «Mapa minulých životov», el cobrador es **«vymáhač»**, la deuda **«dlh»**. Botón de Meta: «Ďalšie informácie».
- **Copiar la tienda redondea los precios** (59,90 pasó a 60; 262 a 260): después de copiar, revisar uno por uno y corregir.
- **Reemplazar un PDF en la tienda copiada no toca el de la tienda de origen** (comprobado bajando los 7 PDFs búlgaros después del reemplazo).
- **HeyGen:** cada video nuevo vuelve a «Avatar 6 Pro»; hay que pasarlo a Avatar IV 720p todas las veces (71 créditos contra 176 en la parte 1 del VSL).

## Archivos (raíz `~/Desktop/Vidas Pasadas/eslovaco/`)
- `landing/quiz-tvoj-minuly-zivot.html` y `PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py sk <iframe.txt> <segundos>`.
- Guiones: `OUTPUTS/2026-12-20-ads-vidas-pasadas-SK.md`, `OUTPUTS/2026-12-20-guion-vsl-vidas-pasadas-SK.md`, descripción `OUTPUTS/2026-12-20-descripcion-ads-vidas-pasadas-SK.md`.
- `anuncios/`: VP-SK-01 a 06 (avatar HeyGen Avatar IV 720p + b-roll + subtítulos) y 07 a 10 (fotos). Scripts: `.taller/ads/montar_sk.py N`, `.taller/ads/fotos_sk.py`.
- `producto/`: Mapa minulých životov, Darček 1 (audio 9:37, MP3 + MP4), Darček 2, Darček 3, con tapas. Scripts en `OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-sk/`.
- `producto/pospagos/`: Zošit Majstra Salima, Dlh tvojich blízkych, Preťatie rodového dlhu, Eliáš každý deň, con tapas. Scripts: `OUTPUTS/scripts-vsl/pp_vp_{tapas,pdfs}_sk.py`.
- VSL: `.taller/vsl/plan/` (voz final de 14:04, placas, subtítulos).

## Estado (20/12/2026)
- ✅ Tienda `tvoj-minuly-zivot.impultienda.ar` «🇸🇰 (VP) Tvoj minulý život» (copiada de la búlgara, en USD): quiz en vivo **con el VSL de Panda** (`946a893b…`), 8 productos con PDF y tapa en eslovaco, Darček 1 como link externo, 8 páginas TSL, página de gracias. Embudo **Activo**, recorrido en la demo por la rama de rechazo completa, con los 8 precios correctos.
- ✅ 10 ads en Drive *Test de vida pasada / ADS ESLOVAQUIA*. En el 4 y el 6 se sacó el plano `62.03` / `54.90` del b-roll portugués: es una tablet con el logo de **Netflix** justo en el llamado a la acción. Las versiones anteriores que usan ese b-roll lo tienen.
- ✅ **VSL `vsl/VSL-TVOJ-MINULY-ZIVOT.mp4`** (14:04, 148 MB), avatar en Avatar IV 720p (139 créditos). Control final: labios 0 cuadros en 15 puntos, voz 0 ms, subtítulos 13/15 (los 2 «falsos» son del transcriptor). La oferta («Pod týmto videom je tlačidlo») arranca a los **732,8 s**.
- ✅ Embed pegado y probado en vivo: la oferta sigue tapada a los 730 s y se abre a los 733. El audio de Panda coincide con el VSL local.
- **Etiquetas de meses (paso 1):** las filas van de a trimestres (enero a marzo…), así que el rótulo tiene que decir «Január – Marec», no «December – Február». Corregido en SK; siguen mal BG, CZ, FR, HU, EN y UA.
- Falta (de Santiago): cobro, pixel y dominio.
- **A decidir:** el checkout de Impul dice «Garantía 7 días» y el quiz y el VSL prometen 30. Pasa igual en la búlgara.

## Preguntas abiertas
- Sólo el primer tramo del VSL tiene puntaje de acento (8/10). El resto de las voces se controló palabra por palabra contra el guion, no por acento.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-bg]] · [[vidas-pasadas-cz]] · [[vidas-pasadas-ua]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 20/12/2026.
