# Quadro Studio (Francia) — clon de Studio Quadri

> Oferta nueva para **Francia**, clonada de **Studio Quadri** (`studio-quadri.impultienda.ar`): una **app web para diseñar tableros eléctricos** (arrastrar componentes al riel DIN; el unifilar y la lista de materiales salen solos; PDF con logo para el cliente). Pago único (~19 € en IT, 17 € en PT, 69 zł en PL). Pedido de Santiago del 28/11/2026: clonar **exactamente igual** los ads que el original tiene duplicados.

## Nuestra oferta
- **Nombre: Quadro Studio.** Landing: `https://quadro-studiofrance.impultienda.ar/` (en francés, trata de *vous*). **23 €** pago único (tachado 65 €), 5 bonos, garantía 30 días, sin abono, anda en el navegador.
- Bonos: guía del simulador gratuito **CADe SIMU**, biblioteca de +200 componentes, protocolo de 7 pasos de diagnóstico, las 23 errores de diagnóstico, plan 90 días.
- ⚠️ **El ad original promete "un simulador eléctrico realista de regalo"; nosotros damos la GUÍA de un simulador gratuito.** En el guion y en el cartel va lo que se entrega: *"tu reçois en cadeau le guide d'un simulateur électrique gratuit"* / *"Guide du simulateur offert"*. Lo que no se entrega no se promete (reclamos y disputas).
- Los ads tutean (*tu*) como los del competidor en francés, aunque la landing trate de *vous*.

## Radiografía (relevada el 28/11/2026, orden por impresiones)
| Dato | Valor |
|---|---|
| Ads activos levantados | **185** (174 tarjetas) |
| Videos distintos | **125** |
| Videos duplicados | **44, todos x2 y todos en italiano** |
| Más viejo | 29/09/2026 |
| Duración de los ganadores | 13 a 33 s |

- **El mercado madre es Italia.** Las versiones PT (`quadro-studio`), PL (`rozdzielnica-studio`), CZ (`rozvadec-studio`), HU (`eloszto-studio`) y **FR (`tableau-studio`)** son traducciones recientes (desde el 13-15/11) y **ninguna está duplicada todavía**.
- ⚠️ **Ya está en Francia:** 8 ads en francés desde el 15/11 con la app traducida (*Tableau Studio*, interfaz en francés). Vamos a competir contra el mismo vendedor, en el mismo mercado.
- **Un solo texto principal** para casi todo lo italiano ("🚨 Se spieghi ancora i tuoi quadri a voce…"). Testean creativo, no copy.
- **Visual:** 100 % grabación de pantalla de la app (celular, tablet, compu) + algún b-roll de tableros reales. Subtítulo quemado amarillo con borde negro en el centro, cartel fijo arriba ("Progetta i tuoi quadri elettrici +200 componenti", "Il quadro in 15 minuti", "Simulatore elettrico in regalo").

## Los 6 duplicados de más impresiones (un formato cada uno)
| # | Asset | Dur. | Hook | Formato |
|---|---|---|---|---|
| 1 | 2014578755926105 | 24 s | *Se disegni ancora i quadri a mano, guarda questo* | demo + beneficios + pago único |
| 2 | 1082791711198316 (=1596…, 1080…, 3012…) | 33 s | *Questo quadro l'ho progettato in meno di 15 minuti e senza AutoCAD* | demo + simulador de regalo "solo per oggi" — **corre en 4 versiones** |
| 3 | 2829746990731597 | 21 s | *Se disegni ancora… un clic e il magnetotermico va da solo sulla guida DIN* | demo paso a paso, cierra con WhatsApp al cliente |
| 4 | 1699985498361504 | 14 s | *Sei elettricista? Guarda cosa fa questa app* | ultra corto |
| 5 | 1884010122755166 | 27 s | *Ti faccio vedere come faccio lo schema unifilare in tre passi* | tutorial 3 pasos |
| 6 | 4714710915467634 | 30 s | *19 euro, una volta sola, ecco cosa ricevi* | oferta / stack de valor + garantía 30 días |

