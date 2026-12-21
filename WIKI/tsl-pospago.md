# TSL de pospago (estructura ganadora)

> Desde el 12/12/2026 los pospagos (upsells) se hacen como **TSL**: página de texto, **sin VSL**, con el precio sólo abajo de todo, en la línea legal. Molde original: `OUTPUTS/moldes/tsl-pospago-ejemplo.html` (fuente: Santiago, `upsell-ejemplo.html`, 12/12/2026).

## Ideas clave
- **Sin video.** Todo el argumento va en texto corto. El VSL de los pospagos se reemplaza.
- **El precio NO va en el botón ni arriba.** Aparece una sola vez, en la línea legal chiquita del final: *«Precio: {price}. Pago único. Al tocar el botón aceptás…»*.
- **Dos botones «Sí»** iguales (a mitad de página y en el cierre), grandes, con el nombre del producto y sin precio. **Un solo «No, gracias»**, chico y subrayado, abajo de todo, pero siempre visible.
- Todo se siente como **la continuación de la compra**, no como otra venta: «guardando tu…», «falta una sola cosa».

## Estructura (en orden)
1. **Pantalla de carga** (1,7 s): ruedita + «Guardando tu retrato…». Conecta con lo que acaba de pagar.
2. **Relato**: 3 líneas cortas que aparecen una por una (≈0,65 s entre cada una). Línea 1: lo que ya tiene. Línea 2: «Pero falta una sola cosa». Línea 3: qué es, con la palabra clave resaltada.
3. **Titular**: flechita ↓, eyebrow naranja/dorado «Esperá · todavía no cierres», H1 *«Si te llevás algo más, que sea esto.»* y una bajada de una línea.
4. **Tarjeta bloqueada**: ícono + nombre del producto, una **línea de tiempo de 3 puntos** (hoy → el momento clave → el resultado) y 2-3 **datos clave borrosos** (`filter: blur(5px)`) + «🔒 Se desbloquea al agregarlo». Debajo, un **texto que se escribe solo** (3 frases que se tipean y se borran, la última «Solo falta agregarlo.»).
5. **Argumento**: 2 párrafos. Qué pasa si no lo tiene, y por qué va aparte (en negrita).
6. **Primer botón «Sí»**.
7. **Qué incluye**: tarjeta con 3-4 ítems (título + una línea) y un remate gris.
8. **Cita** en recuadro: dos frases que contrastan (hacerlo bien una vez vs. improvisar siempre).
9. **Cierre**: *«Si te quedás con una sola cosa extra, que sea <resaltado>…</resaltado>»* + **segundo botón «Sí»**.
10. **P. D.**: con borde de color a la izquierda: se suma en el mismo acceso, sin volver a poner la tarjeta (y la urgencia, si la hay).
11. **Legal con el precio** + **«No, gracias»**.

## Detalles / notas
- Los elementos aparecen con *fade* al hacer scroll (IntersectionObserver). Los botones se ven siempre.
- **En Impultienda** no hace falta el bloque oculto de hilvapay del molde: cualquier elemento con `data-pp-accept` cobra y `data-pp-decline` rechaza. Tokens: `{price}`, `{compare}`, `{product-title}`, `{product-image}`. Las páginas van como fragmento (sin `<html>`), con el CSS dentro de un `#id` propio para no pisar el de Impul.
- Los downsells siguen con su ruleta (decisión de Santiago, 12/12/2026, Retrato AR).
- Aplicado primero en **Retrato del Amor AR** (12/12/2026): generador `OUTPUTS/scripts-vsl/tsl_retrato_ar.py`.
- **12/12/2026 — pasado a todas las tiendas** con los mismos productos que ya tenían: Vidas Pasadas AR, LATAM y FR; Retrato EN, HU y FR; Emergency EN (27 upsells). Textos en `OUTPUTS/scripts-vsl/tsl_textos.py`, armado en `tsl_pospagos_todas.py` → `tsl_todas/<tienda>/UPn.html`. Tres paletas: *bordo* (Retrato), *claro* (Vidas Pasadas y Retrato EN/HU, Urbanist) y *teal* (Emergency, Poppins).
- **Precio tachado**: sale del VSL viejo, escrito a mano en la línea legal. Ojo con la moneda: en LATAM los VSL tenían pesos ($47.980) pero la tienda cobra en US$, así que se corrigió al doble del precio en dólares. Revisar siempre que el tachado esté en la misma moneda que `{price}`.

