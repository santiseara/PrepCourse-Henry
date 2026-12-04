# Gel de Arroz Violeta Coreano

> Oferta ganadora que estamos modelando en **Argentina**: la receta casera de un gel de **arroz violeta + miel**
> como reemplazo del bótox. El ganador es la página **Dra. Hana Seo** (~150 anuncios activos desde el 14/11/2026).
> Embudo: ad → landing con VSL (VTurb) → checkout de Impultienda a **AR$ 17.990**.
> (fuente: biblioteca de anuncios + landing, relevado el 2026-12-04)

## Ficha del ganador
| | |
|---|---|
| Anunciante | **Dra. Hana Seo** (page_id `1347939248411717`) |
| Anuncios activos | **~150**, el más viejo del **14 nov. 2026** (3 semanas) |
| Reposición | constante: 7 ads el 19/11, 5 el 30/11 |
| País | Argentina |
| Landing | `gelarrozvioleta.impultienda.ar` (VSL con player **VTurb / converteai**) |
| Checkout | `gelarrozvioleta.impultienda.ar/checkout` (Impultienda) |
| Precio | **AR$ 17.990** · ancla tachada AR$ 36.000 ("ahorrás AR$ 18.010") |
| Order bump | **Envío prioritario +AR$ 3.990** (antes 5.700, −30 %): *"Saltate la fila, recibí tu acceso…"* |
| Pago | MercadoPago + tarjeta · **garantía 7 días** |
| Escasez | timer de 10 min · "quedan sólo 5 disponibles" · "2 personas están comprando ahora" |

## Ideas clave
- **Un solo primary text para los ~150 anuncios.** No rotan copy: rotan creativo. El texto es siempre:
  > La Dra. Hana Seo compartió la receta casera del Gel de Arroz Violeta Coreano: una mascarilla de arroz violeta
  > y miel que preparás en tu cocina en pocos minutos. / Hacé el test de 1 minuto y recibí tu ritual personalizado
  > según tu piel: 💜 cómo preparar el gel paso a paso 💜 el ritual nocturno de 2 minutos durante 21 días
  > 💜 el masaje facial coreano de 3 dedos / 👉 Tocá en Más información y empezá el test.
- **El gancho de entrada no es "comprá": es "hacé el test de 1 minuto"**. Promete un *ritual personalizado según tu piel*.
  La oferta y el precio no aparecen hasta el checkout, detrás del VSL (igual que [[monjaro-violeta]]).
- **Los tres entregables que vende el copy**: el paso a paso del gel, el ritual nocturno de 2 minutos por 21 días,
  y el masaje facial coreano de 3 dedos. Es un recetario + protocolo, no un producto físico.
- **Dos formatos de creativo y nada en el medio**: VSL largos de **2:51 a 4:40** y cortos de **0:17 a 0:43**.
- ⭐ **Sus creativos NO son una doctora coreana a cámara.** Son **UGC con actores IA latinos/españoles**:
  mujeres de 30 a 60 en cocinas y living reales, un maquillador con su mamá de 68, siempre con el **frasquito de
  gel violeta en la mano**. La Dra. Hana (coreana, lentes, guantes violetas) aparece **en el VSL de la landing**,
  no en los ads de feed.
- **Estilo gráfico fijo**: subtítulos en MAYÚSCULA blancos con la **palabra clave en amarillo**, y placa de titular
  arriba en caja blanca o negra (*"MAQUILLADOR PRUEBA EL GEL COREANO EN SU MAMÁ DE 68"*,
  *"EL RITUAL VIOLETA COREANO PARA UNA PIEL DE PORCELANA"*).

## Nuestra versión (tanda 1, 4/12/2026)
- **Mercado: LATAM entero** → todo en **español neutro**, nunca voseo (ellos corren solo en AR y van en voseo).
- Avatar propio: **Nari Lee**, coreana de ~50. **Cinco escenas del mismo rostro**, generadas con `nano_banana`
  de Higgsfield pasando su foto como `image_references` (Gemini imagen estaba sin cuota):
  `~/Desktop/gel-arroz-violeta/imagenes/escenas/` — mesa coreana tradicional con el set de ingredientes
  (calcada del ganador A), cocina revolviendo el bol, baño aplicándose el gel, living y consultorio.
  Todas en **plano medio y con las manos a la vista**.
- Voz: **Gemini `gemini-2.5-flash-preview-tts`, voz Despina**, con el bloque de estilo de
  `anuncios/guiones-v2/estilo-neutro-latam.txt`, acelerada a 1.08. ⛔ El clon de la voz de ElevenLabs en
  HeyGen salió **castellano** y se descartó entero (ver [[guiones-y-anuncios]], 4/12).
- Montaje propio: `OUTPUTS/scripts-vsl/gfx_gav.py` — subtítulos MAYÚSCULA Poppins ExtraBold con **la palabra
  clave en amarillo**, placa de titular arriba en caja blanca y cierre **"TOCA ABAJO" + flecha**, calcado de ellos.
  Además, lo que salió de medirles el audio y los cortes (ver [[guiones-y-anuncios]], 4/12):
  **corte de encuadre cada ~5 s** (abierto / medio / cerrado, alternando), **silencios recortados** con el
  salto escondido dentro de un corte de plano, **velocidad x1,10** sobre imagen y audio juntos (≈1,19 con el
  TTS) y **cama musical `nastelbom` a 21 dB bajo el habla** (arrancó en 16, Santiago pidió bajarla), medida y corregida en un lazo.
  Ellos **no llevan música**: su fondo es el ruido de sala de una grabación con celular (piso −35/−50 dB,
  autocorrelación 0,07). La cama nuestra ocupa ese lugar.
- **Entregados en el Drive:** `Mi unidad / Ebook Dami / Ebook Gel de Arroz Violeta (LATAM) / Videos terminados`
  — https://drive.google.com/drive/folders/1QRi80FK2hHbCzs6pwEhzu99kNjKSugOL — nombrados por el arranque
  de su hook: *Si tu cara se ve caída* · *Dos ingredientes y una olla* · *Cuando este surco se empieza a
  marcar* · *Toda mujer de más de cincuenta* · *El bótox lo necesitás cada tres meses*. Masters en
  `~/Desktop/gel-arroz-violeta/anuncios/videos-v2/` (25 a 28 s).
  La tanda vieja (primer plano, acento castellano, sin edición) quedó en `anuncios/_descartado-v1/`.

## Preguntas abiertas
- ¿Nuestra landing va a clonar el quiz + VSL de ellos, o arrancamos con VSL directo?
- ¿Precio propio? El ganador está a AR$ 17.990 con bump de 3.990.
- ¿Los ads de UGC con actores (su formato dominante) entran en la tanda 2?

## Relacionado
[[guiones-y-anuncios]] · [[monjaro-violeta]] · [[quizzes-reglas-de-armado]] · [[caza-de-ofertas]]

## Fuentes
- Biblioteca de anuncios de Meta, página Dra. Hana Seo (`view_all_page_id=1347939248411717`), 2026-12-04
- `gelarrozvioleta.impultienda.ar` y su checkout, 2026-12-04
- Muestra de 11 creativos bajados en `~/Desktop/gel-arroz-violeta/espionaje/videos-hana/`