Banco: 1294736082766732 (= #1 con hook *"Se usi ancora Excel o Paint…"*), 1157168580217887 (antes/después a pantalla partida), 1716667916495905 (*"Guarda questo schema unifilare. Non l'ho disegnato io"*).

Material: `~/Desktop/studio-quadri-fr/anuncios/material/originales/` (12 IT) y `originales-fr/` (sus 8 FR).

## Ad 1 «Sin AutoCAD» (clon del duplicado #2), 28/11
- Base: `sq_03` (versión vertical del #2). Visuales del original con **las letras borradas** (inpaint + blur solo sobre la máscara de letra amarilla con borde negro, más la marca "PARTE 1") y encima el texto francés en el mismo lugar y tamaño (Montserrat ExtraBold 56, cartel 44 con letras que rebotan). Música: la cama original separada con `stems.py`.
- Motor: `OUTPUTS/scripts-vsl/render_sq.py`. La base limpia queda en `work/_base/<ID>_limpio.mp4` y **no depende del idioma ni del nombre**: cambiar el guion es rehacer solo voz y texto.
- 2026-11-28 · Santiago pasó primero un nombre equivocado ("Studio Solaire", de otra oferta) y se renderizó con él. Se cortó antes de entregar. **Regla: el nombre del producto se saca de la landing, no de un mensaje suelto; antes de grabar la voz, pedir la landing** (ya era regla del 05/11 en [[guiones-y-anuncios]]).

## La tanda completa (6 ads, 28/11) — `~/Desktop/studio-quadri-fr/anuncios/`
| # | Archivo | Clon de | Cómo se tapó el italiano |
|---|---|---|---|
| 1 | `28-11 - 1 Sin AutoCAD (FR).mp4` | dup #2 (33 s) | letras amarillas borradas + texto encima |
| 2 | `28-11 - 2 Regarde ça (FR).mp4` | dup #1 (24 s) | ídem |
| 3 | `28-11 - 3 Un clic (FR).mp4` | dup #3 (21 s) | barra "Ton tableau en [15] minutes", subtítulo en mayúsculas con la palabra activa en amarillo, pastillas "Paiement unique / Pour toujours", botón "Découvre Quadro Studio" |
| 4 | `28-11 - 4 Électricien (FR).mp4` | dup #4 (14 s) | ídem + logo "Quadro [Studio]". ⚠️ abre con un hombre hablando 1,5 s: el labial no coincide |
| 5 | `28-11 - 5 Trois étapes (FR).mp4` | dup #5 (27 s) | plantilla azul marino: 8 pastillas+títulos traducidos en sus tiempos, subtítulo amarillo |
| 6 | `28-11 - 6 Vingt-trois euros (FR).mp4` | dup #6 (30 s) | tarjeta "QUADRO STUDIO 23 €", pastillas verdes con tilde y caja negra **tapadas cuadro a cuadro** (la caja nueva = unión de la detectada y la del texto) |

- Voces: Orus. #1 en `gemini-2.5-flash-preview-tts`; #2-#6 en `gemini-3.8-flash-tts` (la cuota del 2.5 se terminó: 10 por día), con el bloque de estilo cortado por Whisper (`cortar_estilo.py` en el scratchpad). F0 132-145 Hz, salvo **#6 a 162 Hz** (una sola toma; rehacer cuando haya cuota).
- 🐞 El subtítulo en mayúsculas se corta midiendo en minúsculas: con `maxw=640` tocaba el borde. Va `maxw=480`, `maxpal=3`, y una palabrita suelta ("tu", "et") se pega al bloque siguiente.
- 🐞 Una toma del 3.8 puede empezar el guion **antes** de terminar el estilo y el corte no la agarra (A1 toma A, 46 s): se descarta por duración.
- Guiones FR + traducción: `OUTPUTS/2026-11-28-guiones-quadro-studio-FR.md`.

## Preguntas abiertas
- Precio del ad #6 (*"19 euro, una volta sola"*): el nuestro es 23 €.

## Relacionado
[[internacionalizacion]] · [[guiones-y-anuncios]] · [[voces-con-google-ai-studio]]

## Fuentes
- Biblioteca de anuncios, búsqueda `studio-quadri.impultienda.ar`, 28/11/2026.
