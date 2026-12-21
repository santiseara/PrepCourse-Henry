# Vidas Pasadas en noruego (Ditt tidligere liv)

> La oferta de [[vidas-pasadas]] clonada a **noruego bokmål («du»), 179 kr en el quiz y US$ 17,90 en Impul**. Mismo molde que [[vidas-pasadas-sk]]. Palabra clave: **DITT TIDLIGERE LIV**. Pedido el 21/12/2026 («mismos videos, mismo funnel, mismo precio que en las demás»).

## Ideas clave
- **Precio:** US$ 17,90 en Impul; quiz y VSL **179 kr**. Stack tachado 3 660 kr (2 690 + 290 + 390 + 290). Pospagos US$ 59,90 / 39,90 / 20,90 / 59,90; downsells 35,90 / 23,90 / 14,90 / 29,90.
- **Personajes:** Elías Varela = **Elias Vardal**; maestro = **Mester Salim**. Ejemplos del VSL: Solveig fra Hamar y Vigdis fra Molde.
- **Palabras fijas:** «Testen av tidligere liv», «Ritualet for karmisk oppgjør», «Kartet over dine tidligere liv», la deuda «gjeld», el cobrador «innkrever», regalos «Gave 1-3». Botón de Meta: «Finn ut mer».
- **Voces:** Gemini en AI Studio web. **3.8 Flash Lite TTS** (Orus / Leda) mientras duró; el «Quota limit reached» a veces deja seguir a los minutos, pero tiene **límite diario real**. Siguió **2.5 Flash Preview TTS** (acento 10/10 en la muestra juzgada), lento y con riesgo de silencios largos: un bloque del audio nocturno salió de 655 s casi mudo y repetido volvió a salir cortado. Se arregló en tramos cortos, **un solo párrafo** y sin pedir «long pauses» en el estilo (las pausas las pone `regalo1.py`). Medir siempre duración y silencios. El 3.1 web cortaba a los 11 s y el 2.5 Pro no tiene cuota gratis.
- **Bajar de HeyGen sin ruido:** pedir el link con el conector (`get_video`) y bajarlo por consola; la página del video se reproduce sola con sonido.
- **Drive por conector:** las fotos van con `disableConversionToGoogleType: true`; si no, las convierte en Google Docs. Los videos, por la web de Drive.
- **Copiar la tienda:** al elegir la tienda de origen la moneda vuelve a pesos; ponerla en USD **después** de elegirla. Redondea los precios: corregir los 8.
- **PDF de la tienda:** después de reemplazar, bajar y comparar el tamaño. El de un upsell falló con «Failed to fetch» y seguía el del idioma viejo.

## Archivos (raíz `~/Desktop/Vidas Pasadas/noruego/`)
- `landing/PEGAR-EN-IMPULTIENDA.txt`: `python3 OUTPUTS/scripts-quiz/vidas-pasadas/build_idioma.py no <iframe.txt|-> <segundos>`.
- Guiones: `OUTPUTS/2026-12-21-ads-vidas-pasadas-NO.md`, `OUTPUTS/2026-12-21-guion-vsl-vidas-pasadas-NO.md`, `OUTPUTS/2026-12-21-descripcion-ads-vidas-pasadas-NO.md`.
- `producto/`: ebooks y tapas (`OUTPUTS/scripts-quiz/vidas-pasadas/ebooks-no/`); `producto/pospagos/` (`OUTPUTS/scripts-vsl/pp_vp_{tapas,pdfs}_no.py`).
- `anuncios/`: `.taller/ads/montar_no.py N` y `fotos_no.py`. VSL: `.taller/vsl/plan/`.

## Estado (21/12/2026)
- ✅ Tienda `ditt-tidligere-liv.impultienda.ar` «🇳🇴 (VP) Ditt tidligere liv» (copiada de la eslovaca, USD): quiz, 8 productos con PDF y tapa, 8 páginas TSL y gracias. Embudo **Activo**, recorrido en la demo por la rama de rechazo con los 8 precios correctos.
- ✅ 10 ads (6 videos + 4 fotos) en Drive *Test de vida pasada / ADS NORUEGA* y en `anuncios/`.
- ✅ **VSL `vsl/VSL-DITT-TIDLIGERE-LIV.mp4`** (13:31, 145 MB), avatar en Avatar IV 720p. Control final: labios 0 cuadros en 15 puntos, voz 0 ms, subtítulos 11/16 (los 5 «falsos» son del transcriptor o del borde de la muestra). La oferta («Under denne videoen er det en knapp») arranca a los **702,9 s**.
- ✅ Gave 1 en audio noruego (11:30) enlazado en la tienda. Impul rechazó el MP4 de 10,2 MB («Failed to fetch») y aceptó el de 6,8 MB (audio a 64 kbps).
- ✅ Embed de Panda (`05301892…`) pegado y probado en vivo el 21/12: la oferta sigue tapada a los 702 s y se abre a los 703. El audio de Panda coincide con el VSL local.
- Falta (de Santiago): cobro, pixel y dominio.
- **A decidir:** el checkout de Impul dice «Garantía 7 días» y el quiz y el VSL prometen 30. Pasa igual en las otras versiones.

## Preguntas abiertas
- El acento se puntuó sólo en dos voces (10/10 en el primer tramo del VSL y en el anuncio 2). El resto se controló contra el guion, no por acento.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-sk]] · [[vidas-pasadas-bg]] · [[quizzes-reglas-de-armado]]

## Fuentes
- Pedido de Santiago en el chat del 21/12/2026.
