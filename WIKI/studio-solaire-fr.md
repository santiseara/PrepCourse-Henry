# Studio Solaire (Francia) — clon de Studio Solare

> Oferta para **Francia**, clonada de **Studio Solare** (`studio-solare.impultienda.ar`, Italia), del mismo molde que [[studio-quadri-fr]]: una **app web para instaladores fotovoltaicos**. Ponés la comuna y los kWh de la factura y saca producción PVGIS, strings verificados, protecciones, calepinage, techo, unifilar, nota de cálculo y presupuesto. Pedido de Santiago del 28/11/2026: 6 ads de testeo, misma lógica que Quadro Studio.

## Nuestra oferta
- **Studio Solaire** · `https://studio-solaire.impultienda.ar/` · **23 €** pago único (tachado 60 €), garantía 30 días, sin suscripción, anda en el celu. La landing trata de *vous*; los ads tutean, como los del competidor.
- Lo que promete la landing y se puede decir en el ad: PVGIS (Comisión Europea), strings a −10 °C y 70 °C, protecciones DC/AC según NF C 15-100 y UTE C 15-712-1, proyecto completo en un clic (A3 con tu rótulo), nota de cálculo + presupuesto con prima a l'autoconsommation y amortización, **11 instalaciones listas**, **146 componentes en foto**, PDF por WhatsApp.

## Radiografía del original (28/11/2026, orden por impresiones)
| Dato | Valor |
|---|---|
| Ads activos | **81** (64 videos) |
| Más viejo | 19/10/2026 |
| Duplicados | 3 (x2): 1431107218458548, 2210536346547972, 1084986214431103 |
| Texto principal | uno solo: *"☀️ Dal comune e dai kWh della bolletta al progetto fotovoltaico completo, in 10 minuti."* |

- **Dos cuerpos que se repiten:** la lista de 4 puntos (pagás una vez / comuna y consumo / online / exportás en PDF) con dos ganchos de identidad (*"Sei elettricista e fai fotovoltaico?"* y *"Se progetti impianti fotovoltaici, questo strumento non può mancarti"*), y piezas sueltas con ganchos de historia, objeción, arrepentimiento y comparación.
- **Visual:** 100 % grabación de la app en italiano (celu, compu, tablet) + algo de b-roll de tableros. **No hay nada que buscar en TikTok:** es su app; se reusa su visual y se borran las letras.
- Videos HD bajados de la Biblioteca (el `video.src` de la tarjeta es SD 360×640; el `video_hd_url` está en el HTML de la página y se cruza por el nombre del archivo SD).

## Tanda 1 (28/11): 6 videos, un gancho distinto cada uno ([[guiones-y-anuncios]], regla de ganchos distintos)
| # | Clon de | Gancho | Dur. |
|---|---|---|---|
| 1 | r00, el de más impresiones (duplicado) | *T'es électricien et tu fais du photovoltaïque ?* + lista de 4 | 22 s |
| 2 | r04 | historia: *Il est vingt et une heures…* el cliente firmó con otro | 51 s |
| 3 | r06 (cuadrado) | objeción: *t'as pas besoin d'un logiciel de CAO hors de prix* | 18 s |
| 4 | r08 | arrepentimiento: *J'ai perdu un temps fou…* | 27 s |
| 5 | r09 | comparación: *À gauche… à droite…* (2 errores antes de comprar) | 20 s |
| 6 | r11 | advertencia: *Avant de commander panneaux et onduleur, regarde ça* | 20 s |

- Guiones FR + ES: `OUTPUTS/2026-11-28-studio-solaire-fr-guiones.md`. Videos: `~/Desktop/studio-solaire-fr/anuncios/28-11 - N … (FR).mp4`.
- **Motor nuevo `OUTPUTS/scripts-vsl/render_ss.py`** (generaliza `render_sq.py` a varios estilos):
  - Subtítulos: máscara de letra (amarillo / blanco / rojo con borde negro, componentes con forma de letra) solo en la banda del subtítulo → inpaint + blur. Encima, el francés alineado a la voz con Whisper, en el estilo de cada ad (amarillo; mayúsculas blancas con palabra amarilla; blanco con palabra roja).
  - Carteles y etiquetas: **OCR de Vision con cajas** (`ocrcajas`, 6 fps) → cada etiqueta italiana se reemplaza en su lugar: `pill` repinta la pastilla con su color, `plain`/`hand` borra por contraste y escribe, `kw` pone la palabra clave en caja amarilla. La caja se toma **de la muestra de OCR más cercana** (sigue carteles que se mueven).
  - Cartel amarillo de letras que rebotan (ads 1 y 4): **si está en pantalla lo dice la máscara amarilla**, el OCR solo dice cuál va.
  - Cama: la del original, separada con `stems.py`.
- 🐞 Bugs que se cazaron: (1) el color de la pastilla sacado con `uint8 * 12` da la vuelta (252 → 258 → 2): amarillo salía verde; se calcula en `int`. (2) La caja del OCR es justa al texto: el color de la pastilla se mide en un anillo de 2-5 px por fuera, no adentro (adentro gana la letra). (3) Dos carteles en el mismo lugar se pisaban en las transiciones: el que entra corta al anterior, solo si se superponen en X e Y.
- ⚠️ **Voz:** la cuota gratis diaria de `gemini-3.1-flash-tts-preview` y de `gemini-3.8-flash-tts` se agotó en este pedido. Ads 3, 5 y 6 salieron con 3.8 (estilo leído en voz alta y cortado con Whisper, `voz_fr_control.py`), ads 1, 2 y 4 con **`gemini-3.8-flash-lite-tts`** (cuota aparte, también lee el estilo). Orus, F0 130-143 Hz (hombre). El juez (`gemini-3.8-flash`) le dio **5/10 "IA"** a la del ad 1; los demás no se pudieron juzgar (429). 2026-11-28, 22:50: se probó de nuevo el 3.1 y dejó pasar solo 2 pedidos (la del ad 1 dio 183 Hz, al límite). Santiago: *"Terminalos dale"* → **se entregan con las voces 3.8 / 3.8-lite**. Versiones para Drive (≤ 6,4 MB) en `anuncios/work/drive/`. Si se quiere la voz 3.1, se rehace y se corre `render_ss.py S1 … S6`.

## Preguntas abiertas
- ¿Se corren también los otros dos ganchos de identidad del cuerpo de 4 puntos como variables del ad 1?
- Texto principal en francés: falta.

## Relacionado
[[studio-quadri-fr]] · [[internacionalizacion]] · [[guiones-y-anuncios]] · [[voces-con-google-ai-studio]] · [[solar-installer-pro]]

## Fuentes
- Biblioteca de anuncios, búsqueda `studio-solare.impultienda.ar`, 28/11/2026.
- https://studio-solaire.impultienda.ar/ (leída el 28/11/2026).
