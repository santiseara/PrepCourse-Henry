# Memoria Activa (AR)

> Plan de hábitos de 21 días para cuidar la memoria, con VSL propio. Presentador: Martín Ríos, avatar de IA **sin título médico**.

## Ideas clave
- Referencia: "Resgate da Memória", del Dr. Paulo Porto de Melo, un neurocirujano **real**. VSL de 26:03 en 480x720.
- **No se clona:** las primeras fotos de avatar parecían cuadros de ese médico retocados. Se descartaron y Santiago mandó otra cara (14/12/2026).
- El guion es propio: datos con fuente en pantalla, sin prometer prevención ni cura, sin testimonios ni cupos inventados.

## ▶️ Estado · palabra clave MEMORIA (14/12/2026): VSL terminado
- **VSL:** `~/Desktop/Memoria Activa/vsl/VSL-MEMORIA-ACTIVA-AR.mp4` (8:57, 720x1280, 194 MB). $19.990 un solo pago, 30 días de garantía.
- **Producto** (Santiago pidió que lo creara Claude): `producto/` tiene la guía de 21 días (37 páginas) y la hoja de preguntas para el médico. Cubre lo que promete el VSL. Se genera con `OUTPUTS/scripts-vsl/producto_memoria.py`.
- **HeyGen:** 158 créditos (54 + 56 + 48) por 7:45 de avatar, Avatar 6 Estándar 720p.
- **Controles:** 13.425 cuadros = voz; labios en 0 cuadros en los 72 planos; subtítulos con mediana 0,00 s.
- Scripts del montaje: `OUTPUTS/scripts-vsl/memoria/`.

**Falta:**
- Que Santiago escuche el cierre (desde 6:56): esos 4 tramos son de Gemini 2.5 Pro y el resto de Flash. Si se nota, rehacer 27-30 con Flash.
- **Santiago:** cargar el medio de cobro (el checkout todavía no puede cobrar) y el pixel.
- **No usar** las dos primeras fotos (`WhatsApp Image 2026-12-14 at 14.46.11` y `14.45.00`).

## Tienda (14/12/2026)
- **`plan-memoria-activa.impultienda.ar`** (`memoria-activa` estaba tomado). Nombre «🇦🇷 Memoria Activa»; checkout y pestaña sin bandera. Pesos argentinos.
- VSL en Panda: video `09a672e7-1a2c-49af-a5e7-a446d2a2fbde`, pull zone `vz-c3e8527f-c25`.
- Principal: guía de 21 días a $19.990, sin tachado. Bono gratis: hoja de preguntas para el médico. PDFs propios, no de la IA de Impul.
- Verificado en vivo: el botón aparece en el precio con el tiempo real de Panda, las UTMs pasan y el checkout cobra $19.990 con garantía de 30 días.
- **Tapas nuevas** (pedido de Santiago: "unas buenas portadas"): papel recortado; perfil con sendero y sol (guía) y anotador (hoja). Ilustración en Gemini web, título en HTML (`OUTPUTS/scripts-vsl/tapas_memoria.py`). La guía lleva la misma tapa en la página 1 del PDF.
- ⚠️ 14/12, 19 h: la tienda pasó a **Multidivisa con Impul Pay** y el precio quedó en **US$ 19,990**. Hay que pasarla a pesos (Mercado Pago) o cargar el precio en dólares. Avisado a Santiago.

## Landing (14/12/2026)
- Misma estructura que `drpauloportoneuro.com.br/resgate-da-memoria/`: titular → VSL → botón que aparece en el precio → ficha del presentador → pie. Entregable: `~/Desktop/Memoria Activa/landing/`.
- El botón sale a los **461 s** del video (Martín dice el precio), por `panda_timeupdate`; queda visible si la persona vuelve. Probado.
- La ficha de Martín no lleva títulos ni cifras inventadas: usa datos del video y del plan.
- **Aviso fuera del VSL:** Santiago pidió sacar del video el cartel de "generado con IA" y "no reemplaza la consulta médica" (14/12). Los dos avisos van en el pie de la landing.

## Detalles / notas
- Del original sirve el ritmo: avatar sobre fondo fijo, placas de dato negro y amarillo, planos 3D del cerebro y subtítulo con la palabra en caja amarilla.
- Voz: Orus en AI Studio web (modelo 2.5), ×1,20. Avatar: HeyGen web, Avatar 6 Estándar 720p (confirmado por Santiago el 14/12).
- Carpeta: `~/Desktop/Memoria Activa/`.

## Regla para ofertas de salud
- Si el presentador del original es un profesional real, no se usa su cara ni una versión retocada, y el nuestro no se presenta como médico.

## Preguntas abiertas
- ¿Se nota el cambio de voz en el cierre?

## Relacionado
[[vsl-reglas-de-armado]] · [[guiones-y-anuncios]]

## Fuentes
- [Guion](../OUTPUTS/2026-12-14-vsl-memoria-activa-AR.md) · [Plan de edición](../OUTPUTS/2026-12-14-vsl-memoria-activa-plan-edicion.md)
