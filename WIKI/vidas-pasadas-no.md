# Vidas Pasadas en noruego (Ditt tidligere liv)

> La oferta de [[vidas-pasadas]] clonada a **noruego bokmål («du»), 179 kr en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-sk]]. Palabra clave: **DITT TIDLIGERE LIV**. Pedido el 21/12/2026 («mismos videos, mismo funnel, mismo precio que en las demás»).

## Ideas clave
- **Precio:** US$ 17,90 en Impul; quiz y VSL **179 kr**. Stack tachado 3 660 kr (2 690 + 290 + 390 + 290). Pospagos US$ 59,90 / 39,90 / 20,90 / 59,90; downsells 35,90 / 23,90 / 14,90 / 29,90.
- **Personajes:** Elías Varela = **Elias Vardal**; maestro = **Mester Salim**. Ejemplos del VSL: Solveig fra Hamar y Vigdis fra Molde.
- **Palabras fijas:** «Testen av tidligere liv», «Ritualet for karmisk oppgjør», «Kartet over dine tidligere liv», la deuda «gjeld», el cobrador «innkrever», regalos «Gave 1-3». Botón de Meta: «Finn ut mer».
- **Voces:** Gemini **3.8 Flash Lite TTS** (Orus, 10/10 de acento según el juez). El «Quota limit reached» de ese modelo es **por ritmo**: cada 3-4 pedidos corta y a los ~2 minutos vuelve. No hay que cambiar de modelo, sólo esperar. El 3.1 web cortaba el audio a los 11 s («audio stream could not be completed»).
- **Copiar la tienda:** al elegir la tienda de origen la moneda vuelve a pesos; ponerla en USD **después** de elegirla. Redondea los precios: corregir los 8.
- **PDF de la tienda:** después de reemplazar, bajar y comparar el tamaño. El de un upsell falló con «Failed to fetch» y seguía el del idioma viejo.

## Archivos (raíz `~/Desktop/Vidas Pasadas/noruego/`)
- `landing/PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py no <iframe.txt|-> <segundos>`.
- Guiones: `OUTPUTS/2026-12-21-ads-vidas-pasadas-NO.md`, `OUTPUTS/2026-12-21-guion-vsl-vidas-pasadas-NO.md`, `OUTPUTS/2026-12-21-descripcion-ads-vidas-pasadas-NO.md`.
- `producto/`: ebooks y tapas (`OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-no/`); `producto/pospagos/` (`OUTPUTS/scripts-vsl/pp_vp_{tapas,pdfs}_no.py`).
- `anuncios/`: `.taller/ads/montar_no.py N` y `fotos_no.py`. VSL: `.taller/vsl/plan/`.

## Estado (21/12/2026)
- ✅ Tienda `ditt-tidligere-liv.impultienda.ar` «🇳🇴 (VP) Ditt tidligere liv» (copiada de la eslovaca, USD): quiz, 8 productos con PDF y tapa, 8 páginas TSL y gracias. Embudo **Activo**, recorrido en la demo por la rama de rechazo con los 8 precios correctos.
- ✅ 4 fotos VP-NO-07 a 10.
- ⏳ Voces, 6 videos, audio del Gave 1 (en la tienda sigue el link eslovaco hasta subirlo), VSL.
- Falta (de Santiago): VSL en Panda (pasar el embed), cobro, pixel y dominio.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-sk]] · [[vidas-pasadas-bg]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 21/12/2026.