## Precios fijos de pospagos internacionales (regla, 16/12/2026)
- **Santiago:** todas las tiendas internacionales (todas menos las dos argentinas) van con **4 upsells** y estos precios, **siempre en US$** («por más que sea una tienda con otra moneda, porque después al cliente se le convierte automáticamente»):

  | N.º | Upsell | Tachado | Downsell | `$ Off` en Impul | La ruleta canta |
  |---|---|---|---|---|---|
  | 1 | 59,90 | 119,80 | 35,90 | 24 | 40 % |
  | 2 | 39,90 | 79,80 | 23,90 | 16 | 40 % |
  | 3 | 20,90 | 41,80 | 14,90 | 6 | 28 % |
  | 4 | 59,90 | 119,80 | 29,90 | 30 | 50 % |

- El tachado es el doble del precio (criterio de siempre; la tabla de Santiago no lo trae) y va escrito a mano en la línea legal de cada UP.
- El número va por **posición en el embudo** (UpSell 1-4), no por producto.
- La ruleta se cambia en 3 lugares: gajo de `WIN`, `GANA` y `MAX` (el mayor gajo).
- **Aplicado el 16/12** en 12 tiendas, releído y OK: VP PL, NL, HU y FR; Retrato EN, HU, FR, IT, PL y NL; Emergency EN y Médecine FR.
- **4.º upsell nuevo** en Retrato FR, IT, PL y NL: *El Corte de Linaje* (como en EN y HU). Textos y armador: `OUTPUTS/scripts-vsl/up4_retrato_1612.js` (arma UP4/DS4 sobre UP3/DS3 en vivo, y saca «es la última pantalla» del UP3).
- **Sin embudo:** Psoas Release, Akai Ito y CertiObra LATAM. Decisión de Santiago (16/12): **se quedan sin upsells**. El precio principal de Médecine FR tampoco se toca.
- **Agregar un 4.º upsell:** en el árbol, «Copiar de una oferta existente» → UpSell 3 (la copia queda en vivo al instante: cambiarle producto y HTML enseguida); después DownSell 3 en la rama de rechazo, `$ Off` 30, y DS3 → UP4 en las dos ramas. Cada conexión se guarda sola y recarga el árbol.
- La cola de ebooks de Impul puede marcar 2 h; el producto se crea primero y la oferta recién con el PDF «Listo».
- 🐞 **Precio por código:** el campo de Impul es `type=number`: por JavaScript va con **punto** (59.90); con coma queda vacío y se guarda sin precio. A mano, con coma.
- 🐞 **Tiendas holandesas** (`vorige-levens`, `liefdesportret`): los downsells no estaban conectados al upsell siguiente. Conectados el 16/12. Al duplicar una tienda, contar los «↗ Salto a esta oferta»: 6 con 4 upsells, 4 con 3.

## Downsell: 50 % (regla del 12/12; desde el 16/12 sólo vale para las tiendas argentinas)
- **Registro 12/12/2026, Santiago:** «El downsell siempre tiene que ser de 50 % de descuento. Nada más, no le pongas más.»
- En Impul: oferta → **Descuento** → `% Off` = **50** (nunca `$ Off`). Y la ruleta del HTML tiene que caer en 50: `GANA = 50` y el gajo de `WIN` dice «50 %». Si el gajo decía 52/53/55/47, se cambia el número del gajo, no el resto de la rueda.
- Corregidos ese día: Retrato FR (DS $15/$11/$7 Off → 50 %, ruedas 52 y 47 → 50) y Emergency (DS $19/$54/$15/$9 Off → 50 %, ruedas 55, 53 y 47 → 50). Las otras 5 tiendas ya estaban en 50 %.

## Polonia y lecciones del 15/12
- **Polonia (15/12/2026):** `poprzednie-wcielenie` (4+4) y `portret-milosci` (3+3). Textos en `OUTPUTS/scripts-vsl/tsl_textos_pl.py`, armado con `tsl_pl.py` (Python: en esta Mac no hay node).
- **Página de gracias:** sale en castellano por defecto, pero título, mensaje y botón se editan en el embudo → «Página de Agradecimiento» (en las dos polacas ya están traducidos). El resumen y el aviso los pone Impul.
- **Subir PDFs a Impul:** menos de 10 MB por tanda y de a uno; a veces falla sin avisar, así que recargar y mirar que diga «Listo».

## Molde Hígado Sano (relevado el 20/12/2026) — para las 2 tiendas argentinas
Pedido de Santiago: *"esta misma estructura de tsl para las tiendas de retrato y vidas pasadas, pero solo las de argentina… los precios quiero que sean los mismos que tienen ellos, pero los productos son los mismos que ya tenemos"*. Recorrido entero rechazando (fuente: higado-sano.impultienda.ar/post-purchase, 20/12/2026).

