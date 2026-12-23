# Vidas Pasadas en japonés

> La oferta de [[vidas-pasadas]] clonada al **japonés**. Mismo molde que [[vidas-pasadas-fi]]. Palabra clave: **VIDAS PASADAS JP**. Pedido el 23/12/2026.

## Decisiones de Santiago (23/12/2026)
- «Hacé el avatar igual pero asiático»: eligió la **opción 3** (`~/Desktop/Vidas Pasadas/japones/.taller/avatar/ELEGIDO.png`). Hecha con `gpt_image_2_6` usando la foto de Elías de referencia.
- **Labios:** HeyGen en la **cuenta de ebooks** (web), Avatar IV 720p si aparece. La de searasantiago58 está en 6 créditos hasta el 30/12.
- **Guion:** igual que en finlandés (deuda, cobrador, «única salida»), avisado del riesgo de abajo.

## Ojo con Japón
- **Ley de contratos de consumo, art. 4.3 n.º 8 (霊感商法):** si se asusta con un daño espiritual y se dice que comprar es indispensable para evitarlo, el comprador puede anular: 3 años desde que puede ratificar, 10 desde el contrato. Fuente: moj.go.jp/content/001400569.pdf.
- **特定商取引法:** la venta por internet pide mostrar nombre del vendedor, dirección, precio, pago, entrega y devoluciones. Falta que Santiago pase esos datos.
- Precio: US$ 17,90 ≈ ¥2.893 (cambio 161,64 del 23/12).

## Estado (23/12/2026)
- ✅ Tienda **`anata-no-zensei.impultienda.ar`** («🇯🇵 (VP) あなたの前世»): quiz a 2.880 ¥, Impul a US$ 17,90, 3 regalos y 4 pospagos.
- ✅ Embudo de 4 UP + 4 DS **activo**, recorrido en la demo. Precios: 59,90 / 39,90 / 20,90 / 59,90 y 35,90 / 23,90 / 14,90 / 29,90.
- ✅ Checkout igual al argentino: banner, botón «前世の地図を受け取る», sellos y cabecera por pospago. Los rótulos salen en el idioma del visitante.
- ✅ App `anata-no-zensei-app` (`ja`), puesta como link del producto principal.
- ✅ 10 ads VP-JP-01 a 10 (6 videos + 4 fotos) en Drive [ADS JAPON](https://drive.google.com/drive/folders/1fBfp1UemwS4E1VLJprGh4arz6OphIlcb) y en `anuncios/`.
- ✅ VSL `vsl/VSL-ANATA-NO-ZENSEI.mp4` (18:46, 205 MB, Avatar 6 Estándar 720p porque el IV no aparecía). Control: labios 0 cuadros en 18 puntos, voz 0 ms, subtítulos 13/16 (los otros 3 son cifras o nombres mal oídos). La oferta («この動画の下に、ボタンがあります») arranca a los **980 s**.
- ✅ Embed de Panda (`ebca041b…`, copia en `vsl/iframe-panda.txt`) pegado y probado en vivo el 23/12: la oferta sigue tapada a los 979 s y se abre a los 980. El audio de Panda coincide con el VSL local.
- ⏳ **De Santiago:** cobro, pixel, dominio; datos del vendedor para la 特定商取引法.
- Para cambiar el video: tocar sólo `vsl-template` y `SEGUNDOS_OFERTA` en Contenido y apretar «Guardar cambios»; la página pública puede tardar un rato en actualizarse. Se comprueba en Chrome: a `curl` lo bloquea Cloudflare.

## Palabras fijas
瀬川宗一 (数秘術師) · サリム老師 · 前世診断 · カルマ清算の儀式 · 前世の地図 · la deuda «借り», saldarla «清算» · botón de Meta «詳しくはこちら». Glosario completo: `OUTPUTS/scripts-quiz/vidas-pasadas/ads-jp-1223/GLOSARIO.txt`.

## Sin revisar / detalles
- Ningún japonés nativo leyó los textos ni escuchó las voces.
- Las TSL muestran «通常価格» al doble: si nunca se vendió a ese precio, puede ser publicidad engañosa.
- UP1 tiene una foto con mate (cap. 3) y UP2 dos páginas casi vacías (26 y 51). En VP-JP-05 se ven billetes de dólar.

## Lo aprendido
- **App en japonés:** el texto del PDF sale con radicales Kangxi y espacios entre ideogramas; `pack_vp.py` lo limpia (`limpia_ja`), rearma calendario, tabla de vínculos y nombres.
- **Cortes de renglón:** `word-break:auto-phrase` + `text-wrap:balance`, o BudouX, para no dejar una letra sola.
- **Drive web:** el tope de 10 MB vale para todo el `browser_batch` junto: videos de ~9,5 MB, un `file_upload` suelto por archivo, y después un solo `drop`.
- **Checkout de un pospago:** el parámetro es `?p=<id>`.

## Relacionado
[[vidas-pasadas]] · [[vidas-pasadas-fi]] · [[vidas-pasadas-vsl]]
