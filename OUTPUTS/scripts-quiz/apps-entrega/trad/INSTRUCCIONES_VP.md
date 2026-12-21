# Traducción de la app de Vidas Pasadas

Fuente: `~/Desktop/apps-entrega/trad/fuente_vp_es.json` (castellano rioplatense, voseo).
Es el texto de una app de entrega para clientes que compraron el «Ritual de Saldo Kármico + Mapa de las Vidas Pasadas» de Elías (numerólogo; en cada país tiene nombre local).

Reglas:
1. Devolvé EXACTAMENTE la misma estructura JSON (mismas claves, mismo orden, misma cantidad de items). Traducí solo los valores de texto.
2. En los "h" hay HTML: conservá todas las etiquetas, clases y atributos tal cual. Traducí solo el texto visible.
3. Nunca escribas `{{` ni `}}`. Conservá `{n}`, `{a}`, `{b}` y `<b>…</b>` tal cual.
4. Registro: el mismo trato que usa el PDF principal de la tienda (`principal.txt`), casi siempre tuteo cálido. Nada de voseo. Que suene nativo.
5. Usá los términos exactos del PDF de esa tienda: nombre del producto y del Mapa, nombre del experto (Elías → el nombre local que figure en el PDF), «número kármico», «registro», nombres de los regalos («El Alivio de la Primera Noche», «Mapa de los Vínculos Kármicos», «Calendario de tus Días de Mayor Fuerza»), «don Salim» con su forma local, etc. Si el PDF usa otra palabra, seguí el PDF.
6. `L.hello` = «Hola, soy <nombre local del experto>». `L.shop_title` = «Tienda de <nombre>». `L.day_short` es una palabra corta en mayúsculas («PARTE»).
7. `L.listen` habla en femenino («acostada») en castellano: en el otro idioma usá una forma neutra si existe.
8. Guardá con Python (json.dump, ensure_ascii=False, indent=1) en la ruta de salida y verificá: carga como JSON, mismas claves y cantidad de items, y la misma secuencia de etiquetas HTML en cada "h" que la fuente.
