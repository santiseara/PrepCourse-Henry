# The Jericho Protocol (inglés, US$ 19,90)

> Versión en inglés del Protocolo Jericó (hongo de uñas, VSL). Palabra clave: **JERICHO**. Pedido el 25/12/2026.

## Ideas clave
- Narrador: Walter Hayes, sin título médico. No se hace un médico inventado, ni testimonios inventados, ni promesa de cura.
- En lugar de los testimonios va «What to look for, lap by lap».
- El original dice que la uña es grasa y deja pasar el aceite: es falso, se cambió por ablandar, limar y aplicar por el borde.

## Estado (26/12/2026): armado, falta lo de Santiago
- Carpeta: `~/Desktop/jericho-protocol-en/` (vsl, anuncios, landing, producto; `.taller/` = scripts).
- **VSL** EN, 28:10, 720p: `vsl/jericho-protocol-vsl-EN.mp4`. Desde el 26/12 Walter **habla a cámara** en los mismos 6 momentos en que habla el doctor en el original (`.taller/final2.py`). La oferta (botón) aparece en el segundo **1357** (22:37).
- **7 anuncios** JP01-JP07, copiados de los originales de Santiago (esmalte, Listerine, bíblico, pasta dental, bicarbonato, mientras dormís, vinagre + Julia), todos de menos de 4:30. Mismos hooks, cuerpos y CTA recortados; mismas tomas con subtítulos y carteles en inglés; avatares nuevos en HeyGen. Guiones EN + ES: `OUTPUTS/2026-12-26-guiones-anuncios-jericho-7-EN.md`. Los 10 anteriores fueron rechazados.
- **JP08-JP10** completan la tanda (pedido de Santiago, 26/12): voz en off ya hecha, elegidos por parecido con los originales: 3 errores, la muralla, la abuela que esconde los pies. Los otros 7 quedaron en `anuncios-viejos/`.
- Los 10 están en Drive «Ebook The Jericho Protocol (INGLES) / Videos terminados» y en `anuncios/` a calidad completa.
- **Avatares** (HeyGen, cuenta de ebooks): JER Walter (vertical), JER Walter VSL (horizontal), JER Whiteboard, JER Scarf, JER Patio, JER Car. Voces de AI Studio: Orus, Charon, Gacrux, Vindemiatrix y Despina.
- **Originales** (26 activos, página Dr Fausto) bajados en `.taller/fausto/` con transcripción en `txt/`. De 3:41 a 7:50, con avatares que hablan a cámara e imágenes intercaladas. Se ven con `OUTPUTS/scripts-vsl/biblioteca_cdp.py` (sin sesión); con la sesión de Facebook de su Chrome sale «No hay ningún anuncio».
- **Tienda** `the-jericho-protocol` (US$ 19,90 + 3 regalos) con landing y checkout propio: https://the-jericho-protocol.impultienda.ar
- **Embudo** activo: UP 59,90 / 39,90 / 20,90 / 59,90 y DS 35,90 / 23,90 / 14,90 / 29,90. Recorrido en demo por la rama de rechazo: 8 pantallas y precios bien. Rebaja directa, sin ruleta ni precio inflado tachado.
- **Checkout** (26/12) con el mismo diseño que el argentino (`protocolojerico…/checkout/opcion-1`): plantilla Kiwi, fondo `#f4f7f5`, botón y precio `#16a34a`, sólo email, sellos y garantía de 30 días. Abajo del checkout va un bloque HTML propio: `~/Desktop/jericho-protocol-en/.taller/checkout/abajo.html` (viñetas, 3 pasos, preguntas, garantía, sello redondo y cartel del 10 %).
- **26/12, corrección de Santiago:** el checkout no lleva mail de soporte («A question before you pay?»), aunque el argentino lo tenga.
- **Cartel del 10 %:** aparece a los 120 s con el checkout a la vista, una vez por sesión, y aplica el cupón `JERICHO10` (US$ 17,91). No sale en los pospagos (`?p=`), ni si ya hay cupón, ni mientras se escribe la tarjeta. El tiempo es `ESPERA` en el bloque.
- **App** de entrega (rehecha 27/12/2026): https://the-jericho-protocol-app.impultienda.ar/ , sin login, es el «Link de descarga externa» del principal. Fuentes en `.taller/app2/` y copia en `OUTPUTS/scripts-quiz/jericho-app/`. Para cambiarla: editar `guias.py` / `dias.py` / `app.js` → `python3 app2/build.py` → pegar `app2/app.html` en `/dashboard/the-jericho-protocol-app/miembros/landing`. Pruebas: `test.py <url> pag390|pag320|flujo|fotos|reloj`.
  - Trae: control de seguridad, quiz de 7 señales, elección de uñas, lista de los 49 días con versículo y consejo, muro de 49 ladrillos, ritual guiado con temporizadores, 12 guías (67 páginas), 12 baños naturales, «When it bothers you» (molestias), Exodus y compras con casillas, 9 videos de Walter cortados del VSL, diario de fotos con comparador, informe, recordatorio en el calendario, copia de seguridad, 39 respuestas con buscador, los 3 regalos y los 4 pospagos.
  - **El plan cambia según lo que marcan en salud (27/12, «lo más seguro, nada raro»).** Si marcan varias, se suman todas las restricciones. Diabetes o circulación/pies dormidos → *Basic Care*: mirar, lavado de 2 min, secar, calzado (sin baños, lima, alicate ni aceites). Dolor/pus o mancha → no arranca hasta que confirme que se lo vieron; después sin lima. Defensas bajas/psoriasis → sin lima. Embarazo, medicación o alergia → sin té ni aderezo. Todo el que marca algo: agua sola y aceite de oliva solo. Las guías, los videos y la ayuda llevan un aviso arriba. Prueba: `test.py <url> riesgo0..riesgo3` (256 combinaciones).
  - Fotos y videos en Diseño → Recursos de `the-jericho-protocol` (prefijo `jer-`). **No borrarlos: la app los usa.**
  - La app vieja quedó en `.taller/app/app.html`.
