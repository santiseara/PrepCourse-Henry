# Yoga por Dentro (Argentina)

> Atlas visual de anatomía para profes de yoga, a $16.990. Ángulos validados de KINEA · Anatomia dello Yoga (Italia, US$ 19,99). Nombre provisorio. Palabra clave: **YOGA AR**.

## Ideas clave
- Pedido de Santiago (25/12/2026): 10 anuncios de testeo, landing y tienda en Impultienda, lo más pegado posible al original.
- Guiones, landing, dibujos y videos **propios**. De KINEA se usan ángulos, estructura, duraciones y ritmo; no sus textos ni sus videos.
- Sin testimonios inventados: la historia (YD04) va en segunda persona.

## Análisis de ads (78 activos al 25/12/2026)
- Fechas: del 18/10 al 22/11/2026. 66 videos y 12 imágenes. Orden de la Biblioteca: impresiones.
- Por texto del anuncio: «Sfogliamolo insieme» 31 videos · «una alumna te pregunta» 28 videos · 7 videos con textos únicos.
- De los 21 videos sin la marca de impresiones bajas: 11 de «Sfogliamolo», 8 de la pregunta, 2 de los talones.
- Muestra de 12 transcripta: dos cuerpos se repiten.
  - **A · «el libro que explica cada músculo»** (68 a 76 s): 5 de 12. Cambian solo los primeros segundos.
  - **B · «talones abajo no es la corrección»** (42 a 49 s): 4 de 12, uno con otro desarrollo.
  - Sueltos: pregunta + bonos (68 s), historia (127 s), avatar corto (34 s); los tres con impresiones bajas.
- Visual dominante: manos pasando un cuaderno anillado sobre madera. Después, clases, maniquí 3D con músculos encendidos y avatar a cámara. Todo parece hecho con IA. Subtítulo de 1 a 3 palabras y botón amarillo al final.

## Landing de KINEA (orden)
Oferta con cuenta regresiva → fichas de muestra → 3 dolores → qué trae cada ficha → 8 capítulos → atlas → 6 clases → 4 bonos → app → para quién es → suma de valor → garantía de 30 días → preguntas.

## Decisiones (25/12/2026)
- Santiago: versión chica, **40 posturas** (28 músculos, 6 clases, 4 bonos y app). **El producto no se hace por ahora.**
- ⛔ **Cero créditos en esta oferta:** «No generes clips vos, no tenés que usar nada con créditos». Voz en Google AI Studio, b-roll real, edición local. Se gastaron 3 créditos de Higgsfield en 4 dibujos antes del aviso.
- B-roll: pidió TikTok, con visuales similares a los de KINEA. TikTok queda como referencia de tomas; los clips salen de bancos con licencia comercial gratuita.
- Antes de prender anuncios tiene que existir el producto que prometen.

- **«Hacela desde 0»** (25/12): Santiago dijo que la oferta es suya pero perdió los archivos. Se hizo todo propio: no hay textos, imágenes ni videos de KINEA, ni blur, ni clips de TikTok. Precio final **$16.990**.
- Sin contador, sin tachado y sin «N personas comprando» (apagado en el checkout): no hay precio anterior ni compradores reales que mostrar.

## Estado
- ✅ Análisis, 10 guiones y **10 videos** YD01 a YD10 (voz Despina, AI Studio; clips de Mixkit con licencia gratuita; páginas y dibujos propios).
- ✅ Landing: https://yoga-por-dentro.impultienda.ar/ (`~/Desktop/yoga-por-dentro-ar/landing/`).
- ✅ Tienda «🇦🇷 (YD) Yoga por Dentro»: principal $16.990 + 4 bonos con tapa, garantía de 30 días en el checkout.
- ⏳ **Producto: no existe.** Los 5 productos figuran «Sin contenido». Hay 10 fichas, 2 músculos y 1 clase diseñados como muestra; faltan 30 posturas, 26 músculos, 5 clases, 4 guías y la app.
- ⏳ De Santiago: cobro, pixel y dominio. No prender anuncios antes de tener el producto cargado.

## Pospagos (26/12/2026) — embudo ACTIVO
| | Producto | Precio | Downsell (50 %) | Juego |
|---|---|---|---|---|
| UP1 | El Colega de Anatomía (asistente para ChatGPT/Gemini) | $32.990 | $16.495 | tragamonedas |
| UP2 | Grupo Lleno (30 días para sumar alumnos) | $23.990 | $11.995 | ruleta |
| UP3 | Savasana (21 relajaciones guiadas) | $15.990 | $7.995 | nueve cajas |
| UP4 | Taller de Dos Horas (4 talleres) | $16.990 | $8.495 | raspadita |

- Funnel `a4df410e-8336-4713-b4c2-ff914e8ef798`. DS1→UP2, DS2→UP3, DS3→UP4 en las dos ramas. Demo recorrida rechazando todo hasta «¡Compra completa!» y aceptando DS1 y UP2.
- PDF propios con contenido completo: `OUTPUTS/scripts-quiz/yoga-por-dentro-ar/upsells/` (`pdf.py`, `fotos.py`). Páginas: `OUTPUTS/scripts-vsl/tsl_yoga_ar.py`. Sin créditos.
- El checkout redirige a Mercado Pago: en los UP dice «Pago seguro», **no** «Sin cargar la tarjeta de nuevo».
- Impul: en el gráfico, cada «Conectar a una existente» guarda sola y recarga; esperar entre una y otra.
- ⚠️ La tienda ya vende (13 ventas el 26/12) y el principal y los 4 bonos siguen **«Sin contenido»**.

## Producción (aprendizajes)
- Videos en Drive: https://drive.google.com/drive/folders/1Fb5O0whg6RLMmqqsx8tCSJTBC-rgUmTa
- Drive web, varios a la vez: un input propio junta los archivos (uno por llamada, tope 10,4 MB) en un `DataTransfer` y se los pasa juntos al input de Drive.
- Scripts en `OUTPUTS/scripts-quiz/yoga-por-dentro-ar/`: `plan.py` ata cada plano a una frase del guion; `montar.py` arma el video; `paginas/gen.py` hace las fichas.
- AI Studio: controlar con whisper que cada audio diga **su** guion. La voz 3 se había guardado con el texto de la 9 y por duración parecía bien.
- Página del libro en pantalla: zoom máximo 1,2, si no se cortan los textos de los costados.

## Preguntas abiertas
- Que un profe de yoga o kinesiólogo revise las fichas antes de vender.

## Relacionado
[[guiones-y-anuncios]] · [[emergency-medicine-pt]] · [[app-de-entrega-area-impul]]

## Fuentes
- Biblioteca de Anuncios, `kyit.didactalab.online` (25/12/2026)
- OUTPUTS/2026-12-25-guiones-yoga-por-dentro-AR.md
