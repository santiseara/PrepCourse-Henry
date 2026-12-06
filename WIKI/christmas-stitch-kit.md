# Christmas Stitch Kit — costura navideña (mercado hispano)

> Oferta clonada el 5/12/2026 del ganador `christmasstitchkit.impultienda.ar` (fanpage **Mariana Williams Creations**, 72 ads activos, 32 días en el aire). Kit digital de **100 proyectos de costura navideña con moldes a tamaño real**. Nuestra tanda: **10 videos en español neutro**, voz en off + b-roll de ellos.

## Ideas clave

- **Es el mismo molde que Scented Stones**: producto digital low ticket, promesa de "lo imprimís y lo hacés hoy", sin precio en el ad, CTA a "Más información". Ver [[scented-stones]].
- **El enemigo del nicho es Pinterest**: te da la foto, nunca el molde. Es el ángulo más fuerte y lo repiten en varios ads.
- **El avatar no es la que cose: es la que YA tiene la tela guardada.** Mujer de 35-55 que cose, tiene retazos navideños esperando y no sabe qué hacer con ellos.
- Tres usos cerrados, siempre los tres: **decorar la casa / hacer los regalos / vender en ferias**.
- Tres "no" cerrados: **sin dibujar, sin agrandar, sin adivinar medidas**.
- **Nunca dicen el precio** y nunca nombran el producto. En nuestros guiones va "este kit".

## La estructura fija del guion (la de ellos, clonada)

```
HOOK
→ INVENTARIO DE PIEZAS (gnomos, Papá Noel, botas, topes de puerta, adornos de fieltro)
→ EL KIT (cien proyectos, molde a tamaño real, imprimir / cortar / coser)
→ LOS TRES "NO" (sin dibujar, sin agrandar, sin adivinar medidas)
→ LOS TRES USOS (decorar / regalar / vender)
→ CTA
```

Largo: **20 a 26 s**, 58 a 72 palabras, 160-170 PPM. Nada más largo.

## Los 3 formatos que corren (de ellos)

- **A · Voz en off + b-roll** — el de los más viejos (30-32 días). Es el que replicamos.
- **B · Tutorial paso a paso** — el que más escalaron en diciembre (11 ads): "Let's sew a Santa door stopper together", paso 1 / 2 / 3 / "Ta-da". Hay versión **sin locución, solo música**, y lleva 21 días: vale la pena probarla.
- **C · Avatar recortada** con IA sosteniendo el tope de puerta. 30 días.

## Detalles de producción (lo que quedó andando)

- **Titular de ellos: SIN caja.** Dos renglones blancos en mayúscula, contorno negro grueso (stroke 7) y sombra suave, centrados en y≈430, que se apagan a mitad del guion. El motor propio está en `OUTPUTS/scripts-vsl/edit_cs.py` (copia de `edit_sr.py` con `png_hook` reescrito).
- **Subtítulo karaoke**: mayúsculas blancas, palabra activa en **amarillo `&H0000D4FD&`**, sin caja (`hibord=0`), a `capy=1440` de 1920.
- **Voz**: Gemini TTS por API, **Despina**, español latinoamericano neutro de doblaje. F0 medido de los 10: 197-229 Hz (mediana ~212), dentro del ±8 % de la regla de la casa.
- **B-roll: el de ellos.** Sus 42 videos son 720x1280 limpios; se recortan al 9:16 máximo sin texto y quedan mejor que cualquier TikTok del nicho. Pool final: **32 clips, 209,7 s**, después de tres filtros encadenados (texto quemado → collage → nitidez y exposición).
- **Música: `music_db -9`** (`nastelbom-advertising`). La primera entrega salió a `-7`, que medido
  sobre el habla real daba **−11,5 dB**, y Santiago pidió bajarla: quedó en **−13,5 dB**, el mismo
  número que aprobó en [[mini-plaster-studio]]. Se corrigió **sin re-renderizar**: con `video.mp4`,
  `vo.wav` y `music.wav` de las carpetas `_tmp` alcanza con rehacer la mezcla y remuxear con
  `-c:v copy` (segundos por video, en vez de 20 minutos de tanda).
- Quedó un **banco de 156 clips de TikTok** filtrados (55 con ventana limpia) en el scratchpad, por si hace falta variedad en una tanda futura.

## Lo que NO entra en el ad

- ⛔ El **mockup de la caja** del kit y la **hoja de molde con su marca al pie** ("The Christmas Stitch Shop Kit"): es branding ajeno adentro de nuestro anuncio. Se cayeron 7 clips por esto (`e45, e14, e17, e18, e21, e22, e26`).
- ⛔ Los **emojis quemados** de ellos (🎄🧵) arriba del cuadro: el filtro de OCR no los ve porque no son texto. Hay que mirar la **franja superior de cada clip del pool a 1 fps** antes de montar.
- ⛔ Los **cuadros de transición lavados** (blanco al 250 de luz) y los **fuera de foco**: se van con el filtro de nitidez + exposición, no a ojo.
- ⛔ Sus **creativos collage** (dos escenas, una arriba y otra abajo, con rayita blanca al medio): como plano suelto se ve como un error de montaje. Se cayó `e39`, del ad 2404281190404042.
- ⛔ El nombre del producto y el precio.

## Preguntas abiertas

- ¿Corremos también el formato B (tutorial) **mudo con música**? Es el que escalaron en diciembre y no necesita voz.
- ¿Backend? Todavía no se espió el post-compra de ellos; el molde por defecto son los 4 OTOs de [[scented-stones]].

## Relacionado

[[scented-stones]] · [[guiones-y-anuncios]] · [[como-trabajar-con-santiago]]

## Fuentes

- OUTPUTS/2026-12-05-analisis-christmas-stitch-kit.md
- OUTPUTS/2026-12-05-guiones-christmas-stitch-kit.md
- Biblioteca de anuncios del dominio `christmasstitchkit.impultienda.ar` (72 ads activos, 5/12/2026)
