# Reset Vagal 28 FR (Francia)

> Réplica en francés del funnel del socio de Santiago (`luciamedina.life`: quiz + VSL según la dolencia + oferta). Hecho el 31/12/2026: quiz y 3 VSL. Palabra clave: **RESET VAGAL FR**.

## Ideas clave
- **Pedido:** «exactamente igual, pero para el francés, lo vamos a hacer los dos juntos. Yo voy a hacer el quiz y el VSL». El producto, la app y los anuncios son del socio.
- **Precio:** US$ 16,99. En pantalla y en el VSL dice **15,99 €** (tachado 31,99 €), al cambio del 31/12 (0,9431). En Impul se carga US$ 16,99.
- **Tres VSL con el mismo cuerpo y distinta apertura.** El quiz elige según «lo que más te molesta».

| Versión | Ruta del quiz | Archivo | Largo | Oferta en |
|---|---|---|---|---|
| Nuca | Nuca y mandíbula | `vsl-reset-vagal-fr-1-nuque.mp4` | 209,5 s | 154 s |
| Madrugada | Despertar de madrugada | `vsl-reset-vagal-fr-2-nuit.mp4` | 203,6 s | 148 s |
| Análisis | Energía, mareos, panza | `vsl-reset-vagal-fr-3-analyses.mp4` | 212,9 s | 158 s |

- La portada del quiz cambia con `?d=nuque`, `?d=3am` o `?d=analyses` en el link del anuncio.

## Archivos
- VSL: `~/Desktop/reset-vagal-fr/vsl/`. Quiz: `~/Desktop/reset-vagal-fr/landing/index.html` (560 KB, un solo archivo; copia en `OUTPUTS/2026-12-31-quiz-reset-vagal-FR.html`).
- Guion FR + ES: `OUTPUTS/2026-12-31-guion-vsl-reset-vagal-FR.md`. Scripts: `OUTPUTS/scripts-quiz/reset-vagal-fr/` y `OUTPUTS/scripts-vsl/reset-vagal-fr/`.
- **Panda puesto el 31/12/2026** (los 3, duración verificada contra los MP4). La barra sigue el segundo real del video y no avanza sin play. Para cambiarlo: pegar cada iframe (sin el div de afuera) en `~/Desktop/reset-vagal-fr/.taller/quiz/embed-nuque.txt`, `embed-nuit.txt` y `embed-analyses.txt`, y correr `arma.py` en esa carpeta.
- Título y descripción de los ads (FR + ES): `OUTPUTS/2026-12-31-descripcion-ads-reset-vagal-FR.md`.

## Cambios frente al original
- Afuera: «vale hasta el 31 de diciembre», «reservado 10 minutos», logo de Stanford (queda la cita del estudio), checkout de Hotmart y pixel del socio.
- «Menos que una caja de pastillas» → «menos que un solo masaje». Respiración 4-8 en pantalla, igual que la voz (el original mostraba 4-6). 7 minutos por día en todo.
- «Lucía» → «Lucie». Las pantallas de la app se rehicieron en francés; se agregó la semana 4, que el original no mostraba.

## Producción
- Voz Despina, Gemini 3.8 Flash TTS en AI Studio web. HeyGen Avatar 6 Estándar 720p, 3 tramos, **66 créditos** (25 + 22 + 19), cuenta de Damián, avatar «RV28 Lucie».
- Controles: labios con 0 de desfase; subtítulos a 0,16 s como máximo; 5 rutas del quiz completas; oferta probada con un video simulado.

## Preguntas abiertas
- Faltan tienda, cobro, pixel y dominio.
- ⚠️ La app del socio tiene que existir en francés y traer lo prometido: 28 días con audio y video, SOS, Dormir d'une traite, módulo 3 h, test y diario. En las capturas del original la rutina de dormir decía «Audio en preparación».
- La presentadora es la del VSL del socio. Confirmar con él que se puede usar en Francia.
- «De jour» al comienzo del cuerpo suena casi igual a «deux jours»; el subtítulo lo aclara. Sin revisión de hablante nativo.

## Relacionado
[[nervio-vago]] · [[nervio-vago-ar]] · [[vsl-reglas-de-armado]] · [[quizzes-reglas-de-armado]] · [[app-de-entrega-area-impul]]

## Fuentes
- Pedido de Santiago en el chat (31/12/2026) y `https://luciamedina.life/`.