| Paso | Qué es | Precio |
|---|---|---|
| UP1 | Asistente IA del experto, 90 días (el más caro) | **$ 193.999** |
| DS1 | **Tragamonedas** «tirá de la palanca» (5/10/15/25 % y JACKPOT 50 %) | $ 96.999,50 (50 %) |
| UP2 | Protocolo de 21 días (otro dolor) | **$ 74.999** |
| DS2 | **Ruleta** verde/roja (5–50 %) | $ 37.499,50 |
| UP3 | Método 3-30 (otro dolor) | **$ 74.999** |
| DS3 | **9 cajas de regalo**, «elegí una caja» | $ 37.499,50 |
| UP4 | «Última oferta · no vuelve», método 28 días | **$ 74.999** |
| DS4 | **Raspadita** dorada «raspá y ganá» | $ 37.499,50 |
| fin | Página de descarga con todos los productos | — |

**Estructura de cada UP (TSL largo):**
1. Barra fija arriba roja «PROCESANDO · ⚠ No cierres esta página · Estamos activando tu acceso» + barra de progreso que sube por paso (80 → 88 → 94 → 98 %).
2. Relato de 3 líneas: lo que ya tiene → «pero hay algo que no te dije en el video» → el dolor nuevo resaltado.
3. Eyebrow («ESPERÁ · NO CIERRES TODAVÍA», «UN MOMENTO · ANTES DE QUE SIGAS», «ÚLTIMA OFERTA · NO VUELVE») + H1 de dolor + bajada.
4. Tarjeta «SOLO EN ESTA PÁGINA» con nombre del producto + **botón «SÍ, QUIERO SUMAR…»** + línea legal **con el precio** («incluido el cobro de $ X (pago único)»).
5. Maqueta «TUS PRÓXIMOS N DÍAS» (semana/hábito 1-2-3 + 3 cosas que se desbloquean) con 🔒.
6. Relato largo (3 párrafos: el porqué, el mecanismo, «esto nunca lo vendí por separado»).
7. Fila de confianza: 🔒 Sin cargar la tarjeta de nuevo · 🛡️ 30 días de garantía · ⚡ Llega a tu mismo correo.
8. «Lo que se abre cuando tocás el botón»: 5-6 ítems «INCLUIDO · n · DIGITAL», cada uno con **Valor: $ X**, el último «Regalo sorpresa».
9. Ancla: «Una consulta / diez sesiones… cuestan $ X».
10. Cita del experto + resumen «Valor total $ X» → «HOY, SOLO ACÁ $ precio · PAGO ÚNICO · SIN SUSCRIPCIÓN» + «no se vende en la tienda».
11. «Imaginá dos escenas» ✅ si tocás / ❌ si cerrás.
12. Garantía de 30 días, frase de cierre, P. D. («tu compra ya es tuya de todos modos»), disclaimer y «No gracias, seguir sin esto» (el último: «No gracias, llevame a mi …»).
- Botón «Sí» repetido ~6 veces, cada uno con la línea legal y el precio. Hay barra fija abajo «Sumar / No, gracias».

**Estructura de cada DS (corto, juego):** «Pará un segundo / No quiero que el precio sea el motivo» → «si fue por el precio, dejame hacer una cosa» → recuadro con la consigna del juego → juego → cartel «¡PREMIO MAYOR! 50 %» + «Cobrar mi premio» → tarjeta «50 % OFF en X · solo en esta pantalla», **temporizador de 2:00**, tachado y precio, «Sí, lo quiero por $ X», ✓ 30 días de garantía ✓ Pago único ✓ Acceso inmediato, «No gracias, prefiero perder el premio». **Cada DS usa un juego distinto** (tragamonedas, ruleta, cajas, raspadita) y siempre cae en 50 %.
- **Decisiones de Santiago (20/12/2026):** ① el producto asistente pasa a **UP1** ($ 193.999) en las dos tiendas: VP AR «Elías, Todos los Días», Retrato AR «El Asistente Personal de Marta»; ② Retrato AR suma un **4.º upsell, El Corte de Linaje**, y queda 4 + 4; ③ downsells con **4 juegos distintos** (DS1 tragamonedas, DS2 ruleta, DS3 cajas, DS4 raspadita), todos al 50 % y con temporizador de 2:00. Las tiendas de los otros países no se tocan.
- ✅ **Aplicado y probado el 20/12/2026** (demo recorrida por la rama de rechazo hasta «¡Compra completa!» en las dos tiendas; ambos embudos quedan **Activos**):
  - **Vidas Pasadas AR** (`tu-vida-pasada`, funnel `0f6a193c…`): UP1 Elías $ 193.999 (tachado 450.000) · UP2 Don Salim · UP3 Cuenta de los Tuyos · UP4 Corte de Linaje a $ 74.999 (tachados 320/220/180 mil). DS con % Off 50 (ya estaban).
  - **Retrato AR** (`retrato-del-amor`, funnel `925facea…`): UP1 Asistente de Marta $ 193.999 (440.000) · UP2 Ritual de Año Nuevo · UP3 7 Señales · **UP4 El Corte de Linaje ✂️✨ nuevo** (producto creado con la IA de Impul, Editorial, con descripción propia) a $ 74.999 (240/160/180 mil). Los DS pasaron de `$ Off` 17.000/13.000/8.000 a **% Off 50**; UP4/DS4 copiados de UP3/DS3 y DS3 → UP4 en las dos ramas.
  - Generador: `OUTPUTS/scripts-vsl/tsl_hs_ar.py` + textos `tsl_hs_ar_textos.py` → `tsl_hs_ar/<tienda>/{UP,DS}n.html`. El HTML anterior de cada oferta quedó en el `localStorage` del panel (`hsar_bak_<vp|ra>_<UPn|DSn>`).
  - Impul redondea el 50 % en pesos: DS1 cobra **$ 97.000** (no 96.999,50) y DS2-4 **$ 37.500**.
  - Los «incluidos» de cada UP se chequearon contra los PDF reales: no se lista nada que el PDF no tenga.
