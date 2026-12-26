# The Jericho Protocol (inglés, US$ 19,90)

> Versión en inglés del Protocolo Jericó (hongo de uñas, VSL). Palabra clave: **JERICHO**. Pedido el 25/12/2026.

## Ideas clave
- Narrador: Walter Hayes, sin título médico. No se hace un médico inventado, ni testimonios inventados, ni promesa de cura.
- En lugar de los testimonios va «What to look for, lap by lap».
- El original dice que la uña es grasa y deja pasar el aceite: es falso, se cambió por ablandar, limar y aplicar por el borde.

## Estado (26/12/2026): armado, falta lo de Santiago
- Carpeta: `~/Desktop/jericho-protocol-en/` (vsl, anuncios, landing, producto; `.taller/` = scripts).
- **VSL** EN, 28:10, 720p: `vsl/jericho-protocol-vsl-EN.mp4`. La oferta (botón) aparece en el segundo **1357** (22:37).
- **10 anuncios** JP01-JP10, 10 formatos distintos, en Drive «Ebook The Jericho Protocol (INGLES) / Videos terminados». ⛔ RECHAZADOS por Santiago el 26/12: no son sus anuncios. Hay que rehacerlos sobre los originales.
- **Originales** (26 activos, página Dr Fausto) bajados en `.taller/fausto/` con transcripción en `txt/`. De 3:41 a 7:50, con avatares que hablan a cámara e imágenes intercaladas. Se ven con `OUTPUTS/scripts-vsl/biblioteca_cdp.py` (sin sesión); con la sesión de Facebook de su Chrome sale «No hay ningún anuncio».
- **Tienda** `the-jericho-protocol` (US$ 19,90 + 3 regalos) con landing y checkout propio: https://the-jericho-protocol.impultienda.ar
- **Embudo** activo: UP 59,90 / 39,90 / 20,90 / 59,90 y DS 35,90 / 23,90 / 14,90 / 29,90. Recorrido en demo por la rama de rechazo: 8 pantallas y precios bien. Rebaja directa, sin ruleta ni precio inflado tachado.
- **App** de entrega: área `the-jericho-protocol-app`.
- Falta (de él): subir el VSL a Panda y pasar el embed (la landing hoy dice «The video is on its way»), cobro, pixel, dominio.
- Al llegar el embed: `.taller/embed.txt` → `landing.py` → pegar `landing/index.html` en la tienda.

## Aprendizajes
- **26/12, corrección de Santiago:** si pide copiar sus anuncios y la Biblioteca no los muestra, frenar y decirlo en el momento; probar enseguida el raspador sin sesión. Nunca inventar otros y avisar al final.
- Reusar un VSL argentino en otro país: revisar **cada plano al inicio, medio y final** buscando banderas, mate, Obelisco y carteles. En hojas chicas se escapan: el 26/12 aparecieron 31 planos con eso después de dar el VSL por revisado. Se resuelven recortando o cambiando el plano.
- Los carteles verdes duran menos de 1 s al empezar el plano: correr el inicio.
- Al copiar una tienda: el precio pasa a pesos y se redondea, y «Nombre en el checkout» (Configuración → General) queda con el de la tienda vieja.
- `~/.local/bin/ffprobe` sólo imprime la duración: para ver pistas, `ffmpeg -i`.

## Relacionado
[[vsl-reglas-de-armado]] · [[embudo-vsl-post-pago]] · [[vidas-pasadas-en-hu]]
