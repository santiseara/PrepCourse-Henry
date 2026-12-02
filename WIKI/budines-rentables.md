# Budines Rentables

> Oferta low ticket argentina de budines sin TACC para vender desde casa, clonada de **Budines Que Venden** (page_id 1012628035277020). Arrancada el 2/12/2026. Estado al día: [[../OUTPUTS/2026-12-02-estado-budines-rentables]] — palabra clave para retomar: **BUDINES**.

## Ideas clave
- **El ángulo es el nicho sin competencia:** el budín sin harina de trigo se cobra al doble y casi nadie lo hace. Probado por el ganador con seis creativos.
- **El reparto del ganador es PLANO:** 117 anuncios activos, 6 creativos únicos, de 16 a 24 duplicados cada uno (14 %-21 %). No hay creativo dominante. "Los que más duplicados tienen" son los dos del avatar cocinera (24 y 23), y son los que se clonaron en los guiones 1 y 2.
- **4 de 6 de sus creativos son avatar de IA** (65 de 117 duplicados, 56 %) y uno solo es voz en off pura (15 %) — y es justo el del gancho más potente, el de plata concreta. Santiago pidió la tanda al revés: 4 de voz en off y 2 de IA.
- **Ellos capturan, no venden:** los 117 anuncios van a `api.whatsapp.com` con la guía "100 % gratis" de imán. **Nosotros vamos a checkout**, así que el CTA se reescribe (link abajo, descarga al instante, baratísimo) y la confianza para pagar online hay que resolverla de frente.
- **Su punto flojo es el dolor:** en ~120 anuncios no hay una sola línea que toque el bolsillo del espectador salvo "con lo que gano en esta tanda pago la luz y el gas". El dolor que describen es el del celíaco, no el de la señora que mira. Ahí se gana.
- **Cero testimonios** en los 117. Terreno libre.
- **Error suyo que no se clona:** el copy escrito es idéntico en los 117 y habla de "barritas saludables" mientras el video muestra budines.

## Entregables y oferta
- Recetario + manual de ventas + guía de empaques (los mismos tres que el ganador, confirmado por Santiago el 2/12).
- Destino: checkout / landing de pago. Sin precio en los guiones.

## Las cifras, verificadas en Mercado Libre el 2/12/2026
- Premezcla sin TACC 1 kg: **$7.100 a $8.400** (Santa María, Nutrizio, Dimax, Glutal).
- Budín sin TACC industrial de 200-250 g: **$5.690 a $8.600** (Smams, Schär, Angiola).
- En los guiones se citan **por debajo** del mercado, para que el que verifica encuentre más y no menos: "un kilo de premezcla sale ocho mil y te da cuatro budines" y "doscientos gramos, arriba de seis mil pesos". Las dos se comprueban en treinta segundos, y el "frená el video y fijate" es parte del gancho ([[guiones-y-anuncios]], regla del 27/11).

## Formato visual a clonar
9:16, 48-55 s, ritmo lento y voz cálida (público grande). Banner arriba que se apaga a los 12 s, subtítulos quemados en mayúsculas con la palabra que suena en amarillo sin caja, y el **descargo de IA** abajo en letra chica, que ellos mismos ponen.

## Producción
- Voz: **«voz roma»** por HeyGen ([[como-trabajar-con-santiago]], regla del 1/12). De las **dos** «voz roma» guardadas en la cuenta, la buena es `31e9525dfbba4b559f24ad341df1bca5`, elegida midiendo cuál pega con la V6 validada (coseno 0,9752 contra 0,9436); son el mismo clon subido dos veces. Generadas por el MCP a **speed 0,90**, porque a 1,00 salían a 193-206 ppm y rompían el ritmo lento del formato.
- Visual de los 4 de voz en off: el pool arrancó con 142 clips de `@ladelkilodeharina`, `@gleve_bakery` y `@mar_singluten`, pero el filtro denso dejó **32 útiles y 30 eran de un solo perfil**, así que se amplió con 119 clips de 80 perfiles nuevos sacados de cinco tags con `tiktok_cdp.py` ([[como-trabajar-con-santiago]], reglas del 2/12). El pool 2 rindió mucho mejor que el 1: **31 limpios de 119 y de 26 perfiles**, contra 16 de 142.
- Del pool unificado se sacaron **7 clips que no mostraban nada que ver** (una paella, una iglesia, una cabaña, el mar, una calle, una mesada vacía y uno con bandas blancas): habían pasado el filtro, que valida higiene y no pertinencia ([[como-trabajar-con-santiago]], regla del 2/12 ter). Quedaron **38 clips de 23 perfiles**, con `@gleve_bakery` capeado en 12 por el tope por perfil de `mk_vent_br.py`.
- **Ritmo (corregido el 2/12 a la tarde, a pedido de Santiago):** los seis van ~12 % más rápido que el formato de ellos. Los de avatar a `vel` 1,12 con **9 encuadres + 3 tramos de b-roll** cada uno en vez de plano fijo; los de voz en off con la voz a 188 ppm (era 168) y cortes de 2,15 s (eran 2,6). Quedaron en **42-48 s**, por debajo de la ventana de 47-51 s que corren ellos ([[como-trabajar-con-santiago]], regla del 2/12 quater).
- Montaje final de los 6: **banner sólo en V2** (sus dos creativos top se diferencian justo en eso: `1748571343118116` va sin rótulo y `1139111701900431` con rótulo rojo), subtítulos en mayúscula con la palabra en amarillo, 3 chips por video y el descargo de IA abajo.
- Los 2 de avatar: **Avatar 6 Turbo** (el barato de HeyGen hoy; "Avatar IV" ya no existe en el MCP), 1080p, 9:16, con la cocinera `BUDINES cocinera AR` generada gratis con Nano Banana y la «voz roma» por `engine_type: heygen_voice` **sin locale** (locale vacío = acento original = el argentino del clon).
- ApiMart queda sin usar: Santiago pidió no mezclar las dos herramientas.

## Preguntas abiertas
- ~~Qué avatar usar para los 2 de IA~~ **resuelto el 2/12**: no había ninguna cocinera entre sus avatares (las tres mujeres eran una maestra, una abuela asiática en un plano de a dos y una doctora), así que se generó una. Santiago eligió **una sola cocinera de ~45 para los dos videos**, que es lo que hace el ganador: sus dos creativos más duplicados son la misma mujer y lo único que cambia es el rótulo rojo.
- Si la landing propia va a repetir su estructura (oportunidad → prueba → objeciones → oferta) o arrancar por el dolor, que es donde ellos no están.

## Relacionado
[[guiones-y-anuncios]] · [[como-trabajar-con-santiago]] · [[barras-premium]] · [[caza-de-ofertas]] · [[estilo-de-video-ia]]

## Fuentes
- https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&is_targeted_country=false&media_type=all&search_type=page&sort_data[mode]=total_impressions&sort_data[direction]=desc&view_all_page_id=1012628035277020
- /Users/santiagoseara/Downloads/ANALISIS-DE-LOS-ANUNCIOS.md (análisis previo de sus 6 creativos)
- OUTPUTS/2026-12-02-guiones-budines-rentables-tanda1.md
- OUTPUTS/2026-12-02-estado-budines-rentables.md