- 🔧 **Corrección de Santiago (21/12/2026) — los «incluidos» van como los de ellos:**
  - **El valor de cada incluido va TACHADO** («Valor: ~~$ 150.000~~», tachado en rojo). Ahí está la oferta: nunca un valor sin tachar.
  - **Cada incluido lleva su foto** (3:2, 1100×734 WebP): la escena oscura con el libro de la colección, la tablet o el celular con el chat, y el regalo como caja de regalo con los libros. La tapa de cada foto es **un libro de la misma colección con el nombre del incluido** (arriba, chico, el nombre del producto; grande, el del incluido). La pastilla «INCLUIDO · N · DIGITAL» va encima de la foto.
  - Cómo se hacen: **ChatGPT de Santiago en su Chrome** (Nano Banana en AI Studio ya pide plan pago, 21/12). Una conversación por producto: se adjunta la tapa real del producto (la imagen del ebook en Impul) como referencia de estilo y se mandan las indicaciones de a una; ~20-40 s por foto. Indicaciones en `OUTPUTS/scripts-vsl/tsl_hs_ar_fotos.py`. Se suben a **Recursos** de cada tienda y los links quedan en `tsl_hs_ar_fotos_urls.json`; el generador las pone solo.
  - ⚠️ Al bajarlas de ChatGPT: cada imagen aparece **dos veces** en la página y las que salen de pantalla se desmontan. Hay que tomarlas por respuesta (`[data-response-body]`) y revisar una hoja de contactos antes de subir: así se cazaron 2 repetidas.
  - Fotos en `~/Desktop/Vidas Pasadas/.taller/pospagos-ar/fotos-tsl/` y `~/Desktop/retrato-del-amor/pospagos-tsl/fotos-tsl/`.
- ↩️ **21/12/2026 — Santiago: "No funcionó aumentarlo", vuelven los precios de antes** (la estructura TSL, el orden y los DS al 50 % quedan):
  - **Vidas Pasadas AR:** Elías $ 13.990 · Don Salim $ 23.990 · Cuenta de los Tuyos $ 32.990 · Corte de Linaje $ 16.990.
  - **Retrato AR:** Asistente $ 23.990 · Ritual de Año Nuevo $ 32.990 · 7 Señales $ 15.990 · Corte de Linaje $ 16.990 (nuevo: mismo precio que en VP, pedido de él).
  - Sólo se cambió el **Precio** de cada producto en Diseño de ebooks; el precio original (tachado) quedó igual que el «Valor total» de cada TSL. Las páginas usan `{price}`: la demo de Retrato cobra $ 23.990 en el UP1.
- ⚠️ Error de ellos: en las cajas el regalo dice «53 %» y aplica 50 %. En los nuestros el número cantado es 50.

## Preguntas abiertas
- Retrato AR (el modelo) tiene downsells de $15.990/$10.990/$7.990 (≈48–52 %), no exactamente 50: no se tocó porque no estaba en el pedido.
- Retrato DE (das-portrat-der-liebe) no tiene funnel de post-compra: falta armarlo.

## Relacionado
[[embudo-vsl-post-pago]] · [[retrato-del-amor]] · [[quizzes-reglas-de-armado]]

## Fuentes
- `OUTPUTS/moldes/tsl-pospago-ejemplo.html` (Santiago, 12/12/2026)