- Landing con el embed del VSL nuevo (Panda `566b8aba-c12c-424d-8444-94b1db5a137d`, 26/12). Botón en el segundo 1357 probado con mensajes simulados del player: oculto en 1356, visible en 1357. Falta (de él): cobro, pixel y dominio; sin probar una compra real.

## Aprendizajes
- **27/12, pedido de Santiago:** el producto es natural y básico (baños de pies, secado, lima, aceite, limpieza del calzado). No se ofrece ni nombra ningún medicamento, ni cuidados médicos. La Guía de Seguridad queda porque el VSL la promete. Y tiene que entregar **todo** lo que prometen el VSL, los anuncios y el checkout, para no recibir reclamos.
- **Lecciones en video gratis:** cortar tramos del VSL propio con los tiempos de `voz2/*.json` (640×360, hasta 3,7 MB) y subirlos a Recursos de a uno: dos de 3,7 MB juntos cortaron la conexión.
- **26/12, corrección de Santiago:** si en el original el presentador habla a cámara, en la copia también tiene que hablar (avatar de HeyGen), en el VSL y en los anuncios. Si es hombre, va hombre. No alcanza con planos mudos y voz en off.
- **Copiar un anuncio propio a otro idioma:** detectar las tomas del original, marcar cuáles son del presentador (se reemplazan por el avatar nuevo) y cuáles son imagen (se conservan). El subtítulo viejo se tapa rellenando la franja con lo de arriba y abajo, sin manchas de color. Script: `.taller/ads2/ad.py`.
- **Control de anuncios copiados:** además de la hoja general, mirar el **primer cuadro de cada toma** (`.taller/ads2/ini.py`): ahí asoman restos de la toma anterior (el doctor original) y carteles viejos que en una hoja cada 2,6 s no se ven.
- **Drive web:** `file_upload` corta con archivos de más de ~9,2 MB; comprimir a 9 MB. Cada «Subir archivo» acepta una sola carga: abrir un selector por video.
- **HeyGen:** juntar varios bloques de voz en un solo audio de 2 a 3 minutos y medio = menos renders. El desfase es siempre 0,80 s, sin deriva. El motor vuelve a Pro en cada video: verificar «Avatar 6 · Estándar» antes de generar.
- **26/12, corrección de Santiago:** si pide copiar sus anuncios y la Biblioteca no los muestra, frenar y decirlo en el momento; probar enseguida el raspador sin sesión. Nunca inventar otros y avisar al final.
- Reusar un VSL argentino en otro país: revisar **cada plano al inicio, medio y final** buscando banderas, mate, Obelisco y carteles. En hojas chicas se escapan: el 26/12 aparecieron 31 planos con eso después de dar el VSL por revisado. Se resuelven recortando o cambiando el plano.
- Los carteles verdes duran menos de 1 s al empezar el plano: correr el inicio.
- Al copiar una tienda: el precio pasa a pesos y se redondea, y «Nombre en el checkout» (Configuración → General) queda con el de la tienda vieja.
- `~/.local/bin/ffprobe` sólo imprime la duración: para ver pistas, `ffmpeg -i`.

- **Saber qué versión de un VSL está en Panda sin reproducirlo:** comparar el peso de cada tramo (`EXT-X-BYTERANGE` de `360p/video.m3u8`) contra la versión anterior; sólo difieren los tramos editados.
- **Oferta de salida nativa de Impul:** no deja elegir el momento. Para un cartel con tiempo fijo: cupón en Marketing → Cupones + bloque HTML que lleva a `/checkout?cupon=CODIGO`. Con Whop el cupón por link se aplica igual, aunque el panel diga que el campo no aparece.
- Con la plantilla Kiwi, cada pospago ya trae su cabecera nativa con el precio real: el bloque `ra-up` queda cargado pero oculto desde el bloque de abajo, para que no salga dos veces.

## Relacionado
[[vsl-reglas-de-armado]] · [[embudo-vsl-post-pago]] · [[vidas-pasadas-en-hu]]
